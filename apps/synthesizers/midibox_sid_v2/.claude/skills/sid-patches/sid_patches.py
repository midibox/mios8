#!/usr/bin/env python3
"""Generate the .html overview of a MIDIbox SID V2 patch bank (.syx).

usage: python3 sid_patches.py [-o out.html] [bank.syx ...]

Without file names all presets/*.syx of the application are converted. The page
is written next to the .syx file (same name, .html) unless -o is given. It is
self-contained (inline CSS and SVG) and depends only on the .syx file and on the
sources of this repository, so the same input always gives the same output.

Every patch is compared with the init patch of its engine:
  src/sid_preset_{lead,bassline,drum,multi}.inc   init patches
  doc/mbsidv2_parameter_chart.txt                 names for knob/WT assignments
The meaning of the patch bytes is described in doc/mbsidv2_sysex_implementation.txt.

Structure: formats, parameter tables of the Bassline engine, small graphics,
wavetable graph, one function per engine (lead, bass, drum, multi), page.
Python 3.6 or newer, standard library only.
"""
import argparse,html,math,os,re,sys
from collections import Counter
APP=os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
esc=lambda s:html.escape(str(s),quote=True)
# ---------------------------------------------------------------- data
ENGINES=['Lead','Bassline','Drum','Multi']
def read(*path):
    with open(os.path.join(APP,*path),encoding='latin-1') as f: return f.read().splitlines()
def load_init(engine):
    """512 bytes of the init patch, from the "db" lines of the firmware source"""
    r=[]
    for l in read('src',f'sid_preset_{engine.lower()}.inc'):
        m=re.match(r"\s*db\s+(.*)",l)
        if m:
            for a,h,z in re.findall(r"'(.)'|0x([0-9a-fA-F]{2})|\b(\d+)\b",m[1].split(';')[0]): r.append(ord(a) if a else int(h,16) if h else int(z))
    if len(r)!=512: sys.exit(f'init patch of the {engine} engine has {len(r)} instead of 512 bytes')
    return r
INI=[load_init(e) for e in ENGINES]; I=INI[1]
def load_names():
    """parameter names of the four engines, used for knob and wavetable assignments"""
    r=[{},{},{},{}]; cur=None
    for l in read('doc','mbsidv2_parameter_chart.txt'):
        if l.startswith('Parameter Chart'): cur=[i for i,n in enumerate(ENGINES) if n in l][0]
        m=re.match(r'\s*(\d+) \| ([0-9A-F]{2})h \| (\S.*?)\s*\|',l)
        if m and cur is not None: r[cur][int(m[1])]=m[3]
    return r
PNE=load_names()
def load_bank(name):
    """list of (bank, patch, 512 bytes); other SysEx strings in the file are ignored"""
    with open(name,'rb') as f: d=f.read()
    r=[];skipped=0
    for m in re.findall(b'\xf0[^\xf0\xf7]*\xf7',d):
        if m[:5]!=b'\xf0\x00\x00\x7e\x4b' or len(m)!=1036 or m[6]!=2 or m[7] not in (0,8): skipped+=1; continue
        if sum(m[10:1035])&127: sys.exit(f'{name}: wrong checksum in the dump of patch {m[9]+1}')
        r.append((m[8],m[9],[m[i]&15|(m[i+1]&15)<<4 for i in range(10,1034,2)]))
    if not r: sys.exit(f'{name}: no MIDIbox SID V2 patch dump found')
    if skipped: print(f'{name}: {skipped} other SysEx string(s) ignored',file=sys.stderr)
    return r
# ---------------------------------------------------------------- formats
num=lambda v:str(v)
def sg(c): return lambda v:'0' if v==c else f'{v-c:+d}'.replace('-','−')
onoff=lambda v:'on' if v else 'off'
def wave(v):
    if not v&15: return 'off'
    w='+'.join(n for b,n in ((1,'Tri'),(2,'Saw'),(4,'Pulse'),(8,'Noise')) if v&b)
    return w+(' (disabled)' if v&16 else '')+(' +Sync' if v&32 else '')+(' +Ring' if v&64 else '')
def chn(v): return ' '.join(n for b,n in ((1,'O1'),(2,'O2'),(4,'O3'),(8,'Ext')) if v&b) or 'none'
def fmode(v): return ('+'.join(n for b,n in ((16,'LP'),(32,'BP'),(64,'HP')) if v&b) or 'none')+(' O3off' if v&128 else '')
LW=['Sine','Triangle','Saw','Pulse','Random','Pos. Sine','Pos. Triangle','Pos. Saw','Pos. Pulse']
lw=lambda v:LW[v] if v<9 else f'#{v}'
CR='off,16 bars,14 bars,12 bars,10 bars,9 bars,8 bars,7 bars,6 bars,5 bars,4 bars,3.5 bars,3 bars,2.5 bars,2 bars,1.5 bars,1 bar,1/2.,1/1T,1/2,1/4.,1/2T,1/4,1/8.,1/4T,1/8,1/16.,1/8T,1/16,1/32.,1/16T,1/32'.split(',')
NN=['C','C#','D','D#','E','F','F#','G','G#','A','A#','B']
note=lambda n:f'{NN[n%12]}-{n//12-2}' if n>=24 else f'{NN[n%12]} (MIDI {n})'
pw=lambda v:f'{v*100/4096:.0f} %'
octv=lambda v:'0' if not v&7 else (f'+{v&7}' if not v&4 else f'−{8-(v&7)}')+' oct'
casg=lambda v:'+'.join(n for b,n in ((1,'Atk'),(2,'Dec'),(4,'Rel')) if v&b) or 'none'
pname=lambda e,v:'none' if v==0 else PNE[e].get(v,f'unassigned parameter #{v}')
pasg=lambda v:pname(1,v)
pmd=lambda v:['Portamento','Const. time','Glissando','Glissando+CT'][v]
# ---------------------------------------------------------------- parameter table
# (group, label, menu item, offsets, getter, format, range(lo,hi,centre) or None, silent(p,base)->reason or None)
VOICE=[];SIDE=[];GLOB=[]
b=lambda o,sh=0,m=255:(lambda p,B:(p[B+o]>>sh)&m)
def V(g,l,mn,offs,get,f,r=None,sil=None): VOICE.append((g,l,mn,offs,get,f,r,sil))
sync=lambda w:(w&15) and (w&0x60)
def o_off(n):
    wo={2:0x40,3:0x48}[n]
    def f(p,B): return f'OSC{n} is off' if not p[B+wo]&15 else None
    return f
def o_pitch(n):
    # pitch of a silent OSC2 still matters if OSC3 is synced to or ring-modulated by it
    def f(p,B):
        if p[B+{2:0x40,3:0x48}[n]]&15: return None
        nxt=p[B+(0x48 if n==2 else 0x01)]
        return None if sync(nxt) else f'OSC{n} is off'
    return f
def nopulse(wo):
    def f(p,B): return None if (p[B+wo]&4 and not p[B+wo]&8) else 'no pulse waveform selected'
    return f
G='Oscillator 1 (master)'
V(G,'Waveform','OSC Wav',(1,),b(1),wave)
V(G,'Pulsewidth','OSC PW',(4,5),lambda p,B:p[B+4]|(p[B+5]&15)<<8,pw,(0,4095,2048),nopulse(1))
for l,mn,o,sh in (('Attack','Atk',2,4),('Decay','Dec',2,0),('Sustain','Sus',3,4),('Release','Rel',3,0)): V(G,'VCA '+l,'OSC '+mn,(o,),b(o,sh,15),num,(0,15,None))
V(G,'VCA Delay','OSC Del',(7,),b(7),num,(0,255,None))
V(G,'Transpose','OSC Trn',(8,),b(8,0,127),sg(64),(0,127,64))
V(G,'Finetune','OSC Fin',(9,),b(9),sg(128),(0,255,128))
V(G,'Pitch range','OSC PRn',(10,),b(10,0,127),num,(0,127,None))
V(G,'Portamento','OSC Por',(11,),b(11),num,(0,255,None))
V(G,'Portamento mode','OSC PMd',(0,),b(0,0,3),pmd)
V(G,'Gate always on','OSC GSA',(0,),b(0,2,1),onoff)
for n,o in ((2,0x40),(3,0x48)):
    G=f'Oscillator {n} (slave)'
    V(G,'Waveform',f'O23 Wv{n}/SR{n}',(o,),b(o),wave)
    V(G,'Pulsewidth',f'O23 PW{n}',(o+1,o+2),lambda p,B,o=o:p[B+o+1]|(p[B+o+2]&15)<<8,pw,(0,4095,2048),(lambda n,o:lambda p,B:o_off(n)(p,B) or nopulse(o)(p,B))(n,o))
    V(G,'Octave',f'O23 Oc{n}',(o+3,),b(o+3,0,7),octv,None,o_pitch(n))
    V(G,'Static note',f'O23 Nt{n}',(o+4,),b(o+4,0,127),lambda v:note(v) if v else 'off',None,o_pitch(n))
for n,o in ((1,0x14),(2,0x1b)):
    G=f'LFO {n}'
    V(G,'On','',(o,),b(o,0,1),onoff)
    V(G,'Waveform','LFO Wav',(o,),b(o,4,15),lw)
    V(G,'Rate','LFO Rte',(o+2,o),lambda p,B,o=o:(p[B+o+2],(p[B+o]>>2)&1),lambda v:CR[v[0]>>3] if v[1] else str(v[0]),(0,255,None))
    V(G,'Depth pitch','LFO D.P',(o+1,),b(o+1),sg(128),(0,255,128))
    V(G,'Depth pulsewidth','LFO DPW',(o+5,),b(o+5),sg(128),(0,255,128))
    V(G,'Depth filter','LFO D.F',(o+6,),b(o+6),sg(128),(0,255,128))
    V(G,'Clock sync','LFO CSn',(o,),b(o,2,1),onoff)
    V(G,'Note sync','LFO Snc',(o,),b(o,1,1),onoff)
    V(G,'One shot','LFO One',(o,),b(o,3,1),onoff)
    V(G,'Delay','LFO Del',(o+3,),b(o+3),num,(0,255,None))
    V(G,'Phase','LFO Phs',(o+4,),b(o+4),num,(0,255,None))
