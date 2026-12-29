"""Drum patches for MIDIbox SID V2 which fit to bassline patches. Used by sid_generate.py"""
import os,random,re
from collections import Counter
from basslines import g,NOTE,fail
ENV=[]
for l in open(os.path.join(g.APP,'src','sid_env_table.inc')):
    m=re.match(r'\s+d[wW]\s+(.*)',l.split(';')[0])
    if m: ENV+=[int(x.strip(),0) for x in m[1].split(',')]
GMS=[65536/ENV[i]*2 if i and ENV[i] else 0 for i in range(64)]           # gate length in ms
gl=lambda ms:min(range(1,64),key=lambda i:abs(GMS[i]-ms))
K4=['X...X...X...X...','X...X...X...X.2.','X...X...X..2X...','X..2X...X...X...','X...X.2.X...X...','X...X...X...X..2','X...X..2X...X.2.']
KE=['X.....X...X.....','X..X..X...X.....','X.....2.X.X.....','X..2....X.2.....','X.....X.X.....2.','X..X....X.X.....','X.2...X...X..2..']
KB=['X.o.......X.....','X.X....X..X.....','X......X.XX.....','X..o....X.X.....','X.o....o.oX...2.','X.X.......X..2..','X..X......X....2']
KG=['X.........X.....','X......2..X.....','X..2......X.....','X.........X..2..','X......2.2X.....','X..2...2..X.....']
KM=['X..o..o...X.....','X..X....X.X..o..','X.....X.X.X.....','X..o..X...X..X..','X.X...X...X.X...','X..X..X...X...o.']
S0=['................']; SC=['....2.......2...']; SN=['....X.......X...']
SNG=['....X..o....X...','....X..o.o..X...','....X.......X..o','....X....o..X..o','....X.o.....X.o.']; SCG=['....2.......2..2','....2.....o.2...','....2..o....2...','....2.......2.o.']
HO=['..2...2...2...2.','..2...2...2...2o','..2...2...2..o2.']; HF=['oo2.oo2.oo2.oo2.','o.2.o.2.o.2.o.2.','oo2ooo2ooo2ooo2o','o.2oo.2oo.2oo.2o','.o2..o2..o2..o2o','o.2.oo2.o.2.oo2.']
HE=['X.o.X.o.X.o.X.o.','X.ooX.ooX.ooX.oo','X.o.X.2.X.o.X.o.','X.ooX.o2X.ooX.o.','XoooX.o.XoooX.2.','X.oo..ooX.oo..2.']
HB=['X.o.X.o.X.o.X.o.','X.o.X.o.X.o.X.2.','o.o.o.o2..o.o.o.','X.ooX.o.X.o.X.oo','o.o.o.2...o.o.2.']
HG=['..o...oo..o...o2','..o.o.o...oo..o.','..oo..2...oo..o.','..o..oo...o..o2.','o.o...o.o.o2..o.']
HM=['o...o...o...o...','..o...o...o...o.','..o..o....o..o..','..2.....o.2.....','..oo......oo....']
SH=['.o.o.o.o.o.o.o.o','XoooXoooXoooXooo','..oo..oo..oo..oo','o..oo..oo..oo..o','.oX..oX..oX..oX.']; RI=['2...2...2...2...','..2...2...2...2.','2.o.2.o.2.o.2.o.']
PC=['..o..o....o..o..','...o..o...o..o..','.o..o..o...o..o.','...o...o..o....o','o..o..o....o....','..o....o..o..2..','.....o.2.....o2.','...2......o2....','o..2..o...2.o...']
PS=['...o.......o....','......o.......2.','.......o..2.....','..........o..o..','...o......2.....']
FI=['............oooo','............o.oo','..........oo.oXo','........o.o.oooo','...........o.ooX','............XoXo','.........o.oo.oo']
#      kicks, first snare, snares, hat simple, hats full, shakers, percs, n blips, kick kit, snare kit, extras
G=dict(techno=(K4,S0,SC,HO,HF,SH+RI,PC,2),house=(K4,SC,SCG,HO,HF,SH,PC,2),acid=(K4,S0,SCG,HO,HF,SH+RI,PC,2),wet=(K4,S0,SCG,HO,HF,SH,PC,3),detroit=(K4,SC,SCG,HO,HF,SH+RI,PC,3),
 garage=(KG,SN,SNG,HG[:2],HG,SH[:1]+SH[4:],PC,2),breaks=(KB,SN,SNG,HB[:2],HB,SH[1:3]+RI[:1],PC,2),trance=(K4,SC,SC+SCG[:1],HO,HF,SH+RI,PS,2),goa=(K4,S0,SC,HO,HF,SH,PC,4),
 clash=(KE+K4[:1],SN,SNG[2:]+SC,HE[:2],HE,SH[1:2],PS,3),miami=(KM,SN,SNG+SCG[:1],HE[:2],HE,SH[1:3],PC,3),minimal=(K4[:3],S0,PS[:3]+SC,HM[1:3],HM,SH[:1],PC,3),dark=(K4+KB[:2],S0,SC+SN,HM[:2]+HO[:1],HF[:2]+HB,RI,PS,2),
 rave=(KB+K4[:2],SN,SNG+SC,HO,HF+HB,SH[1:3]+RI[:1],PC,3),sid=(KE,SN,SNG,HE[:2],HE,SH[1:3],PS,4))
