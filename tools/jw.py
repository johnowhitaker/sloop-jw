#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
"""FM-1 local USB MIDI tools. Run via ./jw from the checkout."""
import argparse
import json
import struct
import subprocess
import time
from pathlib import Path

import rtmidi

APP = "FM-1 SLOOP 3"
TRACKS = (0, 1, 2, 4, 3)
S3 = b'\x7dS3'


def pack(raw):
    return bytes((int.from_bytes(raw[i:i+7], 'little') >> shift) & 127
                 for i in range(0, len(raw), 7)
                 for shift in range(0, min(7, len(raw)-i)*8, 7))


def unpack(data):
    return b''.join(sum(b << (7*j) for j, b in enumerate(data[i:i+8]))
                    .to_bytes(8, 'little')[:len(data[i:i+8])*7//8]
                    for i in range(0, len(data), 8))


class Midi:
    def __init__(self, name):
        self.rx = rtmidi.MidiIn()
        self.tx = rtmidi.MidiOut()
        self.rx.ignore_types(sysex=False)
        for port in (self.rx, self.tx):
            names = port.get_ports()
            if names.count(name) != 1:
                raise SystemExit(f'Need one {name} port. Found {names}')
            port.open_port(names.index(name))
        time.sleep(.25)

    def send(self, data):
        self.tx.send_message(list(b'\xf0' + data + b'\xf7'))

    def receive(self, timeout=2, retry=None):
        again = time.monotonic() + .5
        end = time.monotonic() + timeout
        while time.monotonic() < end:
            if retry and time.monotonic() >= again:
                retry()
                again = time.monotonic() + .5
            msg = self.rx.get_message()
            if msg and msg[0][0] == 240 and msg[0][-1] == 247:
                return bytes(msg[0][1:-1])
            if not msg:
                time.sleep(.0005)
        raise SystemExit('No SysEx reply. Check USB and close other editors.')

    def ask(self, cmd, data=b''):
        self.send(S3 + bytes([cmd]) + pack(data))
        reply = self.receive(retry=(lambda: self.send(S3 + bytes([1]))) if cmd == 1 else None)
        if reply[:4] != S3 + bytes([cmd]):
            raise SystemExit(f'Unexpected or refused reply {reply[:8].hex()}')
        return unpack(reply[4:])

    def info(self):
        data = self.ask(1)
        if data[:2] != bytes([2, 5]):
            raise SystemExit('Expected SLOOP 3 editor protocol 2')
        return dict(version=data[10:].split(b'\0')[0].decode(), project=data[3]+1,
                    protocol=data[0])

    def boot_send(self, cmd, body=b''):
        self.send(pack(bytes([0, 89, cmd]) + len(body).to_bytes(3, 'little')
                       + body + bytes([~sum(body) & 255])))

    def boot_read(self, cmd):
        msg = unpack(self.receive(8, (lambda: self.boot_send(18)) if cmd == 18 else None))
        if len(msg) < 7 or msg[1:3] != bytes([89, cmd]) or (sum(msg[6:]) & 255) != 255:
            raise SystemExit(f'Invalid bootloader response {msg[:8].hex()}')
        return msg[6:-1]


def flash():
    # Only install an area which has passed the entire build and simulator.
    subprocess.run(['shasum','-a','256','-c','build/fw/verified.sha256'], check=True)
    port = Midi('FM-1 Update')
    port.boot_send(0x12)
    info = port.boot_read(0x12)
    if info[:5] != b'MBOOT' or info[6] != 1 or int.from_bytes(info[10:14],'little') < 0x78000:
        raise SystemExit('Expected installed m-bootloader with room for FM-1 image')
    key = int.from_bytes(info[8:10], 'little')
    pkg = subprocess.check_output(['node','-e', """
const {buildPackage, checkPackage} = require('./web/fwpkg.js');
const area = new Uint8Array(require('fs').readFileSync('build/fw/fw.area'));
const p = buildPackage(area, +process.argv[1]);
const bad = checkPackage(p, +process.argv[1]);
if (bad || p.size > 0x78000) throw Error(bad || 'area too large');
process.stdout.write(p.pkg);
""", str(key)])
    print('Installing through m-bootloader. Keep USB and power connected.', flush=True)
    port.send(bytes([0x22, 0x24, 0x35, 127]))
    served = 0
    while True:
        req = port.boot_read(0x30)
        addr = int.from_bytes(req[1:5], 'little')
        n = int.from_bytes(req[5:8], 'little')
        if len(req) != 8 or n > 65536:
            raise SystemExit('Invalid package request')
        if addr == 0xf0000000:
            port.boot_send(0x30, req + bytes(n))
            time.sleep(.3)
            print('Transfer complete. Check the running version with ./jw info.')
            return
        port.boot_send(0x30, req + pkg[addr:addr+n].ljust(n, b'\xff'))
        served += n
        if served // 65536 != (served-n) // 65536:
            print(f'{served//1024} KiB served (check and write passes)', flush=True)


def read_pattern(port, track, slot):
    notes = []
    while True:
        data = port.ask(10, struct.pack('<BBHB', track, slot, len(notes), 1))
        t, p, steps, bpm, total, start, count = struct.unpack_from('<BBHHHHB', data)
        if (t != track or slot not in (p, 255) or start != len(notes)
                or total > 128 or (not count and total > start)):
            raise SystemExit('Inconsistent pattern response')
        slot = p
        for i in range(count):
            notes.append(list(struct.unpack_from('<HHBBBB', data, 11 + i*8)))
        if len(notes) == total:
            return dict(track=TRACKS.index(track)+1, slot=p+1, steps=steps, bpm=bpm, notes=notes)


def check_pattern(pattern):
    steps, rows = pattern['steps'], pattern['notes']
    if type(steps) != int or not 1 <= steps <= 128 or len(rows) > 128:
        raise SystemExit('Use 1–128 steps and at most 128 events')
    notes = []
    for row in rows:
        if len(row) not in (4, 6) or any(type(x) != int for x in row):
            raise SystemExit('Expected [tick, length, note, velocity, optional condition and ratchet]')
        at, length, note, velocity, cond, rat = row if len(row)==6 else row + [0, 1]
        if not (0 <= at < steps*96 and 12 <= length <= steps*96 and
                0 <= note <= 127 and 1 <= velocity <= 127 and 0 <= cond <= 255
                and 0 <= rat <= 119 and 1 <= (rat & 7) <= 4 and not rat & 8):
            raise SystemExit(f'Invalid note {row}')
        notes.append([at, length, note, velocity, cond, rat])
    return sorted(notes)


def put(port, track, slot, pattern):
    notes = check_pattern(pattern)
    steps = pattern['steps']
    for start in range(0, max(1, len(notes)), 60):
        part = notes[start:start+60]
        data = struct.pack('<BBHHB', track, slot, start, steps, len(part))
        data += b''.join(struct.pack('<HHBBBB', *row) for row in part)
        if struct.unpack('<BBH', port.ask(16, data)) != (track, slot, start+len(part)):
            raise SystemExit('Partial write. Read the pattern before retrying.')
    actual = read_pattern(port, track, slot)
    if sorted(actual['notes']) != notes or actual['steps'] != steps:
        raise SystemExit('Pattern readback mismatch')
    return actual


def sound(port, track):
    def name(raw):
        return raw.split(b'\0')[0].decode('utf8', 'replace').strip()

    patch = port.ask(2, bytes([track]))
    desc = port.ask(4, patch[1:2])
    params = []
    for k in range(48):
        lo, hi, label = struct.unpack_from('<hh8s', desc, 13+12*k)
        if name(label):
            value, = struct.unpack_from('<h', patch, 20+2*k)
            params.append(dict(id=k, name=name(label), value=value, min=lo, max=hi))
    return dict(track=TRACKS.index(track)+1, engine=name(desc[1:13]),
                preset=name(patch[4:20]), params=params)


def edit_sound(port, track, args):
    state = sound(port, track)
    if args.cmd == 'sound':
        return state
    found = [p for p in state['params'] if str(p['id']) == args.param or
             p['name'].casefold() == args.param.casefold()]
    if len(found) != 1:
        raise SystemExit('Use a unique parameter name or numeric id from ./jw sound')
    p = found[0]
    if not p['min'] <= args.value <= p['max']:
        raise SystemExit(f"Expected {p['min']} to {p['max']}")
    data = struct.pack('<BBh', track, p['id'], args.value)
    if port.ask(3, data) != data:
        raise SystemExit('Parameter acknowledgement mismatch')
    updated = sound(port, track)
    if not any(q['id'] == p['id'] and q['value'] == args.value for q in updated['params']):
        raise SystemExit('Parameter readback mismatch')
    return dict(track=args.track, name=p['name'], previous=p['value'], value=args.value)


def main():
    cli = argparse.ArgumentParser(description='SLOOP JW • FM-1 USB MIDI')
    sub = cli.add_subparsers(dest='cmd', required=True)
    sub.add_parser('info')
    sub.add_parser('flash').add_argument('--install', action='store_true', required=True)
    for name in ('get', 'put', 'sound', 'set'):
        parser = sub.add_parser(name)
        parser.add_argument('track', type=int, choices=range(1,6), help='1–4 synths, 5 drums')
        if name == 'set':
            parser.add_argument('param')
            parser.add_argument('value', type=int)
        if name in ('sound', 'set'):
            continue
        if name == 'put':
            parser.add_argument('file', type=Path)
        parser.add_argument('--slot', type=int, choices=range(1,9), help='default: playing slot')
    args = cli.parse_args()
    if args.cmd == 'flash':
        return flash()
    port = Midi(APP)
    result = port.info()
    if args.cmd in ('sound', 'set'):
        result = edit_sound(port, TRACKS[args.track-1], args)
    elif args.cmd != 'info':
        track = TRACKS[args.track-1]
        result = read_pattern(port, track, args.slot-1 if args.slot else 255)
        if args.cmd == 'put':
            pattern = json.loads(args.file.read_text())
            check_pattern(pattern)
            backups = Path(__file__).resolve().parents[1] / 'build' / 'history'
            backups.mkdir(parents=True, exist_ok=True)
            path = backups / f"{time.time_ns()}-t{args.track}-p{result['slot']}.json"
            path.write_text(json.dumps(result))
            import sys
            print(f'Previous notes: {path}', file=sys.stderr)
            result = put(port, track, result['slot']-1, pattern)
    print(json.dumps(result))


if __name__ == '__main__':
    main()
