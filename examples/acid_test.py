# SPDX-License-Identifier: GPL-3.0-only
"""The Well-Tempered Acid Test • 40 bars for SLOOP JW, D minor, 114 BPM.
Run with --install to replace the project, save all eight sections and play.
"""
import struct
import sys
import time
import zlib
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'tools'))
from jw import Midi, APP, TRACKS, check_pattern, put, read_pattern
from tide import live

# Interleaved half-bar chords voiced from D3. First pitch is the bass root.
chords = {
    'd': [50,53,57,62], 'g': [43,50,55,58], 'A': [45,52,55,61],
    'F': [41,48,53,57], 'C': [48,52,55,60], 'B': [46,50,53,58],
    'e': [40,50,55,58], 'D': [50,54,57,62], 'a': [45,52,57,60],
    'E': [40,50,56,59], 'G': [43,50,55,59],
}
changes = ['ddAAddgA', 'dAdACFBA',
           'dAgCFBeA', 'FCdaBgEA', 'BaCGgeAA',
           'dAdAdAdA', 'dAgCFBeA', 'dBgAeADD']
# A subject that leaps up a fifth and folds back down in sixteenths.
subject = [(0,62,3),(3,69,1),(4,65,2),(6,64,1),(7,62,1),
           (8,61,2),(10,64,1),(11,67,1),(12,70,2),(14,69,2),
           (16,65,3),(19,67,1),(20,69,2),(22,74,2),(24,70,2),
           (26,67,2),(28,64,1),(29,62,1),(30,61,2)]
# Tonal answer in the dominant, then a turn back towards D.
answer = [57,62,60,58,57,56,59,62,65,64,60,62,64,69,65,62,61,59,57]


