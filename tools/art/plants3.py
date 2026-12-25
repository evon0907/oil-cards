from flora import *
from plants1 import path, needle
from plants2 import strap, leaflet, tear
U=-math.pi/2; D=math.pi/2
def brushflower(S,p,a,L,r,cols=('#FFFDF3','#F3EDCB'),anth='#E5C368',n=None,spread=1.0,lw=1.0):
    """a little shaving-brush of stamens: a pale fan, fine lines, a dot on each"""
    p=np.asarray(p,float); n=n or int(r.integers(9,14)); an=np.sort(a+np.linspace(-spread,spread,n)+r.normal(size=n)*.08); tips=[p+np.array([math.cos(t),math.sin(t)])*L*r.uniform(.78,1.10) for t in an]
    for t,e in zip(an,tips):
        d=blob(e,L*r.uniform(.045,.07),r,1,0,.3,9); S.wash(d,anth,None,1.2,edge=.4,jit=.2,soft=.3); S.line(d,.9,.6,0,0,wob=.1,closed=True,gap=0); S.block(d,.2); m=p+(e-p)*.55+np.array([-math.sin(t),math.cos(t)])*L*r.normal()*.06; S.line(curve(p+(e-p)*.06,m,e,8),lw,r.uniform(.42,.75),.05,.15,wob=.25,gap=0)
    G=[p]; 
    for i,e in enumerate(tips): 
        G.append(p+(e-p)*.97)
        if i<n-1: G.append(p+((e+tips[i+1])/2-p)*r.uniform(.74,.86))
    G=np.array(G); S.wash(G,cols[1],cols[0],.75,edge=.35,jit=.8,axis=(p,p+np.array([math.cos(a),math.sin(a)])*L)); S.block(G,.6)
def teatree(S):
    r=S.r; M=path([(470,1600),(438,1290),(424,980),(470,700),(430,470),(416,350)]); B=[path(p,40) for p in ([(436,1270),(320,1110),(214,960),(170,780)],[(426,1000),(560,880),(660,740),(716,650)],[(462,730),(330,610),(250,480),(236,390)],[(456,1430),(610,1300),(724,1170),(776,1040)],[(462,640),(560,520),(620,420),(640,340)])]
    def spike(P,t0,t1,n,s):
        for i in range(n):
            t=t0+(t1-t0)*i/(n-1); p,a=along(P,t)
            for q in ([-1,1] if i%2 else [1,-1]): brushflower(S,p+np.array([-math.sin(a),math.cos(a)])*q*4,a+q*r.uniform(1.05,1.45),s*r.uniform(.85,1.12)*(1.1-.3*abs((t-t0)/(t1-t0)-.45)),r)
        p,a=along(P,t1); brushflower(S,p,a,s*.9,r)
    spike(M,.70,.90,8,50); spike(B[0],.50,.86,8,46); spike(B[1],.46,.84,8,48); spike(B[2],.52,.88,7,42); spike(B[3],.50,.86,8,46)
    for t,q in [(.36,1),(.385,-1),(.41,1),(.435,-1),(.46,1)]:
        c0,h0=along(M,t); oval(S,c0+np.array([-math.sin(h0),math.cos(h0)])*q*5,h0+q*1.25,25,23,r,'#B99A6C','#8E6E44','#6E5233',lw=1.6,seams=1)
    C=['#9DB98E','#8BAA84','#B1C79A','#86A58C']; fr=[]
    for P,n,k0,Lm in [(M,74,.12,104)]+[(b,40,.08,92) for b in B]:
        for i in range(n): t=k0+(1-k0)*(i+r.random())/n; p,a=along(P,t); q=1 if r.random()<.5 else -1; fr.append((r.random(),p,a+q*r.uniform(.25,.95),Lm*r.uniform(.6,1.2)*(1.05-.35*t),r.uniform(7.5,11)))
        for i in range(7): p,a=along(P,r.uniform(.93,1)); fr.append((r.random(),p,a+r.uniform(-.8,.8),Lm*r.uniform(.4,.7),r.uniform(6,9)))
    fr.sort(key=lambda z:z[0]); k=int(len(fr)*.55)
    for _,p,a,l,w in fr[:k]: needle(S,p,a,l,w,r,C if r.random()<.9 else ['#C99A7E','#C4A98A'],'#527258')
    for b in B: twig(S,b,8.5,3.4,r,bark=True)
    twig(S,M,16,4.4,r,bark=True)
    for _,p,a,l,w in fr[k:]: needle(S,p,a,l,w,r,C,'#6B8A6C')
