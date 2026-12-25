from flora import *
U=-math.pi/2
def path(pts,n=70): return resample(smoothpoly(pts,n,False),n,False)
def cutfruit(S,c,R,r,peel,rimc,flesh,deep,n=10,rot=0.):
    c=np.asarray(c,float); th=np.linspace(0,2*math.pi,n,endpoint=False)+rot+r.normal(size=n)*.05
    for i in range(n):
        a0,a1=th[i]+.055,(th[(i+1)%n]+(2*math.pi if i==n-1 else 0))-.055; q=np.linspace(a0,a1,9); m=(a0+a1)/2; r1=R*r.uniform(.76,.81); G=np.vstack([[c+np.array([math.cos(m),math.sin(m)])*R*.12],np.c_[c[0]+np.cos(q)*r1,c[1]+np.sin(q)*r1]]); G=deform(resample(smoothpoly(G,60),60),R*.010,r,k=9)
        for _ in range(15):      # juice sacs
            a=r.uniform(a0+.05,a1-.05); s0=r.uniform(.20,.55); s1=s0+r.uniform(.10,.24); S.line(np.array([c+np.array([math.cos(a),math.sin(a)])*R*s0,c+np.array([math.cos(a+r.normal()*.03),math.sin(a)])*R*min(s1,.76)]),r.uniform(1.,2.),r.uniform(.22,.5),.6,.1,wob=.4,gap=0)
        S.wash(G,pk(r,flesh),pk(r,deep),r.uniform(.75,1.05),edge=.85,jit=1.2,axis=(c,c+np.array([math.cos(m),math.sin(m)])*R)); S.line(G,1.5,.62,.05,.05,wob=.5,closed=True,gap=.08); S.block(G,.6)
        if r.random()<.35: oval(S,c+np.array([math.cos(m),math.sin(m)])*R*.30,m,R*.13,R*.07,r,'#EFE3B8','#D9C58A',lw=1.3,seams=1)
    P0=blob(c,R*.90,r,1,0,.012,80); S.wash(P0,'#FBF3D8','#F6EBC4',.55,edge=.5,jit=1.); S.line(P0,1.2,.40,.05,.05,wob=.5,closed=True,gap=.12); S.block(P0,.2)
    P1=blob(c,R,r,1,0,.012,80); S.wash(P1,peel,rimc,1.15,edge=.6,jit=1.4); S.line(P1,2.4,.85,.03,.03,wob=.7,closed=True,gap=.05); S.block(P1,1.)
