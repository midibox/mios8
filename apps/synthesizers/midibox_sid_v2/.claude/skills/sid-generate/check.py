#!/usr/bin/env python3
"""Checks generated banks for MIDIbox SID V2. Exit code 1 if something is wrong.

  check.py bass  bank.syx 57-128 [--riffs riffs.txt] [--base bank.syx]
  check.py drums drums.syx bass.syx styles.txt
"""
import argparse,math,os,re,sys
sys.dont_write_bytecode=True
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import basslines as b, drums as d
from basslines import g
from sid_generate import load,isbass,N
ERR=[]
def err(*x): ERR.append(x); print('ERROR',*x)
def raw(f):
    s=open(f,'rb').read(); ds=re.findall(rb'\xf0[^\xf7]*\xf7',s)
    if sum(map(len,ds))!=len(s): err(f,'bytes outside of SysEx strings')
    for x in ds:
        if len(x)!=1036 or x[:8]!=bytes([0xf0,0,0,0x7e,0x4b,0,2,0]) or (sum(x[10:-1]))&127 or max(x[1:-1])>127: err(f,'bad dump, patch',x[9]+1)
    if len({x[8] for x in ds})!=1: err(f,'more than one bank number')
    return ds
def cut(p,side,note,acc,env):
    """CutOff (0..4095) for an envelope level, approximation"""
    B,F=((0x60,0x54),(0xb0,0x5a))[side]; c=p[F+1]|(p[F+2]&15)<<8; k=p[F+4]; dp=p[B+0x25]-128
    if acc: dp=min(127,dp+p[B+6]) if dp>=0 else -128
    return c+32*dp*env/255+(32*(note-60)*(k+1)/256 if k else 0)