KIT=dict(techno='909 clap',house='909 clap',acid='909 clap',wet='tight clap',detroit='909 clap',garage='tight 909',breaks='break sd1',trance='909 clap',goa='tight clap',clash='elec sd3',miami='808 clap',minimal='tight rim',dark='dirt sd1',rave='dirt 909',sid='chip sd3')
FLT=dict(minimal=(0x10,(2300,3000),(60,130)),dark=(0x10,(2500,3200),(40,110)),wet=(0x40,(600,1500),(90,170)))   # others: high pass
def I(v,m,A,D,Su,R,ms,spd,tune=128,p3=0): return dict(v=v,m=m,ad=A<<4|D,sr=Su<<4|R,g=gl(ms),spd=spd,tune=tune,p3=p3)
def semis(x):
    r=2**(x/12); return max(0,min(255,round(128+(r-1)*128/3) if r>=1 else round(128-(1-r)*128/.75)))
def analyse(p):
    """per pattern: steps of both basslines; root = most frequent pitch class of the first bassline"""
    P=[]
    for s in range(8):
        P.append([None]*16 if g.seqkey(p,s)==g.IK else [(x['m'],bool(x['eacc'])) if x['on'] else None for x in g.steps(p,s)])
    c=Counter((x[0]+p[0x68]-64)%12 for q in P[:4] for x in q if x); return P,c