def petitgrain(S):
    r=S.r; M=path([(300,1570),(372,1330),(430,1050),(500,770),(560,520),(556,400)]); L1=path([(398,1210),(310,1060),(196,960)],40); R1=path([(452,960),(590,860),(700,806)],40); R2=path([(352,1400),(500,1290),(640,1240)],40)
    WH,SH=['#FFFDF4','#FCF6E6','#FDF9EC'],['#F3E9C9','#EAE3C2','#F1E2C4']
    for x,y,s,ro,sq,cu in [(560,404,88,.1,.80,.05),(472,470,72,-.5,.58,.2),(700,800,74,.5,.62,.15),(628,900,54,.2,.9,0)]: flower5(S,(x,y),s,ro,sq,r,WH,SH,5,wide=.27,heart='star',nst=17,stl=.40,cup=cu,blunt=.75,start=.10,anth='#E3A22C')
    K=[(648,470,U+.8,54,31,(562,500)),(652,528,U+1.25,42,25,(556,545)),(516,322,U-.2,50,29,(552,420)),(604,316,U+.35,38,23,(562,412)),(764,852,U+1.5,46,27,(690,812)),(776,768,U+1.0,38,22,(706,806)),(176,898,U-.5,44,26,(200,965))]
    for x,y,a,l,w,_ in K: oval(S,(x,y),a,l,w,r,'#FBF5E2','#EFE5C2','#D9D2A0')
    late=lambda:[budstalk(S,(x,y),q,r) for x,y,a,l,w,q in K]
    for x,y,R in [(150,1010,33),(222,1040,27),(170,930,22)]: fruit(S,(x,y),R,r,['#B9CF7E','#8FB25C','#7DA04E'],'#4F7A3C','#40612F',spots=12)
    lv=[(M,.12,-1,.85,240,98,0),(M,.20,1,.95,250,104,1),(M,.33,-1,1.0,228,96,1),(M,.44,1,.9,246,104,0),(M,.52,-1,.85,232,98,0),(M,.62,1,.75,220,92,1),(M,.70,-1,.95,216,92,1),(M,.82,-1,.7,176,78,0),(M,.86,1,.95,170,74,0),(L1,.40,-1,.8,190,82,0),(L1,.75,1,.9,176,78,1),(L1,.98,-1,.25,186,80,0),(R1,.30,1,1.0,196,84,0),(R1,.62,-1,.9,186,82,1),(R2,.35,-1,.8,204,88,1),(R2,.62,1,.95,212,90,0),(R2,.98,-1,.15,206,88,0)]
    late(); budstalk(S,(160,980),(212,985),r); budstalk(S,(226,1014),(236,990),r)
    jobs=[(f,*along(P,t),q,o,l,w) for P,t,q,o,l,w,f in lv]
    for f,p,a,q,o,l,w in jobs:
        if not f: winged(S,p,a+q*o+r.normal()*.08,l*r.uniform(.93,1.07),w,r,CIT,q*r.uniform(.03,.20))
    for P,w0,w1 in((L1,8.5,5),(R1,8.5,5),(R2,9,5)): twig(S,P,w0,w1,r)
    twig(S,M,16,7,r,cols=['#A9AE78','#97A068','#B3B884'])
    for f,p,a,q,o,l,w in jobs:
        if f: winged(S,p,a+q*o+r.normal()*.08,l*r.uniform(.93,1.07),w,r,CIT,q*r.uniform(.03,.20),dens=.72)
def bergamot(S):
    r=S.r; M=path([(-30,330),(150,352),(330,420),(500,540),(620,690),(664,800)]); s1=path([(318,414),(330,520),(318,640)],24); s2=path([(604,668),(652,770),(660,858)],24)
    COL=['#F0E06A','#DCCB45','#C9BE48']; WH,SH=['#FFFDF4','#FCF6E6','#FDF9EC'],['#F3E9C9','#EAE3C2','#F1E2C4']
    calyx(S,(318,655),150,math.pi/2,r); fruit(S,(312,818),168,r,COL,'#8F9A34','#6C7426',nub=.15,tilt=.05,spots=120); calyx(S,(662,868),128,math.pi/2,r); fruit(S,(664,1008),140,r,['#E9DD66','#C9CB52','#AFBB4B'],'#7F9436','#5F7029',nub=.16,tilt=-.08,spots=95)
    cutfruit(S,(318,1300),160,r,'#D9C840','#B9B23A',['#F7F2B8','#F3ECA0','#EFEAA6'],['#E3DC7E','#DDD76E'],n=11,rot=.2)
    for x,y,s,ro,sq,cu in [(520,520,78,.35,.72,.12),(440,392,62,-.3,.62,.2)]: flower5(S,(x,y),s,ro,sq,r,WH,SH,5,wide=.27,heart='star',nst=16,stl=.40,cup=cu,blunt=.75,start=.10,anth='#E3A22C')
    K=[(596,462,U+.6,50,29,(524,560)),(632,528,U+1.1,38,23,(540,572)),(486,318,U+.15,40,24,(444,488))]
    for x,y,a,l,w,_ in K: oval(S,(x,y),a,l,w,r,'#FBF5E2','#EFE5C2','#D9D2A0')
    for x,y,a,l,w,q in K: budstalk(S,(x,y),q,r)
    lv=[(M,.10,-1,.75,216,92,0),(M,.20,1,1.0,236,98,1),(M,.30,-1,.85,238,100,0),(M,.42,1,1.15,226,96,1),(M,.46,-1,.70,232,96,1),(M,.62,1,1.05,200,86,1),(M,.74,-1,.95,214,90,0),(M,.90,-1,.80,206,86,0),(M,.97,1,.9,196,84,1)]
    jobs=[(f,*along(P,t),q,o,l,w) for P,t,q,o,l,w,f in lv]
    for f,p,a,q,o,l,w in jobs:
        if not f: winged(S,p,a+q*o,l,w,r,CIT,q*r.uniform(.05,.20))
    twig(S,s1,7,8.5,r); twig(S,s2,6,8,r); twig(S,M,17,8,r,cols=['#A9A46E','#978F5C','#B7B07E'])
    for f,p,a,q,o,l,w in jobs:
        if f: winged(S,p,a+q*o,l,w,r,CIT,q*r.uniform(.05,.20),dens=.72)
    winged(S,(478,1360),-.10,220,92,r,CIT,.12); winged(S,(470,1400),.42,186,80,r,CIT,-.10,dens=.8)