def sandalwood(S):
    r=S.r; M=path([(300,1590),(352,1330),(420,1040),(490,760),(520,520),(508,360)]); s1=path([(408,1090),(300,960),(196,880),(150,780)],40); s2=path([(480,800),(600,700),(690,620),(724,560)],40)
    RD=['#D9766E','#C95F62','#E39482']; DK=['#A93F4C','#8F3444']
    def panicle(p,a,L,n):
        p=np.asarray(p,float); u=np.array([math.cos(a),math.sin(a)]); P=curve(p,p+u*L*.5+[r.normal()*10,0],p+u*L,24); st=[]
        for i in range(n):
            t=.22+.78*i/(n-1); q,h=along(P,t); z=1 if i%2 else -1; o=q+np.array([math.cos(h+z*1.0),math.sin(h+z*1.0)])*L*r.uniform(.14,.26)*(1.15-.6*t); s=r.uniform(17,25)*(1.1-.35*t)
            if r.random()<.30 or t>.92: oval(S,o,h+z*.7,s*.95,s*.72,r,'#E7A08C','#C4626A','#8F3444',lw=1.35,seams=1)
            else: flower5(S,o,s,r.uniform(-.5,.5),r.uniform(.72,.98),r,RD,DK,4,wide=.40,heart='eye',hc=('#F3CF6A','#DF9A35'),blunt=.62,start=.18,ink=1.35,vein=.35)
            st.append((o,q))
        for o,q in st: budstalk(S,o,q,r,w=2.8,cols=['#B8A070','#A7905F'],bend=.05)
        twig(S,P,5.5,2.8,r,cols=['#B1A46C','#9F925E'])
    panicle((508,360),U-.05,170,13); panicle((150,780),U-.25,150,11); panicle((724,560),U+.35,0.1+118,9); panicle((474,830),U-.95,130,9)
    for x,y,R,q in [(640,944,28,(470,880)),(690,900,25,(470,880)),(586,900,23,(470,880))]: fruit(S,(x,y),R,r,['#9A5A80','#6E3A62','#55294C'],'#3C1C38','#3A1B30',spots=8); 
    for x,y in [(640,920),(690,880),(586,880)]: budstalk(S,(x,y),(520,830) if x<600 else (560,812),r,w=3.4,bend=.12)
    budstalk(S,(560,812),(484,790),r,w=5)
    PL=(['#A5BE86','#93AF78','#B4CA95'],['#CBDBB0','#C0D2A2'],['#5F7F4E','#6B8B58','#56754A']); lv=[]
    for P,ts,Ls in [(M,(.14,.28,.43,.57,.71,.84,.94),(196,214,214,200,178,146,104)),(s1,(.38,.66,.92),(168,150,112)),(s2,(.40,.70,.95),(158,136,100))]:
        for t,l in zip(ts,Ls):
            p,a=along(P,t)
            for q in(-1,1): lv.append((r.random(),p,a+q*r.uniform(.72,1.12),l*r.uniform(.90,1.10),l*r.uniform(.40,.50),q))
    lv.sort(key=lambda z:z[0]); k=int(len(lv)*.6); f=lambda z,d:broad(S,z[1],z[2],z[3],z[4],r,PL,z[5]*r.uniform(-.02,.18),veins=6,edge_wave=.03,tip=.9,base=.12,dens=d)
    for z in lv[:k]: f(z,.95)
    twig(S,s1,9,5,r,bark=True); twig(S,s2,9,5,r,bark=True); twig(S,M,18,6,r,bark=True)
    for z in lv[k:]: f(z,.72)
    # a short length of heartwood
    c=np.array([610.,1400.]); a=-.34; ca,sa=math.cos(a),math.sin(a); el=lambda k,n=60,am=.012:np.c_[(lambda t,q:(c[0]+np.cos(t)*62*k*q*ca-np.sin(t)*104*k*q*sa,c[1]+np.cos(t)*62*k*q*sa+np.sin(t)*104*k*q*ca))(np.linspace(0,6.283,n,endpoint=False),1+smooth1d(n,9,r)*am)]
    el=lambda k,n=60,am=.012:(lambda t,q:np.c_[c[0]+np.cos(t)*62*k*q*ca-np.sin(t)*104*k*q*sa,c[1]+np.cos(t)*62*k*q*sa+np.sin(t)*104*k*q*ca])(np.linspace(0,2*math.pi,n,endpoint=False),1+smooth1d(n,9,r)*am)
    E=el(1.)
    for k in (.16,.27,.37,.46,.56,.64,.73,.81,.90): S.line(el(k,am=.03),1.25,r.uniform(.35,.65),.05,.05,wob=.7,closed=True,gap=.10)
    for _ in range(7): t=r.uniform(0,6.28); S.line(np.array([c+(el(.2)[0]-c)*0+np.array([math.cos(t)*18,math.sin(t)*30]),c+np.array([math.cos(t)*50,math.sin(t)*84])*r.uniform(.7,1)]),1.1,.4,.1,.5,wob=.8,gap=0)
    S.wash(el(.72),'#D99B57','#C47F3E',.85,edge=.5,jit=1.5,soft=1.6); S.wash(E,'#F3DDB0','#EBCB92',.95,edge=.8,jit=1.2); S.line(E,2.4,.88,.03,.03,wob=.5,closed=True,gap=.03); S.block(E,1.)
    ax=np.array([ca,sa]); T=E+ax*0; F=el(1.)+ax*188; top=E[np.argmin(E@np.array([-sa,ca]))]; bot=E[np.argmax(E@np.array([-sa,ca]))]; body=np.vstack([[top],[top+ax*188],F[(F-(c+ax*188))@ax>0][np.argsort((F[(F-(c+ax*188))@ax>0])@np.array([-sa,ca]))],[bot+ax*188],[bot]])
    for _ in range(34): t=r.uniform(-.92,.92); p=c+np.array([-sa,ca])*104*t+ax*(62*math.sqrt(1-t*t)+r.uniform(4,120)); S.line(np.array([p,p+ax*r.uniform(14,60)+r.normal(size=2)]),1.3,r.uniform(.35,.65),.15,.4,wob=.8,gap=0)
    S.wash(body,'#B58A5C','#94683F',1.05,edge=.7,jit=1.6); S.wash(np.vstack([[c+ax*20],[c+ax*230],[bot+ax*200],[bot]]),'#6E4A2C',None,.45,edge=.1,jit=2,soft=7.); S.line(np.vstack([body,body[:1]]),2.4,.88,.02,.02,wob=.9,gap=.03); S.block(body,1.)
