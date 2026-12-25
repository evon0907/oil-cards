from trees import *
from grow import grow, limbs_of
GR=(['#BACC86','#ABBF78','#C9D697'],['#E0E6B2','#D3DDA2'],['#86A05A','#7A9452']); OL=(['#A9BD90','#9AB083','#B8C99F'],['#CFDAB6','#C2D1A8'],['#738C66','#7F9675']); GD=(['#E6C46B','#DCB455','#EDD286'],['#F4E2A6','#ECD490'],['#B78C40','#AB8039']); PL=(['#BFCBAE','#B2C1A2'],['#D8E0CB','#CDD7BE'],['#8C9C82','#97A68C'])
def pinnate(S,p,a,L,n,r,pal,dn=.95):        # one feathered leaf, drooping a little at the end
    p=np.asarray(p,float); u=uv(a); v=np.array([-u[1],u[0]]); P=curve(p,p+u*L*.5+v*L*r.normal()*.10,p+u*L*.95+np.array([0,L*r.uniform(.08,.26)]),26); e,h=along(P,1); leaf2(S,e,h,L*r.uniform(.21,.26),L*r.uniform(.095,.115),r,pal,dn,False)
    for i in range(n-1,-1,-1):
        t=.22+.72*i/(n-1); q,h=along(P,t)
        for z in(-1,1):
            if r.random()<.05: continue
            leaf2(S,q,h+z*r.uniform(.78,1.15),L*r.uniform(.20,.27)*(1.06-.34*abs(t-.55)*2),L*r.uniform(.088,.115),r,pal,dn,False)
    S.line(P,2.6,.8,.02,.25,wob=.5,gap=0)
def bead(S,c,s,r):        # a hardened tear of resin sitting on the bark: small, still, never the same twice
    c=np.asarray(c,float); n=int(r.integers(1,4)); T=[('#FBE9B8','#EFC36A','#C98B3E'),('#FAF1D2','#F0D290','#CFA055'),('#F7DA98','#E5AC50','#B4742F')][int(r.integers(0,3))]
    for k in range(n):
        R=s*r.uniform(.55,1.)*(1 if k==0 else .7); p=c+(np.array([r.normal()*s*1.1,s*r.uniform(.9,1.7)*k]) if k else 0); t=np.linspace(0,2*math.pi,34,endpoint=False); G=np.c_[p[0]+np.cos(t)*R*(.80-.14*np.sin(-t)*-1),p[1]+np.sin(t)*R*r.uniform(.95,1.25)]; G=deform(G,R*.07,r,k=6); old=S.occ.copy(); S.block(blob(p+[-R*.28,-R*.32],R*.20,r,1.2,.4,.2,10),0); S.wash(G,T[0],T[1],1.05,edge=1.,jit=.5,soft=.5,layers=3,axis=(p-[R,R],p+[R,R])); S.wash(G[(G-p)@np.array([.6,.7])>R*.25],T[2],None,.6,edge=.3,jit=.5,soft=1.); S.occ=old; S.line(G,1.35,.8,.03,.03,wob=.3,closed=True,gap=.05); S.block(G,.6)
def sinew(S,P,R,r,dens=1.):        # long fibres that twist round the wood: strength without bulk
    N,_=ribs(P,R); n=len(P); L=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]
    for _ in range(int(L[-1]/26*dens*max(1,np.mean(R)/16))):
        a=r.uniform(0,L[-1]*.92); l=r.uniform(60,190); q=np.linspace(a,min(L[-1],a+l),14); ii=np.interp(q,L,np.arange(n)).astype(int)
        if R[ii[0]]<7: continue
        o0=r.uniform(-.85,.55); o1=o0+r.uniform(.15,.55); o=o0+(o1-o0)*np.linspace(0,1,14)**1.2; S.line(P[ii]+N[ii]*(R[ii]*np.clip(o,-.9,.9))[:,None],r.uniform(.9,1.9)*min(1.1,.6+R[ii[0]]/60),r.uniform(.28,.62),.25,.45,wob=.7,gap=.03)