def orange(S):
    r=S.r; M=path([(690,1590),(664,1380),(590,1130),(510,900),(430,690),(318,500),(230,420)]); s1=path([(520,928),(610,850),(640,760)],24); s2=path([(470,790),(340,790),(262,846)],26); s3=path([(622,1230),(500,1210),(436,1262)],24)
    COL=['#FBC45E','#F29A33','#E5822A']; WH,SH=['#FFFDF4','#FCF6E6','#FDF9EC'],['#F3E9C9','#EAE3C2','#F1E2C4']
    calyx(S,(640,646),140,U,r); fruit(S,(640,664-6),132,r,COL,'#C25F1C','#8F4A14',sx=1.04,spots=95,tilt=.1); fruit(S,(236,984),152,r,['#FACB6B','#F1A33E','#E58C31'],'#C4661F','#8F4A14',sx=1.05,spots=115,tilt=-.1); calyx(S,(254,846),140,math.pi/2,r)
    cutfruit(S,(330,1386),148,r,'#F09A35','#DE8026',['#FCD27C','#FBC968','#FAD78E'],['#F2A53E','#EE9A34'],n=10,rot=.1)
    for x,y,s,ro,sq,cu in [(226,404,76,-.4,.74,.12),(322,352,58,.3,.66,.2)]: flower5(S,(x,y),s,ro,sq,r,WH,SH,5,wide=.27,heart='star',nst=16,stl=.40,cup=cu,blunt=.75,start=.10,anth='#E3A22C')
    K=[(150,346,U-.7,46,27,(236,424)),(262,296,U-.1,42,25,(300,480)),(150,448,U-1.4,38,23,(240,432))]
    for x,y,a,l,w,_ in K: oval(S,(x,y),a,l,w,r,'#FBF5E2','#EFE5C2','#D9D2A0')
    for x,y,a,l,w,q in K: budstalk(S,(x,y),q,r)
    lv=[(M,.12,1,.85,214,92,0),(M,.22,-1,.95,206,88,1),(M,.32,1,.95,226,94,1),(M,.44,1,.80,214,90,0),(M,.50,-1,1.05,196,84,1),(M,.60,1,1.10,196,84,1),(M,.68,-1,.85,214,90,0),(M,.78,1,.75,204,86,0),(M,.86,-1,.95,186,80,1),(M,.95,1,.85,164,72,0),(s1,.55,-1,.9,170,76,0),(s2,.45,1,.9,168,74,1)]
    jobs=[(f,*along(P,t),q,o,l,w) for P,t,q,o,l,w,f in lv]
    for f,p,a,q,o,l,w in jobs:
        if not f: winged(S,p,a+q*o,l,w,r,GLO,q*r.uniform(.05,.20))
    twig(S,s1,7,8,r); twig(S,s2,7,8.5,r); twig(S,M,17,7,r,cols=['#A9A46E','#978F5C','#B7B07E'])
    for f,p,a,q,o,l,w in jobs:
        if f: winged(S,p,a+q*o,l,w,r,GLO,q*r.uniform(.05,.20),dens=.72)