def lotus(S,c,s,r,cols,shade,narrow=1.,tilt=0.,heart=True,tips=None):
    """side-on lotus; petals are laid front to back"""
    c=np.asarray(c,float)
    def pet(a,L,w,b=(0,0),cu=0.):
        a+=tilt; o=c+np.array(b)*s; u=np.array([math.cos(a),math.sin(a)]); v=np.array([-u[1],u[0]]); P=np.array([o+u*L*t+v*L*cu*math.sin(t*math.pi) for t in np.linspace(0,1,24)]); k=r.uniform(.50,.62)
        wf=lambda t:w*.5*((.30+.70*math.sin(math.pi/2*t/k)) if t<k else max(0,math.cos(math.pi/2*(t-k)/(1-k)))**r_)
        r_=r.uniform(.62,.86); A,B=ribbon(P,wf); G=deform(np.vstack([A,B[::-1]]),w*.025,r,k=7); c1=pk(r,cols); c2=pk(r,tips or shade)
        S.wash(G,c1,c2,r.uniform(.62,.92),edge=.75,jit=1.2,axis=(P[2],P[-1])); S.wash(np.vstack([(B if r.random()<.5 else A),P[::-1]]),pk(r,shade),None,r.uniform(.18,.42),edge=.2,jit=1.4,soft=2.4)
        for i in range(int(5+4*narrow)):
            x=-.82+1.64*(i+.5)/int(5+4*narrow)+r.normal()*.05; t1=r.uniform(.62,.92); S.line(np.array([along(P,t)[0]+(A[min(23,int(t*23))]-P[min(23,int(t*23))])*x for t in np.linspace(.08,t1,12)]),.95,r.uniform(.22,.45),.1,.5,wob=.4,gap=.04)
        S.line(A,1.7*r.uniform(.8,1.1),r.uniform(.65,.88),.05,.10,wob=.6,gap=.06); S.line(B,2.*r.uniform(.8,1.2),r.uniform(.7,.95),.05,.10,wob=.6,gap=.05); S.block(G,1.)
    j=lambda x,k=.07:x+r.normal()*k; W=narrow
    for a in ([-.52,.50,.02] if W>.8 else [-.55,.55,-.18,.2]): pet(U+j(a),s*r.uniform(.60,.70),s*.36*W,(a*.10,.03),a*.16)
    if heart:
        for _ in range(26): t=r.uniform(-1,1); p=c+np.array([t*s*.30,-s*r.uniform(.56,.74)]); S.line(np.array([c+[t*s*.16,-s*.36],p]),1.2,.6,.1,.1,wob=.4,gap=0); d=blob(p,s*.024,r,1.6,U,.3,9); S.wash(d,'#EDB02E',None,1.3,edge=.4,jit=.3,soft=.3); S.block(d,.3)
        S.wash(np.array([c+[-s*.34,-s*.34],c+[-s*.30,-s*.68],c+[0,-s*.76],c+[s*.30,-s*.68],c+[s*.34,-s*.34],c+[0,-s*.22]]),'#F8D86A','#F1BE45',.9,edge=.4,jit=1.5,soft=1.4); S.block(np.array([c+[-s*.31,-s*.34],c+[-s*.28,-s*.66],c+[0,-s*.73],c+[s*.28,-s*.66],c+[s*.31,-s*.34],c+[0,-s*.22]]),0)
    for a in ([-1.0,-.72,.74,1.02,-.34,.32] if W>.8 else [-1.05,-.78,-.5,.5,.8,1.06,-.28,.28,0]): pet(U+j(a),s*r.uniform(.84,.96),s*.37*W,(a*.12,0),a*.13)
    for a in ([-1.32,1.34,-.86,.88,-.50,.52,-.16,.18] if W>.8 else [-1.3,1.3,-.92,.94,-.64,.66,-.4,.38,-.13,.14]): pet(U+j(a),s*r.uniform(.96,1.10),s*.37*W,(a*.12,0),a*.10)
    for a in (-1.62,1.64): pet(U+j(a),s*r.uniform(.84,.96),s*.32*W,(a*.10,.03),-a*.10)