def kit(sty,root,rng):
    """16 instruments, root: pitch class"""
    j=lambda a,b:rng.randint(a,b); kk,sn=KIT[sty].split(); low=root+24
    while low<29: low+=12
    n=lambda lo:lo+(root-lo)%12                          # root note at or above lo
    fx1=lambda v,note,*e:I(v,11,*e,0,128,note-60)
    kt=semis(low-32); bt=semis(low-42); o=lambda: semis(-((12-root)%12))      # FX tables consist of C notes
    K={'909':(I(1,0,0,8,j(9,11),7,j(95,125),j(2,4),kt,j(6,16)),I(1,0,0,5,6,5,50,1,kt,0)),'tight':(I(1,0,0,7,j(9,11),6,j(70,95),j(1,2),kt,j(8,18)),I(1,0,0,4,6,5,40,1,kt,0)),
       '808':(I(1,0,0,9,j(11,13),9,j(190,260),j(1,3),kt,0),I(1,0,0,9,8,8,120,2,kt,0)),'break':(I(1,1,0,6,j(7,9),6,j(70,95),j(2,4),bt,0),I(1,0,0,5,7,5,50,2,kt,0)),
       'elec':(I(1,0,0,8,j(10,12),7,j(95,130),j(1,2),kt,j(12,22)),I(1,1,0,4,5,5,45,2,bt,0)),'dirt':(I(1,1,0,7,j(9,11),7,j(90,120),j(3,5),bt,0),I(1,0,0,5,7,5,50,2,kt,0)),'chip':(I(1,1,0,5,j(7,9),5,j(60,85),j(1,3),bt,0),I(1,2,0,3,5,4,40,1,semis(-j(2,8)),0))}[kk]
    tone=n(50)-60
    SDS={'clap':I(5,3,0,6,5,6,j(50,80),j(2,3),128,tone),'909':I(5,4,0,7,j(5,7),6,j(60,90),j(2,3),128,tone),'sd1':I(5,3,0,7,j(6,8),6,j(60,95),j(2,4),semis(-j(0,4)),tone),'sd3':I(5,5,0,6,j(5,7),6,j(60,90),j(0,2),semis(j(0,7)),tone),'rim':I(5,7,0,2,3,3,18,1,semis(j(0,7)),0)}
    clap=I(5,10,0,j(2,4),j(6,8),j(6,8),j(50,80),j(3,5),semis(j(-3,3)),0)
    ch=I(2,rng.choice((6,6,7)),0,j(0,2),j(3,5),j(2,4),j(12,22),j(1,3),128,-j(0,5)); oh=I(2,6,0,j(1,3),j(5,6),j(7,8),j(75,125),10,128,-j(0,4))
    sh=I(4,6,3,3,j(3,4),4,j(22,34),10,128,-j(7,14)); ri=I(4,rng.choice((6,7)),0,2,4,9,j(35,60),j(3,6),128,-j(1,6))
    PA=[(fx1(3,n(53),0,5,j(3,5),5,j(35,55)),fx1(3,n(53)-5,0,6,4,6,j(50,70))),(I(3,7,0,2,3,3,16,1,semis(j(-2,8)),0),fx1(3,n(76),0,3,2,3,25)),(I(3,8,0,5,5,5,45,j(0,1),semis(root-6 if root>6 else root),0),I(3,8,0,6,5,6,65,1,semis(root-12),0)),(I(3,12,0,3,4,5,40,0,o(),0),I(3,7,0,3,3,4,20,0,128,0))]
    pa=PA[rng.choice(dict(garage=(1,3),miami=(0,2,3),sid=(1,3),clash=(1,3),minimal=(0,1),goa=(0,2),breaks=(0,2)).get(sty,(0,1,2,3)))]
    B=[(fx1(6,n(72),0,4,j(3,5),6,j(35,60)),fx1(6,n(72)+12,0,4,3,6,40)),(I(6,16,0,4,4,6,j(45,80),j(1,3),o(),0),fx1(6,n(72),0,5,4,7,50)),(I(6,17,0,4,4,6,j(45,80),j(2,5),o(),0),I(6,16,0,5,4,7,70,2,o(),0)),(I(6,12,0,4,4,6,j(40,70),j(1,3),o(),0),fx1(6,n(72)+12,0,4,3,7,40)),(I(6,15,0,4,3,5,j(50,80),j(0,2),o(),0),fx1(6,n(72),0,4,4,6,45))]
    b=B[rng.choice(dict(goa=(1,2,4),sid=(1,2,4),clash=(1,2,3,4),miami=(3,4),minimal=(0,3),garage=(0,3),detroit=(0,2,3)).get(sty,(0,1,2,3)))]
    F=[I(3,14,0,7,6,7,j(110,180),j(2,5),128,0),I(3,18,0,5,5,6,j(70,120),j(1,3),semis(-j(0,7)),0),I(3,9,0,5,5,6,j(60,110),0,semis(j(5,14)),0),I(3,15,0,6,5,7,j(90,150),j(1,3),o(),0),I(3,19,0,5,4,6,j(80,130),j(1,2),o(),0)]
    fa,fb=rng.sample(F,2); tom=I(6,rng.choice((8,8,9)),0,8,j(7,9),7,j(85,125),j(3,4),semis(root-12 if root>4 else root),0); cr=I(4,6,0,10,5,11,200,10,128,-j(3,8))
    sd=SDS[sn if sn!='clap' else rng.choice(('clap','909','sd1'))]; return [K[0],K[1],sd,clap,ch,oh,sh,ri,pa[0],pa[1],b[0],b[1],fa,fb,tom,cr]