G='Envelope and accent'
V(G,'Depth pitch','ENV D.P',(0x23,),b(0x23),sg(128),(0,255,128))
V(G,'Depth pulsewidth','ENV DPW',(0x24,),b(0x24),sg(128),(0,255,128))
V(G,'Depth filter','ENV D.F',(0x25,),b(0x25),sg(128),(0,255,128))
for l,mn,o in (('Attack','Att',0x26),('Decay','Dec',0x27),('Decay on accent','DcA',0x30),('Sustain','Sus',0x28),('Release','Rel',0x29)): V(G,l,'ENV '+mn,(o,),b(o),num,(0,255,None))
V(G,'Curve','ENV Cur',(0x2a,),b(0x2a),sg(128),(0,255,128))
V(G,'Curve used for','ENV CAs',(0x22,),b(0x22,4,7),casg)
V(G,'Clock sync','ENV',(0x22,),b(0x22,7,1),onoff)
V(G,'Accent amount','ENV Acc',(6,),b(6),num,(0,255,None))
G='Sequencer'
V(G,'Sequencer','SQC On',(0x10,),b(0x10,1,1),onoff)
V(G,'Start pattern','SQC Seq',(0x2c,),b(0x2c,0,15),lambda v:str(v+1) if v<8 else 'off')
V(G,'Clock divider','SQC Spd',(0x2b,),b(0x2b,0,63),lambda v:str(v+1),(0,63,None))
V(G,'Change on bar','SQC S16',(0x2b,),b(0x2b,7,1),onoff)
V(G,'Length','SQC Len',(0x2d,),b(0x2d,0,15),lambda v:f'{v+1} steps',(0,15,None))
V(G,'Parameter track','SQC Par',(0x2e,),b(0x2e),pasg)
V(G,'Legato','CFG Leg',(0x10,),b(0x10,0,1),onoff)
V(G,'SusKey','CFG SuK',(0x10,),b(0x10,2,1),onoff)
G='Arpeggiator'
arp=lambda p,B:None if p[B+12]&1 else 'arpeggiator is off'
V(G,'Arpeggiator','ARP On',(12,),b(12,0,1),onoff)
V(G,'Mode flags','ARP',(12,),b(12,1,127),lambda v:f'0x{v:02x}',None,arp)
V(G,'Speed','ARP Spd',(13,),b(13,0,63),lambda v:str(v+1),(0,63,None),arp)
V(G,'Easy chord','ARP Esy',(13,),b(13,6,1),onoff,None,arp)
V(G,'One shot','ARP One',(13,),b(13,7,1),onoff,None,arp)
V(G,'Gate length','ARP GLn',(14,),b(14,0,31),lambda v:str(v+1),(0,31,None),arp)
V(G,'Octave range','ARP Rng',(14,),b(14,5,7),lambda v:str(v+1),(0,7,None),arp)
G='Filter'
F=[(G,'Channels','FIL Chn',(0,),b(0,0,15),chn,None,None),
 (G,'Mode','FIL Mod',(0,),b(0,0,0xf0),fmode,None,None),
 (G,'CutOff','FIL Cut',(1,2),lambda p,B:p[B+1]|(p[B+2]&15)<<8,num,(0,4095,None),None),
 (G,'Interpolation','FIL FIP',(2,),b(2,7,1),onoff,None,None),
 (G,'Resonance','FIL Res',(3,),b(3),num,(0,255,None),'RES'),
 (G,'Key tracking','FIL KTr',(4,),b(4),num,(0,255,None),None)]
KN=['Knob 1','Knob 2','Knob 3','Knob 4','Knob 5','Velocity','Pitch bender','Aftertouch']
gb=lambda o,sh=0,m=255:(lambda p,B:(p[o]>>sh)&m)
def S(g,l,mn,offs,get,f,r=None,sil=None): GLOB.append((g,l,mn,offs,get,f,r,sil))
S('Global','Volume','CFG Vol',(0x52,),gb(0x52,0,127),num,(0,127,None))
S('Global','Oscillator detune','O23 Det',(0x51,),gb(0x51),num,(0,255,None))
S('Global','Oscillator phase','O23 Phs',(0x53,),gb(0x53),lambda v:'free running' if not v else ('synced' if v==1 else f'offset {v}'))
S('Global','ADSR bug workaround','CFG ABW',(0x12,),gb(0x12,0,1),onoff)
for k,n in enumerate(KN):
    o=0x18+5*k
    S('Knobs',n+' controls','KNB',(o,),gb(o),pasg)
    S('Knobs',n+' controls also','KNB',(o+1,),gb(o+1),pasg)
    S('Knobs',n+' minimum','KNB',(o+3,),gb(o+3),num,(0,255,None))
    S('Knobs',n+' maximum','KNB',(o+4,),gb(o+4),num,(0,255,None))
    S('Knobs',n+' stored position','KNB',(o+2,),gb(o+2),num,(0,255,None),lambda p,B:'not applied when the patch is loaded')
ORDER=['Oscillator 1 (master)','Oscillator 2 (slave)','Oscillator 3 (slave)','Filter','Envelope and accent','LFO 1','LFO 2','Sequencer','Arpeggiator','Global','Knobs']
def scal(v): return v[0] if isinstance(v,tuple) else v
def track(r,iv,lv,rv):
    if not r: return ''
    lo,hi,c=r; X=lambda v:4+92*(v-lo)/(hi-lo); s='<svg class="tr" viewBox="0 0 100 12" aria-hidden="true"><path class="ax" d="M4 6H96"/>'
    if c is not None: s+=f'<path class="ax" d="M{X(c):.1f} 3V9"/>'
    for v in sorted({scal(x) for x in iv}): s+=f'<path class="in" d="M{X(v):.1f} 1V11"/>'
    if rv is not None: s+=f'<path class="R" d="M{X(scal(rv)):.1f} 2.2l3.8 3.8l-3.8 3.8l-3.8 -3.8z"/>'
    if lv is not None: s+=f'<circle class="{"L" if rv is not None or lv is not None else ""}" cx="{X(scal(lv)):.1f}" cy="6" r="2.9"/>'
    return s+'</svg>'
def delta(p):
    """returns rows per group, silent rows, covered bytes"""
    rows={g:[] for g in ORDER}; quiet=[]; cov=set(range(16))
    def side(t,p,B):
        g,l,mn,offs,get,f,r,sil=t; a=get(I,B); v=get(p,B); ch=a!=v; why=None
        if ch:
            if sil=='RES': why='SID uses only the upper 4 bits' if a>>4==v>>4 else None
            elif sil: why=sil(p,B)
            elif f is wave and f(a)==f(v): why='off in both cases'
        return a,v,ch,why
    for tab,BL,BR in ((VOICE,0x60,0xb0),(F,0x54,0x5a)):
        for t in tab:
            g,l,mn,offs,get,f,r,sil=t
            for B in (BL,BR): cov|={B+o for o in offs}
            ia,va,ca,wa=side(t,p,BL); ib,vb,cb,wb=side(t,p,BR)
            for c,w,i,v,s in ((ca,wa,ia,va,'L'),(cb,wb,ib,vb,'R')):
                if c and w: quiet.append((g+' '+s,l,f(i),f(v),w))
            sa,sb=ca and not wa,cb and not wb
            if sa or sb:
                init=esc(f(ia)) if f(ia)==f(ib) else f'<i class="tl">L</i> {esc(f(ia))} <i class="tr_">R</i> {esc(f(ib))}'
                tip=f'{mn} · address '+', '.join(f'0x{BL+o:03x}/0x{BR+o:03x}' for o in offs)
                cell=lambda s,v,c:f'<td class="{c}">{esc(f(v))}</td>' if s else '<td class="eq">=</td>'
                rows[g].append(f'<tr title="{esc(tip)}"><th>{esc(l)}</th><td class="ini">{init}</td>{cell(sa,va,"vl")}{cell(sb,vb,"vr")}<td>{track(r,(ia,ib),va,vb)}</td></tr>')
    for t in GLOB:
        g,l,mn,offs,get,f,r,sil=t; cov|=set(offs); i,v,c,w=side(t,p,0)
        if c and w: quiet.append((g,l,f(i),f(v),w))
        elif c: rows[g].append(f'<tr title="{esc(mn)} · address {", ".join(f"0x{o:03x}" for o in offs)}"><th>{esc(l)}</th><td class="ini">{esc(f(i))}</td><td class="vg" colspan="2">{esc(f(v))}</td><td>{track(r,(i,),v,None).replace(chr(34)+"L"+chr(34),chr(34)+"g"+chr(34))}</td></tr>')
    for o in range(16,256):
        if I[o]!=p[o] and o not in cov: quiet.append(('Reserved',f'byte 0x{o:03x}',I[o],p[o],'not used by the firmware'))
    # reserved bits inside covered bytes
    mask={0x03:0xf8,0x02:0xf0}
    for B,n in ((0x60,'L'),(0xb0,'R')):
        for o,m in ((0x43,0xf8),(0x4b,0xf8),(0x44,0x80),(0x4c,0x80),(0x42,0xf0),(0x4a,0xf0),(5,0xf0),(8,0x80),(0,0xf8),(0x10,0xf8),(0x22,0x0f),(0x2b,0x40),(0x2c,0xf0),(0x2d,0xf0)):
            if (p[B+o]^I[B+o])&m: quiet.append(('Reserved '+n,f'byte 0x{B+o:03x}, reserved bits',f'0x{I[B+o]:02x}',f'0x{p[B+o]:02x}','not used by the firmware'))
    # every differing byte must be visible somewhere
    for o in range(16,256):
        if I[o]==p[o]: continue
        hit=any(t[4](I,B)!=t[4](p,B) for tab,Bs in ((VOICE,(0x60,0xb0)),(F,(0x54,0x5a)),(GLOB,(0,))) for t in tab for B in Bs if o in {B+x for x in t[3]})
        if not hit and not any(f'0x{o:03x}' in q[1] for q in quiet): quiet.append(('Reserved',f'byte 0x{o:03x}, reserved bits',f'0x{I[o]:02x}',f'0x{p[o]:02x}','not used by the firmware'))
    return rows,quiet
# ---------------------------------------------------------------- sequences
def steps(p,s):
    r=[]
    for i in range(16):
        n,a=p[0x100+s*16+i],p[0x180+s*16+i]
        r.append(dict(m=60+(n&15)+{0:0,1:12,2:-12,3:24}[(n>>4)&3],slide=n>>6&1,gate=n>>7,acc=a>>7))
    # looped playback, as in SIDSE_B_SEQ: a slide keeps the gate open until the next step,
    # and the accent of the previous step is kept in this case
    held=False; ps=0; acc=0
    for _ in range(3):
        for x in r:
            x['tied']=bool(held and ps)
            x['on']=bool(x['gate'] or x['tied'])
            if not ps: acc=x['acc']
            x['eacc']=acc; held=x['on']; ps=x['slide']
    return r
def seqkey(p,s): return tuple(p[0x100+s*16:0x110+s*16]),tuple(v&128 for v in p[0x180+s*16:0x190+s*16])
IK=seqkey(I,0)
CW,RH=17,4.0
def roll(st,lo,hi,num_):
    H=(hi-lo+1)*RH; W=16*CW; x0=22; h=H+12
    Y=lambda m:(hi-m)*RH
    s=[f'<svg class="roll" viewBox="0 0 {x0+W+1} {h:.0f}" role="img" aria-label="Pattern {num_}: '+esc(' '.join((note(x["m"])+("!" if x["eacc"] else "")+("~" if x["slide"] else "")) if x["on"] else '.' for x in st))+'">']
    for m in range(lo,hi+1):
        if m%12 in (1,3,6,8,10): s.append(f'<path class="bk" d="M{x0} {Y(m)+RH/2:.1f}h{W}"/>')
        if m%12==0: s.append(f'<path class="oc" d="M{x0} {Y(m)+RH:.1f}h{W}"/><text x="{x0-3}" y="{Y(m)+RH:.1f}">{note(m)}</text>')
    for i in range(17): s.append(f'<path class="{"b4" if i%4==0 else "b1"}" d="M{x0+i*CW} 0V{H:.0f}"/>')
    for i,x in enumerate(st):
        X=x0+i*CW; y=Y(x['m'])
        nx=st[(i+1)%16]
        c='na' if x['eacc'] else 'nn'
        s.append(f'<g><title>Step {i+1}: '+(f'{note(x["m"])}'+(', accent' if x['eacc'] else '')+(', slide to next step' if x['slide'] else '')+(', tied (no new attack)' if x['tied'] else '') if x['on'] else 'rest')+f'</title><rect class="hit" x="{X}" y="0" width="{CW}" height="{h:.0f}"/>')
        if x['on']:
            w=CW if x['slide'] else CW*4/6
            s.append(f'<rect class="{c}" x="{X+.5:.1f}" y="{y:.1f}" width="{w-.5 if not x["slide"] else CW-.5:.1f}" height="{RH}" rx="1"/>')
            if x['slide'] and nx['m']!=x['m'] and i<15: s.append(f'<path class="{c} gl" d="M{X+CW} {y+RH/2:.1f}V{Y(nx["m"])+RH/2:.1f}"/>')
        if x['on'] and x['eacc']: s.append(f'<path class="na" d="M{X+CW/3-3:.1f} {H+10:.1f}l3 -6l3 6z"/>')
        s.append('</g>')
    return ''.join(s)+'</svg>'