def pad(S,c,rx,ry,r,rot=0.,notch=False):   # lotus leaf from above, veins from the middle
    c=np.asarray(c,float); n=96; t=np.linspace(0,2*math.pi,n,endpoint=False); k=1+smooth1d(n,11,r)*.035; ca,sa=math.cos(rot),math.sin(rot); X,Y=np.cos(t)*rx*k,np.sin(t)*ry*k
    if notch: q=np.exp(-((t-1.35)/.10)**2)*.78; X,Y=X*(1-q),Y*(1-q)
    G=np.c_[c[0]+X*ca-Y*sa,c[1]+X*sa+Y*ca]; o=c+[0,-ry*.06]
    for i in range(17):
        e=G[int((i+.5)/17*n)]; f=o+(e-o)*r.uniform(.86,.96); m=(o+f)/2+r.normal(size=2)*4; S.line(curve(o,m,f,12),1.4,r.uniform(.4,.65),.03,.5,wob=.8)
        if r.random()<.75: z=o+(f-o)*r.uniform(.5,.68); S.line(curve(z,z+(f-z)*.5+[4,3],z+(f-z)*.9+np.array([-(f-z)[1],(f-z)[0]])*r.uniform(-.28,.28),7),1.,.4,.05,.6,wob=.5,gap=0)
    S.wash(G,'#A9CDB2','#86B49A',.95,edge=.9,jit=2.); S.wash(blob(c+[rx*.20,ry*.26],rx*.62,r,ry/rx,rot,.12),'#5E9480',None,.45,edge=.1,jit=2,soft=9.); S.wash(blob(o,rx*.10,r,ry/rx,rot,.15,20),'#DCEBC2',None,.5,edge=.4,jit=1); S.line(G,2.2,.86,.02,.02,wob=.8,closed=True,gap=.05); S.block(G,1.)
def sama(S):
    r=S.r
    lotus(S,(452,600),196,r,['#FFFBF2','#FDF5E8','#FBF1E4'],['#F2E3C6','#EDDCC4','#F4DFD6'],tips=['#FFFDF6','#F9E9DD'])
    lotus(S,(226,936),172,r,['#FCE3E4','#F9D3DA','#FDE9E4'],['#E99AB2','#E48BA8','#EFB0BE'],tips=['#EE9FB7','#E88CAB'],tilt=-.10)
    lotus(S,(662,1006),168,r,['#D5DFF6','#C3D2F1','#E1E6F8'],['#8E9FDB','#7F93D4','#A9B2E4'],tips=['#8FA2DF','#7C8FD2'],narrow=.60,tilt=.08)
    # red plumeria floats at the front
    RD,DK=['#E5586A','#DD4A62','#EA6C74'],['#F6B066','#F29A62']
    for x,y,s,ro,sq in [(420,1392,92,-.2,.70),(548,1452,80,.35,.62),(300,1466,74,.1,.66)]: flower5(S,(x,y),s,ro,sq,r,RD,DK,5,wide=.40,heart='eye',hc=('#F9CF5E','#EFA63A'),blunt=.36,start=.06,ink=1.9,vein=.6)
    pad(S,(208,1236),196,82,r,-.06); pad(S,(664,1290),176,70,r,.07,True)
    for P,w in [(path([(452,604),(462,800),(440,1050),(452,1330),(446,1560)],50),12),(path([(228,940),(250,1080),(262,1160)],24),11),(path([(660,1010),(646,1130),(652,1230)],24),10)]: twig(S,P,w,w+2,r,cols=['#A9C38C','#97B47E'])
    pad(S,(452,1540),250,72,r,.02)