def pattern(sty,P,rng):
    """8 sequences with 8 tracks: 1 basic, 2 + snare, 3 full, 4 full with fill, 5 break without kick, 6 second groove, 7 second groove full, 8 peak with fill"""
    ks,s1,ss,h1,hs,shs,ps,nb=G[sty]; E='................'; out=[]
    def bass(k): return P[k%4],P[4+k%4]
    def kick(k,ex=()):
        L,_=bass(k); f=lambda t:sum((2*(L[i][1]) if L[i] else -.5) for i in range(16) if i%4 and t[i]!='.')+rng.random()*4
        return max([t for t in ks if t not in ex],key=f)
    def perc(k,ex=()):
        L,R=bass(k); f=lambda t:sum((1 if R[i] is None else 0)+(1 if L[i] and L[i][1] else 0) for i in range(16) if t[i]!='.')/max(1,16-t.count('.'))+rng.random()*1.2
        return max([t for t in ps if t not in ex],key=f)
    def blip(k,kt,pt,n):
        L,R=bass(k); c=[i for i in range(16) if kt[i]=='.' and i%4]
        w=lambda i:(2 if R[i] is None else 0)+(1.5 if L[i] and L[i][1] else 0)+(.7 if L[i] is None else 0)-(1 if pt[i]!='.' else 0)+(.5 if i%4==3 else 0)+rng.random()*1.6
        r=[];sc=sorted(((w(i),i) for i in c),reverse=True)
        for _,i in sc:
            if len(r)<n and all(abs(i-x)>1 for x in r): r.append(i)
        t=['.']*16
        for q,i in enumerate(sorted(r)): t[i]='2' if q==len(r)-1 and rng.random()<.5 else ('X' if q==0 and rng.random()<.4 else 'o')
        return ''.join(t)
    def fx(st): t=['.']*16; t[st]=rng.choice('o2'); return ''.join(t)
    k1=kick(0); k2=kick(1,()) ; k6=kick(1,(k1,)); s2=rng.choice(ss); s6=rng.choice([x for x in ss if x!=s2] or ss); hA=rng.choice(h1); hB=rng.choice(hs); hC=rng.choice([x for x in hs if x!=hB]); sA=rng.choice(shs); sB=rng.choice([x for x in shs if x!=sA] or shs)
    p1=perc(2); p2=perc(1,(p1,)); f1,f2=rng.sample(FI,2); base=s1[0] if s1!=S0 else E
    fillt=lambda t,f:''.join(a if b=='.' else '.' for a,b in zip(t,f)) # room for the fill
    b3=blip(2,k1,p1,nb); b7=blip(2,k6,p2,nb); snr=lambda t:''.join('o' if c=='o' else 'X' if c=='X' else '.' for c in t)
    A=[k1,base,hA,E,E,E,E,E]
    out.append(A); out.append([k1,s2,hA if sty in('minimal','garage','dark') else hB,E,E,blip(1,k1,E,max(1,nb-1)),E,E])
    out.append([k1,s2,hB,sA,p1,b3,E,E])
    roll=rng.random()<.5
    out.append([k1,s2 if not roll else s2[:12]+snr(f1)[12:],hB,sA,p1,blip(3,k1,p1,nb)[:12]+'....',E if rng.random()<.5 else fx(14),E if roll else f1])
    out.append([E if rng.random()<.6 else 'X...............',E if rng.random()<.5 else s2,h1[-1] if hA!=h1[-1] else h1[0],sB,p1,blip(0,E,p1,nb+1),fx(rng.choice((0,8,14))),E])
    out.append([k6,s6,hC,E,p2,blip(1,k6,p2,nb),E,E])
    out.append([k6,s6,hC,sB,p2,b7,fx(rng.choice((7,11,15))),E])
    out.append([k6,s6[:12]+snr(f2)[12:],hC,sB[0:0]+sB,p2,blip(3,k6,p2,nb),fx(6),'2...............' if roll else '2'+f2[1:]])
    # one voice per step: 3 = tracks 5+7, 6 = tracks 6+8, 4 = track 4 + crash; the later track wins
    for q in out:
        a,b,c,d,e,f,h,t=map(list,q)
        for i in range(16):
            if h[i]!='.': e[i]='.'
            if t[i] in 'oX': f[i]='.'
            if t[i]=='2': d[i]='.'
        q[:]=[''.join(x) for x in (a,b,c,d,e,f,h,t)]
    return out
