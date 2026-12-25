from flora import *
from plants1 import path, needle, cutfruit
U=-math.pi/2; D=math.pi/2
def strap(S,P,w,r,c1,c2,shade,twist=0.,lw=1.8,lines=3,wide=.42,tip=.9,base=.35):
    """a long strap petal along P that can turn over once"""
    n=len(P); tw=r.uniform(.40,.70) if r.random()<twist else None
    def wf(t):
        v=(base+(1-base)*math.sin(math.pi/2*t/wide)) if t<wide else max(0,math.cos(math.pi/2*(t-wide)/(1-wide)))**tip
        if tw is not None: v*=.16+.84*min(1,abs(t-tw)/.17)**.9
        return w*.5*v
    A,B=ribbon(P,wf); G=np.vstack([A,B[::-1]]); G=deform(G,w*.035,r,k=9)
    S.wash(G,c1,c2,r.uniform(.8,1.1),edge=.8,jit=1.2,axis=(P[0],P[-1]))
    if tw is not None: j=int(tw*n); H=np.vstack([A[j:],B[j:][::-1]]); S.wash(H,shade,None,.38,edge=.3,jit=1.)
    S.wash(np.vstack([(B if r.random()<.6 else A),P[::-1]]),shade,None,r.uniform(.30,.55),edge=.25,jit=1.2,soft=1.4)
    for i in range(lines): o=r.uniform(-.62,.62); t0,t1=r.uniform(0,.2),r.uniform(.5,.92); q=np.array([along(P,t)[0]+(A[min(n-1,int(t*n))]-P[min(n-1,int(t*n))])*o for t in np.linspace(t0,t1,14)]); S.line(q,lw*.45,r.uniform(.25,.5),.1,.5,wob=.6,gap=.05)
    S.line(P[:int(n*r.uniform(.6,.9))],lw*.55,r.uniform(.4,.65),.05,.5,wob=.6); S.line(A,lw*r.uniform(.7,1.1),r.uniform(.65,.9),.05,.12,wob=.9,gap=.07); S.line(B,lw*r.uniform(1.,1.35),r.uniform(.75,.95),.05,.12,wob=.9,gap=.05); S.block(G,1.)
def ylang_flower(S,c,s,r,ripe=1.,q=None,sway=0.):
    c=np.asarray(c,float); Y=[('#F6DF6E','#EBC63E','#C89A24'),('#F3D95E','#E9D672','#BF9A2A'),('#EFDB7A','#D9D27A','#A9A03A')]; G=[('#CFDB94','#B9CC78','#86A04E'),('#D9E09C','#C2D184','#8CA452')]
    for i in range(3): paint_bract(S,c+[(i-1)*s*.02,-s*.01],D+(i-1)*.95+r.normal()*.1,s*.13,s*.085,r,'#9DB567','#B9CB82',1.1,lw=1.5,vein=.2,blunt=.7,shade='#6F8B45')
    order=[0,2,-2,1,-1,.35]; r.shuffle(order)
    for k in order:
        a=D+k*.36*(1.15 if ripe>.5 else .8)+r.normal()*.10+sway; L=s*r.uniform(.80,1.12); u=np.array([math.cos(a),math.sin(a)]); v=np.array([-u[1],u[0]]); b=r.uniform(.05,.20)*r.choice([-1,1])*(1 if ripe>.5 else .6)
        P=np.array([c+u*L*t+v*L*(b*math.sin(t*math.pi*r_)+k*.045*t*t)+np.array([0,L*.10*t*t]) for r_ in [1.45] for t in np.linspace(.03,1,34)]); a1,a2,a3=(Y if ripe>.5 else G)[int(r.integers(3 if ripe>.5 else 2))]
        strap(S,P,s*r.uniform(.088,.125),r,a1,a2,a3,twist=.55 if ripe>.5 else .2,wide=r.uniform(.30,.48))
