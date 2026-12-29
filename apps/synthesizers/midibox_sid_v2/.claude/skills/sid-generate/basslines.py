"""Bassline patches for MIDIbox SID V2: riffs and sound names (text) -> patch (512 bytes). Used by sid_generate.py"""
import os,random,re,sys
sys.dont_write_bytecode=True
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','sid-patches'))
import sid_patches as g

NOTE={n:i for i,n in enumerate('C C# D D# E F F# G G# A A# B'.split())}
SC=dict(min=(0,2,3,5,7,8,10),dor=(0,2,3,5,7,9,10),phr=(0,1,3,5,7,8,10),hmi=(0,2,3,5,7,8,11),phm=(0,1,4,5,7,8,10))   # scales
def fail(s): sys.exit('ERROR: '+s)

# ---- sounds: L for the first bassline (left SID), R for the second one (right SID)
OFF,TRI,SAW,PUL,SYNC,RING=0,1,2,4,0x20,0x40
def snd(w,pw=50,ad=(0,0),sr=(12,0),o2=None,o3=None,sus=700,peak=2300,env=(0,45,30,16),da=36,acc=30,res=255,kt=0,mode=0x3f,por=30,l1=None,l2=None,dp=0,det=0,ph=0): return dict(locals())
# o2/o3: (wave, pw %, octave, static note relative to the root of the bassline or None)
# env: attack, decay, sustain, release; sus/peak: cutoff (0..4095) at the median note
# l1/l2: (wave, clock sync, note sync, rate, depth pitch, depth PW, depth filter)
L=dict(
 acid=snd(SAW,sus=520,peak=2300,env=(0,46,20,20),da=34,acc=34,por=34),
 acidsq=snd(PUL,pw=52,sus=480,peak=2200,env=(0,42,24,20),da=30,acc=38,por=30),
 acid2=snd(SAW,sus=700,peak=3000,env=(0,58,14,24),da=26,acc=45,kt=128,por=26),
 acidlfo=snd(SAW,sus=560,peak=2100,env=(0,48,22,20),da=34,acc=30,por=32,l1=(0,0,0,6,0,0,14)),
 tight=snd(PUL,pw=38,sr=(10,0),sus=620,peak=2500,env=(0,30,16,16),da=38,acc=20,res=200,kt=255,por=18),
 pump=snd(SAW,sr=(13,4),o2=(SAW,50,0,None),sus=560,peak=1900,env=(0,40,26,24),da=48,acc=24,res=210,kt=128,det=14,por=20),
 sub=snd(TRI,sr=(15,6),o2=(PUL,46,0,None),sus=420,peak=1000,env=(0,50,60,30),da=60,acc=20,res=100,kt=64,por=36),
 lfosub=snd(PUL,pw=48,sr=(14,6),sus=520,peak=1200,env=(0,60,40,40),da=70,acc=20,res=235,por=30,l1=(0,0,0,7,0,40,12)),
 dist=snd(SAW,sr=(15,2),o2=(PUL,30,0,None),o3=(SAW,50,-1,None),sus=900,peak=2900,env=(0,38,34,20),da=46,acc=40,res=230,det=20,por=16),
 funk=snd(PUL,pw=60,ad=(0,9),sr=(8,3),sus=500,peak=2900,env=(0,34,8,18),da=44,acc=36,res=225,kt=255,por=16),
 slap=snd(PUL,pw=24,ad=(0,9),sr=(7,2),o2=(TRI,50,0,None),sus=640,peak=3300,env=(0,26,6,14),da=34,acc=30,res=190,kt=255,por=14),
 warp=snd(SAW,sr=(14,5),o2=(PUL,50,0,None),sus=380,peak=1700,env=(0,60,18,30),da=80,acc=26,res=250,det=10,por=54),
 reese=snd(SAW,sr=(15,7),o2=(SAW,50,0,None),o3=(SAW,50,-1,None),sus=800,peak=1500,env=(0,90,50,50),da=80,acc=26,res=150,det=30,por=44,l1=(0,0,0,8,0,0,9)),
 fat=snd(PUL,pw=44,sr=(14,3),o2=(SAW,50,0,None),o3=(PUL,30,-1,None),sus=700,peak=2700,env=(0,42,22,20),da=52,acc=42,res=215,det=12,por=24),
 rolling=snd(SAW,ad=(0,8),sr=(9,0),sus=440,peak=2000,env=(0,28,10,12),da=34,acc=20,res=170,kt=200,por=10),
 psy=snd(SAW,ad=(0,7),sr=(8,0),sus=380,peak=2600,env=(0,24,4,10),da=30,acc=22,res=220,kt=128,por=9),
 saw8=snd(SAW,sr=(12,2),o2=(SAW,50,1,None),sus=900,peak=2500,env=(0,38,30,18),da=42,acc=22,res=140,kt=128,det=10,por=14),
 hoover=snd(SAW,sr=(14,4),o2=(PUL,40,0,None),o3=(SAW,50,-1,None),sus=1300,peak=3100,env=(0,36,0,24),da=40,acc=16,res=110,det=33,por=40,dp=10,l1=(0,0,0,60,0,50,0)),
 chipbass=snd(PUL,pw=30,sr=(12,2),sus=1500,peak=3200,env=(0,30,40,16),da=36,acc=18,res=80,kt=200,por=8,l1=(1,0,0,24,0,60,0)),
)
R=dict(
 acidhi=snd(SAW,sus=800,peak=2900,env=(0,42,24,20),da=30,acc=40,kt=128,por=30),
 pwlead=snd(PUL,pw=40,sr=(12,7),sus=1300,peak=2900,env=(0,50,40,30),da=46,acc=24,res=170,kt=200,por=28,l1=(1,0,0,38,0,80,0)),
 softsaw=snd(SAW,sr=(12,8),o2=(SAW,50,0,None),o3=(SAW,50,0,None),sus=1200,peak=2700,env=(2,60,50,40),da=54,acc=18,res=120,kt=200,det=16,por=36,l1=(0,0,0,12,0,0,8)),
 bell=snd(TRI,ad=(0,9),sr=(5,9),o2=(TRI|RING,50,2,12),o3=(TRI|RING,50,1,None),sus=2200,peak=3600,env=(0,50,30,40),da=50,acc=14,res=60,kt=128,por=12),
 organ=snd(TRI,sr=(12,3),o2=(PUL,50,1,None),o3=(PUL,30,0,None),sus=1500,peak=2800,env=(0,32,40,20),da=40,acc=16,res=90,kt=200,por=16),
 pluck=snd(SAW,ad=(0,8),sr=(4,8),o2=(PUL,35,0,None),sus=700,peak=3500,env=(0,38,8,30),da=48,acc=16,res=190,kt=255,det=12,por=10),
 chordy=snd(SAW,ad=(0,8),sr=(5,7),o2=(SAW,50,1,None),o3=(PUL,40,-1,None),sus=700,peak=2900,env=(0,44,10,36),da=58,acc=22,res=200,kt=128,det=14,por=14),
 sync=snd(SAW|SYNC,sr=(12,5),o3=(OFF,50,0,None),sus=1300,peak=3100,env=(0,66,10,40),da=80,acc=12,res=130,kt=0,por=30,dp=48),
 ring=snd(TRI|RING,sr=(11,6),o3=(OFF,50,1,7),o2=(PUL,45,0,None),sus=1500,peak=3000,env=(0,46,30,26),da=52,acc=18,res=150,kt=64,por=22),
 filterup=snd(SAW,sr=(13,4),o2=(PUL,45,0,None),sus=2300,peak=3300,env=(44,40,150,40),da=36,acc=16,res=225,det=12,kt=64,por=26),
 wah=snd(PUL,pw=42,sr=(13,3),sus=1500,peak=2600,env=(0,44,30,24),da=40,acc=26,res=250,kt=64,por=24,l2=(0,1,0,200,0,0,26)),
 nasty=snd(PUL,pw=25,sr=(14,2),o2=(SAW|SYNC,50,1,None),o3=(SAW,50,0,None),sus=1100,peak=3300,env=(0,40,26,22),da=34,acc=40,res=235,det=8,por=20),
 chip=snd(PUL,pw=20,sr=(11,3),sus=2300,peak=3600,env=(0,30,60,20),da=34,acc=12,res=60,kt=128,por=10,l1=(0,0,1,115,2,0,0)),
 zap=snd(PUL,pw=50,ad=(0,8),sr=(5,5),sus=1000,peak=3200,env=(0,26,0,18),da=30,acc=12,res=210,kt=0,por=12,dp=36),
 dubchord=snd(SAW,ad=(0,9),sr=(3,10),o2=(PUL,40,1,None),o3=(SAW,50,0,None),sus=600,peak=2500,env=(0,72,8,70),da=90,acc=24,res=215,kt=64,det=15,por=14,l1=(0,0,0,5,0,0,12)),
 chiparp=snd(PUL,pw=25,ad=(0,8),sr=(6,4),sus=2000,peak=3700,env=(0,30,40,20),da=34,acc=10,res=50,kt=128,por=6,l1=(1,0,0,50,0,70,0)),
)
R.update(
 syncpw=snd(PUL|SYNC,pw=38,sr=(12,5),o3=(OFF,50,0,None),sus=1300,peak=3000,env=(0,60,14,40),da=74,acc=14,res=140,kt=0,por=28,dp=42,l1=(0,0,0,30,0,55,0)),
 syncring=snd(TRI|RING|SYNC,sr=(12,5),o3=(OFF,50,0,None),o2=(PUL,45,0,None),sus=1500,peak=3200,env=(0,62,14,36),da=76,acc=14,res=120,kt=0,por=26,dp=44),
 synclfo=snd(SAW|SYNC,sr=(12,6),o3=(OFF,50,0,None),sus=1400,peak=3000,env=(0,70,16,44),da=84,acc=12,res=150,kt=0,por=32,dp=40,l2=(0,0,0,7,0,0,14)))