def mini(st):
    ms=[x['m'] for x in st if x['on']] or [60]; lo,hi=min(ms),max(ms); rng=max(hi-lo,12)
    return '<svg class="mini" viewBox="0 0 64 18" aria-hidden="true">'+''.join(f'<rect class="{"na" if x["eacc"] else "nn"}" x="{i*4}" y="{15.0-14*(x["m"]-lo)/rng:.1f}" width="{4 if x["slide"] else 2.8}" height="2.4"/>' for i,x in enumerate(st) if x['on'])+'</svg>'
bits=lambda o,sh=0,m=255:(lambda p,B:(p[B+o]>>sh)&m)
# ------------------------------------------------ small graphics
def glyph(v,w=34,h=14):
    """waveform(s) of an oscillator"""
    if v&16 or not v&15: return f'<svg class="gly" viewBox="0 0 {w} {h}" style="width:{w}px"><path class="goff" d="M2 {h/2}H{w-2}"/></svg>'
    sh=[]
    if v&8: sh=[[(0,.5),(.08,.1),(.16,.8),(.24,.3),(.32,.95),(.4,.2),(.5,.6),(.58,0),(.66,.7),(.74,.25),(.84,.9),(.92,.4),(1,.5)]]
    else:
        if v&1: sh.append([(0,1),(.25,0),(.5,1),(.75,0),(1,1)])
        if v&2: sh.append([(0,1),(.5,0),(.5,1),(1,0),(1,1)])
        if v&4: sh.append([(0,1),(0,0),(.25,0),(.25,1),(.5,1),(.5,0),(.75,0),(.75,1),(1,1)])
    W=(w-2)/len(sh); s=''
    for i,q in enumerate(sh): s+='<path class="gon" d="M'+'L'.join(f'{1.5+i*W+x*(W-3):.1f} {1.5+y*(h-3):.1f}' for x,y in q)+'"/>'
    return f'<svg class="gly" viewBox="0 0 {w} {h}" style="width:{w}px">{s}</svg>'
def lfog(w):
    sin=[(i/24,.5-.5*math.sin(i/24*2*math.pi)) for i in range(25)]
    S_={0:sin,1:[(0,.5),(.25,0),(.75,1),(1,.5)],2:[(0,1),(1,0),(1,1)],3:[(0,1),(0,0),(.5,0),(.5,1),(1,1)],4:[(0,.4),(.2,.4),(.2,.9),(.4,.9),(.4,.1),(.6,.1),(.6,.6),(.8,.6),(.8,.2),(1,.2)]}
    q=S_.get(w if w<5 else w-5,sin)
    if w>4: q=[(x,y*.5) for x,y in q]
    return '<svg class="gly" viewBox="0 0 22 12" style="width:22px"><path class="gax" d="M1 6H21"/><path class="gon" d="M'+'L'.join(f'{1+x*20:.1f} {1+y*10:.1f}' for x,y in q)+'"/></svg>'
def adsr(ad,sr,w=56,h=16):
    a,d_,s,r=ad>>4,ad&15,sr>>4,sr&15; X=[1]; 
    for q in (a,d_): X.append(X[-1]+1+q*.9)
    X.append(X[-1]+9); X.append(X[-1]+1+r*.9); y=lambda l:1.5+(h-3)*(1-l)
    pts=[(X[0],0),(X[1],1),(X[2],s/15),(X[3],s/15),(X[4],0)]; w=round(X[4]+1.5)
    return f'<svg class="gly" viewBox="0 0 {w} {h}" style="width:{w}px;height:{h}px"><path class="gfill" d="M'+'L'.join(f'{x:.1f} {y(l):.1f}' for x,l in pts)+'"/></svg>'
def meter(v,i,r):
    if not r: return ''
    lo,hi,c=r; X=lambda q:1+58*(q-lo)/(hi-lo); x0=X(c) if c is not None else X(lo); x1=X(v)
    return f'<svg class="mt" viewBox="0 0 60 6" aria-hidden="true"><path class="ax" d="M1 3H59"/><path class="mv" d="M{min(x0,x1):.1f} 3H{max(x0,x1)+.01:.1f}"/><path class="in" d="M{X(i):.1f} 0V6"/></svg>'
# ------------------------------------------------ bookkeeping
class Card:
    def __init__(s,p,e): s.p=p; s.I=INI[e]; s.e=e; s.shown=set(); s.q=[]; s.qc=set(); s.known=set(range(16)); s.n=0
    def quiet(s,where,label,i,v,why,offs): s.q.append((where,label,i,v,why)); s.qc|=set(offs)
    def finish(s):
        for o in range(16,512):
            if s.p[o]!=s.I[o] and o not in s.shown and o not in s.qc:
                s.quiet('Reserved' if o in s.known or o in RES[s.e] else 'UNKNOWN',f'byte 0x{o:03x}',f'0x{s.I[o]:02x}',f'0x{s.p[o]:02x}','reserved, not used by the firmware',(o,))
                assert o in s.known or o in RES[s.e],(s.e,hex(o),s.I[o],s.p[o])
    def qhtml(s):
        if not s.q: return ''
        g={}
        for w,l,i,v,y in s.q: g.setdefault((l,str(i),str(v),y),[]).append(w)
        return f'<details><summary>{len(g)} more stored difference{"s" if len(g)>1 else ""} without effect on the sound</summary><table class="q"><tr class="hd"><th></th><td>Parameter</td><td>Init</td><td>Patch</td><td>Why no effect</td></tr>'+''.join(f'<tr><th>{esc(", ".join(dict.fromkeys(w)))}</th><td>{esc(l)}</td><td>{esc(i)}</td><td>{esc(v)}</td><td>{esc(y)}</td></tr>' for (l,i,v,y),w in g.items())+'</table></details>'
RES=[set(range(0x15,0x18))|{0x13,0x11,0x59,0x5f,0xdf,0x16a,0x16b}|{0x60+16*v+x for v in range(6) for x in (6,15)},None,
     set(range(0x15,0x18))|{0x13,0x11,0x59,0x5f}|{0x69+10*i for i in range(16)},set(range(0x15,0x18))|{0x13,0x11,0x50,0x51,0x53,0x59,0x5f}|{0x60+48*v+x for v in range(6) for x in (6,15)}]
def table(c,title,plist,cols,why=lambda t,p,B:None):
    """cols: list of (name, [bases]) ; several bases are merged if they hold the same values"""
    out=[]
    for t in plist:
        g,l,mn,offs,get,f,r=t[:7]; sil=t[7] if len(t)>7 else None; cells=[];any_=False
        gr=t[8] if len(t)>8 else None
        for nm,Bs in cols:
            for B in Bs: c.known|={B+o for o in offs}
            B=Bs[0]; a,v=get(c.I,B),get(c.p,B); w=None
            if a!=v:
                w=why(t,c.p,B) or ((('SID uses only the upper 4 bits' if a>>4==v>>4 else None) if sil=='RES' else sil(c.p,B)) if sil else None)
                if not w and l=='Waveform' and gr is glyph and f(a)==f(v): w='silent in both cases'
            if a!=v and w:
                for B_ in Bs: c.quiet(nm if nm!='All' else title,l,f(a),f(v),w,[B_+o for o in offs])
            elif a!=v:
                any_=True; c.n+=1
                for B_ in Bs: c.shown|={B_+o for o in offs}
            cells.append((a,v,a!=v and not w))
        if any_:
            ia=[f(a) for a,_,_ in cells]; init=ia[0] if len(set(ia))==1 else ' / '.join(ia)
            h=''.join(f'<td class="ch">{gr(v)+" " if gr else ""}<span>{esc(f(v))}</span>{meter(scal(v),scal(a),r)}</td>' if s else '<td class="eq">=</td>' for a,v,s in cells)
            out.append(f'<tr title="{esc(mn)} · address {", ".join(f"0x{B+o:03x}" for _,Bs in cols for B in Bs for o in offs)}"><th>{esc(l)}</th><td class="ini">{esc(init)}</td>{h}</tr>')
    if not out: return ''
    hd=''.join(f'<td>{esc(n) if n!="All" else "Patch"}</td>' for n,_ in cols)
    return f'<section class="{"w" if len(cols)>3 else ""}"><h4>{esc(title)}</h4><table class="d"><tr class="hd"><th></th><td>Init</td>{hd}</tr>'+''.join(out)+'</table></section>'
def adtxt(o): return lambda p,B:(p[B+o],p[B+o+1])
adf=lambda v:f'A{v[0]>>4} D{v[0]&15} S{v[1]>>4} R{v[1]&15}'
adg=lambda v:adsr(*v)
swave=lambda v:'off' if (v&16 or not v&15) else wave(v)
ADIR=['up','down','up & down','down & up','up & down 2','down & up 2','random','random']
noarp=lambda p,B:None if p[B+12]&1 else 'arpeggiator is off'
def vparams(accent=False):
    return [('','Waveform','OSC Wav',(1,),bits(1),swave,None,None,glyph),
     ('','VCA envelope','OSC Atk/Dec/Sus/Rel',(2,3),adtxt(2),adf,None,None,adg),
     ('','Pulsewidth','OSC PW',(4,5),lambda p,B:p[B+4]|(p[B+5]&15)<<8,pw,(0,4095,2048)),
     ('','Transpose','OSC Trn',(8,),bits(8,0,127),sg(64),(0,127,64)),
     ('','Finetune','OSC Fin',(9,),bits(9),sg(128),(0,255,128)),
     ('','Portamento','OSC Por',(11,),bits(11),num,(0,255,None)),
     ('','Portamento mode','OSC PMd',(0,),bits(0,0,3),pmd,None),
     ('','Pitch range','OSC PRn',(10,),bits(10,0,127),num,(0,127,None)),
     ('','VCA delay','OSC Del',(7,),bits(7),num,(0,255,None)),
     ('','Gate always on','OSC GSA',(0,),bits(0,2,1),onoff,None),
     ('','Arpeggiator','ARP On',(12,),bits(12,0,1),onoff,None),
     ('','Arp direction','ARP Dir',(12,),bits(12,1,7),lambda v:ADIR[v],None,noarp),
     ('','Arp sorted','ARP Sor',(12,),bits(12,4,1),onoff,None,noarp),
     ('','Arp hold','ARP Hld',(12,),bits(12,5,1),onoff,None,noarp),
     ('','Arp sync','ARP Snc',(12,),bits(12,6,1),onoff,None,noarp),
     ('','Arp constant cycle','ARP CAC',(12,),bits(12,7,1),onoff,None,noarp),
     ('','Arp speed','ARP Spd',(13,),bits(13,0,63),lambda v:str(v+1),(0,63,None),noarp),
     ('','Arp easy chord','ARP Esy',(13,),bits(13,6,1),onoff,None,noarp),
     ('','Arp one shot','ARP One',(13,),bits(13,7,1),onoff,None,noarp),
     ('','Arp gate length','ARP GLn',(14,),bits(14,0,31),lambda v:str(v+1),(0,31,None),noarp),
     ('','Arp octaves','ARP Rng',(14,),bits(14,5,7),lambda v:str(v+1),(0,7,None),noarp)]
FP=[t[:7]+((t[7],) if t[7] else ()) for t in F]
def filt(c):
    p=c.p; same=p[0x54:0x59]==p[0x5a:0x5f] and c.I[0x54:0x59]==c.I[0x5a:0x5f]
    return table(c,'Filter'+(' (left = right)' if same else ''),FP,[('All',[0x54,0x5a])] if same else [('Left',[0x54]),('Right',[0x5a])])
