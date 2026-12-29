#!/usr/bin/env python3
"""Generates bassline and drum patches for MIDIbox SID V2 (.syx banks). See SKILL.md for the file formats.

  bass   riffs.txt --base bank.syx --first 57 -o new.syx     new bassline patches, all other slots are taken from the base bank
  drums  bass.syx styles.txt -o drums.syx --bank F           drum patches which fit to the basslines with the same number
  move   from.syx "44:F# min, 50:F phr" --to 42 --base bank.syx -o new.syx     move favourites, optionally repair them to a scale
  seq    bank.syx 53 5 "F2 min" "<16 steps>" ... -o new.syx  replace sequences of a bassline patch
  show   bank.syx 53                                         print the sequences of a bassline patch in riff notation
  list   bass.syx [drums.syx]                                names, root notes and kick patterns
"""
import argparse,os,sys
sys.dont_write_bytecode=True
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import basslines as b, drums as d
from basslines import g,fail
N=list(b.NOTE); SIZE=1036
def load(f):
    """bank with 128 slots: {slot: patch}, bank number"""
    r={};bk=None
    for x in g.load_bank(f):
        if x[1] in r: fail(f'{f}: patch {x[1]+1} exists twice')
        bk=x[0] if bk is None else bk; r[x[1]]=list(x[2])
    if not r: fail(f'{f}: no patches found')
    return r,bk
def save(f,P,bk,inputs):
    if any(os.path.exists(f) and os.path.samefile(f,i) for i in inputs): fail('the output file must not be one of the input files')
    if os.path.exists(f): fail(f'{f} already exists: use another name, or remove it if it is not needed anymore')
    open(f,'wb').write(b''.join(b.dump(bk,i,P[i]) for i in sorted(P))); print(f'{f}: {len(P)} patches, bank {"ABCDEFGH"[bk]}')
def bankno(s,default):
    if not s: return default
    if s.upper() not in 'ABCDEFGH' or len(s)!=1: fail('bank: A..H')
    return 'ABCDEFGH'.index(s.upper())
def isbass(p): return p[0x10]&3==1
def put(P,i,p,force):
    """use a slot; patches which are not empty are only replaced with --replace"""
    if i>127: fail('more patches than slots')
    if i in P and not empty(P[i]) and not force: fail(f'slot {i+1} contains "{g.name(P[i])}": choose another slot, or use --replace')
    P[i]=p