# ---- sequences
FORM=('0 0f 0v 0vf','0 0f 0s 0vf','0 0v 0f 0vf')      # four sequences: 0 riff, f with fill, v with variation, s halves swapped
# probability that rests are filled with a low pedal note (first, second bassline)
D=dict(wet=(.8,.6),acid=(.8,.6),detroit=(.4,.4),garage=(.05,.15),breaks=(.3,.5),trance=(0,.6),goa=(0,1),clash=(.4,.6),miami=(.4,.6),
  minimal=(0,0),dark=(.4,.5),rave=(.2,.4),sid=(.5,.6),techno=(.4,.4),house=(.2,.4))
def key(s):
    """'F#1 phr' -> (MIDI note of the root, scale name)"""
    m=re.match(r'^([A-G]#?)(\d) +(\w+)$',s.strip())
    if not m or m[1] not in NOTE or m[3] not in SC: fail(f'key "{s}": expected e.g. "F#1 phr", scales: {" ".join(SC)}')
    return 24+NOTE[m[1]]+12*int(m[2]),m[3]
def parse(s,n=None):
    """riff notation -> steps: number = semitones above the root, . = rest, _ = tie, ! = accent, ~ = slide into the next step"""
    r=[]
    for t in s.split():
        if t=='_' and r and r[-1]['n'] is not None: r[-1]['s']=1; r.append(dict(n=r[-1]['n'],s=0,a=0)); continue
        m=re.match(r'^(?:(\d+)|\.)([!~]*)$',t)
        if not m: fail(f'step "{t}" in "{s}"')
        r.append(dict(n=int(m[1]) if m[1] else None,s='~' in m[2],a='!' in m[2]))
    if n and len(r)!=n: fail(f'{len(r)} instead of {n} steps: "{s}"')
    if n==16 and all(x['n'] is None for x in r): fail(f'no note in "{s}"')
    return r
