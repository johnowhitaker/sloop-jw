# SPDX-License-Identifier: GPL-3.0-only
"""Tide • 72 BPM in D minor. Replaces all five parts in slot 8 and starts playback."""
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'tools'))
from jw import Midi, APP, TRACKS, put


def score():
    parts = [[] for _ in TRACKS]

    def hit(t, step, length, pitch, velocity, nudge=0):
        parts[t].append([step*96+nudge, int(length*96), pitch, velocity])

    # D pedal, a move to C, then back home. Leave the top octave to the flute.
    for bar, (root, chord) in enumerate([
            (38, [53, 57, 60]), (38, [55, 57, 62]),
            (36, [53, 55, 60]), (38, [50, 57, 60])]):
        b = bar*16
        hit(0, b, 10, root, 82)
        if bar != 3:
            hit(0, b+11, 3, 45 if bar < 2 else 43, 60, 5)
        for i, n in enumerate(chord):
            hit(1, b+2, 6, n, 53-i*3, i*12)
        for n in (root+12, chord[1]):
            hit(2, b, 15, n, 53)
        hit(4, b, 1, 0, 90)
        if bar != 3:
            hit(4, b+10, 1, 0, 60)
        hit(4, b+8, 1, 7, 48, 9)
        for step, v in [(2, 45), (6, 34), (10, 42), (14, 31)]:
            hit(4, b+step, .5, 13, v, 6)
        if bar % 2:
            hit(4, b+13, 1, 14, 42, 7)
    for step, n in [(12, 62), (15, 57), (39, 60), (42, 55), (58, 57)]:
        hit(3, step, 2, n, 52)
    return [dict(steps=64, notes=notes) for notes in parts]


def live(port, op=0, a=0, b=0, c=0):
    return port.ask(15, bytes([op, a, b, c]))[1:]


def start(port):
    live(port, 5, 0)
    live(port, 6, 255, 7)
    time.sleep(.2)
    live(port, 13, 208, 2, 8)
    for t, patch, part, mix in zip(TRACKS, [110, 45, 13, 31, 153], score(), [
            (83, 64, 0, 0, 4), (78, 58, 10, 10, 45), (49, 70, 9, 0, 43),
            (65, 75, 0, 27, 51), (80, 64, 0, 0, 15)]):
        live(port, 10, t, patch)
        live(port, 4, t, 7, 0)
        live(port, 4, t, 5, 64)  # neutral track filter
        for k, v in enumerate(mix):
            live(port, 4, t, k, v)
        port.ask(17, bytes([t, 7, 0]))
        put(port, t, 7, part)
        print(t, port.ask(2, bytes([t]))[4:20].rstrip(b'\0'), len(part['notes']))
    status = live(port)
    if any(status[45+22*t] != 7 for t in TRACKS):
        raise SystemExit('Check selected patterns before starting')
    live(port, 5, 1)
    time.sleep(.5)
    state = live(port)
    print('Playing', state[0] & 1, 'BPM', int.from_bytes(state[1:3], 'little')/10,
          'voices', state[11])


if __name__ == '__main__':
    if sys.argv[1:] != ['--play']:
        raise SystemExit('Use --play to replace slot 8 on all tracks')
    port = Midi(APP)
    print(port.info())
    start(port)