def globs(c,extra):
    e=c.e
    G=[('','Volume','CFG Vol',(0x52,),bits(0x52,0,127),num,(0,127,None)),('','ADSR bug workaround','CFG ABW',(0x12,),bits(0x12,0,1),onoff,None),('','External switches','EXT',(0x14,),bits(0x14),lambda v:f'{v:08b}',None)]+extra
    K=[]
    for k,n in enumerate(KN):
        o=0x18+5*k; pn=lambda v:pname(e,v)
        K+=[('',n+' controls','KNB',(o,),bits(o),pn,None),('',n+' controls also','KNB',(o+1,),bits(o+1),pn,None),('',n+' minimum','KNB',(o+3,),bits(o+3),num,(0,255,None)),('',n+' maximum','KNB',(o+4,),bits(o+4),num,(0,255,None)),('',n+' stored position','KNB',(o+2,),bits(o+2),num,None,lambda p,B:'not applied when the patch is loaded')]
    X=[('',f'External output {k+1}','EXT',(0x40+2*k,0x41+2*k),lambda p,B,k=k:p[0x40+2*k]|p[0x41+2*k]<<8,num,None) for k in range(8)]
    return table(c,'Global',G+X,[('All',[0])])+table(c,'Knobs',K,[('All',[0])])
# ------------------------------------------------ wavetables
def clk(n):
    q={96:'1/4',48:'1/8',24:'1/16',12:'1/32',72:'1/8 dotted',36:'1/16 dotted',32:'1/8 triplet',16:'1/16 triplet',8:'1/32 triplet',6:'1/64',192:'1/2'}.get(n)
    return f'{n} clock{"s" if n>1 else ""} per step'+(f' ({q})' if q else '')
def wtgraph(tab,b0,b1,loop,oneshot,e,par,title):
    lo,hi=min(b0,b1),max(b0,b1); st=min(lo,loop) if not oneshot and loop<=hi else lo
    vals=[tab[i&127] for i in range(st,hi+1)]; n=len(vals); cw=max(9,min(20,300/n)); x0=46; W=n*cw
    pn=pname(e,par); isnote='Play Note' in pn; iswave='Waveform' in pn and 'LFO' not in pn; istr='Transpose' in pn
    a=[v&127 if v&128 else None for v in vals]; s=[]; lab=[]
    if isnote:
        real=[v for v in a if v is not None and v>1]
        if any(v>=124 for v in real) or not real:
            rows=sorted(set(real)); H=max(len(rows),1)*9; Y={v:H-9-rows.index(v)*9 for v in rows}; rh=7
            lab=[(Y[v]+6,{124:'1st key',125:'2nd key',126:'3rd key',127:'4th key'}.get(v) or note(v)) for v in rows]
        else:
            r0,r1=min(real)-1,max(real)+1; k=5; H=(r1-r0+1)*k; Y={v:(r1-v)*k for v in range(r0,r1+1)}; rh=k
            for v in range(r0,r1+1):
                if v%12 in (1,3,6,8,10): s.append(f'<path class="bk" style="stroke-width:{k}" d="M{x0} {Y[v]+k/2}h{W:.1f}"/>')
            lab=[(Y[v]+k,note(v)) for v in (min(real),max(real))] if min(real)!=max(real) else [(Y[real[0]]+k,note(real[0]))]
        held=None
        for i,v in enumerate(a):
            X=x0+i*cw
            if v is None or v==1: 
                if held is not None: s.append(f'<rect class="nn" x="{X-1:.1f}" y="{Y[held]}" width="{cw:.1f}" height="{rh}"/>')
                continue
            held=None if v==0 else v
            if held is not None: s.append(f'<rect class="nn" x="{X+1:.1f}" y="{Y[v]}" width="{cw-2:.1f}" height="{rh}" rx="1"/>')
        tx=lambda v,q:'no change' if v is None and q==64 else f'relative {q-64:+d}' if v is None else {0:'note off',1:'hold',124:'1st pressed key',125:'2nd pressed key',126:'3rd pressed key',127:'4th pressed key'}.get(v) or note(v)
    elif iswave:
        L_=[('Tri',1),('Saw',2),('Pulse',4),('Noise',8),('Sync',32),('Ring',64),('Osc off',16)]; L_=[x for x in L_ if any(v is not None and v&x[1] for v in a)] or L_[:1]
        H=len(L_)*8; lab=[(i*8+7,l) for i,(l,_) in enumerate(L_)]; last=None
        for i,v in enumerate(a):
            cl='nn' if v is not None else 'ho'
            if v is not None: last=v
            for j,(l,b_) in enumerate(L_):
                if last is not None and last&b_: s.append(f'<rect class="{cl}" x="{x0+i*cw+(1 if v is not None else -1):.1f}" y="{j*8+1}" width="{cw-(2 if v is not None else 0):.1f}" height="6"/>')
        tx=lambda v,q:'no change' if v is None and q==64 else f'relative {q-64:+d}' if v is None else wave(v) if v else 'no waveform'
    else:
        real=[v for v in a if v is not None]
        if istr:
            m0,m1=min([v-64 for v in real]+[0]),max([v-64 for v in real]+[0]); m0-=1;m1+=1; H=max(30,min(60,(m1-m0)*2)); y=lambda v:H*(m1-(v-64))/(m1-m0)
            lab=[(y(v)+2.5,f'{v-64:+d}'.replace('-','−') if v!=64 else '0') for v in {min(real+[64]),max(real+[64])}]+([(y(64)+2.5,'0')] if all(abs(y(v)-y(64))>7 for v in real if v!=64 and v in (min(real),max(real))) and 64 not in (min(real+[64]),max(real+[64])) else [])
            base=y(64)
        else: H=32; y=lambda v:H-1-(H-2)*v/127; base=H-1; lab=[(6,'100 %'),(H,'0')]
        s.append(f'<path class="oc" d="M{x0} {base:.1f}h{W:.1f}"/>'); last=None
        for i,v in enumerate(a):
            X=x0+i*cw
            if v is not None: last=v; Y0=y(v); s.append(f'<rect class="nn" x="{X+.7:.1f}" y="{min(Y0,base)-.8:.1f}" width="{cw-1.4:.1f}" height="{abs(Y0-base)+1.6:.1f}"/>')
            elif vals[i]==64:
                if last is not None: Y0=y(last); s.append(f'<rect class="ho" x="{X-.7:.1f}" y="{min(Y0,base)-.8:.1f}" width="{cw:.1f}" height="{abs(Y0-base)+1.6:.1f}"/>')
            else: s.append(f'<text class="rel" x="{X+cw/2:.1f}" y="{H/2+3}">{"▲" if vals[i]>64 else "▼"}</text>')
        tx=lambda v,q:'no change' if v is None and q==64 else f'relative {q-64:+d}' if v is None else (f'{v-64:+d} semitones' if istr else f'{v} of 127')
    fr=''.join(f'<path class="{"b4" if i%4==0 else "b1"}" d="M{x0+i*cw:.1f} 0V{H}"/>' for i in range(n+1))
    lt=''.join(f'<text x="{x0-4}" y="{yy:.1f}">{esc(t)}</text>' for yy,t in lab)
    hit=''.join(f'<g><title>Position {st+i} ({st+i:02X}h): {esc(tx(a[i],vals[i]))}</title><rect class="hit" x="{x0+i*cw:.1f}" y="0" width="{cw:.1f}" height="{H}"/></g>' for i in range(n))
    if oneshot: foot=f'<text class="ft" x="{x0+W:.1f}" y="{H+10}">stops here</text>'
    else:
        xl=x0+(loop-st)*cw; foot=f'<path class="lp" d="M{x0+W-1:.1f} {H+3}v4H{xl+1:.1f}v-4"/><path class="lpa" d="M{xl+1:.1f} {H+1.5}l-2.4 3.6h4.8z"/>'
        if n*cw>60: foot+=f'<text class="ft" x="{(xl+x0+W)/2+9:.1f}" y="{H+14.5}">loop</text>'
    if lo>st or oneshot is False and b0!=st: foot+=f'<text class="ft" x="{x0+(b0-st)*cw+cw:.1f}" y="{H+14.5}">start</text>' if b0!=st else ''
    w=x0+W+2
    return f'<svg class="roll wt" viewBox="0 0 {w:.0f} {H+16}" style="width:{w*1.35:.0f}px" role="img" aria-label="{esc(title)}: {esc(", ".join(tx(x,q) for x,q in zip(a,vals)))}">{"".join(s)}{fr}{lt}{foot}{hit}</svg>'
def rng(b0,b1): return range(min(b0,b1),max(b0,b1)+1)
def tabrest(c,used):
    rest=[i for i in range(128) if c.p[0x180+i]!=c.I[0x180+i] and i not in used]
    if rest: c.quiet('Wavetable',f'{len(rest)} table value{"s" if len(rest)>1 else ""}','no change','other values','not reached by an active wavetable',[0x180+i for i in rest])
    c.shown|={0x180+i for i in used}
# ------------------------------------------------ LEAD
SRC=['','ENV1','ENV2']+[f'LFO{i}' for i in range(1,7)]+[f'Path {i}' for i in range(1,9)]+['ModWheel','Key','Knob 1','Knob 2','Knob 3','Knob 4','Knob 5','Velocity','Pitch bend','Aftertouch','WT1','WT2','WT3','WT4']
TRG=['','Pitch 1L','Pitch 2L','Pitch 3L','Pitch 1R','Pitch 2R','Pitch 3R','PW 1L','PW 2L','PW 3L','PW 1R','PW 2R','PW 3R','CutOff L','CutOff R','Volume L','Volume R']+[f'LFO{i} depth' for i in range(1,7)]+[f'LFO{i} rate' for i in range(1,7)]+[f'Ext {i}' for i in range(1,9)]+[f'WT{i} position' for i in range(1,5)]
OPS=['off','1','2','+','−','×','XOR','OR','AND','min','max','<','>','=','S&H','reserved']
TN=['Note On','Note Off','ENV1 sustain','ENV2 sustain']+[f'LFO{i} period' for i in range(1,7)]+['Clock','Clock / 6','Clock / 24','MIDI Start']
TT=['OSC1 L','OSC2 L','OSC3 L','OSC1 R','OSC2 R','OSC3 R','ENV1 attack','ENV2 attack','ENV1 release','ENV2 release']+[f'LFO{i} reset' for i in range(1,7)]+[f'WT{i} reset' for i in range(1,5)]+[f'WT{i} step' for i in range(1,5)]
trg=lambda p,n:p[0x140+3*n]|p[0x141+3*n]<<8|p[0x142+3*n]<<16
def trgrid(tg):
    U=tg[0][3]; col=[i for i in range(24) if U[i]]; cs,x0,y0=17,78,62
    W=x0+len(col)*cs+30; H=y0+len(tg)*cs+1; s=[]
    for j,i in enumerate(col):
        s.append(f'<text class="tc" transform="translate({x0+j*cs+cs/2+3:.1f} {y0-5}) rotate(-55)">{TT[i]}</text>')
    for k,(n,a,v,_) in enumerate(tg):
        s.append(f'<text class="tr" x="{x0-6}" y="{y0+k*cs+cs/2+3.5}">{TN[n]}</text>')
        for j,i in enumerate(col):
            A,V=a>>i&1,v>>i&1; X,Y=x0+j*cs,y0+k*cs
            s.append(f'<g><title>{TN[n]} → {TT[i]}: {["not connected","added","removed","connected, as in init"][A*2+V]}</title><rect class="c0" x="{X+1}" y="{Y+1}" width="{cs-2}" height="{cs-2}" rx="2"/>'+('' if not A|V else f'<rect class="{"tk" if A&V else "nn"}" x="{X+3}" y="{Y+3}" width="{cs-6}" height="{cs-6}" rx="2"/>' if V else f'<path class="tx" d="M{X+5} {Y+5}l{cs-10} {cs-10}M{X+cs-5} {Y+5}l{10-cs} {cs-10}"/>')+'</g>')
    return f'<svg class="tg" viewBox="0 0 {W} {H}" style="width:{W*1.15:.0f}px" role="img" aria-label="Trigger matrix">{"".join(s)}</svg><p class="nt"><span class="lk nn"></span>added <span class="lk tk"></span>as in init <span class="lx">×</span> removed. Rows: event, columns: what it triggers.</p>'