def needle(S,p,a,L,w,r,cols,dark,lw=1.35):
    G,P,A,B=bract(p,a,L,w,r,r.normal()*.10,base=.5,blunt=.9); S.wash(G,pk(r,cols),pk(r,cols),r.uniform(.75,1.15),edge=.7,jit=.7,axis=(P[0],P[-1])); S.wash(np.vstack([B,P[::-1]]),dark,None,r.uniform(.3,.6),edge=.2,jit=.5,soft=.8); S.line(A,lw*r.uniform(.7,1.1),r.uniform(.55,.85),.06,.12,wob=.4,gap=.06); S.line(B,lw*r.uniform(.9,1.3),r.uniform(.65,.95),.06,.12,wob=.4,gap=.05); S.line(P[1:11],lw*.55,r.uniform(.3,.55),.1,.5,wob=.3,gap=0); S.block(G,.7)
def manuka(S):
    r=S.r; M=path([(486,1590),(452,1310),(410,1010),(424,740),(396,480),(404,330)]); B=[path(p,40) for p in ([(452,1300),(330,1150),(200,1040),(146,900)],[(420,1080),(560,960),(690,880),(744,760)],[(414,850),(290,720),(196,640),(168,500)],[(412,600),(520,500),(580,420),(590,320)],[(470,1430),(620,1320),(740,1240),(800,1130)])]
    PK,SH=['#FBE3E6','#F8D3DA','#FCEDEC','#F6C6D2'],['#EDA6B8','#E58FA8','#F0B4C0']; HC=('#7F9A54','#8E2F45')
    bx=[]
    fl=[(404,330,62,.0,.86),(330,430,50,-.5,.62),(500,452,56,.4,.78),(596,330,50,.35,.60),(168,496,54,-.35,.66),(262,612,46,-.1,.9),(424,640,60,.1,.88),(748,752,58,.4,.70),(640,856,50,-.15,.9),(344,800,44,-.4,.62),(142,892,56,-.45,.70),(260,1030,48,.05,.88),(520,1010,46,.3,.72),(806,1122,54,.45,.64),(676,1236,50,0,.88),(404,1146,40,-.2,.66)]
    for x,y,s,ro,sq in fl: flower5(S,(x,y),s*r.uniform(1.02,1.14),ro,sq,r,PK,SH,5,wide=.40,lmin=.84,lmax=1.0,heart='cup',hc=HC,blunt=.34,start=.26,anth='#C9A24A',nst=int(r.integers(17,24)),ink=1.7,vein=.75)
    for P,n in [(M,5)]+[(b,3) for b in B]:
        for _ in range(n):
            t=r.uniform(.45,.99); q,h=along(P,t); sd=r.choice([-1,1]); a=h+sd*r.uniform(.5,1.1); e=q+np.array([math.cos(a),math.sin(a)])*r.uniform(24,40); oval(S,e,a+r.normal()*.2,r.uniform(20,30),r.uniform(16,22),r,'#F0B2C2','#D9708F','#B64F70',lw=1.5); budstalk(S,e,q,r,w=3.4,cols=['#B49A6C','#A0875B'])
    NG=['#8FA468','#7F9659','#A2AE72','#8A8F5C','#A08A5E']; fr=[]
    def put(P,n,k0,Lm):
        for i in range(n):
            t=k0+(1-k0)*(i+r.random())/n; p,a=along(P,t); q=1 if r.random()<.5 else -1; fr.append((r.random(),p,a+q*r.uniform(.4,1.15),Lm*r.uniform(.7,1.25),r.uniform(8.5,12.5)))
    put(M,72,.16,46)
    for b in B: put(b,44,.10,44)
    fr.sort(key=lambda z:z[0]); k=int(len(fr)*.52)
    for _,p,a,l,w in fr[:k]: needle(S,p,a,l,w,r,NG,'#55683B')
    for b in B: twig(S,b,8,3.4,r,bark=True)
    twig(S,M,15,4,r,bark=True)
    for _,p,a,l,w in fr[k:]: needle(S,p,a,l,w,r,NG[:3],'#6D7F4E')