cp=lambda r:[dict(x) for x in r]
def vary(r,rng,strong,lead,hi):
    r=cp(r); on=[i for i in range(1,16) if r[i]['n'] is not None]
    # octave jumps on weak steps
    for i in rng.sample([i for i in on if i%4],min(3 if strong else 2,len([i for i in on if i%4]))):
        n=r[i]['n']; c=[v for v in (n+12,n-12) if 0<=v<=hi]
        if c: r[i]['n']=rng.choice(c)
    # answer in a rest
    rest=[i for i in range(1,16) if r[i]['n'] is None and r[i-1]['n'] is not None]
    if len(rest)>3 and (strong or lead): i=rng.choice(rest); r[i]['n']=r[i-1]['n']; r[i]['a']=0
    # slides into notes with another pitch
    c=[i for i in range(15) if r[i]['n'] is not None and r[i+1]['n'] not in (None,r[i]['n']) and not r[i]['s'] and not r[i+1]['s']]
    for i in rng.sample(c,min(len(c),3 if strong else 2)): r[i]['s']=1
    # one more accent, if it isn't hidden by a slide
    c=[i for i in on if not r[i]['a'] and not r[i-1]['s'] and r[i]['n'] is not None]
    for i in rng.sample(c,min(len(c),2 if strong else 1)): r[i]['a']=1
    return r
