#!/usr/bin/env python3
"""Check the generated .html overview against the .syx file.

usage: python3 check.py [bank.syx ...]      (default: all presets/*.syx)

Decodes the dumps independently of sid_patches.py and compares them with the
texts in the page: bassline steps, drum pattern cells, wavetable positions and
trigger matrix cells. The exit code is 1 if something differs.
"""
import html,os,re,sys
APP=os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
NOTES='C C# D D# E F F# G G# A A# B'.split()
EVENTS=['Note On','Note Off','ENV1 sustain','ENV2 sustain']+[f'LFO{i} period' for i in range(1,7)]+['Clock','Clock / 6','Clock / 24','MIDI Start']
TARGETS=['OSC1 L','OSC2 L','OSC3 L','OSC1 R','OSC2 R','OSC3 R','ENV1 attack','ENV2 attack','ENV1 release','ENV2 release']+[f'LFO{i} reset' for i in range(1,7)]+[f'WT{i} reset' for i in range(1,5)]+[f'WT{i} step' for i in range(1,5)]

def note(n): return f'{NOTES[n%12]}-{n//12-2}' if n>=24 else f'{NOTES[n%12]} (MIDI {n})'

def bassline(p,card):
    """yields (place, shown, expected)"""
    for caption,svg in re.findall(r'<figcaption>(.*?)</figcaption>(<svg class="roll".*?</svg>)',card,re.S):
        steps=re.findall(r'<title>Step (\d+): (.*?)</title>',svg)
        for pat in re.match(r'Pattern ([\d, ]+)',caption)[1].split(','):
            n=p[0x100+16*(int(pat)-1):][:16]; a=p[0x180+16*(int(pat)-1):][:16]
            for i in range(16):
                # a step is heard if its gate is set, or if slides connect it to a step with gate
                j=i; tied=False
                for _ in range(16):
                    if n[(j-1)%16]&0x40:
                        j=(j-1)%16
                        if n[j]&0x80: tied=True; break
                    else: break
                # the accent is taken over from the first step of a chain of slides
                k=i
                for _ in range(16):
                    if not n[(k-1)%16]&0x40: break
                    k=(k-1)%16
                if n[i]&0x80 or tied:
                    e=note(60+(n[i]&15)+(0,12,-12,24)[n[i]>>4&3])+(', accent' if a[k]&0x80 else '')+(', slide to next step' if n[i]&0x40 else '')+(', tied (no new attack)' if tied else '')
                else: e='rest'
                yield f'pattern {pat} step {i+1}',steps[i][1],e

def drum(p,card):
    for pat,label in re.findall(r'aria-label="Pattern (\d): (.*?)"',card):
        shown=[r.split(' ')[-1] for r in label.split('; ')]; exp=[]
        for t in range(8):
            g1,a1,g2,a2=p[0x100+32*(int(pat)-1)+4*t:][:4]
            exp.append(''.join('.xXo'[(g>>i&1)+2*(a>>i&1)] for g,a in ((g1,a1),(g2,a2)) for i in range(8)))
        rest='.'*16
        yield f'pattern {pat}',[r for r in shown if r!=rest],[r for r in exp if r!=rest]

def wavetable(p,card):
    for pos,text in re.findall(r'<title>Position (\d+) \(\w+h\): (.*?)</title>',card):
        v=p[0x180+int(pos)]; q=v&127
        if v==64: ok=['no change']
        elif v<128: ok=[f'relative {v-64:+d}']
        else:
            w='+'.join(n for b,n in ((1,'Tri'),(2,'Saw'),(4,'Pulse'),(8,'Noise')) if q&b) or ('off' if q else 'no waveform')
            if q&15: w+=(' (disabled)' if q&16 else '')+(' +Sync' if q&32 else '')+(' +Ring' if q&64 else '')
            ok=[f'{q} of 127',f'{q-64:+d} semitones',{0:'note off',1:'hold',124:'1st pressed key',125:'2nd pressed key',126:'3rd pressed key',127:'4th pressed key'}.get(q) or note(q),w]
        yield f'wavetable position {pos}',text,text if text in ok else ' / '.join(ok)

def triggers(p,card):
    for ev,tg,state in re.findall(r'<title>([^<]*?) → ([^<]*?): (not connected|added|removed|connected, as in init)</title>',card):
        i=TARGETS.index(tg); bit=p[0x140+3*EVENTS.index(ev)+i//8]>>(i%8)&1
        yield f'trigger {ev} to {tg}',state in ('added','connected, as in init'),bool(bit)

def check(syx):
    with open(syx,'rb') as f: d=f.read()
    with open(os.path.splitext(syx)[0]+'.html',encoding='utf-8') as f: page=f.read()
    cards={int(a):b for a,b in re.findall(r'<article id="p(\d+)"(.*?)</article>',page,re.S)}
    dumps=[m for m in re.findall(b'\xf0[^\xf0\xf7]*\xf7',d) if m[:5]==b'\xf0\0\0\x7e\x4b' and len(m)==1036]
    count={};bad=0
    for k,m in enumerate(dumps):
        p=[m[10+2*i]|m[11+2*i]<<4 for i in range(512)]
        if k+1 not in cards:
            if bytes(p[:16]).strip(b' \0'): bad+=1; print(f'{syx}: patch {k+1} is missing')
            continue
        card=html.unescape(cards[k+1])
        for f in ((wavetable,triggers),(bassline,),(drum,),(wavetable,))[p[16]&3]:
            for place,shown,exp in f(p,card):
                count[f.__name__]=count.get(f.__name__,0)+1
                if shown!=exp: bad+=1; print(f'{syx}: patch {k+1}, {place}: page shows {shown!r}, dump has {exp!r}')
    print(f'{os.path.basename(syx)}: {len(cards)} patches, '+', '.join(f'{n} {c}' for n,c in count.items())+f', {bad} differences')
    return bad

if __name__=='__main__':
    d=os.path.join(APP,'presets')
    files=sys.argv[1:] or sorted(os.path.join(d,f) for f in os.listdir(d) if f.lower().endswith('.syx'))
    sys.exit(1 if sum([check(f) for f in files]) else 0)