def envpts(q):
    lv=0;x=0;P_=[(0,0)]
    if q[2]: x+=2+q[2]/255*30; P_.append((x,0))
    for rate,target in ((q[3],q[4]),(q[5],255),(q[6],q[7]),(q[8],q[9])):
        if target!=lv: x+=1.5+rate/255*46; lv=target; P_.append((x,lv))
    x+=16; P_.append((x,lv)); sx=x
    for rate,target in ((q[10],q[11]),(q[12],0)):
        if target!=lv: x+=1.5+rate/255*46; lv=target; P_.append((x,lv))
    return P_,sx
def envg(q,iq):
    P_,sx=envpts(q); Q,_=envpts(iq); w=max(P_[-1][0],Q[-1][0])+4; Y=lambda l:2+44*(1-l/255)
    d=lambda R:'M'+'L'.join(f'{2+x:.1f} {Y(l):.1f}' for x,l in R)
    return f'<svg class="env" viewBox="0 0 {w:.0f} 49" style="max-width:{w*1.5:.0f}px"><path class="oc" d="M2 46H{w:.0f}"/><path class="ei" d="{d(Q)}"/><path class="gfill" d="{d(P_)}"/><path class="rl" d="M{2+sx:.1f} 2V46"/></svg>'
def chip(c,s,used):
    p=c.p
    if s&128: return f'<b class="chip">constant {s&127}</b>'
    if 3<=s<=8:
        o=0xc0+5*(s-3); r=CR[p[o+2]>>3] if p[o]&4 else p[o+2]
        return f'<b class="chip s">{SRC[s]} {lfog(p[o]>>4)}</b><small>rate {r}{", depth 0" if p[o+1]==128 else ""}{"" if p[o]&1 else ", LFO off"}</small>'
    if 1<=s<=2 and p[0xe1+16*(s-1)]==128: return f'<b class="chip s">{SRC[s]}</b><small>depth 0</small>'
    return f'<b class="chip s">{esc(SRC[s] if s<len(SRC) else f"#{s}")}</b>'
def lead(p):
    c=Card(p,0); H=''
    path=lambda m:p[0x100+8*m:0x108+8*m]
    act={m for m in range(8) if path(m)[3]!=128 and path(m)[2]&15 and any(path(m)[4:8]) and (path(m)[0] or path(m)[1])}
    while True:
        add={s-9 for m in act for s in path(m)[:2] if 9<=s<=16 and path(s-9)[3]!=128}-act
        if not add: break
        act|=add
    srcs={s for m in act for s in path(m)[:2]}; lt={path(m)[i] for m in act for i in (6,7)}
    # wavetables
    WT=[];tab=p[0x180:]
    for w in range(4):
        B=0x16c+5*w; sp,asg,b0,b1,lp=p[B:B+5]; use=set(rng(b0&127,b1&127))
        if not lp&128 and (lp&127)<=(b1&127): use|=set(range(lp&127,(b1&127)+1))
        steps_=[TN[n] for n in range(14) if trg(p,n)>>(20+w)&1]; run=steps_ or b0&128 or b1&128
        eff=run and ((asg and sp&0xc0 and any(tab[i]!=64 for i in use)) or 27+w in srcs)
        WT.append((w,B,sp,asg,b0,b1,lp,use,steps_,eff))
    wasg={x[3] for x in WT if x[9]}|{p[0x18+5*k+j] for k in range(8) for j in (0,1)}
    wmod=lambda v:32 in wasg or 33+v%3 in wasg
    def quietosc(v):
        x=p[0x61+16*v]; return (x&16 or not x&15) and not wmod(v)
    def why(t,q,B):
        v=(B-0x60)//16; l=t[1]
        if l=='Waveform': return None
        if quietosc(v):
            nx=v//3*3+(v+1)%3; x=p[0x61+16*nx]
            if l in ('Transpose','Finetune','Portamento','Portamento mode','Pitch range','VCA delay') or l.startswith('Arp'):
                if x&0x60 and not quietosc(nx): return None if not l=='VCA delay' else 'oscillator is silent'
            return 'oscillator is silent'
        if l=='Pulsewidth' and not wmod(v) and (not p[B+1]&4 or p[B+1]&8): return 'no pulse waveform selected'
    sym=p[0x60:0x90]==p[0x90:0xc0]
    osc=table(c,'Oscillators (left = right)' if sym else 'Oscillators',vparams(),[(f'OSC{i+1}',[0x60+16*i,0x90+16*i]) for i in range(3)] if sym else [(f'OSC{i%3+1} {"LR"[i//3]}',[0x60+16*i]) for i in range(6)],why)
    # modulation paths
    def active(P_):
        a={m for m in range(8) if P_[0x103+8*m]!=128 and P_[0x102+8*m]&15 and any(P_[0x104+8*m:0x108+8*m]) and any(P_[0x100+8*m:0x102+8*m])}
        return a
    rows=[]; lost=[]
    for m in range(8):
        B=0x100+8*m; q=path(m); c.known|=set(range(B,B+8))
        if m in act:
            c.shown|=set(range(B,B+8)); c.n+=sum(q[i]!=c.I[B+i] for i in range(8)); op=q[2]&15
            if op==1 or (op in (3,4,7,6) and not q[1]): s=chip(c,q[0],0)
            elif op==2 or (op in (3,7,6) and not q[0]): s=chip(c,q[1],0)
            else: s=(chip(c,q[0],0) if q[0] else '<b class="chip">0</b>')+f' <i class="op">{esc(OPS[op])}</i> '+(chip(c,q[1],0) if q[1] else '<b class="chip">0</b>')
            T=[]
            for a,(bt,nm) in enumerate(((7,'Pitch'),(56,'PW'),(64,'CutOff'),(128,'Volume'))):
                L,R=q[4]&bt,q[5]&bt; sh=[0,3,6,7][a]
                if L or R:
                    f_=lambda z:' '.join(str(i+1) for i in range(3) if z>>sh>>i&1) if a<2 else ''
                    if L==R: T.append((f'{nm} {f_(L)}'.strip(),'',''))
                    else:
                        if L: T.append((f'{nm} {f_(L)}'.strip()+' L','',''))
                        if R: T.append((f'{nm} {f_(R)}'.strip()+' R','',''))
            for i in (6,7):
                if q[i]: T.append((TRG[q[i]] if q[i]<len(TRG) else f'#{q[i]}','',''))
            if any(9+m in path(z)[:2] for z in act): T.append((f'source of path {", ".join(str(z+1) for z in sorted(act) if 9+m in path(z)[:2])}','',''))
            inv=[n for b_,n in ((64,'left / target 1'),(128,'right / target 2')) if q[2]&b_]
            dp=q[3]-128; X=40+38*dp/128
            bar=f'<svg class="dep" viewBox="0 0 80 12"><path class="ax" d="M2 6H78M40 2V10"/><path class="{"nn" if dp>=0 else "na"}" d="M{min(40,X):.1f} 3.5H{max(40,X):.1f}V8.5H{min(40,X):.1f}z"/></svg>'
            same=q==c.I[B:B+8]
            rows.append(f'<tr{" class=asi" if same else ""} title="{"Same as in the init patch. " if same else ""}Modulation path {m+1} · address 0x{B:03x}"><td class="no">{m+1}</td><td>{s}</td><td class="dv">{bar}<span>{sg(128)(q[3])}</span></td><td>{" ".join(f"<b class=chip>{esc(t[0])}</b>" for t in T)}{" <small>inverted for "+", ".join(inv)+"</small>" if inv else ""}</td></tr>')
        elif q!=c.I[B:B+8] and m in active(c.I):
            c.shown|=set(range(B,B+8)); c.n+=1; z=c.I[B:B+8]
            T_=[n for b_,n in ((7,'Pitch'),(56,'PW'),(64,'CutOff'),(128,'Volume')) if (z[4]|z[5])&b_]+[TRG[x] for x in z[6:8] if x]
            lost.append(f'{m+1} ({" / ".join(SRC[x] for x in z[:2] if x)} → {", ".join(T_)})')
        elif q!=c.I[B:B+8]: c.quiet(f'Path {m+1}','Modulation path','init','changed','has no target, no source or depth 0',range(B,B+8))
    mod='<section class="full"><h4>Modulation</h4><table class="mod"><tr class="hd"><td></td><td>Source</td><td>Depth</td><td>Target</td></tr>'+''.join(rows)+'</table>'+(f'<p class="nt">Init paths switched off: {esc("; ".join(lost))}</p>' if lost else '')+'</section>' if rows or lost else ''
    # LFOs
    lcol=[]
    for n in range(6):
        ok=3+n in srcs or trg(p,4+n); lcol.append((n,ok))
    LP=[('','Waveform','LFO Wav',(0,),bits(0,4,15),lw,None,None,lfog),('','Rate','LFO Rte',(2,0),lambda p,B:(p[B+2],(p[B]>>2)&1),lambda v:CR[v[0]>>3] if v[1] else str(v[0]),(0,255,None)),('','Depth','LFO Dep',(1,),bits(1),sg(128),(0,255,128)),('','On','',(0,),bits(0,0,1),onoff,None),('','Clock sync','LFO CSn',(0,),bits(0,2,1),onoff,None),('','One shot','LFO One',(0,),bits(0,3,1),onoff,None),('','Delay','LFO Del',(3,),bits(3),num,(0,255,None)),('','Phase','LFO Phs',(4,),bits(4),num,(0,255,None))]
    use=[n for n,ok in lcol if ok]; un=[n for n,ok in lcol if not ok]
    lfo=table(c,'LFOs',LP,[(f'LFO{n+1}',[0xc0+5*n]) for n in use]) if use else ''
    if un: table(c,'',LP,[(f'LFO{n+1}',[0xc0+5*n]) for n in un],lambda t,q,B:'LFO is not used by any modulation path')
    # envelopes
    PH=['off','Attack 1','Attack 2','Decay 1','Decay 2','Sustain','Release 1','Release 2']
    EP=[('','Depth','ENV Dep',(1,),bits(1),sg(128),(0,255,128)),('','Delay','ENV Del',(2,),bits(2),num,(0,255,None))]+[('',l,'ENV '+m_,(o,),bits(o),num,(0,255,None)) for l,m_,o in (('Attack 1','At1',3),('Attack level','ALv',4),('Attack 2','At2',5),('Decay 1','De1',6),('Decay level','DLv',7),('Decay 2','De2',8),('Sustain','Sus',9),('Release 1','Re1',10),('Release level','RLv',11),('Release 2','Re2',12))]+[('',l,'ENV',(o,),bits(o),sg(128),(0,255,128)) for l,o in (('Attack curve',13),('Decay curve',14),('Release curve',15))]+[('','Loop start','ENV LBe',(0,),bits(0,0,7),lambda v:PH[v],None),('','Loop end','ENV LEn',(0,),bits(0,4,7),lambda v:PH[v],None),('','Clock sync','ENV',(0,),bits(0,7,1),onoff,None)]
    eu=[n for n in (0,1) if 1+n in srcs or trg(p,2+n)]
    env=''
    if eu:
        t_=table(c,'Envelopes',EP,[(f'ENV{n+1}',[0xe0+16*n]) for n in eu])
        gs=''.join(f'<figure><figcaption>ENV{n+1}</figcaption>{envg(p[0xe0+16*n:0xf0+16*n],c.I[0xe0+16*n:0xf0+16*n])}</figure>' for n in eu if any(p[0xe2+16*n+i]!=c.I[0xe2+16*n+i] for i in range(11)))
        env=t_.replace('</h4>','</h4><div class="envs">'+gs+'</div>',1) if gs else t_
    for n in (0,1):
        if n not in eu: table(c,'',EP,[(f'ENV{n+1}',[0xe0+16*n])],lambda t,q,B:'envelope is not used by any modulation path')
    # wavetables
    figs=[];used=set()
    for w,B,sp,asg,b0,b1,lp,us,stp,eff in WT:
        c.known|=set(range(B,B+5))
        if eff:
            used|=us; c.shown|=set(range(B,B+5)); c.n+=sum(p[B+i]!=c.I[B+i] for i in range(5))
            ch={0x40:', left only',0x80:', right only'}.get(sp&0xc0,''); ti=f'WT{w+1}: {pname(0,asg) if asg else "modulation source only"}'+ch
            how='position follows the played key' if b1&128 else 'position controlled by modulation' if b0&128 else clk((sp&63)+1) if stp==['Clock'] else f'{(sp&63)+1} × {", ".join(stp) if len(stp)<4 else f"any of {len(stp)} trigger events"} per step'
            figs.append(f'<figure title="{esc("Stepped by "+", ".join(stp)) if stp else ""}"><figcaption>{esc(ti)} <small>{esc(how)}</small></figcaption>{wtgraph(tab,b0&127,b1&127,lp&127,bool(lp&128),0,asg,ti)}</figure>')
        else:
            y='no parameter assigned' if not asg else 'table contains only "no change" values' if stp or b0&128 or b1&128 else 'never triggered'
            for i,(l,f_) in enumerate((('Speed',lambda v:f'{(v&63)+1}'+{0:' (no channel)',64:' (left)',128:' (right)',192:''}[v&0xc0]),('Parameter',lambda v:pname(0,v)),('Begin',num),('End',num),('Loop',lambda v:f'{v&127}'+(' (one shot)' if v&128 else '')))):
                if p[B+i]!=c.I[B+i]: c.quiet(f'WT{w+1}',l,f_(c.I[B+i]),f_(p[B+i]),y,(B+i,))
    tabrest(c,used)
    wt=f'<h4>Wavetables</h4><div class="wts">{"".join(figs)}</div>' if figs else ''
    # trigger matrix
    tr=[]; tg=[]; nch=0
    for n in range(14):
        a,v=trg(c.I,n),trg(p,n); c.known|=set(range(0x140+3*n,0x143+3*n))
        if a!=v:
            U=[1]*6+[0 in eu,1 in eu]*2+[z in use for z in range(6)]+[x[9] for x in WT]*2
            nou=[('+' if v>>i&1 else '−')+TT[i] for i in range(24) if (a^v)>>i&1 and not U[i]]
            tg.append((n,a,v,U)); msk=sum(1<<i for i in range(24) if U[i])
            if nou: c.quiet('Trigger matrix',TN[n],'init',', '.join(nou),'the triggered module is not used',range(0x140+3*n,0x143+3*n))
            a&=msk; v&=msk
            if a==v: continue
            c.shown|=set(range(0x140+3*n,0x143+3*n)); plus=[TT[i] for i in range(24) if v>>i&1 and not a>>i&1]; minus=[TT[i] for i in range(24) if a>>i&1 and not v>>i&1]; c.n+=len(plus)+len(minus); nch+=len(plus)+len(minus)
            grp=lambda l:', '.join(l)
            tr.append(f'<tr title="address 0x{0x140+3*n:03x}"><th>{TN[n]}</th><td class="ch">{grp(plus) or "–"}</td><td>{grp(minus) or "–"}</td></tr>')
    if nch>10: tm='<section class="full"><h4>Trigger matrix</h4>'+trgrid(tg)+'</section>'
    else: tm='<section><h4>Trigger matrix</h4><table class="d"><tr class="hd"><th>Event</th><td>additionally triggers</td><td>no longer triggers</td></tr>'+''.join(tr)+'</table></section>' if tr else ''
    g=globs(c,[('','Legato','CFG Leg',(0x50,),bits(0x50,0,1),onoff,None),('','Notes from wavetable only','CFG WTO',(0x50,),bits(0x50,1,1),onoff,None),('','SusKey','CFG SuK',(0x50,),bits(0x50,2,1),onoff,None),('','Oscillator detune','OSC Det',(0x51,),bits(0x51),num,(0,255,None)),('','Oscillator phase','OSC Phs',(0x53,),bits(0x53),lambda v:'free running' if not v else 'synced' if v==1 else f'offset {v}',None),('','Detune mode','OSC DtM',(0xde,),bits(0xde),lambda v:['normal','SuperSaw −','SuperSaw +'][v] if v<3 else str(v),None)])
    H=wt+f'<div class="grps">{osc}{mod}{filt(c)}{env}{lfo}{tm}{g}</div>'
    mini_='<svg class="mini" viewBox="0 0 64 18">'+''.join(f'<g transform="translate({i*22} 3)">'+re.sub(r'</?svg[^>]*>','',glyph(p[0x61+16*i],20,12))+'</g>' for i in range(3))+'</svg>'
    return c,H,mini_,f'{len(figs)} wavetable{"s" if len(figs)!=1 else ""}' if figs else ''