def densify(r,ped):
    """fill rests with a low pedal note (as in the originals)"""
    r=cp(r)
    for i,x in enumerate(r):
        if x['n'] is None: x['n']=ped; x['a']=0
    return r
def glide(r,rng,k):
    """slides into the octave or into the neighbour note"""
    c=[i for i in range(15) if r[i]['n'] is not None and r[i+1]['n'] is not None and r[i+1]['n']!=r[i]['n'] and not r[i]['s'] and not (i and r[i-1]['s'])]
    c.sort(key=lambda i:(abs(r[i+1]['n']-r[i]['n'])%12!=0,rng.random()))
    for i in c[:k]: r[i]['s']=1
    return r
def dev(form,base,fill,rng,lead,hi):
    out=[]
    for k,f in enumerate(form.split()):
        r=cp(base)
        if 's' in f:                                    # halves swapped
            r=r[8:]+r[:8]
            if r[0]['n'] is None and r[15]['s']: r[15]['s']=0
        if 'v' in f or 's' in f: r=vary(r,rng,k==3,lead,hi)
        if 'f' in f:
            r[12:]=cp(fill)
            if fill[0]['n'] is None: r[11]['s']=0
        out.append(r)
    return out
def fit(A,C,sc):
    """second bassline: no semitone/tritone against any sequence of the first bassline at the same step"""
    n=0
    for q in C:
        for i,x in enumerate(q):
            if x['n'] is None: continue
            o=[a[i]['n'] for a in A if a[i]['n'] is not None]; ok=lambda v:v%12 in sc and not any(cl(v,y) for y in o)
            if ok(x['n']): continue
            pv=[q[i-1]['n'],q[(i+1)%16]['n']]; c=[v for v in range(x['n']-9,x['n']+10) if ok(v)]
            if not c: fail('no matching note for the second bassline, step %d'%(i+1))
            x['n']=min(c,key=lambda v:(abs(v-x['n'])+1.5*(v in pv)+.6*(v%12 not in (0,3,4,7,10)),v)); n+=1
    return n