def ollabae(S):
    r=S.r; M=path([(250,1600),(318,1330),(410,1040),(520,770),(620,560),(664,430)]); s1=path([(396,1080),(290,920),(206,760),(196,600)],40); SP=path([(800,1560),(716,1370),(612,1200),(560,1090)],44); sp2=path([(716,1370),(780,1250),(806,1130)],26); sp3=path([(650,1262),(560,1280),(470,1330)],24)
    for x,y,a,L in [(470,900,-.2,52),(520,866,.4,56),(432,872,-.9,46),(492,940,.95,44)]: brushflower(S,(x,y),U+a,L,r,spread=1.25,n=17)
    for x,y,a in [(470,906,-.2),(518,874,.4),(434,880,-.9),(488,946,.95)]: oval(S,np.array([x,y])-np.array([math.cos(U+a),math.sin(U+a)])*30,U+a,36,32,r,'#C5D2B4','#9DB396','#728C74',lw=1.6,seams=2)
    for x,y,a in [(452,930,-.6),(506,908,.1),(540,900,.9)]: oval(S,(x,y),U+a,34,25,r,'#CBD8B8','#A6BA9A','#7B937A',lw=1.5,seams=2)
    for x,y in [(470,930),(500,920),(452,944)]: budstalk(S,(x,y),(462,980),r,w=4.6,cols=['#B1BE97','#9FAE88'],bend=.05)
    BL=(['#A9C9BE','#97BBB3','#B9D5C6'],['#D3E3D6','#C4DACF','#DDD2C6'],['#5C8781','#6B9690','#527D78']); lv=[]
    for t,q,o,l,w in [(.30,1,.85,300,54),(.44,-1,.80,318,56),(.55,1,.70,330,54),(.66,-1,.75,300,52),(.76,1,.72,286,50),(.84,-1,.60,262,46),(.93,1,.55,236,44),(.99,-1,.15,216,42)]: lv.append((M,t,q,o,l,w,0))
    for t,q,o,l,w in [(.46,-1,.80,236,46),(.64,1,.80,226,44),(.80,-1,.6,214,42),(.99,1,.2,190,38)]: lv.append((s1,t,q,o,l,w,0))
    fr=[z for i,z in enumerate(lv) if i%3!=1]; bk=[z for i,z in enumerate(lv) if i%3==1]
    def sick(z,d): P,t,q,o,l,w,_=z; p,a=along(P,t); broad(S,p,a+q*o,l*r.uniform(.9,1.08),w,r,BL,q*r.uniform(.16,.34),veins=9,tip=1.05,base=.18,wide=r.uniform(.30,.40),dens=d,lw=1.8)
    for z in fr: sick(z,.95)
    for t,l in [(.14,104),(.22,112)]:      # round young leaves low on the branch
        p,a=along(M,t)
        for q in(-1,1): broad(S,p,a+q*r.uniform(1.0,1.25),l*1.12,l*r.uniform(.92,1.04),r,BL,q*.04,veins=5,tip=.42,base=.45,wide=.50)
    # spruce: cones, then needles all round the twigs
    def cone(c,a,L,w):
        c=np.asarray(c,float); u=np.array([math.cos(a),math.sin(a)]); v=np.array([-u[1],u[0]]); n=8
        for i in range(n):
            k=(n-1-i)/(n-1); m=4 if i%2 else 3; W=w*math.sin(math.pi*(.16+.74*k))**.7
            for j in np.argsort(-np.abs(np.arange(m)-(m-1)/2)+r.random(m)*.2)[::-1]:
                x=(j-(m-1)/2)/m; paint_bract(S,c+u*L*k+v*x*W*1.0,a+x*.9+r.normal()*.05,L*r.uniform(.17,.21),W*r.uniform(.38,.46),r,pk(r,['#B98A5C','#A87848']),pk(r,['#D9B487','#CDA172']),1.,lw=1.6,vein=.4,blunt=.40,shade='#7E5532')
    cone((716,1410),D-.12,176,86); cone((592,1330),D+.30,140,70)
    N=[]
    for P,n in((SP,150),(sp2,60),(sp3,58)):
        for i in range(n): t=(i+r.random())/n; p,a=along(P,t); q=1 if i%2 else -1; N.append((r.random(),p,a+q*r.uniform(.45,1.25),r.uniform(38,56),r.uniform(5.2,7.5)))
        for i in range(12): p,a=along(P,1); N.append((r.random(),p,a+r.uniform(-1.1,1.1),r.uniform(32,46),6))
    N.sort(key=lambda z:z[0]); k=int(len(N)*.6); GC=['#6E9B72','#5F8C68','#83AB7C']
    for _,p,a,l,w in N[:k]: needle(S,p,a,l,w,r,GC,'#3C6450',lw=1.15)
    twig(S,sp2,7,4,r,bark=True); twig(S,sp3,7,4,r,bark=True); twig(S,SP,14,6,r,bark=True)
    for _,p,a,l,w in N[k:]: needle(S,p,a,l,w,r,GC[:2],'#4C735A',lw=1.1)
    twig(S,s1,10,4.5,r,cols=['#C4A58A','#B39276']); twig(S,M,18,6.5,r,bark=True)
    for z in bk: sick(z,.72)