def ylang(S):
    r=S.r; M=path([(-30,372),(150,340),(350,352),(540,420),(672,540),(742,690)]); F=[((262,560),330,1.,(230,342)),((478,640),352,1.,(430,374)),((120,640),226,0.,(96,350)),((694,880),272,1.,(716,632)),((626,650),190,0.,(612,476))]
    for c,s,rp,q in F: ylang_flower(S,c,s,r,rp,sway=r.normal()*.05)
    for c,s,rp,q in F: budstalk(S,c,q,r,w=7,cols=['#A5B36C','#93A25C'],bend=.10)
    ylang_flower(S,(300,1210),268,r,1.,sway=-.95); 
    for P,w in [(path([(520,1290),(600,1330),(690,1310),(770,1350)],34),32),(path([(470,1420),(560,1456),(640,1440),(690,1470)],34),28)]: strap(S,P,w,r,'#F6DF6E','#E9C94A','#C39A28',twist=.6)
    lv=[(.07,-1,.55,268,112,0),(.24,-1,.75,300,124,0),(.45,-1,.85,286,118,1),(.58,-1,.55,262,108,0),(.86,-1,.75,240,100,0),(.17,1,1.0,250,104,1),(.36,1,1.15,264,108,1),(.72,1,1.2,236,98,1)]
    jobs=[(f,*along(M,t),q,o,l,w) for t,q,o,l,w,f in lv]
    for f,p,a,q,o,l,w in jobs:
        if not f: broad(S,p,a+q*o,l,w,r,GLO,q*r.uniform(.04,.16),veins=9,edge_wave=.045,tip=.95)
    twig(S,M,17,8,r,bark=True)
    for f,p,a,q,o,l,w in jobs:
        if f: broad(S,p,a+q*o,l,w,r,GLO,q*r.uniform(.04,.16),veins=9,edge_wave=.045,tip=.95,dens=.72)