# ------------------------------------------------ DRUM
DM=['BD1','BD2','BD3','SD1','SD2','SD3','HH1','HH2','TOM1','TOM2','CLAP']+[f'FX{i}' for i in range(1,10)]
dm=lambda v:DM[v] if v<len(DM) else f'model #{v}'
VA=['any','left','right','OSC1 L','OSC2 L','OSC3 L','OSC1 R','OSC2 R','OSC3 R']
def cells(p,s,t):
    o=0x100+32*s+4*t; g=p[o]|p[o+2]<<8; a=p[o+1]|p[o+3]<<8
    return [(g>>i&1)|(a>>i&1)<<1 for i in range(16)]
def grid(p,s,tr,lab):
    cw,rh,x0=15,13,58; H=len(tr)*rh
    o=[f'<svg class="roll dg" viewBox="0 0 {x0+16*cw+1} {H+1}" role="img" aria-label="Pattern {s+1}: '+esc('; '.join(f'{lab[t][0]} '+''.join('.xXo'[v] for v in cells(p,s,t)) for t in tr))+'">']
    for r,t in enumerate(tr):
        n1,n2=lab[t]; o.append(f'<text x="{x0-4}" y="{r*rh+9.5}">{esc(n1)}{" / "+esc(n2) if n2 else ""}</text>')
        for i,v in enumerate(cells(p,s,t)):
            X=x0+i*cw; o.append(f'<g><title>{["rest",n1,n1+" with accent","2nd sound of the track: "+dm(p[0x61+10*(2*t+1)])][v]}, step {i+1}</title><rect class="c{0 if i//4%2 else 1}" x="{X+1}" y="{r*rh+1}" width="{cw-2}" height="{rh-2}" rx="2"/>')
            if v in (1,2): o.append(f'<rect class="{"nn" if v==1 else "na"}" x="{X+1}" y="{r*rh+1}" width="{cw-2}" height="{rh-2}" rx="2"/>')
            if v==3: o.append(f'<circle class="n2" cx="{X+cw/2}" cy="{r*rh+rh/2}" r="3.6"/>')
            o.append('</g>')
    for i in range(0,17,4): o.append(f'<path class="b4" d="M{x0+i*cw} 0V{H}"/>')
    return ''.join(o)+'</svg>'
def drum(p):
    c=Card(p,2); tr=[t for t in range(8) if any(any(cells(p,s,t)) for s in range(8))]
    lab={t:(dm(p[0x61+20*t]), (dm(p[0x6b+20*t]) if any(3 in cells(p,s,t) for s in range(8)) else '')) for t in range(8)}
    st=p[0x51]&15; key=[tuple(p[0x100+32*s:0x120+32*s]) for s in range(8)]; fig=[];ini=[]
    for s in range(8):
        if key[s]==tuple(c.I[0x100:0x120]): ini.append(s+1); continue
        c.shown|=set(range(0x100+32*s,0x120+32*s))
        if key.index(key[s])!=s: continue
        same=[z for z in range(8) if key[z]==key[s]]
        fig.append(f'<figure><figcaption>Pattern {", ".join(str(z+1) for z in same)}{" (identical)" if len(same)>1 else ""}{"<b class=bl>start</b>" if st in same else ""}</figcaption>{grid(p,s,tr,lab)}</figure>')
    nt=f'<p class="nt">Pattern {", ".join(map(str,ini))}: unchanged init pattern, not shown.</p>' if ini else ''
    IP=[('Model',(1,),bits(1),dm,None,None),('VCA envelope',(2,3),adtxt(2),adf,None,adg),('Tune',(4,),bits(4),sg(128),(0,255,128),None),('Gate length',(5,),bits(5),sg(128),(0,255,128),None),('Speed',(6,),bits(6),sg(128),(0,255,128),None),('Parameter 3',(7,),bits(7),sg(128),(0,255,128),None),('Voice',(0,),bits(0,4,15),lambda v:VA[v] if v<9 else str(v),None,None),('Velocity controls',(8,),bits(8),lambda v:pname(2,v),None,None)]
    keep=[t for t in IP if any(t[2](p,0x60+10*i)!=t[2](c.I,0x60+10*i) for i in range(16))]
    R=[]; unch=[]
    for i in range(16):
        B=0x60+10*i; c.known|=set(range(B,B+9)); r=''
        for l,offs,get,f,rg,gr in keep:
            a,v=get(c.I,B),get(p,B)
            if a!=v: c.n+=1; c.shown|={B+o for o in offs}; r+=f'<td class="ch" title="init {esc(f(a))} · address 0x{B+offs[0]:03x}">{gr(v)+" " if gr else ""}<span>{esc(f(v))}</span>{meter(v,a,rg) if rg else ""}</td>'
            else: r+=f'<td class="eq">{esc(f(v)) if l=="Model" else "="}</td>'
        if 'class="ch"' not in r: unch.append(i+1); continue
        R.append(f'<tr class="{"t2" if i%2 else "t1"}"><td class="no">{i+1}</td><th>{f"Track {i//2+1}"+(", 2nd sound" if i%2 else "")}</th>{r}</tr>')
    ih=[]
    for l,offs,get,f,rg,gr in keep:
        v=Counter(f(get(c.I,0x60+10*i)) for i in range(16)).most_common(1)[0]; ih.append(f'<td>{l}<br><small>{("init " if v[1]==16 else "init mostly ")+esc(v[0]) if v[1]>1 else "init varies"}</small></td>')
    same=f'<p class="nt">Instrument {", ".join(map(str,unch))}: unchanged, not shown.</p>' if unch else ''
    kit=f'<section class="full"><h4>Drum kit</h4><div class="sc"><table class="kit"><tr class="hd"><td></td><th>Instrument</th>{"".join(ih)}</tr>{"".join(R)}</table></div>{same}</section>' if R else ''
    sq=table(c,'Sequencer',[('','Sequencer','SQC On',(0x50,),bits(0x50,6,1),onoff,None),('','Start pattern','SQC Seq',(0x51,),bits(0x51,0,15),lambda v:str(v+1) if v<8 else 'off',None),('','Clock divider','SQC Spd',(0x50,),bits(0x50,0,63),lambda v:str(v+1),(0,63,None)),('','Change on bar','SQC S16',(0x50,),bits(0x50,7,1),onoff,None),('','Length','SQC Len',(0x53,),bits(0x53,0,15),lambda v:f'{v+1} steps',None)],[('All',[0])])
    H=f'<div class="seqs">{"".join(fig)}</div>{nt}<div class="grps">{kit}{filt(c)}{sq}{globs(c,[])}</div>'
    s0=st if st<8 else 0; m='<svg class="mini" viewBox="0 0 64 18">'+''.join(f'<rect class="{"na" if v==2 else "nn"}" x="{i*4}" y="{r*18/max(len(tr),1):.1f}" width="3" height="{18/max(len(tr),1)-.8:.1f}"/>' for r,t in enumerate(tr) for i,v in enumerate(cells(p,s0,t)) if v)+'</svg>'
    return c,H,m,f'{len(fig)} pattern{"s" if len(fig)!=1 else ""}'