def score(section):
    parts = [[] for _ in TRACKS]

    def add(t, x, pitch, length=1, v=80, lag=0):
        if x < 64:
            parts[t].append([x*96+lag, int(length*84), pitch, v])

    def theme(track, x, shift=0, reply=False, speed=1, v=88):
        for i,(at,n,dur) in enumerate(subject):
            pitch = answer[i] if reply else n
            add(track, x+at*speed, pitch+shift, dur*speed, v+(6 if at%4==0 else -6))

    def arch(track, at, name, shift=12, reverse=False):
        notes = chords[name][1:]
        order = [0,1,2,1,0,2,1,0]
        if reverse:
            order = [2-k for k in order]
        for j,k in enumerate(order):
            add(track, at+j, notes[k]+shift, .82, (82,56,67,52)[j%4])

    def bass(i, c):
        root = chords[c][0]-12
        if root < 32: root += 12
        x = 8*i
        add(0,x,root,2.7,95)
        add(0,x+3,root+12,.8,70)
        add(0,x+5,root+7,1.6,79)
        if i%2:
            target = chords[changes[section][(i+1)%8]][0]-12
            add(0,x+7,target-1 if target>=34 else target+11,.9,68)

    # T1 pedal, T2 upper manual, T3 answer, T4 hallucinatory descant, T5 kit.
    for i,c in enumerate(changes[section]):
        x = 8*i
        if section in (1,2,3,6,7) and not (section==7 and i>=6):
            bass(i,c)
        if section in (2,6):
            arch(1,x,c,12, bool((i+section//4)%2))
            add(2,x,chords[c][2],3,73)
            add(2,x+4,chords[c][3],3,78)
            for j,k in [(2,2),(5,1),(7,3)]:
                if section==6 or i%2:
                    add(3,x+j,chords[c][k]+24,1.3,58,5)
        if section==3:
            # Mirror the broken chord line across the speakers, an eighth behind.
            arch(3,x,c,12,i%2)
            for j,k in enumerate([3,2,1,2]):
                add(1,x+j*2,chords[c][k]+12,1.7,77)
            if i%2==0:
                for n in chords[c][1:]: add(2,x,n,7,59)
        if section==4:
            # B-A-C-H in German note names. Let the choir breathe.
            add(0,x,chords[c][0]-12,7.8,79)
            for n in chords[c][1:]: add(2,x,n,7.4,58)
            add(3,x+3,chords[c][2]+24,2,58)
            add(3,x+6,chords[c][1]+24,1,47)
        if section==7 and i<6:
            arch(1,x,c,12,i%2)
            for n in chords[c][1:]: add(2,x,n,6,68)

    if section==0:
        theme(1,0)
        theme(2,32,reply=True)
        for j,n in enumerate([65,64,62,64,65,67,69,67,65,64,62,60,58,57,55,57]):
            add(1,32+j*2,n+12,1.6,67)
    elif section==1:
        theme(1,0,12)
        theme(2,0,-12)
        for i in range(4,8):
            arch(1,i*8,changes[section][i],12,i%2)
        for j,n in enumerate([60,64,65,69,70,65,64,61]):
            add(2,32+j*4,n,3,70)
            add(3,34+j*4,n+12,2,61)
    elif section==4:
        for i,n in enumerate([70,69,72,71,70,67,64,61]):
            add(1,8*i,n,7,76)
    elif section==5:
        theme(0,0,-24,v=97)
        theme(2,16,0,v=73)
        theme(1,32,12)
        theme(3,48,12,reply=True,v=65)
        for i in range(4,8): bass(i,changes[section][i])
    elif section==7:
        for j,n in enumerate([70,69,72,71,70,67,64,61]):
            add(3,32+2*j,n+12,1.65,70)
        # Picardy third. A low D, a rolled major triad, then space for the tails.
        add(0,48,38,11,99)
        for t in (1,2,3):
            for j,n in enumerate([50,57,62,66]):
                add(t,48,n+(12 if t!=2 else 0),9,72 if t!=3 else 54,j*17)

    for bar in range(4):
        b=bar*16
        if section==0 or (section==5 and bar==0): continue
        if section==7 and bar==3:
            add(4,b,0,1,99); add(4,b,11,1,64)
            continue
        if section==4:
            add(4,b,0,1,68); add(4,b+10,7,1,50)
            continue
        kicks = [0,6,10] if section in (1,3,5) else [0,4,8,12]
        for k in kicks: add(4,b+k,0,1,103 if k==0 else 87)
        for k in (4,12): add(4,b+k,3 if section in (2,6) else 2,1,80,5)
        for k in (2,6,10,14): add(4,b+k,5 if k==14 else 4,1,71 if k%8==2 else 54,4)
        if section in (3,6):
            for k in (1,7,9,15): add(4,b+k,13,1,46,7)
        if bar==3 or (bar==2 and section==7):
            for k in range(4): add(4,b+12+k,10 if k<2 else 9,1,48+k*11)
    return [dict(steps=64,notes=notes) for notes in parts]


# Each scene can change timbre independently of the other movements.
patches = [
    [110,25,98,37,159], [110,25,98,37,159], [4,25,94,31,159],
    [34,42,13,123,160], [110,98,71,37,157], [4,25,98,42,159],
    [4,25,95,37,159], [110,25,98,37,159],
]
# 40 bars. Reprise the circle of fifths after the breakdown, then go to the coda.
order = [0,1,2,3,4,5,2,6,1,7]


def project(port,kind):
    buf = bytearray()
    while True:
        r = port.ask(5,struct.pack('<BBIH',kind,0,len(buf),384))
        total,crc = struct.unpack_from('<II',r,6)
        if len(r)<=14:
            raise RuntimeError('Short project read')
        buf.extend(r[14:])
        if len(buf)>=total: break
    if len(buf)!=total or zlib.crc32(buf)!=crc:
        raise RuntimeError('Project checksum mismatch')
    return bytes(buf)


def combo(port,button,key):
    live(port,1,button,1)
    try:
        time.sleep(.07)
        live(port,2,key,1)
        time.sleep(.08)
    finally:
        live(port,2,key,0)
        time.sleep(.05)
        live(port,1,button,0)
    time.sleep(.15)


def save(port):
    for _ in range(2):
        combo(port,8,7)  # HOME + white 5
        for _ in range(20):
            status = live(port)
            msg = status[21:45].split(b'\0')[0]
            if msg==b'PROJECT SAVED':
                return
            time.sleep(.08)
    raise RuntimeError(f'Save unconfirmed: {msg}')


def song(port):
    events = b''.join(struct.pack('<HB5B',4*i,0,*([n]*5)) for i,n in enumerate(order))
    body = struct.pack('<BBH',0,len(order),4*len(order))+events
    port.ask(18,body)
    r = port.ask(18,b'\0')
    if r[:4]+r[7:]!=body: raise RuntimeError('Song readback failed')


def install(port):
    music = [score(i) for i in range(8)]
    for section in music:
        for part in section: check_pattern(part)
    history = Path(__file__).resolve().parents[1]/'build'/'history'
    history.mkdir(parents=True,exist_ok=True)
    before = history/f'{time.time_ns()}-before-acid.s3p'
    before.write_bytes(project(port,2))
    print('Previous project',before)
    live(port,5,0)
    live(port,13,116,4,5)  # 1140 tenths
    live(port,14,5,15,100)
    for t in TRACKS:
        live(port,4,t,7,0)
        for k,val in enumerate([2,97,0,100]): live(port,16,t,k,val)
    # Commit the currently active section before moving on. Otherwise the
    # device restores the old take when switching away from a live edit.
    mix = [(80,64,0,3,5),(78,50,12,22,30),(68,77,20,6,35),
           (64,83,18,39,51),(82,64,0,0,9)]
    for slot in reversed(range(8)):
        live(port,6,255,slot)
        time.sleep(.1)
        for t,patch,part,strip in zip(TRACKS,patches[slot],music[slot],mix):
            live(port,10,t,patch)
            for k,val in enumerate((*strip,64)): live(port,4,t,k,val)
            port.ask(17,bytes([t,slot,0]))
            put(port,t,slot,part)
        if slot==0: song(port)
        save(port)
        print('Saved',slot+1,live(port)[21:45].strip(b'\0'))
    for slot in range(8):
        for t,part in zip(TRACKS,music[slot]):
            actual=read_pattern(port,t,slot)
            if actual['steps']!=64 or sorted(actual['notes'])!=check_pattern(part):
                raise RuntimeError(f'Pattern mismatch {slot+1}, track {t}')
    stored=project(port,0)
    if stored!=project(port,2): raise RuntimeError('Saved and working projects differ')
    path=history/'well-tempered-acid-test.s3p'
    path.write_bytes(stored)
    print('Verified all 40 patterns and project',path)
    if not live(port)[0]&8: combo(port,9,21)  # SAVE + white 13
    if not live(port)[0]&8: raise RuntimeError('Check SONG mode')
    live(port,5,1)
    time.sleep(.4)
    print('Transport flags', live(port)[0])


if __name__=='__main__':
    if sys.argv[1:]!=['--install']:
        raise SystemExit('Use --install to replace all eight slots and start playback')
    port=Midi(APP)
    print(port.info())
    install(port)