def encode(r,root,trn):
    """sequence bytes (note/octave/slide/gate, accent), root: played MIDI note of the root"""
    nb=[];pb=[];last=next(x['n'] for x in reversed(r) if x['n'] is not None)
    for i,x in enumerate(r):
        on=x['n'] is not None; n=x['n'] if on else last; last=n; m=root+n-trn
        while m<48: m+=12
        while m>99: m-=12
        if m<60: v=0x20|(m-48)
        elif m<72: v=m-60
        elif m<84: v=0x10|(m-72)
        else: v=0x30|(m-84)
        nx=r[(i+1)%16]
        if on: v|=0x80|(0x40 if x['s'] and nx['n'] is not None else 0)
        nb.append(v); pb.append(0x80 if on and x['a'] else 0)
    return nb,pb
def pwm(p,o,v): v=int(4096*v/100); p[o]=v&255; p[o+1]=v>>8
clamp=lambda v,a,b:max(a,min(b,int(round(v))))
def sound(p,side,s,root,med,rng):
    B,F=((0x60,0x54),(0xb0,0x5a))[side]; j=lambda v,q:v*(1+rng.uniform(-q,q))
    p[B+1]=s['w']; pwm(p,B+4,clamp(j(s['pw'],.12),8,75)); p[B+2]=s['ad'][0]<<4|s['ad'][1]; p[B+3]=s['sr'][0]<<4|s['sr'][1]
    p[B+6]=clamp(j(s['acc'],.2),0,127); p[B+0xb]=clamp(j(s['por'],.2),4,90)
    p[B+0]=(p[B]&~3)|1
    for o,q in ((0x40,s['o2']),(0x48,s['o3'])):
        w,w2,oc,st=q or (OFF,44,0,None); st=None if s is R['bell'] and rng.random()<.6 else st; p[B+o]=w; pwm(p,B+o+1,clamp(j(w2,.1),8,75)); p[B+o+3]=oc&7
        p[B+o+4]=clamp(root+st+12-(p[B+8]-64),1,127) if st is not None else 0
    for o,q in ((0x14,s['l1']),(0x1b,s['l2'])):
        w,cs,ns,rt,dp,dpw,df=q or (0,0,1,0,0,0,0)
        p[B+o]=1|ns<<1|cs<<2|w<<4; p[B+o+1]=128+dp; p[B+o+2]=rt if cs else clamp(j(rt,.25),0,255); p[B+o+3]=p[B+o+4]=0
        p[B+o+5]=128+clamp(j(dpw,.2),-127,127); p[B+o+6]=128+clamp(j(df,.2),-127,127)
    a,d,su,re_=s['env']; d=clamp(j(d,.15),4,255); su=su if su in (0,150) else clamp(j(su,.2),0,255)
    p[B+0x22]=0; p[B+0x23]=128+(s['dp'] and clamp(j(s['dp'],.2),1,60)); p[B+0x24]=128; p[B+0x26]=a; p[B+0x27]=d; p[B+0x28]=su; p[B+0x29]=re_; p[B+0x2a]=128; p[B+0x30]=clamp(j(s['da'],.15),4,255)
    sus,peak=j(s['sus'],.15),j(s['peak'],.12); dep=clamp((peak-sus)/(32*(1-su/255)),0,127); p[B+0x25]=128+dep
    cut=clamp(sus-32*dep*su/255-(32*(med-60)*(s['kt']+1)/256 if s['kt'] else 0),0,4095)
    p[F]=s['mode']; p[F+1]=cut&255; p[F+2]=cut>>8; p[F+3]=s['res']; p[F+4]=s['kt']