# ------------------------------------------------ MULTI
def multi(p):
    c=Card(p,3); BS=[0x60+0x30*i for i in range(6)]
    voi=lambda v:VA[v] if v<9 else str(v); mp=lambda v:pname(3,v)
    def why(t,q,B):
        if t[1]=='Pulsewidth' and (not p[B+1]&4 or p[B+1]&8): return 'no pulse waveform selected'
    conv=lambda pre:[('',)+t[1:7]+((t[7],) if t[7] else ()) for t in VOICE if t[0]==pre]
    ENV=[t for t in conv('Envelope and accent') if t[1] not in ('Accent amount','Decay on accent')]
    INS=vparams()+[('','Poly','CFG Pol',(0x10,),bits(0x10,3,1),onoff,None),('','Legato','CFG Leg',(0x10,),bits(0x10,0,1),onoff,None),('','Notes from wavetable only','CFG WTO',(0x10,),bits(0x10,1,1),onoff,None),('','SusKey','CFG SuK',(0x10,),bits(0x10,2,1),onoff,None),('','Voices','CFG Voi',(0x11,),bits(0x11,0,15),voi,None),('','Velocity controls','CFG Vel',(0x12,),bits(0x12),mp,None),('','Pitch bender controls','CFG PBn',(0x13,),bits(0x13),mp,None)]
    def lif(n): return [(t[:8]+(lfog,) if t[1]=='Waveform' and len(t)>7 else t[:7]+(None,lfog) if t[1]=='Waveform' else t) for t in conv(f'LFO {n}')]
    WP=[('','Wavetable speed','WTC Spd',(0x2b,),bits(0x2b,0,63),lambda v:clk(v+1),None),('','Wavetable parameter','WTC Par',(0x2c,),bits(0x2c),mp,None),('','Begin','WTC Beg',(0x2d,),bits(0x2d,0,127),num,None),('','Waveform from +16','WTC',(0x2d,),bits(0x2d,7,1),onoff,None),('','End','WTC End',(0x2e,),bits(0x2e,0,127),num,None),('','Loop','WTC Loo',(0x2f,),bits(0x2f),lambda v:f'{v&127}'+(' (one shot)' if v&128 else ''),None)]
    figs=[];used=set();eff={}
    for i,B in enumerate(BS):
        sp,asg,b0,b1,lp=p[B+0x2b:B+0x30]; us=set(rng(b0&127,b1&127))|(set(range(lp&127,(b1&127)+1)) if not lp&128 else set())
        eff[B]=bool(asg and any(p[0x180+z]!=64 for z in us))
        if eff[B]:
            used|=us; ti=f'Instrument {i+1}: {mp(asg)}'; figs.append(f'<figure><figcaption>{esc(ti)} <small>{esc(clk((sp&63)+1))}</small></figcaption>{wtgraph(p[0x180:],b0&127,b1&127,lp&127,bool(lp&128),3,asg,ti)}</figure>')
    allp=INS+ENV+lif(1)+lif(2)+WP
    ww=lambda t,q,B:'wavetable has no effect' if not eff[B] else None
    # only instruments with audible changes get a column
    def changed(B): return any(t[4](p,B)!=t[4](c.I,B) and not (why(t,p,B) or (len(t)>7 and callable(t[7]) and t[7](p,B)) or (t in WP and not eff[B])) for t in allp)
    col=[B for B in BS if changed(B)]; rest=[B for B in BS if B not in col]; nm=lambda B:f'Instrument {(B-0x60)//0x30+1}'
    H=''
    if col:
        C=[(nm(B),[B]) for B in col]
        H=table(c,'Oscillator and voice',INS,C,why)+table(c,'Envelope',ENV,C)+table(c,'LFO 1',lif(1),C)+table(c,'LFO 2',lif(2),C)+table(c,'Wavetable',WP,C,ww)
    if rest:
        R_=[(nm(B),[B]) for B in rest]; before=c.n
        table(c,'',INS+ENV+lif(1)+lif(2),R_,why); table(c,'',WP,R_,ww); assert c.n==before
    tabrest(c,used)
    # strip of the six instruments
    strip='<div class="strip">'+''.join(f'<div class="{"on" if B in col else ""}"><b>Instrument {i+1}</b>{glyph(p[B+1],44,18)}<small>{esc(swave(p[B+1]))}</small><small>{"changed" if B in col else "init"}</small></div>' for i,B in enumerate(BS))+'</div>'
    H=strip+(f'<div class="wts">{"".join(figs)}</div>' if figs else '')+f'<div class="grps">{H}{filt(c)}{globs(c,[])}</div>'
    m='<svg class="mini" viewBox="0 0 64 18">'+''.join(f'<rect class="{"nn" if B in col else "c1"}" x="{i*11}" y="4" width="9" height="10" rx="1.5"/>' for i,B in enumerate(BS))+'</svg>'
    return c,H,m,f'{len(figs)} wavetable{"s" if len(figs)!=1 else ""}' if figs else ''
# ------------------------------------------------ BASSLINE (as in the bank 2 page)
def bass(p):
    rows,quiet=delta(p); SS=[steps(p,s) for s in range(8)]; K=[seqkey(p,s) for s in range(8)]
    show=[s for s in range(8) if K[s]!=IK and K.index(K[s])==s]; ms=[x['m'] for s in show for x in SS[s] if x['on']] or [60]
    lo,hi=min(ms)-1,max(ms)+1
    while hi-lo<13: hi+=1; lo-=(hi-lo<13)
    L,R=p[0x8c]&15,p[0xdc]&15; out=[]
    for s in show:
        ss=[z for z in range(8) if K[z]==K[s]]
        out.append(f'<figure><figcaption>Pattern {", ".join(str(z+1) for z in ss)}{" (identical)" if len(ss)>1 else ""}{"<b class=bl>L start</b>" if L in ss else ""}{"<b class=br>R start</b>" if R in ss else ""}</figcaption>{roll(SS[s],lo,hi,s+1)}</figure>')
    ini=[s+1 for s in range(8) if K[s]==IK]; notes=[]
    if ini: notes.append(f'Pattern {", ".join(map(str,ini))}: unchanged init pattern (16 × C-3), not shown.')
    if L>7: notes.append('Left bassline: no start pattern (off).')
    if R>7: notes.append('Right bassline: no start pattern (off).')
    grp=''.join(f'<section><h4>{esc(g)}</h4><table class="bas">'+('<tr class="hd"><th></th><td>Init</td><td class="vl">Left</td><td class="vr">Right</td><td></td></tr>' if g not in('Global','Knobs') else '<tr class="hd"><th></th><td>Init</td><td colspan="2">Patch</td><td></td></tr>')+''.join(r)+'</table></section>' for g,r in rows.items() if r)
    c=Card(p,1); c.q=quiet; c.n=sum(map(len,rows.values()))
    return c,f'<div class="seqs">{"".join(out)}</div>'+(f'<p class="nt">{" ".join(notes)}</p>' if notes else '')+f'<div class="grps">{grp}</div>',mini(SS[L] if L<8 else SS[0]),f'{len(show)} pattern{"s" if len(show)!=1 else ""}'