def bass(o):
    ds=raw(o.bank); P,_=load(o.bank); lo,_,hi=o.range.partition('-'); lo=int(lo); hi=int(hi or lo); seq={}; keys={}
    if o.base:
        q={x[9]:x[10:] for x in raw(o.base)}; w={x[9]:x[10:] for x in ds}; c=[i+1 for i in q if not lo<=i+1<=hi and q[i]!=w.get(i)]
        if c: err('patches outside of the range changed:',c)
    if o.riffs:
        for x,_ in b.riffs(o.riffs): f=x.split('|'); r,s=b.key(f[1]); keys[f[0].strip()]=(r%12,s)
    for i in range(lo,hi+1):
        if i-1 not in P or not isbass(P[i-1]): err(i,'no bassline patch'); continue
        p=P[i-1]; nm=g.name(p); c=b.clashes(p)
        if c: err(i,nm,len(c),'clashes (sequence, sequence, step):',[(x,y,z+1) for x,y,z in c[:4]])
        if o.riffs:
            if nm not in keys: err(i,nm,'not in the riff file')
            else:
                u=b.outside(p,keys[nm])
                if u: err(i,nm,'notes out of scale (sequence, step):',[(x,y+1) for x,y in u[:6]])
        k=[p[0x1a+5*j] for j in range(5)]; as_=[p[0x18+5*j] for j in range(5)]; fw=[k[0]<<4,k[1],128+(k[2]>>1),k[3],k[4]>>1]
        v=[[p[F+1]|p[F+2]<<8,p[F+3],p[B+0x25],p[B+0x27],p[B+6]] for B,F in ((0x60,0x54),(0xb0,0x5a))]
        if as_!=[97,101,105,109,113] or fw!=v[0]: err(i,nm,'knobs 1-5 do not match the sound')
        elif fw!=v[1]: print('note:',i,nm,'- the knobs match only the first bassline')
        for side,rg in ((0,range(4)),(1,range(4,8))):
            n=[(b.played(p,s,j),bool(p[0x180+16*s+j]&128)) for s in rg for j in range(16)]; n=[x for x in n if x[0] is not None]
            if not n: err(i,nm,'no notes for bassline',side+1); continue
            pk=sorted(cut(p,side,m,a,255) for m,a in n)[len(n)//2]
            if pk<900: print('note:',i,nm,f'- bassline {side+1} may be dull, peak CutOff {pk:.0f}')
            if min(n)[0]<24 or max(n)[0]>84: print('note:',i,nm,f'- bassline {side+1} leaves the note range 24..84')
        for s in range(8): seq.setdefault(bytes(p[0x100+16*s:0x110+16*s]+p[0x180+16*s:0x190+16*s]),[]).append((i,s+1))
    for v in seq.values():
        if len(v)>1: err('equal sequences (patch, sequence):',v)
    names=[g.name(p) for p in P.values()]
    for x in sorted({x for x in names if names.count(x)>1}): print('note: name used more than once:',x)
def drumcheck(o):
    raw(o.bank); D,_=load(o.bank); B,_=load(o.bass); st,ro=d.styles(o.styles); src=lambda f:open(os.path.join(g.APP,'src',f))
    T=[int(x,16) for l in src('sid_frq_table.inc') for m in [re.match(r'\s+dw\s+(.*)',l.split(';')[0])] if m for x in m[1].split(',')]
    F=lambda n:T[max(0,min(127,n+21))]
    def freq(n,tune):
        t=F(n); x=2*(tune&127) if tune>128 else 2*(tune&127)-256 if tune<128 else 0
        return t+((F(n+24)-t)*x>>8) if x>0 else t+((t-F(n-24))*x>>8) if x<0 else t
    midi=lambda f:69+12*math.log2(f*1e6/2**24/440); M={};cur=None; txt=src('sid_dmodel.inc').read(); order=re.findall(r'dw\s+\((SID_DMODEL_WT_\w+)\)',txt)
    for l in txt.splitlines():                              # drum models from the firmware source
        m=re.match(r'^(SID_DMODEL_WT_\w+)',l)
        if m and m[1] in order: cur=order.index(m[1]); M[cur]=[]; continue
        m=re.match(r'\s+db\s+(0x\w+) \| (0x\w+), (0x\w+)',l)
        if m and cur is not None: M[cur].append((int(m[1],16),int(m[2],16)>0))
    kits={};pats={};worst=0
    for i in sorted(st):
        p=D.get(i-1)
        if not p or p[0x10]&3!=2: err(i,'no drum patch'); continue
        nm=g.name(p); I=[p[0x60+10*k:0x6a+10*k] for k in range(16)]; root=d.rootof(B[i-1],i,ro)
        def note(k,step): n,f=M[I[k][1]][step]; return midi(freq(n+((I[k][7]>>1)-64 if f else 0),I[k][4]))
        def off(x): x=(x-root)%12; return min(x,12-x)
        e=note(0,-1); worst=max(worst,off(e))
        if not 28.4<e<41 or off(e)>.35: err(i,nm,f'kick ends at MIDI note {e:.2f}, root {N[root]}')
        for k in (8,9,10,11):
            if I[k][1] in (11,12,16,17) and min(off(note(k,0)),off(note(k,0)+5))>.35: err(i,nm,f'instrument {k+1} is not tuned to root or fifth')
        for k in range(16):
            if I[k][0]>>4 not in range(3,9) or not I[k][5]>>2: err(i,nm,f'instrument {k+1}: voice or gate length')
        S=[]
        for s in range(8):
            q=[(p[e]|p[e+2]<<8,p[e+1]|p[e+3]<<8) for e in range(0x100+32*s,0x120+32*s,4)]; S.append(tuple(q))
            for z in range(16):
                v=[I[2*t+(x>>z&y>>z&1)][0] for t,(x,y) in enumerate(q) if (x|y)>>z&1]
                if len(v)!=len(set(v)): err(i,nm,f'sequence {s+1} step {z+1}: SID voice used twice')
        if len(set(S))<8: err(i,nm,'equal sequences')
        kn=[(p[0x18+5*k],p[0x1a+5*k]) for k in range(5)]; c=p[0x55]|p[0x56]<<8
        if kn!=[(4,c>>4),(5,p[0x57]),(128,I[0][4]),(144,I[0][5]),(149,I[5][5])] or c&15 or p[0x55:0x58]!=p[0x5b:0x5e]: err(i,nm,'knobs 1-5 do not match the sound')
        for z,k in ((kits,bytes(p[0x60:0x100])),(pats,tuple(S))):
            if k in z: err(i,nm,'same kit or patterns as patch',z[k])
            z[k]=i
    print(f'{len(st)} drum patches, kick at most {100*worst:.0f} cents off the root note')
def main():
    a=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter); s=a.add_subparsers(dest='cmd',required=True)
    q=s.add_parser('bass'); q.add_argument('bank'); q.add_argument('range'); q.add_argument('--riffs'); q.add_argument('--base')
    q=s.add_parser('drums'); q.add_argument('bank'); q.add_argument('bass'); q.add_argument('styles')
    o=a.parse_args(); (bass if o.cmd=='bass' else drumcheck)(o); print(len(ERR),'errors'); sys.exit(bool(ERR))
if __name__=='__main__': main()