def styles(file):
    """style file -> {patch number: style}, {patch number: pitch class of the root}"""
    st={};ro={}
    for x in open(file,encoding='utf-8').read().splitlines():
        x=x.split('#',1)[0] if x[:1]=='#' else x
        if not x.strip(): continue
        a,_,b=x.partition(':'); a=a.strip()
        if a=='root':
            for t in b.split():
                n,_,k=t.partition('=')
                if k not in NOTE: fail(f'root "{t}": expected e.g. 48=A')
                ro[int(n)]=NOTE[k]
            continue
        if a not in G: fail(f'style "{a}", known: {" ".join(G)}')
        for t in b.split():
            u,_,v=t.partition('-')
            for i in range(int(u),int(v or u)+1):
                if i in st or not 1<=i<=128: fail(f'patch {i} listed twice or out of range')
                st[i]=a
    return st,ro
def rootof(bp,i,ro): return ro.get(i,analyse(bp)[1].most_common(1)[0][0])
def build(i,bp,sty,root):
    """i: patch number, bp: bassline patch"""
    rng=random.Random('mbsid drums %d '%i+g.name(bp)); P,c=analyse(bp)
    p=list(g.INI[2]); nm=g.name(bp).strip(); nm=nm.replace('Bassline','Bassl.') if len(nm)>13 else nm; p[:16]=(nm[:13].strip()+' DR').ljust(16).encode()
    ins=kit(sty,root,rng)
    for k,x in enumerate(ins):
        b=0x60+10*k; p[b:b+10]=[(x['v']+2)<<4,x['m'],x['ad'],x['sr'],x['tune'],x['g']*4+2,(x['spd']+22)*4+2,max(0,min(255,128+2*x['p3'])),0,0]
    mode,cu,re_=FLT.get(sty,(0x40,(250,1100),(20,90))); cut=rng.randint(*cu)//16*16; res=rng.randint(*re_)
    p[0x54:0x58]=[mode|6,cut&255,cut>>8,res]; p[0x5a:0x5e]=[mode|5,cut&255,cut>>8,res]
    p[0x50:0x54]=[0x43,0,127,15]
    for k,(par,v) in enumerate(((4,cut>>4),(5,res),(128,p[0x64]),(144,p[0x65]),(149,p[0x60+50+5]))): p[0x18+5*k:0x1d+5*k]=[par,0,v,0,255]
    T=pattern(sty,P,rng)
    for s,q in enumerate(T):
        for t,x in enumerate(q):
            assert len(x)==16,(x,t); ga=sum(1<<n for n in range(16) if x[n] in 'o2'); ac=sum(1<<n for n in range(16) if x[n] in 'X2'); b=0x100+32*s+4*t; p[b:b+4]=[ga&255,ac&255,ga>>8,ac>>8]
    return p
