from wc import *
STRAW=['#FAF0C2','#F8E7A2','#F4DB83','#F7EBB8']; GOLD=['#F4C744','#F0B636','#EBA62E','#F6D362']; DEEP=['#CF8426','#B8701C','#C6792F']
TONE=[(['#F8E68A','#F3DA5E','#F6E07A'],['#D9B436','#C99C2A'],['#FBF4C6','#F9EDAE']),(GOLD,DEEP,STRAW),(['#EFA83A','#E8962C','#F2B955'],['#B9621C','#A9561C'],['#F9DDA0','#F6CF86']),(['#EBD9A0','#E2C983','#F0E0AC'],['#B98F4A','#A67B3A'],['#FBF5DC','#F7ECC6'])]
GRN=['#D5DAA6','#BCC98C','#A3B57C','#C9CF98']; SAGE=['#D0D8C2','#BAC7AC','#A9B99C','#C3CDB4']; BRN=['#C79C66','#A97B47','#8E6238','#B98A5C']
pk=lambda r,a:a[int(r.integers(len(a)))]
def bract(c,a,L,w,r,curl=0.,base=.4,blunt=.6):
    c=np.asarray(c,float); u=np.array([math.cos(a),math.sin(a)]); v=np.array([-u[1],u[0]])
    P=curve(c,c+u*L*.5+v*curl*L,c+u*L*r.uniform(.97,1.03)+v*curl*L*r.uniform(-.3,.7),15); k=r.uniform(.42,.72)
    def wf(t): return w*.5*((base+(1-base)*math.sin(math.pi/2*t/k)) if t<k else max(0,math.cos(math.pi/2*(t-k)/(1-k)))**blunt)
    A,B=ribbon(P,wf); return deform(resample(np.vstack([A,B[::-1]]),44),w*.07,r,k=6),P,A,B
def paint_bract(S,c,a,L,w,r,cb,ct,dens=.8,curl=0.,lw=2.,vein=.7,blunt=.6,shade=None):
    G,P,A,B=bract(c,a,L,w,r,curl,blunt=blunt); off=r.normal(size=2)*w*.05
    S.wash(G,cb,ct,dens*r.uniform(.6,1.2),edge=r.uniform(.35,.95),jit=max(.6,w*.045),axis=(P[0],P[-1]),off=off)
    if shade and r.random()<.75:
        H=np.vstack([A,P[::-1]]) if r.random()<.6 else np.vstack([B,P[::-1]]); S.wash(H,shade,None,r.uniform(.22,.6),edge=.3,jit=max(.5,w*.05),soft=1.1)
    n=len(A); e=int(r.integers(0,3)); S.line(A[:n-e],lw*r.uniform(.6,1.25),r.uniform(.6,.95),.12,.22,wob=w*.03+.35,gap=.07); S.line(B[int(r.integers(0,2)):],lw*r.uniform(.6,1.25),r.uniform(.6,.95),.12,.22,wob=w*.03+.35,gap=.07)
    if r.random()<vein: S.line(P[1:int(len(P)*r.uniform(.5,.92))],lw*.5,r.uniform(.35,.65),.1,.6,wob=w*.03)
    for _ in range(int(r.integers(0,4))):
        o=r.uniform(-.55,.55); t0=r.uniform(0,.2); t1=t0+r.uniform(.15,.45); q=np.array([along(P,t)[0]+(A[min(14,int(t*14))]-P[min(14,int(t*14))])*o for t in np.linspace(t0,t1,6)]); S.line(q,lw*.42,r.uniform(.25,.55),.1,.6,wob=.4)
    S.block(G,1.)
def blob(c,R,r,sq=1.,rot=0.,amp=.12,n=52):
    t=np.linspace(0,2*math.pi,n,endpoint=False); q=R*(1+smooth1d(n,int(r.integers(5,9)),r)*amp); x,y=np.cos(t)*q,np.sin(t)*q*sq; return np.c_[c[0]+x*math.cos(rot)-y*math.sin(rot),c[1]+x*math.sin(rot)+y*math.cos(rot)]