def share(p,ls,rs,medL,medR,rng):
    """the same CutOff, Resonance, EnvMod, Decay and Accent for both basslines; brightness is balanced with key tracking and sustain"""
    j=lambda v,q:v*(1+rng.uniform(-q,q)); mix=lambda k,w:w*ls[k]+(1-w)*rs[k]
    res=clamp(j(mix('res',.6),.08),0,255); acc=clamp(j(mix('acc',.6),.15),4,60); dec=clamp(j(.6*ls['env'][1]+.4*rs['env'][1],.12),4,255)
    need=lambda s:(s['peak']-s['sus'])/(32*(1-min(s['env'][2],120)/255)); dep=clamp(j(.6*need(ls)+.4*need(rs),.08),12,110)
    tl,tr=j(ls['sus'],.12),j(rs['sus'],.1); best=None
    K=(0,)+tuple(range(31,256,16)); tk=lambda m,k:32*(m-60)*(k+1)/256 if k else 0
    for cut in range(0,256):
        for i,(m,t,s) in enumerate(((medL,tl,ls),(medR,tr,rs))):
            c=[]
            for kt in K:
                su=min(255,max(0,(t-cut*16-tk(m,kt))*255/(32*dep))); su=min(max(su,4),110)
                e=abs(cut*16+tk(m,kt)+32*dep*su/255-t)+.6*abs(su-min(s['env'][2],110))+.25*abs(kt-s['kt']); c.append((e,kt,int(su)))
            b=min(c)
            if i==0: L0=b
        e=L0[0]+b[0]
        if best is None or e<best[0]: best=(e,cut,L0,b)
    _,cut,a,b=best
    for B,F,(e,kt,su) in ((0x60,0x54,a),(0xb0,0x5a,b)):
        p[F+1]=cut<<4&255; p[F+2]=cut>>4; p[F+3]=res; p[F+4]=kt; p[B+0x25]=128+dep; p[B+0x27]=dec; p[B+0x28]=su; p[B+6]=acc
OCT=(0,12,-12,24)
dec=lambda b:60+(b&15)+OCT[b>>4&3]
def enc(m): return 0x20|(m-48) if m<60 else m-60 if m<72 else 0x10|(m-72) if m<84 else 0x30|(m-84)
cl=lambda a,b:(a-b)%12 in (1,6,11)
def played(p,s,i):
    b=p[0x100+16*s+i]; return dec(b)+p[0xb8 if s>3 else 0x68]-64 if b&128 else None
def clashes(p): return [(a+1,b+1,i) for a in range(4) for b in range(4,8) for i in range(16) if None not in (played(p,a,i),played(p,b,i)) and cl(played(p,a,i),played(p,b,i))]
def outside(p,key): return [(s+1,i) for s in range(8) for i in range(16) if played(p,s,i) is not None and (played(p,s,i)-key[0])%12 not in SC[key[1]]]
def setnote(p,s,i,m):
    """m: stored MIDI note; following rests carry the same pitch"""
    o=0x100+16*s; old=p[o+i]&63; p[o+i]=p[o+i]&0xc0|enc(m)
    for j in range(1,16):
        k=(i+j)%16
        if p[o+k]&128 or p[o+k]&63!=old: break
        p[o+k]=p[o+k]&0xc0|enc(m)
def repair(p,key):
    root,sc=key[0],SC[key[1]]; n=0
    for s in range(8):
        for i in range(16):
            m=played(p,s,i)
            if m is None: continue
            L=[x for x in (played(p,a,i) for a in range(4)) if x is not None] if s>3 else []
            ok=lambda v:(v-root)%12 in sc and not any(cl(v,x) for x in L)
            if ok(m): continue
            t=p[0xb8 if s>3 else 0x68]-64
            c=[v for v in range(m-9,m+10) if ok(v) and 48<=v-t<=95]
            if not c: fail(f'no matching note for sequence {s+1}, step {i+1}')
            pv=[played(p,s,j) for j in (i-1,(i+1)%16)]
            setnote(p,s,i,min(c,key=lambda v:(abs(v-m)+(1.5 if v in pv else 0)+(0 if (v-root)%12 in (0,3,4,7,10) else .6)))-t); n+=1
    return n