def turmeric(S):
    r=S.r; base=np.array([476,1330.])
    # rhizome, one finger cut open
    RH=['#DDA95A','#CF9546','#E3B56C']
    def finger(P,w,cut=False):
        P=resample(smoothpoly(P,40,False),40,False); wf=lambda t:w*.5*(1+.13*math.sin(t*15+w)+.05*math.sin(t*33))*(min(1,(1-t)/.10)**.5 if not cut else 1)*min(1,(t+.02)/.06)**.5
        if cut:
            e,a=along(P,1); E=np.array([e+np.array([math.cos(a),math.sin(a)])*w*.17*math.cos(q)+np.array([-math.sin(a),math.cos(a)])*w*.50*math.sin(q) for q in np.linspace(0,6.283,44,endpoint=False)]); E2=(E-E.mean(0))*.62+E.mean(0); S.line(E2,1.4,.6,.1,.1,wob=.5,closed=True,gap=.1)
            for _ in range(16): z=E.mean(0)+(E[int(r.integers(44))]-E.mean(0))*r.uniform(.1,.85); S.line(np.array([z,z+[1.6,.8]]),2.,.45,0,0,wob=0,gap=0)
            S.wash(E,'#F39A26','#E77E14',1.25,edge=.9,jit=1.); S.wash(E2,'#F7B13A',None,.4,edge=.4,jit=1.); S.line(E,2.1,.85,.03,.03,wob=.5,closed=True,gap=.03); S.block(E,1.)
        A,B=ribbon(P,wf); G=np.vstack([A,B[::-1]]); L=np.hypot(*np.diff(P,axis=0).T).sum()
        for t in np.arange(.08,.97,r.uniform(20,26)/L):       # ring scars
            i=int(t*39); m=(A[i]+B[i])/2+(P[min(39,i+1)]-P[i])*r.uniform(1.0,2.2); S.line(curve(A[i],m,B[i],10),1.4*r.uniform(.7,1.2),r.uniform(.4,.75),.15,.15,wob=.8,gap=.08)
        S.wash(G,pk(r,RH),pk(r,RH),1.05,edge=.8,jit=1.6); S.wash(np.vstack([B,P[::-1]]),'#A86C2C',None,.62,edge=.3,jit=1.4,soft=3.); S.line(A,2.,.8,.04,.06,wob=1.2,gap=.06); S.line(B,2.8,.9,.04,.06,wob=1.2,gap=.04); S.block(G,1.)
    finger([(430,1420),(330,1450),(236,1424),(176,1452)],58); finger([(520,1440),(600,1500),(660,1534)],82,cut=True); finger([(470,1480),(420,1540),(400,1586)],46); finger([(560,1410),(650,1400),(730,1364)],50)
    finger([(400,1400),(470,1430),(560,1436),(610,1420)],92)
    for i in range(20): a=r.uniform(.2,2.9); p=np.array([r.uniform(250,650),r.uniform(1440,1480)]); S.line(curve(p,p+[r.normal()*18,34],p+[r.normal()*36,r.uniform(50,86)],10),1.5,.5,.05,.7,wob=1.)
    # flower spike: pouched bracts, green below and rose at the crown
    P=path([(480,1330),(484,1150),(478,940),(486,742)],60); n=13
    for i in range(n):
        t=.36+.58*i/(n-1); p,a=along(P,t); k=i/(n-1); W=118*(1-.34*k)*(1.05 if i else .8)
        for q in ([-1,1,0] if i%2 else [0,-1,1]):
            if q and r.random()<.42 and k<.7:   # a yellow flower looks out
                z=p+np.array([q*W*.38,-16]); 
                for m in(-.5,.25,.9): paint_bract(S,z,U+q*.5+m*.55,r.uniform(34,46),r.uniform(20,27),r,'#F3C746','#FBE79A',.95,lw=1.5,vein=.3,blunt=.4,shade='#DE9F2C')
            cb,ct=(('#BFD39A','#E3EBC4') if k<.55 else ('#F0DDD0','#EFB6BE') if k<.8 else ('#F7E3DC','#E791A6')); paint_bract(S,p+np.array([q*W*.17,18]),U+q*(.62-.20*k)+r.normal()*.05,W*r.uniform(.80,.98),W*r.uniform(.60,.74),r,cb,ct,.85,curl=q*.10,lw=2.,vein=.5,blunt=r.uniform(.34,.52),shade='#9DB873' if k<.55 else '#D98A9A')
    twig(S,P[:26],17,14,r,cols=['#B7CB8C','#A6BE7A'])
    LV=[((474,1330),(330,1130),(214,872),560,150,-.30,1),((470,1330),(400,1080),(372,834),520,142,-.07,1),((484,1330),(590,1120),(650,930),500,140,.30,1),((490,1330),(650,1210),(724,1110),430,122,.62,0),((462,1330),(290,1240),(200,1150),400,112,-.74,0)]
    for b,m,e,L,w,lean,fr in LV: broad(S,e,U+lean,L*r.uniform(.96,1.04),w,r,(['#A5C873','#93BB62','#B5D285'],['#C9DE98','#BCD688'],['#5F8F45','#6E9A4E','#527F3E']),r.uniform(-.09,.09),veins=17,tip=.95,wide=.42,base=.22,edge_wave=.02)
    for b,m,e,L,w,lean,fr in LV: twig(S,curve(b,m,e,30),20,11,r,cols=['#B3CC84','#A3BF74'])
def leaflet(S,c,a,L,w,r,pal,dens=.9):
    G,P,A,B=bract(c,a,L,w,r,r.normal()*.08,base=.35,blunt=r.uniform(.45,.75)); G=deform(G,w*.05,r,k=13); S.wash(G,pk(r,pal[0]),pk(r,pal[1]),dens*r.uniform(.8,1.15),edge=.7,jit=1.,axis=(P[0],P[-1])); S.wash(np.vstack([B,P[::-1]]),pk(r,pal[2]),None,r.uniform(.35,.65),edge=.3,jit=.8,soft=1.1)
    S.line(P[:13],1.,r.uniform(.45,.7),.05,.5,wob=.4)
    for t in(.25,.45,.65):
        for E in(A,B): p=along(P,t)[0]; S.line(np.array([p,p+(E[min(14,int(t*14)+2)]-p)*.8]),.75,r.uniform(.25,.45),.1,.5,wob=.3,gap=0)
    S.line(A,1.5*r.uniform(.7,1.1),r.uniform(.6,.85),.06,.12,wob=.7,gap=.07); S.line(B,1.7*r.uniform(.8,1.2),r.uniform(.65,.95),.06,.12,wob=.7,gap=.06); S.block(G,.9)