def tree(S,seed=34):
    r=np.random.default_rng(seed); S.r=r; GY=1588.
    # a wide, flat crown: the leaves form a roof, the limbs show underneath
    top=lambda x:np.interp(x,[80,200,330,450,580,690,760,860,980,1110],[742,610,510,452,470,560,706,736,790,880])
    def shell(n,d0,d1,lo=96,hi=1104): 
        o=[]
        while len(o)<n:
            x=r.uniform(lo,hi); y=top(x)+r.uniform(d0,d1)+18
            if all((x-a)**2+(y-b)**2>40**2 for a,b in o): o.append((x,y))
        return o
    T=[(512,GY+14),(500,1500),(520,1410),(560,1330),(556,1262)]
    F=[(T,None),([(556,1262),(504,1190),(478,1104),(396,1040),(364,950),(286,890)],0),([(478,1104),(372,1096),(300,1030),(216,1010)],0),([(558,1270),(566,1160),(530,1060),(556,960),(510,860),(520,770)],0),([(530,1060),(462,980),(456,880),(404,800)],0),([(560,1290),(650,1220),(690,1130),(776,1086),(806,990),(890,940)],0),([(776,1086),(880,1090),(950,1030),(1030,1034)],0),([(690,1130),(676,1030),(716,940),(690,850)],0)]
    P,par,_=grow(F,shell(74,0,190),r,wig=.34); W1,E1=limbs_of(P,par,tip=3.7,trunk=43.,taper=.42)
    B=[([(548,1400),(556,1300)],None),([(556,1300),(470,1210),(440,1110),(330,1080),(270,980)],0),([(556,1300),(610,1170),(600,1060),(640,960),(620,850)],0),([(556,1300),(700,1200),(800,1170),(870,1080),(960,1110)],0),([(440,1110),(420,990),(350,900)],0),([(600,1060),(740,1010),(770,900)],0)]
    P2,par2,_=grow(B,shell(46,10,230),r,wig=.34); W2,E2=limbs_of(P2,par2,tip=3.1,trunk=31.,taper=.36)
    W1[0]=(W1[0][0],W1[0][1]*np.interp(np.linspace(0,1,len(W1[0][0])),[0,.05,.12,.2,.4,1],[1.72,1.42,1.16,1.03,1,1]),'foot')
    roots=[limb([(470,1500),(410,1556),(326,1576),(250,1606)],[40,25,14,5]),limb([(556,1500),(626,1560),(716,1574),(800,1604)],[42,27,15,5]),limb([(500,1540),(462,1586),(398,1612)],[34,20,6]),limb([(536,1540),(570,1590),(640,1618)],[34,20,6])]
    # leaves sit only on the outer twigs
    front=[]; back=[]
    for E,fr in((E1,1),(E2,0)):
        for p,h in E:
            if p[1]>top(p[0])+262: continue
            h=toward(h,U,.45); m=int(r.integers(4,6)); A=np.linspace(-1.45,1.45,m)+r.normal(size=m)*.18
            for i in r.permutation(m):
                a=h+A[i]; L=r.uniform(84,128); f=p+uv(a)*L
                if (f[0]>752 and f[1]<690) or f[1]<388 or not 74<f[0]<1128: a=toward(a,D,.5); L*=.72; f=p+uv(a)*L
                if (f[0]>752 and f[1]<676) or not 66<f[0]<1136: continue
                tone=GD if r.random()<.13 else GR if r.random()<.66 else OL; (front if (fr and r.random()<.46) else back).append((p+r.normal(size=2)*3,a,L,int(r.integers(5,8)),tone if fr else (PL if r.random()<.66 else tone)))
    # a small handful of gathered resin
    for x,y,R in [(806,1592,34),(872,1604,27),(752,1608,24),(918,1612,18),(836,1618,17),(784,1624,13),(960,1614,12),(884,1628,10)]: lump(S,(x,y),R,r)
    for x,y,R in [(842,1562,24),(790,1566,17)]: lump(S,(x,y),R,r)
    big=sorted(range(len(W1)),key=lambda i:-W1[i][1][0])[:4]        # beads sit on the bark itself, mostly low on the trunk
    for i,t,o,k in [(big[0],.10,.10,13),(big[0],.15,-.25,10.5),(big[0],.20,.22,11.5),(big[0],.265,-.05,8.5),(big[0],.33,.25,9),(big[1],.20,-.15,7.5),(big[1],.36,.2,6),(big[2],.18,.1,7),(big[3],.2,-.1,6)]:
        PP,R=W1[i][:2]; q=int(t*(len(PP)-1)); N,_=ribs(PP,R); bead(S,PP[q]+N[q]*R[q]*o,k*r.uniform(.9,1.1),r)
    for q in front: pinnate(S,*q[:4],r,q[4])
    for (PP,R),t,o,s in [(W1[0][:2],.20,-.35,15),(W1[0][:2],.34,.30,12),(W1[1],.22,.2,9),(W1[2] if len(W1)>2 else W1[1],.3,-.2,8)]: i=int(t*(len(PP)-1)); N,_=ribs(PP,R); knot(S,PP[i]+N[i]*R[i]*o,r.uniform(0,3),s,r,False)
    A1=W1+roots
    for li in A1:
        PP,R=li[:2]
        for _ in range(int(np.hypot(*np.diff(PP,axis=0).T).sum()/70)):
            i=int(r.uniform(.04,.92)*(len(PP)-1))
            if R[i]<12: continue
            N,TT=ribs(PP,R); a=math.atan2(TT[i][1],TT[i][0]); flake(S,PP[i]+N[i]*R[i]*r.uniform(-.8,.8),a+r.choice([0,math.pi])+r.normal()*.5,r.uniform(9,18),r.uniform(4.5,8),r,'#EFE2C6','#DCC8A2','#A88F6C')
    for li in A1: wrinkles(S,li[0],li[1],r,.9); sinew(S,li[0],li[1],r,1.)
    TI=[('#B7B28A',.42),('#A9A0B4',.34),('#D3A987',.26)]
    close(S,skin(S,A1,'#E4D3AF','#A8916F','#5E4C40',TI,3,fillet=4.5,ink=1.0,depth=.7))
    for li in W2: wrinkles(S,li[0],li[1],r,.5)
    close(S,skin(S,W2,'#D6CAB2','#ABA08E','#746A66',TI,5,fillet=4.,ink=.8,depth=.6))
    for q in back: pinnate(S,*q[:4],r,q[4],.78)
    for x,y,w,h in [(410,1612,170,46),(610,1618,190,48),(280,1616,96,30)]: rock(S,(x,y),w,h,r)
    shadowpatch(S,blob((600,1610),370,r,.085,0.,.14,80),'#D9C8A0','#BFB09C',.75,.60,soft=13.,edge=.15)
if __name__=='__main__':
    import time,sys,export as ex
    t0=time.time(); sd=int(sys.argv[1]) if len(sys.argv)>1 else 34; ex.FN['frankincense']=(lambda S:tree(S,sd),(450,640,330)); ex.plant('frankincense'); print(sd,round(time.time()-t0,1))