def face(S,c,s,rot,sq,r,old=0.):
    """a button seen from the front or three-quarters: domed floret disc inside short papery scales"""
    c=np.asarray(c,float); G,D,ST=TONE[int(r.choice(4,p=[.26,.40,.22,.12]))] if old<.5 else (BRN,BRN[1:3]+DEEP[:1],STRAW+BRN[:1]); R=r.uniform(.46,.62)*s
    lift=np.array([math.sin(rot),-math.cos(rot)])*s*(1-sq)*.34; o=c+lift; d=blob(o,R,r,.62+.38*sq,rot,.06); ca,sa=math.cos(rot),math.sin(rot)
    N=int(r.integers(26,46)); ph=r.uniform(0,6.28)
    for k in range(N):
        if r.random()<.13: continue
        m=R*.93*math.sqrt((k+.6)/N); t=k*2.39996+ph+r.normal()*.22; x,y=m*math.cos(t),m*math.sin(t)*(.62+.38*sq); p=o+[x*ca-y*sa,x*sa+y*ca]; z=s*r.uniform(.040,.066)*(1.15-.35*m/R); g=r.uniform(0,6.28); q=np.linspace(g,g+r.uniform(2.6,5.2),7); arc=np.c_[p[0]+np.cos(q)*z,p[1]+np.sin(q)*z*.9]
        if r.random()<.80: S.line(arc,1.5*r.uniform(.7,1.2),r.uniform(.45,.85),.1,.3,wob=.15,gap=0)
        else: S.line(np.array([p-[.6,0],p+[.7,.5]]),2.3,.8,0,0,wob=0,gap=0)
    e=np.array([math.cos(.9),math.sin(.9)])*R
    S.wash(d,pk(r,G),pk(r,D),r.uniform(.75,1.05),edge=.75,jit=s*.018,axis=(o-e*.9,o+e*1.5)); S.wash(blob(o+e*.42,R*.60,r,.8,rot,.25),pk(r,D),None,r.uniform(.25,.55),edge=.1,soft=3.); S.line(d,1.7,.62,.1,.1,wob=.6,closed=True,gap=.13); S.block(d,.9)
    rings=[(9,12,.24,.40,.80),(10,14,.38,.56,.86)]+([(6,10,.52,.70,.90)] if r.random()<.45 else [])
    for n0,n1,l0,l1,st in rings:
        n=int(r.integers(n0,n1+1)); th=np.linspace(0,2*math.pi,n,endpoint=False)+r.uniform(0,6.28)+r.normal(size=n)*(.9/n); r.shuffle(th)
        for t in th:
            if r.random()<.05+old*.16: continue
            vx,vy=math.cos(t),math.sin(t)*sq; m=math.hypot(vx,vy); low=.5+.5*math.sin(t); L=s*r.uniform(l0,l1)*(1 if r.random()>.12 else r.uniform(.6,.85))*(.78+.38*low); x,y=R*st*math.cos(t),R*st*math.sin(t)*(.62+.38*sq); b=o+[x*ca-y*sa,x*sa+y*ca]
            paint_bract(S,b,math.atan2(vy,vx)+rot+r.normal()*.13,L*(.55+.45*m),s*r.uniform(.24,.38)*(.8+.2*m),r,pk(r,G),pk(r,ST),.8,curl=r.normal()*.10,lw=1.9,vein=.55,blunt=r.uniform(.32,.75),shade=pk(r,G[1:]+D[:1]))
def side(S,c,s,a,r,op=1.,old=0.):
    """c = base of the head (top of its stalk), a = direction it faces, op = how open"""
    c=np.asarray(c,float); u=np.array([math.cos(a),math.sin(a)]); v=np.array([-u[1],u[0]]); mp=lambda x,y:c+v*x*s+u*y*s
    skew=r.normal()*.10
    def row(n,y0,l0,l1,sp,w0,w1,cb,ct,wid,sh):
        xs=np.linspace(-1,1,n)+r.normal(size=n)*.16; xs=xs[np.argsort(np.abs(xs)+r.random(n)*.5)]
        for x in xs: paint_bract(S,mp(x*wid,y0+r.normal()*.03),a+x*sp*(.55+.6*op)+skew+r.normal()*.07,s*r.uniform(l0,l1),s*r.uniform(w0,w1),r,pk(r,cb),pk(r,ct),.85,curl=x*r.uniform(-.03,.14),lw=2.1,blunt=r.uniform(.5,.95),shade=pk(r,sh))
    Y0,D0,S0=TONE[int(r.choice(4,p=[.26,.40,.22,.12]))]; G1,G2=(GRN,S0) if old<.5 else (BRN,STRAW); Y=Y0 if old<.5 else BRN
    row(int(r.integers(2,4)),-.02,.38,.62,.55,.30,.42,G1,G2,.13,GRN[2:]+D0[:1]); row(int(r.integers(3,5)),.10,.70,.98,.46,.30,.42,G1+Y[:1],G2,.22,Y+GRN[1:2])
    row(int(r.integers(3,6)),.22,.88,1.22,.42,.28,.42,Y,G2,.27,Y+D0[:1])
    if op>.45:
        for _ in range(int(r.integers(12,22))):
            x=r.uniform(-1,1); b=mp(x*.30*(.5+.7*op),.86+r.uniform(-.08,.10)); t=a+x*.75*op+r.normal()*.16; L=s*r.uniform(.24,.52); paint_bract(S,b,t,L,s*r.uniform(.07,.12),r,pk(r,Y),pk(r,D0 if r.random()<.40 else Y),1.0,curl=r.normal()*.12,lw=1.5,vein=.1,blunt=.35)