def empty(p): return any(p[16:]==list(x)[16:] for x in g.INI) or not any(p[16:])
def main():
    a=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter); s=a.add_subparsers(dest='cmd',required=True)
    def cmd(n,*args,out=True,base=True):
        q=s.add_parser(n)
        for x in args: q.add_argument(x)
        if out: q.add_argument('-o',required=True); q.add_argument('--bank')
        if base: q.add_argument('--base'); q.add_argument('--replace',action='store_true',help='replace patches of the base bank')
        return q
    q=cmd('bass','riffs'); q.add_argument('--first',type=int,required=True); q.add_argument('--no-abw',action='store_true',help='ADSR bug workaround off')
    cmd('drums','bass','styles'); q=cmd('move','bank_from','patches'); q.add_argument('--to',type=int,required=True); q.add_argument('--abw',action='store_true',help='ADSR bug workaround on')
    q=cmd('seq','file','patch','first','key',base=False); q.add_argument('steps',nargs='+')
    cmd('show','file','patch',out=False,base=False); q=cmd('list','bass',out=False,base=False); q.add_argument('drums',nargs='?')
    o=a.parse_args()
    if o.cmd=='bass':
        P,bk=load(o.base) if o.base else ({},1); n=0; R=b.riffs(o.riffs); names={g.name(p):i for i,p in P.items()}
        if not 1<=o.first<=128: fail('--first: 1..128')
        for i,(x,sec) in enumerate(R,o.first-1):
            p,k,c=b.build(x,sec); n+=c; nm=g.name(p)
            if o.no_abw: p[0x12]&=0xfe
            if names.get(nm,i)!=i: fail(f'the name "{nm}" exists twice (patch {names[nm]+1} and {i+1}); the name also selects the variations')
            names[nm]=i; put(P,i,p,o.replace)
        print(f'{len(R)} new patches in slot {o.first}-{o.first+len(R)-1}, {n} notes of the second bassline adjusted to the first one'); save(o.o,P,bankno(o.bank,bk),[o.riffs]+[o.base]*bool(o.base))
    elif o.cmd=='drums':
        B,_=load(o.bass); st,ro=d.styles(o.styles); P,bk=load(o.base) if o.base else ({},5)
        if 0 not in P and 1 not in st: p=list(g.INI[2]); p[:16]=b'Drum Kit'.ljust(16); P[0]=p
        for i in sorted(st):
            if i-1 not in B or not isbass(B[i-1]): fail(f'patch {i} of {o.bass} is not a bassline patch')
            if not d.analyse(B[i-1])[1]: fail(f'patch {i} of {o.bass} has no notes in sequence 1-4')
            put(P,i-1,d.build(i,B[i-1],st[i],d.rootof(B[i-1],i,ro)),o.replace)
        print(f'{len(st)} drum patches'); save(o.o,P,bankno(o.bank,bk),[o.bass,o.styles]+[o.base]*bool(o.base))
    elif o.cmd=='move':
        F,_=load(o.bank_from); P,bk=load(o.base) if o.base else ({},1); i=o.to-1
        for t in o.patches.split(','):
            n,_,k=t.strip().partition(':'); n=int(n)
            if n-1 not in F or not isbass(F[n-1]): fail(f'patch {n} is not a bassline patch')
            p=list(F[n-1]); c=0
            if k: 
                m=k.split()
                if len(m)!=2 or m[0] not in b.NOTE or m[1] not in b.SC: fail(f'"{k}": expected e.g. F# min')
                c=b.repair(p,(b.NOTE[m[0]],m[1])); b.knobs(p)
            if o.abw: p[0x12]|=1
            put(P,i,p,o.replace); print(f'{n} -> {i+1} {g.name(p)}'+(f', {c} notes repaired' if k else '')); i+=1
        save(o.o,P,bankno(o.bank,bk),[o.bank_from]+[o.base]*bool(o.base))
    elif o.cmd=='seq':
        P,bk=load(o.file); i,f=int(o.patch)-1,int(o.first); root,_=b.key(o.key)
        if i not in P or not isbass(P[i]): fail(f'patch {i+1} is not a bassline patch')
        if not 1<=f<=9-len(o.steps): fail('only sequence 1-8 exist')
        for k,x in enumerate(o.steps,f-1):
            n,a_=b.encode(b.parse(x,16),root,P[i][0xb8 if k>3 else 0x68]-64); P[i][0x100+16*k:0x110+16*k]=n; P[i][0x180+16*k:0x190+16*k]=a_
        save(o.o,P,bankno(o.bank,bk),[o.file])
    elif o.cmd=='show':
        P,_=load(o.file); i=int(o.patch)-1
        if i not in P or not isbass(P[i]): fail(f'patch {i+1} is not a bassline patch')
        p=P[i]; c=d.analyse(p)[1]; r=c.most_common(1)[0][0] if c else 0; print(g.name(p),'- root',N[r])
        for q in range(8):
            v=[b.played(p,q,k) for k in range(16)]; lo=min([x for x in v if x is not None],default=24); ba=lo-(lo-r)%12
            print(q+1,f'{N[r]}{ba//12-2}'.ljust(4),' '.join(f"{'.' if x is None else str(x-ba)+('!' if p[0x180+16*q+k]&128 else '')+('~' if p[0x100+16*q+k]&64 else ''):>4}" for k,x in enumerate(v)))
    elif o.cmd=='list':
        P,_=load(o.bass); D=load(o.drums)[0] if o.drums else {}
        for i in sorted(P):
            c=d.analyse(P[i])[1] if isbass(P[i]) else None; l=f'{i+1:03d} {g.name(P[i]):16} {N[c.most_common(1)[0][0]] if c else "-":2}'
            if i in D and D[i][0x10]&3==2:
                e=0x120; ga=D[i][e]|D[i][e+1]|(D[i][e+2]|D[i][e+3])<<8; l+=f' {g.name(D[i]):16} '+''.join('x' if ga>>k&1 else '-' for k in range(16))
            print(l)
if __name__=='__main__': main()