def tear(S,c,L,w,r,c1='#F8E3A6',c2='#E8B24E'):
    c=np.asarray(c,float); G=smoothpoly(np.array([(0,-L*.55),(w*.22,-L*.24),(w*.52,L*.12),(w*.40,L*.40),(0,L*.50),(-w*.40,L*.40),(-w*.52,L*.12),(-w*.22,-L*.24)])*r.uniform(.94,1.06,(8,2))+c,48); g=blob(c+[-w*.16,L*.10],w*.12,r,1.7,.2,.2,16); old=S.occ.copy(); S.block(g,0); S.wash(G,c1,c2,1.05,edge=1.,jit=.8,axis=(c-[w*.4,L*.4],c+[w*.4,L*.5])); S.occ=old; S.line(G,1.8,.85,.03,.03,wob=.4,closed=True,gap=.04); S.block(G,1.)
def frankincense(S):
    r=S.r; T=path([(300,1600),(352,1360),(438,1140),(470,930),(446,760)],60); b1=path([(462,980),(360,820),(250,700),(212,560)],40); b2=path([(470,1010),(590,860),(662,720),(676,620)],40); b3=path([(448,776),(430,620),(470,480),(462,372)],40); b4=path([(420,1180),(300,1110),(196,1066),(140,1000)],34)
    for x,y,L,w in [(398,1290,62,40),(424,1372,46,32),(500,1050,56,36),(486,1118,40,28),(364,1450,50,34),(330,1376,36,25),(566,922,38,26),(384,858,40,27),(446,1230,34,24)]: tear(S,(x,y),L,w,r)
    PAL=(['#A9BC92','#98AE82','#B7C6A0'],['#C6D2AE','#BACAA0'],['#6E8762','#7B936C','#627C58'])
    def spray(p,a,n,L):
        p=np.asarray(p,float); u=np.array([math.cos(a),math.sin(a)]); v=np.array([-u[1],u[0]]); P=curve(p,p+u*L*.5+v*L*r.normal()*.12,p+u*L+np.array([0,L*.10]),26); e,h=along(P,1); leaflet(S,e,h,L*r.uniform(.20,.25),L*.10,r,PAL)
        for i in range(n-1,-1,-1):
            t=.20+.74*i/(n-1); q,h=along(P,t)
            for z in(-1,1):
                if r.random()<.05: continue
                leaflet(S,q,h+z*r.uniform(.85,1.2),L*r.uniform(.19,.26)*(1.05-.30*abs(t-.55)*2),L*r.uniform(.080,.105),r,PAL)
        twig(S,P,4.6,2.6,r)
    def raceme(p,a,L,n):
        p=np.asarray(p,float); u=np.array([math.cos(a),math.sin(a)]); P=curve(p,p+u*L*.5+[r.normal()*12,0],p+u*L,20)
        for i in range(n):
            t=.28+.72*i/(n-1); q,h=along(P,t); z=1 if i%2 else -1; o=q+np.array([-math.sin(h),math.cos(h)])*z*r.uniform(20,32); s=r.uniform(19,25)*(1.05-.35*t)
            if t>.86: oval(S,o,h+z*.4,s*.8,s*.62,r,'#FBF3E2','#F0DDB8',lw=1.3,seams=1)
            else: flower5(S,o,s,r.uniform(-.4,.4),r.uniform(.72,.95),r,['#FFFBF0','#FDF3E4'],['#F6DDB9','#F3D2B8'],5,wide=.40,heart='eye',hc=('#EE9F5A','#D2643F'),blunt=.45,start=.16,ink=1.35,vein=.2)
            budstalk(S,o,q,r,w=2.6,bend=.05)
        twig(S,P,5,2.6,r)
    raceme((462,372),U+.12,150,9); raceme((212,560),U-.35,140,8); raceme((676,620),U+.05,120,7)
    for p,A,n,L in [((462,380),(-.95,.80,-1.75,1.55),7,218),((212,566),(-1.05,.55,-1.9,1.35),7,204),((676,628),(-.80,.85,1.75,-1.65),7,196),((140,1002),(-.35,-1.25,.75,-2.0),6,176)]:
        for a in A: spray(p,U+a+r.normal()*.08,n,L*r.uniform(.9,1.1))
    BK=['#D3B083','#C49C6C','#DDBE94']
    for P,w0,w1 in((b3,34,13),(b1,38,13),(b2,38,13),(b4,26,10)): twig(S,P,w0,w1,r,bark=True,cols=BK)
    for _ in range(12):       # papery bark lifting at the edge
        t=r.uniform(.05,.92); p,a=along(T,t); z=r.choice([-1,1]); w=(96-54*t)*.5; q=p+np.array([-math.sin(a),math.cos(a)])*z*w*.74; paint_bract(S,q,a+z*r.uniform(.7,1.2),r.uniform(26,46),r.uniform(13,20),r,'#E3C79C','#F0DDBC',.9,curl=z*.25,lw=1.6,vein=.3,blunt=.5,shade='#B98C5A')
    twig(S,T,98,40,r,bark=True,cols=BK)