def stalk(S,P,w0,w1,r,cols=SAGE,lw=1.9):
    A,B=ribbon(P,lambda t:(w0+(w1-w0)*t)*.5*(1+.10*math.sin(t*9+w0))); G=np.vstack([A,B[::-1]])
    S.wash(G,pk(r,cols),pk(r,cols+GRN[:1]),r.uniform(.8,1.15),edge=.5,jit=.8); S.wash(np.vstack([B,P[::-1]]),'#8FA089',None,.8,edge=.2,jit=.6,soft=.9)
    S.line(A,lw*r.uniform(.5,1.),r.uniform(.5,.85),.06,.1,wob=.9,gap=.10); S.line(B,lw*r.uniform(.9,1.4),r.uniform(.7,.95),.06,.1,wob=.9,gap=.06); S.block(G,.8)
def leaf(S,c,a,L,w,r,curl=.1,age=0.,dens=.95):
    G,P,A,B=bract(c,a,L,w,r,curl,base=.45,blunt=.95); cb=pk(r,SAGE); ct=pk(r,GRN) if r.random()>age else pk(r,BRN[:2]+STRAW[2:3])
    S.wash(G,cb,ct,dens*r.uniform(.7,1.2),edge=r.uniform(.4,1.),jit=1.2,axis=(P[0],P[-1]),off=r.normal(size=2)*1.2)
    S.wash(np.vstack([B,P[::-1]]) if r.random()<.7 else np.vstack([A,P[::-1]]),pk(r,['#8FA28C','#7E957F','#9BA67F']),None,r.uniform(.35,.8),edge=.35,jit=.9,soft=.9)
    S.line(A,2.0*r.uniform(.6,1.2),r.uniform(.55,.9),.08,.18,wob=1.1,gap=.10); S.line(B,2.2*r.uniform(.7,1.3),r.uniform(.65,.95),.08,.18,wob=1.1,gap=.08); S.line(P[:int(15*r.uniform(.65,.95))],1.2,r.uniform(.4,.7),.05,.5,wob=.7); S.block(G,1.)
def hairs(S,P,wf,r,n):       # the pale down on stem and leaf
    for _ in range(n):
        t=r.random(); p,a=along(P,t); q=1 if r.random()<.5 else -1; o=wf(t)*q; b=p+np.array([-math.sin(a),math.cos(a)])*o; g=a+q*r.uniform(.5,1.2); l=r.uniform(2,4.6); S.line(np.array([b,b+np.array([math.cos(g),math.sin(g)])*l*.6,b+np.array([math.cos(g+.3*q),math.sin(g+.3*q)])*l]),.9,r.uniform(.14,.32),.0,.7,wob=.3,gap=0,free=True)