# ---------------------------------------------------------------- page
FN=[lead,bass,drum,multi]
CSS=''':root{--bg:#f5f6f8;--card:#fff;--fg:#1b1e24;--mut:#667080;--line:#dde1e7;--soft:#eef0f4;--L:#1c6fd0;--R:#c45f00;--n:#3f8f86;--a:#c22566;--in:#8a94a3}
@media(prefers-color-scheme:dark){:root{--bg:#121419;--card:#1b1e25;--fg:#e7e9ee;--mut:#99a2b1;--line:#313640;--soft:#252932;--L:#6aaef8;--R:#f09a45;--n:#5fbdb2;--a:#ff6d9f;--in:#7d8797}}
*{box-sizing:border-box}html{scroll-padding-top:12px}
body{margin:0;background:var(--bg);color:var(--fg);font:14px/1.45 -apple-system,"Segoe UI",Helvetica,Arial,sans-serif;display:grid;grid-template-columns:236px minmax(0,1fr)}
nav{position:sticky;top:0;height:100vh;overflow:auto;border-right:1px solid var(--line);padding:12px 8px;background:var(--card)}
nav a{display:grid;grid-template-columns:24px 1fr 64px;gap:6px;align-items:center;padding:3px 6px;border-radius:5px;color:inherit;text-decoration:none;font-size:13px}
nav a:hover,nav a:focus-visible{background:var(--soft)}.no{color:var(--mut);font-variant-numeric:tabular-nums}.nm{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.mini{width:64px;height:18px}
main{padding:20px 24px 60px;max-width:1500px}h1{font-size:24px;line-height:1.2;margin:0 0 6px}header p{max-width:78ch;margin:6px 0}
.key{display:flex;flex-wrap:wrap;gap:6px 20px;margin:12px 0 4px;color:var(--mut);font-size:13px}.key span{display:inline-flex;align-items:center;gap:6px}.key svg{height:14px;width:auto}
article{background:var(--card);border:1px solid var(--line);border-radius:8px;padding:14px 16px;margin:18px 0}
h2{font-size:18px;margin:0 0 10px}h2 small{font-weight:400;font-size:13px;color:var(--mut);margin-left:8px}
.seqs{display:grid;grid-template-columns:repeat(auto-fill,minmax(235px,1fr));gap:10px 14px}figure{margin:0}figcaption{font-size:12.5px;color:var(--mut);margin-bottom:3px;min-height:19px}
figcaption b{font-weight:600;font-size:11px;border-radius:4px;padding:1px 5px;margin-left:6px;border:1px solid}.bl{color:var(--L)}.br{color:var(--R)}
.roll{display:block;width:100%;height:auto}.roll text{font-size:7px;fill:var(--mut);text-anchor:end}
.bk{stroke:var(--soft);stroke-width:4}.oc{stroke:var(--in);stroke-width:.5}.b1{stroke:var(--line);stroke-width:.4}.b4{stroke:var(--in);stroke-width:.6}
.nn{fill:var(--n)}.na{fill:var(--a)}.gl{fill:none;stroke-width:1.3}.nn.gl{stroke:var(--n)}.na.gl{stroke:var(--a)}.hit{fill:transparent}g:hover>.hit{fill:var(--in);fill-opacity:.18}
.nt{color:var(--mut);font-size:13px;margin:8px 0 0}
.grps{columns:370px;column-gap:28px;margin-top:14px}section{break-inside:avoid;margin:0 0 14px}h4{margin:0 0 2px;font-size:13px}
table{border-collapse:collapse;width:100%;font-size:12.5px;font-variant-numeric:tabular-nums}th{text-align:left;font-weight:400}td,th{padding:2px 8px 2px 0;border-top:1px solid var(--line);vertical-align:middle}
.bas td:nth-child(5),.bas .vg+td{width:92px;padding-right:0}.bas th{width:30%}.hd td{color:var(--mut);font-size:11.5px;border-top:0}.hd th{border-top:0}.hd .vl{color:var(--L)}.hd .vr{color:var(--R)}
.ini,.eq{color:var(--mut)}td.vl,td.vr,td.vg{font-weight:600}.hd td.vl,.hd td.vr{font-weight:600}.vl{color:var(--L)}.vr{color:var(--R)}i.tl,i.tr_{font-style:normal;font-size:10.5px}i.tl{color:var(--L)}i.tr_{color:var(--R)}
.tr{display:block;width:92px;height:12px}.ax{stroke:var(--line);stroke-width:1.2}.in{stroke:var(--in);stroke-width:1.6}circle.L{fill:var(--L)}path.R{fill:var(--R)}circle.g{fill:var(--fg)}
details{font-size:13px;color:var(--mut)}summary{cursor:pointer}.q{margin-top:6px}.q th{width:auto;white-space:nowrap}
@media(max-width:860px){body{display:block}nav{position:static;height:auto;max-height:240px;border-right:0;border-bottom:1px solid var(--line)}main{padding:16px 12px}.grps{columns:auto}}
@media print{nav{display:none}body{display:block}article{break-inside:avoid}}
nav .fl{display:flex;flex-wrap:wrap;gap:4px;margin:0 0 10px;padding:0 4px}nav .fl button{font:inherit;font-size:12px;border:1px solid var(--line);background:none;color:inherit;border-radius:5px;padding:2px 8px;cursor:pointer}nav .fl button[aria-pressed=true]{background:var(--fg);color:var(--card)}
[hidden]{display:none!important}
.eb{font-size:11.5px;font-weight:600;border:1px solid;border-radius:4px;padding:1px 6px;vertical-align:2px;margin-left:4px}.e0{color:var(--L)}.e1{color:var(--n)}.e2{color:var(--a)}.e3{color:var(--R)}
.gly{height:14px;vertical-align:-2px;flex:none}.gon{fill:none;stroke:var(--n);stroke-width:1.3;stroke-linejoin:round}.goff{stroke:var(--in);stroke-dasharray:2 2}.gax{stroke:var(--line)}.gfill{fill:var(--n);fill-opacity:.22;stroke:var(--n);stroke-width:1.2;stroke-linejoin:round}
.d .ch span,.kit .ch span{white-space:nowrap}.d td{padding-right:10px}.d th{white-space:nowrap}.ch span{font-weight:600}.mt{display:block;width:60px;height:6px;margin-top:1px}.mv{stroke:var(--n);stroke-width:3}
.grps{display:flex;flex-wrap:wrap;columns:auto;gap:4px 32px;align-items:flex-start}.grps section{flex:1 1 330px;max-width:560px;min-width:0}.grps section.w{flex-basis:100%;max-width:900px}.grps section.full{flex:1 1 100%;max-width:none}
.mod{width:auto}.mod td{padding:3px 14px 3px 0}.chip{font-weight:600;background:var(--soft);border-radius:4px;padding:1px 6px;white-space:nowrap;display:inline-block;margin:1px 0}.mod small{color:var(--mut)}.op{font-style:normal;color:var(--mut)}.dep{width:80px;height:12px;vertical-align:-2px}.dv{white-space:nowrap}.dv span{display:inline-block;min-width:34px;text-align:right;margin-left:6px;font-weight:600}
.envs{display:flex;flex-wrap:wrap;gap:4px 20px;margin:4px 0}.envs figure{flex:1 1 140px;max-width:300px}.env{display:block;width:100%;height:auto}.ei{fill:none;stroke:var(--in);stroke-width:1;stroke-dasharray:3 2}.rl{stroke:var(--in);stroke-width:.7}
.ho{fill:var(--n);fill-opacity:.4}.lp{fill:none;stroke:var(--mut);stroke-width:.8}.lpa{fill:var(--mut)}.roll .rel{text-anchor:middle;fill:var(--a);font-size:7px}figcaption small{margin-left:4px;font-size:12px}.wts{display:flex;flex-wrap:wrap;gap:10px 26px;margin-bottom:12px}.wts figure{min-width:0;max-width:100%}.roll.wt{margin-top:2px;max-width:100%}.asi{opacity:.55}.gone{text-decoration:line-through}
.c0{fill:var(--soft)}.c1{fill:var(--line)}.n2{fill:none;stroke:var(--n);stroke-width:2}.dg text{font-size:7.5px}
.sc{overflow-x:auto}.kit td,.kit th{padding-right:12px;white-space:nowrap}.kit tr.t2 th,.kit tr.t2 td{border-top-style:dotted}.kit tr.t2 th{color:var(--mut)}.kit .hd td{vertical-align:bottom}
.strip{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:12px}.strip div{border:1px dashed var(--line);border-radius:6px;padding:6px 10px;display:grid;gap:1px;min-width:104px;font-size:12.5px;color:var(--mut)}.strip div.on{border:1px solid var(--n);color:var(--fg)}.strip .gly{height:18px}
.tg{display:block;max-width:100%;height:auto}.tg text{font-size:9px;fill:var(--mut)}.tg .tr{text-anchor:end}.tk{fill:var(--in)}.tx{stroke:var(--a);stroke-width:1.8;fill:none}.lk{display:inline-block;width:10px;height:10px;border-radius:2px;margin:0 5px 0 0}.lk.nn{background:var(--n)}.lk.tk{background:var(--in);margin-left:12px}.lx{color:var(--a);font-weight:700;margin-left:12px}
article>h4{margin:4px 0 4px}
'''
KEY=[f'''<div class="key"><b>LEADMULTI</b><span>{glyph(2)}waveform</span><span><svg viewBox="0 0 24 12"><rect class="nn" x="0" y="2" width="9" height="8"/><rect class="ho" x="10" y="2" width="12" height="8"/></svg>wavetable value / no change, value kept</span><span><svg viewBox="0 0 26 12"><path class="ei" d="M1 6H25"/></svg>init envelope (stage widths follow the rate values, not real time)</span></div>''',
 '''<div class="key"><b>Bassline</b><span><svg viewBox="0 0 16 10"><rect class="nn" x="1" y="3" width="11" height="4" rx="1"/></svg>note</span><span><svg viewBox="0 0 24 14"><rect class="na" x="1" y="0" width="11" height="4" rx="1"/><path class="na" d="M4 14l3 -6l3 6z"/></svg>accent</span><span><svg viewBox="0 0 36 14"><rect class="nn" x="0" y="9" width="17" height="4" rx="1"/><path class="nn gl" d="M17 11V3"/><rect class="nn" x="17" y="1" width="11" height="4" rx="1"/></svg>slide into the next step</span><span><svg viewBox="0 0 10 12"><path class="in" d="M5 1V11"/></svg>init value</span><span><svg viewBox="0 0 10 12"><circle class="L" cx="5" cy="6" r="3.4"/></svg>left bassline</span><span><svg viewBox="0 0 10 12"><path class="R" d="M5 1.8l4.2 4.2l-4.2 4.2l-4.2 -4.2z"/></svg>right bassline</span><span>= same as init</span></div>''',
 '''<div class="key"><b>Drum</b><span><svg viewBox="0 0 14 12"><rect class="nn" x="1" y="1" width="12" height="10" rx="2"/></svg>note</span><span><svg viewBox="0 0 14 12"><rect class="na" x="1" y="1" width="12" height="10" rx="2"/></svg>accent</span><span><svg viewBox="0 0 14 12"><circle class="n2" cx="7" cy="6" r="4"/></svg>2nd sound of the track</span></div>''']
JS='''document.querySelectorAll('.fl button').forEach(b=>b.onclick=()=>{document.querySelectorAll('.fl button').forEach(x=>x.setAttribute('aria-pressed',x===b));const e=b.dataset.f;document.querySelectorAll('[data-e]').forEach(x=>x.hidden=e!==''&&x.dataset.e!==e)});'''
def name(p): return bytes(p[:16]).decode('latin-1').replace('\0',' ').strip()
def ranges(l):
    r=[]
    for x in l:
        if r and x==r[-1][1]+1: r[-1][1]=x
        else: r.append([x,x])
    return ', '.join(f'{a}' if a==z else f'{a}–{z}' for a,z in r)
def join(l): return ', '.join(l[:-1])+' and '+l[-1] if len(l)>1 else l[0]
def page(title,bank):
    nav=[];cards=[];cnt=Counter();empty=[]
    multi_bank=len({b_ for b_,_,_ in bank})>1
    for k,(bk,no,p) in enumerate(bank):
        e=p[16]&3; nm=name(p); c,H,m,extra=FN[e](p); n=c.n
        if e!=1: c.finish()
        if not nm and not n and not extra: empty.append(no+1); continue
        nm=nm or '(no name)'; lb=(chr(65+bk) if multi_bank else '')+str(no+1); cnt[e]+=1
        nav.append(f'<a href="#p{k+1}" data-e="{e}"><span class="no">{lb}</span><span class="nm">{esc(nm)}</span>{m}</a>')
        head=f'{n} parameter value{"s" if n!=1 else ""} differ{"s" if n==1 else ""}'+(', '+extra if extra else '')
        cards.append(f'<article id="p{k+1}" data-e="{e}"><h2><span class="no">{lb}</span> {esc(nm)} <span class="eb e{e}">{ENGINES[e]}</span><small>{head}</small></h2>{H if n or extra else "<p class=nt>No audible difference from the init patch.</p>"}{c.qhtml()}</article>')
    es=[e for e in range(4) if cnt[e]]; tot=sum(cnt.values())
    intro=f'{tot} patch{"es" if tot!=1 else ""}'+(': '+join([f'{cnt[e]} {ENGINES[e]}' for e in es]) if len(es)>1 else f', {ENGINES[es[0]]} engine' if es else '')+'.'
    intro+=" Each patch is shown as the difference from the firmware's initial patch of the same engine. Parameters that are not listed, and values shown as =, have their init value."
    if empty: intro+=f' Slot{"s" if len(empty)>1 else ""} {ranges(empty)}: no name and no audible difference from the init patch, not listed.'
    notes='Point at a step or a parameter for details. C-3 is MIDI note 60.'
    if cnt[1]: notes+=' Bassline notes are drawn as stored in the pattern; the played pitch also depends on Transpose, which is −24 semitones in the init patch.'
    leg=''
    if cnt[0] or cnt[3]: leg+=KEY[0].replace('LEADMULTI',', '.join(ENGINES[e] for e in (0,3) if cnt[e]))
    leg+=''.join(KEY[e] for e in (2,1) if cnt[e])
    fl='<div class="fl"><button data-f="" aria-pressed="true">All</button>'+''.join(f'<button data-f="{e}" aria-pressed="false">{ENGINES[e]} {cnt[e]}</button>' for e in es)+'</div>' if len(es)>1 else ''
    return f"""<!DOCTYPE html>
<!-- generated by .claude/skills/sid-patches/sid_patches.py, do not edit -->
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>MIDIbox SID V2: {esc(title)}</title><style>{CSS}</style></head><body>
<nav aria-label="Patches">{fl}{"".join(nav)}</nav><main><header><h1>MIDIbox SID V2: {esc(title)}</h1>
<p>{intro}</p>
<p>{notes}</p>{leg}</header>
{"".join(cards)}</main><script>{JS}</script></body></html>
""",cnt,empty
def main():
    a=argparse.ArgumentParser(description='Generate the .html overview of MIDIbox SID V2 patch banks.')
    a.add_argument('syx',nargs='*',help='patch bank(s), default: all presets/*.syx of the application')
    a.add_argument('-o','--output',help='output file (only with a single .syx file)')
    o=a.parse_args(); d=os.path.join(APP,'presets')
    files=o.syx or sorted(os.path.join(d,f) for f in os.listdir(d) if f.lower().endswith('.syx'))
    if o.output and len(files)!=1: a.error('-o needs exactly one .syx file')
    for f in files:
        h,cnt,empty=page(os.path.basename(f),load_bank(f)); out=o.output or os.path.splitext(f)[0]+'.html'
        with open(out,'w',encoding='utf-8',newline='\n') as g: g.write(h)
        print(f'{out}: '+', '.join(f'{cnt[e]} {ENGINES[e]}' for e in range(4) if cnt[e])+(f', {len(empty)} empty' if empty else ''))
if __name__=='__main__': main()