def flowery(S):
    r=S.r; T=np.array([452.,1356.]); PL=(['#A4BE8A','#92AF7C','#B3CA98'],['#C7D8AC','#BCD0A0'],['#5E7F54','#6B8B5E','#54744C']); late=[]
    def stemto(p,w=6,bend=0.,cols=None): p=np.asarray(p,float); m=(p+T)/2+np.array([bend,0]); return curve(T+r.normal(size=2)*[9,3],m,p,50)
    # iris, the tallest
    c=np.array([452.,560.]); s=150; V=['#C9BDE8','#B7A6E0','#D8CFF0']; VD=['#8F79CB','#7C66BE','#9C89D4']
    def fall(a,L,w,cu): 
        P=np.array([c+np.array([math.cos(a),math.sin(a)])*L*t+np.array([0,L*cu*t*t]) for t in np.linspace(.02,1,26)]); wf=lambda t:w*.5*(.22+.78*math.sin(math.pi*min(1,t*.86+.06))**.8)*(1 if t<.93 else math.sqrt(max(0,(1-t)/.07))); A,B=ribbon(P,wf); q=np.sin(np.linspace(0,17,26))[:,None]*w*.035; G=np.vstack([A+q,(B-q)[::-1]])
        for i in range(9): t0=.05+.055*i; p,h=along(P,t0); S.line(np.array([p+[r.normal()*4,0],p+np.array([math.cos(h+r.normal()*.7),math.sin(h+r.normal()*.7)])*9]),2.6,.8,.1,.3,wob=.3,gap=0)
        S.wash(np.vstack([A[:15]*.45+P[:15]*.55,(B[:15]*.45+P[:15]*.55)[::-1]]),'#F6CE4E','#F0B23A',1.1,edge=.5,jit=1,soft=1.6)
        S.wash(G,pk(r,V),pk(r,VD),.85,edge=.9,jit=1.6,axis=(P[3],P[-1])); 
        for i in range(13): x=-.88+1.76*(i+.5)/13; S.line(np.array([along(P,t)[0]+(A[min(25,int(t*25))]-P[min(25,int(t*25))])*x for t in np.linspace(.18,r.uniform(.72,.94),12)]),1.05,r.uniform(.3,.55),.1,.5,wob=.6,gap=.04)
        S.wash(np.vstack([B,P[::-1]]),pk(r,VD),None,.35,edge=.2,jit=1.5,soft=3.); S.line(A+q,2.,.85,.04,.06,wob=.8,gap=.05); S.line(B-q,2.2,.9,.04,.06,wob=.8,gap=.05); S.block(G,1.)
    fall(.95,150,92,.42); fall(math.pi-.95,150,92,.42); fall(.10,150,84,.55); fall(math.pi-.10,150,84,.55)
    for a,L,w in [(U-.02,190,112),(U-.50,176,100),(U+.50,176,100)]:
        P=np.array([c+np.array([math.cos(a),math.sin(a)])*L*t+np.array([-math.sin(a),math.cos(a)])*L*.10*math.sin(t*math.pi)*np.sign(a-U+.01) for t in np.linspace(.0,1,26)]); wf=lambda t:w*.5*(.18+.82*math.sin(math.pi*min(1,t*.80+.10))**.75)*(1 if t<.94 else math.sqrt(max(0,(1-t)/.06))); A,B=ribbon(P,wf); q=np.sin(np.linspace(0,15,26))[:,None]*w*.03; G=np.vstack([A+q,(B-q)[::-1]]); S.wash(G,pk(r,V),pk(r,VD),.75,edge=.9,jit=1.6,axis=(P[-1],P[0])); S.wash(np.vstack([(A if r.random()<.5 else B),P[::-1]]),pk(r,VD),None,.32,edge=.2,jit=1.5,soft=3.)
        for i in range(11): x=-.86+1.72*(i+.5)/11; S.line(np.array([along(P,t)[0]+(A[min(25,int(t*25))]-P[min(25,int(t*25))])*x for t in np.linspace(.08,r.uniform(.7,.94),12)]),1.05,r.uniform(.28,.52),.1,.5,wob=.6,gap=.04)
        S.line(A+q,2.,.85,.04,.06,wob=.8,gap=.05); S.line(B-q,2.2,.9,.04,.06,wob=.8,gap=.05); S.block(G,1.)
    late.append((stemto(c+[0,8],bend=6),12,['#9DBB7E','#8BAC70']))
    # lavender and hyssop spikes
    def spike(top,L,n,cols,bend,wide=1.,oneside=False,w=26,leaf=False):
        P=stemto(top,bend=bend); LL=np.hypot(*np.diff(P,axis=0).T).sum(); t0=1-L/LL
        for i in range(n):
            t=1-(1-t0)*i/(n-1)*1.; p,h=along(P,t); k=i/(n-1); m=int(r.integers(3,5)) if i else 2
            for j in range(m):
                q=(r.uniform(.1,1.) if oneside else r.uniform(-1,1)); a=h+q*1.15; o=p+np.array([math.cos(a),math.sin(a)])*4; l=w*r.uniform(.7,1.1)*(.65+.45*math.sin(math.pi*min(1,k+.12))); paint_bract(S,o,a,l,l*.52*wide,r,pk(r,cols[0]),pk(r,cols[1]),1.,lw=1.35,vein=.3,blunt=.42,shade=pk(r,cols[2]))
                if r.random()<.3: e=o+np.array([math.cos(a),math.sin(a)])*l*.9; paint_bract(S,e,a+r.normal()*.5,l*.45,l*.40,r,cols[1][0],'#F1ECFA',.8,lw=1.2,vein=0,blunt=.35)
        late.append((P,4.6,['#A9BE8C','#97AF7C'])); return P
    LV=(['#A792D6','#957FCB'],['#BFAEE4','#AE9ADB'],['#6D57AE']); HY=(['#7F93D9','#6E82CE'],['#A2B1E8','#8FA0E0'],['#4C5FAE'])
    for x,y,L,b in [(262,520,190,-40),(330,410,205,-26),(188,664,170,-54),(560,392,196,24)]: spike((x,y),L,12,LV,b)
    for x,y,L,b in [(650,520,200,46),(720,650,180,60)]: P=spike((x,y),L,12,HY,b,oneside=True,w=28); [needle(S,*along(P,t)[:1],along(P,t)[1]+q*.8,r.uniform(50,70),9,r,PL[0],PL[2][0]) for t in(.45,.55,.64) for q in(-1,1)]
    # rosemary
    for x,y,b in [(118,840,-60),(204,800,-40)]:
        P=stemto((x,y),bend=b); 
        for i in range(7): t=r.uniform(.70,.97); p,h=along(P,t); q=r.choice([-1,1]); e=p+np.array([math.cos(h+q),math.sin(h+q)])*r.uniform(16,24); [paint_bract(S,e,h+q+m,r.uniform(12,17),r.uniform(8,11),r,'#B9C8F0','#E2E8FA',.9,lw=1.2,vein=.2,blunt=.4,shade='#8698D8') for m in(-.8,0,.8)]
        for i in range(62): t=.44+.56*(i+r.random())/62; p,h=along(P,t); q=1 if i%2 else -1; needle(S,p,h+q*r.uniform(.45,.95),r.uniform(34,52)*(1.15-.4*t),r.uniform(6,8),r,['#8FAA8A','#7F9C80','#A3B998'],'#54735C',lw=1.15)
        late.append((P,6.5,['#B59A74','#A48862']))
    # thyme
    for x,y,b in [(756,860,70),(800,980,80)]:
        P=stemto((x,y),bend=b); p,h=along(P,1)
        for i in range(17): a=r.uniform(0,6.28); d=r.uniform(2,30); e=p+np.array([math.cos(a)*d,math.sin(a)*d*.8]); [paint_bract(S,e,U+m*.9+r.normal()*.2,r.uniform(11,15),r.uniform(8,11),r,'#EBB4CC','#F8DDE8',.9,lw=1.15,vein=.1,blunt=.4,shade='#D07FA4') for m in(-1,0,1)]
        for t in np.linspace(.50,.95,10):
            p,h=along(P,t); [leaflet(S,p,h+q*r.uniform(.8,1.2),r.uniform(24,32),r.uniform(12,16),r,PL) for q in(-1,1)]
        late.append((P,4.4,['#B59A7C','#A5886A']))
    # myrtle on the left, osmanthus on the right
    P=stemto((250,1010),bend=-20)
    for x,y,s in [(250,1004,44),(330,1090,38),(196,1090,36)]: flower5(S,(x,y),s,r.uniform(-.4,.4),r.uniform(.74,.92),r,['#FFFDF6','#FDF7EA'],['#F0E4C8','#EDE0C4'],5,wide=.42,heart='star',nst=26,stl=.72,blunt=.34,start=.12,anth='#E8B84A',ink=1.6)
    for t,q in [(.98,-1),(.95,1),(.82,-1),(.80,1),(.66,-1),(.64,1),(.50,-1),(.48,1)]: p,h=along(P,t); broad(S,p,h+q*r.uniform(.6,1.0),r.uniform(92,118),r.uniform(36,46),r,PL,q*.08,veins=5,tip=.95,lw=1.6)
    late.append((P,6.5,['#B1A278','#A09068'])); late.append((curve((286,1130),(250,1120),(200,1096),12),3.6,['#B1A278'])); late.append((curve((320,1180),(330,1140),(330,1094),12),3.6,['#B1A278']))
    P=stemto((640,1020),bend=26)
    for t in(.97,.84,.70,.56):
        p,h=along(P,t)
        for i in range(8): a=r.uniform(0,6.28); d=r.uniform(6,30); e=p+np.array([math.cos(a)*d,math.sin(a)*d*.85]); flower5(S,e,r.uniform(11.5,15),0,r.uniform(.8,1),r,['#FAD06A','#F7BE4A'],['#EB9A2C','#EDA63A'],4,wide=.46,heart='none',blunt=.34,start=.05,ink=1.15,vein=0)
    for t,q in [(.99,.2),(.93,-1),(.91,1),(.77,-1),(.75,1),(.62,-1),(.60,1)]: p,h=along(P,t); broad(S,p,h+q*r.uniform(.6,1.0),r.uniform(116,146),r.uniform(42,52),r,GLO,q*.08,veins=6,serr=9,tip=.9,lw=1.6)
    late.append((P,7.5,['#B1A278','#A09068']))
    # string round the stems, stems splayed below it
    for i,y in enumerate((-10,2,14)): S.line(curve(T+[-46,y+6],T+[0,y+18],T+[46,y+4],16),3.2,.8,.02,.02,wob=.6,gap=0); st=np.vstack([curve(T+[-47,y],T+[0,y+13],T+[47,y-2],16),curve(T+[47,y-2],T+[0,y+23],T+[-47,y+10],16)]); S.wash(st,'#E6D3A8','#CDB27C',1.05,edge=.6,jit=.6); S.block(st,.6)
    for a,b in [((-14,10),(-120,96)),((10,12),(96,110))]: P=curve(T+a,T+[(a[0]+b[0])*.7,a[1]+20],T+b,18); twig(S,P,5,3,r,cols=['#E0CB9C','#D2B988'])
    for P,w,cl in late: twig(S,P,w,w*.72,r,cols=cl)
    for i in range(13): x=(i-6)*17+r.normal()*4; twig(S,curve(T+[x*.34,6],T+[x*.8,90],T+[x*1.7,r.uniform(190,238)],20),r.uniform(5,9.5),r.uniform(4.6,8.6),r,cols=pk(r,[['#A9BE8C','#97AF7C'],['#B59A74','#A48862'],['#9DBB7E','#8BAC70']]))