def melissa(S):
    r=S.r; PAL=(['#A8CC78','#95BE66','#B7D68A'],['#CBE29C','#BDD98A'],['#588F43','#66994D','#4C823B']); M=path([(438,1600),(452,1260),(430,900),(446,600),(438,372)]); s1=path([(450,1300),(340,1150),(250,1000),(226,820)],40); s2=path([(438,1040),(560,900),(660,780),(700,640)],40)
    def node(P,t,L,fl=0,turn=0.,dens=.95,back=False):
        p,a=along(P,t); out=[]
        for q in(-1,1):
            l=L*r.uniform(.88,1.10); an=a+q*(r.uniform(.95,1.22)+turn); st=p+np.array([math.cos(an),math.sin(an)])*L*.10; out.append((st,an+q*r.uniform(-.05,.18),l,l*r.uniform(.60,.72),q,p))
        return out
    def flowers(P,t,n):
        p,a=along(P,t)
        for q in(-1,1):
            for i in range(n):
                an=a+q*r.uniform(.25,1.35); o=p+np.array([math.cos(an),math.sin(an)])*r.uniform(16,24); e=o+np.array([math.cos(an),math.sin(an)])*r.uniform(18,26)
                for m in(-.6,.05,.65): paint_bract(S,e,an+m*1.05,r.uniform(15,21),r.uniform(10,14),r,'#F7EFC6','#FFFDF2',.75,lw=1.35,vein=.15,blunt=.38,shade='#E9D79A')
                paint_bract(S,o,an,r.uniform(28,35),r.uniform(10,13),r,'#F3EAC0','#FFFCEB',.8,lw=1.3,vein=.2,blunt=.25); paint_bract(S,p+(o-p)*.3,an,r.uniform(24,30),r.uniform(12,15),r,'#9CC070','#BCD78E',1.,lw=1.4,vein=.4,blunt=.7,shade='#6E9A4C')
    jobs=[]
    for P,ts in [(M,[(.10,214),(.24,238),(.39,226),(.53,196),(.66,160),(.78,126),(.88,96),(.96,66)]),(s1,[(.30,150),(.52,142),(.73,116),(.89,84),(.99,56)]),(s2,[(.30,150),(.52,138),(.74,110),(.90,80),(.99,54)])]:
        for i,(t,L) in enumerate(ts): jobs.append((P,t,L,i))
    for P,t,n in [(M,.78,4),(M,.88,4),(M,.66,3),(s1,.73,3),(s1,.89,3),(s2,.74,3),(s2,.90,3)]: flowers(P,t,n)
    fr=[];bk=[]
    for P,t,L,i in jobs:
        for k,z in enumerate(node(P,t,L,turn=0 if i%2 else -.28)): (fr if (i+k)%3 else bk).append(z)
    def lf(z,dens): st,an,l,w,q,p=z; broad(S,st,an,l,w,r,PAL,q*r.uniform(.0,.14),serr=int(max(6,l/17)),veins=6 if l>90 else 4,net=l>100,tip=.62,wide=r.uniform(.32,.40),base=.30,dens=dens); budstalk(S,st+np.array([math.cos(an),math.sin(an)])*4,p,r,w=6.5,cols=PAL[1],bend=.05)
    for z in fr: lf(z,.95)
    twig(S,s1,10,5,r); twig(S,s2,10,5,r); twig(S,M,16,6.5,r)
    for z in bk: lf(z,.72)