def knobs(p):
    """knob positions 1-5 = CutOff, Resonance, EnvMod, Decay, Accent of the first bassline (quantised to the knob resolution)"""
    cut=min(255,(p[0x55]|(p[0x56]&15)<<8)+8>>4); fip=p[0x56]&0xf0; p[0x55]=cut<<4&255; p[0x56]=fip|cut>>4
    if p[0x85]<128: fail('negative EnvMod can not be assigned to a knob')
    for k,(par,v) in enumerate(((97,cut),(101,p[0x57]),(105,(p[0x85]-128)*2),(109,p[0x87]),(113,p[0x66]*2))): p[0x18+5*k:0x1d+5*k]=[par,0,v,0,255]
def build(line,sec):
    """one line of the riff file -> patch, key, number of notes of the second bassline which had to be changed"""
    f=[x.strip() for x in line.split('|')]
    if len(f)!=8: fail(f'8 fields expected: "{line}"')
    name,ks,l,lf,r,rf,ln,rn=f
    if not 0<len(name.encode())<=16: fail(f'name "{name}": 1 to 16 characters')
    if sec not in D: fail(f'style "{sec}", known: {" ".join(D)}')
    if ln not in L or rn not in R: fail(f'{name}: sounds of the first bassline: {" ".join(L)}; second bassline: {" ".join(R)}')
    rng=random.Random('mbsid2 '+name); ls,rs=L[ln],R[rn]
    root,scn=key(ks); sc=SC[scn]; p=list(g.INI[1]); p[:16]=name.ljust(16).encode()
    lb,lt,rb,rt=(parse(x,n) for x,n in ((l,16),(lf,4),(r,16),(rf,4))); dl,dr=D[sec]
    if rng.random()<dl: lb,lt=densify(lb,0),densify(lt,0)
    if rng.random()<dr: ped=0 if min(x['n'] for x in rb if x['n'] is not None)>4 or rng.random()<.5 else 12; rb,rt=densify(rb,ped),densify(rt,ped)
    if sec not in ('minimal','goa','trance'): glide(lb,rng,rng.choice((0,1,2)))
    if sec!='minimal': glide(rb,rng,rng.choice((1,2,3)))
    A=dev(rng.choice(FORM),lb,lt,rng,False,27); C=dev(rng.choice(FORM),rb,rt,rng,True,34); n=fit(A,C,sc)
    p[0x68]=64-24; p[0xb8]=64-12; ro=root+12; v=sorted(x['n']+ro for q in C for x in q if x['n'] is not None)
    if v[len(v)//2]<50: ro+=12
    for s in range(8):
        nb,pb=encode((A+C)[s],root if s<4 else ro,-24 if s<4 else -12); p[0x100+16*s:0x110+16*s]=nb; p[0x180+16*s:0x190+16*s]=pb
    M=lambda ss,t:(lambda v:v[len(v)//2])(sorted(x['m']+t for s in ss for x in g.steps(p,s) if x['on'])); mL,mR=M(range(4),-24),M(range(4,8),-12)
    sound(p,0,ls,root,mL,rng); sound(p,1,rs,ro,mR,rng); share(p,ls,rs,mL,mR,rng)
    p[0x51]=max(ls['det'],rs['det']); p[0x53]=0; p[0x8c]=p[0x8c]&0xf0; p[0xdc]=p[0xdc]&0xf0|4
    p[0x12]|=1                                            # ABW: ADSR bug workaround
    knobs(p); return p,(root%12,scn),n
def riffs(file):
    """riff file -> [(line, style)]"""
    r=[];sec=None
    for x in open(file,encoding='utf-8').read().splitlines():
        if x[:1]=='#': sec=(x[1:].split() or [None])[0]
        elif x.strip():
            if not sec: fail('the riff file has to start with "# <style>"')
            r.append((x,sec))
    return r
def dump(bank,patch,p):
    if len(p)!=512 or not all(0<=v<256 for v in p): fail('invalid patch data')
    n=[b for v in p for b in (v&15,v>>4)]; return bytes([0xf0,0,0,0x7e,0x4b,0,2,0,bank,patch]+n+[-sum(n)&127,0xf7])