def draw(seed=7,only=None):
    S=Sheet(seed=seed); r=S.r; U=-math.pi/2
    main=(446,540); left=(206,764); right=(706,838); lowl=(250,1090); lowr=(618,1166)
    sp={main:[(-6,-112,50,'f',.80,.06),(70,-88,46,'f',.66,.42),(-78,-80,47,'f',.70,-.40),(22,-38,44,'f',.88,.2),(-44,-28,40,'s',U-.16,.95),(112,-44,42,'s',U+.50,1.),(-122,-34,40,'f',.52,-.62),(66,-14,34,'s',U+.24,.8),(-92,12,34,'s',U-.45,.75),(34,-166,42,'s',U+.10,1.),(-52,-164,40,'s',U-.22,.95),(116,-122,36,'s',U+.42,.85),(-126,-116,33,'s',U-.50,.7),(160,-4,34,'f',.50,.75),(-166,14,31,'b',U-.75,0),(6,18,30,'b',U+.02,0),(112,30,28,'b',U+.55,0),(-46,34,26,'b',U-.30,0),(176,-70,25,'b',U+.70,0),(76,42,22,'b',U+.32,0),(-4,-208,30,'b',U-.05,0),(-176,-44,22,'b',U-.85,0)],
        left:[(0,-64,43,'f',.74,-.16),(60,-42,38,'f',.60,.45),(-60,-36,38,'o',.66,-.45),(22,-10,33,'s',U+.12,.85),(-28,2,31,'s',U-.25,.7),(-16,-116,36,'s',U-.08,.95),(44,-106,30,'s',U+.30,.75),(100,-8,29,'s',U+.72,.7),(-102,2,26,'b',U-.75,0),(62,22,22,'b',U+.45,0),(-70,30,21,'b',U-.50,0),(-74,-92,24,'b',U-.45,0)],
        right:[(-8,-60,44,'f',.78,.12),(-70,-32,37,'s',U-.40,.95),(58,-36,41,'f',.56,.52),(20,-6,33,'s',U+.10,.8),(26,-114,37,'s',U+.14,1.),(-44,-102,33,'f',.62,-.35),(98,2,30,'s',U+.75,.7),(-34,12,28,'b',U-.28,0),(-104,8,24,'b',U-.70,0),(60,24,24,'b',U+.42,0),(88,-84,24,'b',U+.55,0)],
        lowl:[(-4,-34,34,'f',.70,-.2),(40,-14,27,'s',U+.32,.8),(-44,-8,26,'s',U-.48,.6),(16,14,20,'b',U+.12,0),(-22,18,18,'b',U-.28,0),(68,8,18,'b',U+.72,0)],
        lowr:[(4,-34,34,'o',.64,-.2),(-42,-12,28,'s',U-.42,.8),(46,-10,31,'f',.58,.45),(12,10,24,'b',U+.10,0),(-22,20,19,'b',U-.30,0),(84,14,19,'b',U+.75,0)]}
    fork={main:(452,690),left:(226,880),right:(690,952),lowl:(268,1172),lowr:(604,1250)}
    if only: sp={k:v for k,v in sp.items() if k==main}
    joints=[]
    for c,L in sp.items():
        for i in sorted(range(len(L)),key=lambda i:-(L[i][1]+L[i][2]*.7+r.normal()*9)):
            dx,dy,s,k,q,z=L[i]; p=np.array([c[0]+dx,c[1]+dy],float)+r.normal(size=2)*2.5; s*=r.uniform(.92,1.10)
            if k in 'fo': face(S,p,s*.92,z,q,r,old=1. if k=='o' else 0.); b=p+[-math.sin(z)*s*.2,s*.30]
            else:
                a=q+r.normal()*.05; b=p-np.array([math.cos(a),math.sin(a)])*s*.45; side(S,b,s*(1. if k=='s' else 1.1),a,r,op=z if k=='s' else 0.)
            joints.append((c,b,s))
    for c,b,s in joints:
        e=np.array(fork[c]); m=e+(b-e)*[.22,.50]+r.normal(size=2)*4; stalk(S,curve(e+r.normal(size=2)*[2.5,5],m,b,18),4.6,2.7,r,lw=1.35)
    # stems bend, the way cut stems do
    way={main:[(478,1556),(488,1380),(470,1180),(474,960),(456,800),fork[main]],left:[(452,1548),(428,1400),(372,1230),(306,1080),(252,970),fork[left]],right:[(506,1550),(540,1410),(600,1280),(640,1130),(676,1040),fork[right]],lowl:[(436,1530),(398,1430),(338,1330),(290,1250),fork[lowl]],lowr:[(494,1540),(512,1440),(556,1370),(590,1310),fork[lowr]]}
    jobs=[];stems=[]
    for c in sp:
        P=resample(smoothpoly(way[c],70,False),70,False); stems.append((c,P)); n={main:23,left:18,right:18,lowl:11,lowr:11}[c]
        for i in range(n):
            t=.05+.86*(i+r.uniform(.05,.95))/n; p,a=along(P,t); q=1 if (i+int(r.random()<.25))%2 else -1; L=r.uniform(74,158)*(1-.40*t)*(1 if r.random()>.2 else .6); jobs.append((r.random(),p,a+q*r.uniform(.28,1.0),L,r.uniform(7.5,12.5)*(1-.2*t),q*r.uniform(-.08,.28)))
    jobs.sort(key=lambda j:j[0]); k=int(len(jobs)*.55); WS={main:(11.5,6.2),left:(9.5,5.4),right:(9.5,5.4),lowl:(7,4.2),lowr:(7,4.2)}
    for c,P in stems: hairs(S,P,lambda t,c=c:(WS[c][0]+(WS[c][1]-WS[c][0])*t)*.5,r,{main:60,left:44,right:44}.get(c,24))
    for _,p,a,L,w,cu in jobs[:k]: leaf(S,p,a,L,w,r,cu,age=.14)
    for c,P in stems: stalk(S,P,*WS[c],r,lw=1.9)
    for _,p,a,L,w,cu in jobs[k:]: leaf(S,p,a,L,w,r,cu,age=.10,dens=.75)
    return S
if __name__=='__main__':
    import time; t=time.time(); S=draw(); im=S.render(); print(round(time.time()-t,1),'s',im.shape); a=(im[...,::-1]*255).astype(np.uint8); cv2.imwrite('p_view.png',cv2.resize(a[int(300*Z):int(1600*Z),0:int(900*Z)],(810,1170),interpolation=cv2.INTER_AREA)); y,x=int(330*Z),int(210*Z); cv2.imwrite('p_zoom.png',a[y:y+800,x:x+800])
