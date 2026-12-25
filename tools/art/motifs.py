"""One shape language per oil, all in layered transparent colour."""
from wc import *; import wc
from card_imm import glaze as _g
QUIET=None
def quiet(h,w):
    z=wc.Z; yy,xx=np.mgrid[0:h,0:w].astype(np.float32); f=lambda x0,x1,y0,y1,s:1/(1+np.exp(-(xx/z-x0)/s))/(1+np.exp((xx/z-x1)/s))/(1+np.exp(-(yy/z-y0)/s))/(1+np.exp((yy/z-y1)/s)); return 1-.50*f(790,1300,40,660,46)-.26*f(-100,800,1630,2100,60)
def wash(S,P,c1,c2=None,dens=.35,edge=.8,axis=None,fade=0.,bloom=0,seed=0,jit=5,soft=1.,sharp=False,hole=None,fine=1.6):
    global QUIET
    if QUIET is None or QUIET.shape!=(S.h,S.w): QUIET=quiet(S.h,S.w)
    r=np.random.default_rng(seed); z=wc.Z; pr=lambda Q:np.asarray(Q,float) if sharp else smoothpoly(Q,150); P=pr(P); x0,y0,x1,y1=S.roi(P*z,int((30+3*soft)*z)); h,w=y1-y0,x1-x0
    if h<4 or w<4: return
    def mask(Q0):
        M=np.zeros((h,w),np.float32); n=int(min(900,max(160,np.hypot(*np.diff(np.vstack([Q0,Q0[:1]]),axis=0).T).sum()/7)))
        for i in range(3): Q=resample(Q0,n); Q=deform(Q,jit*(.5+.5*i),r,k=max(9,n//30)); Q=deform(Q,fine,r,k=max(20,n//4)); t=np.zeros((h,w),np.uint8); fill(t,Q*z,x0,y0); M+=t.astype(np.float32)/255./3
        return M
    M=mask(P); 
    if hole is not None: M=M*(1-mask(pr(hole)))
    M=cv2.GaussianBlur(M,(0,0),max(.6,soft*z)); s=cv2.resize(M,(w//4+1,h//4+1),interpolation=cv2.INTER_AREA); lo=cv2.resize(cv2.GaussianBlur(s,(0,0),4.6*z),(w,h),interpolation=cv2.INTER_LINEAR); E=np.clip(M-lo,0,1); E2=np.clip(M-cv2.GaussianBlur(M,(0,0),2.4*z),0,1)
    fl=[(slice(None),slice(None)),(slice(None,None,-1),slice(None)),(slice(None),slice(None,None,-1)),(slice(None,None,-1),slice(None,None,-1))]; pk=lambda A:A[int(r.integers(len(A)))][fl[int(r.integers(4))]][:h,:w]; n,m=pk(F.los),pk(F.mids); g=F.grain[y0:y1,x0:x1]; yy,xx=np.mgrid[y0:y1,x0:x1].astype(np.float32)
    D=M*(.52+.60*n+.36*m)*(1+.55*(g-.5))+edge*(E*.75+E2*.55)
    if axis is not None: a,b=np.asarray(axis,float)*z; t=np.clip(((xx-a[0])*(b[0]-a[0])+(yy-a[1])*(b[1]-a[1]))/((b-a)**2).sum(),0,1)
    else: t=np.clip((n-.5)*2.4+.5,0,1)
    if fade: D=D*(1-fade*np.clip(t+(m-.5)*.35,0,1))
    for _ in range(bloom): px,py=P[int(r.integers(len(P)))]*z*.5+P.mean(0)*z*.5; R=r.uniform(50,130)*z; dd=np.hypot(xx-px,yy-py)+(m-.5)*R*.8+(n-.5)*R*.6; D=D*(1-.36*np.clip((R-dd)/(R*.35),0,1))+M*.30*np.exp(-((dd-R)/(6*z))**2)*(.4+n)
    D=dens*D*(1-.9*S.occ[y0:y1,x0:x1])*QUIET[y0:y1,x0:x1]; K1=absorb(c1); K=K1 if c2 is None else K1*(1-t[...,None])+absorb(c2)*t[...,None]; S.T[y0:y1,x0:x1]*=np.exp(-D[...,None]*K)
FULL=[(-80,-80),(600,-90),(1290,-80),(1290,900),(1290,2090),(500,2090),(-90,2090),(-90,900)]
def lens(c,a,L,w,bend=0.,n=60,p=1.):
    c=np.asarray(c,float); u=np.array([math.cos(a),math.sin(a)]); v=np.array([-u[1],u[0]]); t=np.linspace(0,1,n); C=c+np.outer((t-.5)*L,u)+np.outer(bend*L*np.sin(t*math.pi),v); return np.vstack(ribbon(C,lambda x:w*.5*math.sin(math.pi*x)**p)[:1]+(ribbon(C,lambda x:w*.5*math.sin(math.pi*x)**p)[1][::-1],))
def ell(c,rx,ry,r,am=.03,rot=0.,n=90): t=np.linspace(0,2*math.pi,n,endpoint=False); k=1+smooth1d(n,11,r)*am; x,y=np.cos(t)*rx*k,np.sin(t)*ry*k; return np.c_[c[0]+x*math.cos(rot)-y*math.sin(rot),c[1]+x*math.sin(rot)+y*math.cos(rot)]
class B:
    def __init__(s,S,p,seed,f): s.S,s.p,s.r,s.f=S,p,np.random.default_rng(seed),f; s.fx=f%2
    def m(s,P): P=np.array(P,float); 
    def __call__(s,P,c1,c2=None,d=.35,flip=True,**k):
        P=np.array(P,float); h=k.pop('hole',None); ax=k.pop('axis',None)
        if s.fx and flip:
            P=P*[-1,1]+[1200,0]
            if h is not None: h=np.array(h,float)*[-1,1]+[1200,0]
            if ax is not None: ax=[(1200-x,y) for x,y in ax]
        wash(s.S,P,c1,c2,dens=d,hole=h,axis=ax,seed=int(s.r.integers(1e6)),**k)
    def base(s,d=.36,a=((200,-600),(1000,3200)),bl=1): s(FULL,s.p[0],s.p[2],d,flip=False,edge=.1,axis=a,jit=2,bloom=bl)
def leaves(b):           # petitgrain: light falling through long leaves
    r,p=b.r,b.p; b.base(); X=np.linspace(-40,1240,11)+r.normal(size=11)*60
    for i in r.permutation(11): b(lens((X[i],r.uniform(700,1500)),-1.57+r.normal()*.34+(X[i]-600)/2600,r.uniform(1000,1700),r.uniform(190,360),r.uniform(-.10,.10),p=.85),p[1+i%6],p[1+(i*3+2)%6],r.uniform(.30,.46),axis=((X[i],300),(X[i],1700)),sharp=True,bloom=int(r.random()<.3))
def ribbons(b):          # ylang: ribbons that curl and turn over
    r,p=b.r,b.p; b.base()
    for i in range(8):
        y=180+i*225+r.normal()*50; t=np.linspace(0,1,90); a1,a2=r.uniform(120,260),r.uniform(40,110); ph=r.uniform(0,6); C=np.c_[-160+1520*t,y+a1*np.sin(t*5.2+ph)+a2*np.sin(t*11+ph*2)-240*(t-.5)*(1 if i%2 else -1)]; tw=r.uniform(.2,.8); w0=r.uniform(170,300); L,Q=ribbon(C,lambda x:w0*.5*(.10+.90*min(1,abs(x-tw)/.26)**.8)); b(np.vstack([L,Q[::-1]]),p[1+i%6],p[1+(i+2)%6],r.uniform(.34,.50),axis=((0,y),(1200,y)),sharp=True)
def discs(b):            # bergamot: slices and suns
    r,p=b.r,b.p; b.base()
    for i,(x,y,R) in enumerate([(330,820,430),(940,1240,340),(250,1560,300),(760,520,250),(1080,1720,330),(620,1300,210),(80,380,260),(520,1840,240),(1010,860,150),(460,300,130),(720,1010,95),(180,1180,110)]):
        c=(x+r.normal()*70,y+r.normal()*70); R*=r.uniform(.85,1.15); q=dict(axis=((c[0]-R,c[1]-R),(c[0]+R,c[1]+R)))
        if i%3==1: b(ell(c,R,R,r,.012),p[1+i%6],p[1+(i+3)%6],.44,hole=ell(c,R*.74,R*.74,r,.012),sharp=True,**q); b(ell(c,R*.62,R*.62,r,.015),p[1+(i+2)%6],None,.30,sharp=True)
        else: b(ell(c,R,R,r,.012),p[1+i%6],p[1+(i+2)%6],r.uniform(.32,.48),sharp=True,bloom=int(R>200),**q)
def dunes(b):            # helichrysum: sun over warm slopes (the first card)
    r,p=b.r,b.p; b.base(); x,y,R=446+r.normal()*30*b.f,560+r.normal()*40*b.f,330; j=lambda P,a:[(u+r.normal()*a,v+r.normal()*a) for u,v in P]; a=14+16*b.f
    b(ell((x,y),R,R,r,.03),p[1],p[2],.60,axis=((x,y-R),(x,y+R)),flip=False)
    for P,c1,c2,d,ax in [([(-90,700),(180,470),(560,640),(900,980),(1080,1420),(700,1500),(260,1330),(-90,1290)],2,3,.46,((-60,700),(1000,1450))),([(640,420),(980,560),(1290,500),(1290,1240),(1010,1380),(720,1130),(560,800)],3,4,.42,((600,500),(1250,1250))),([(-90,-90),(420,-90),(330,240),(150,520),(-90,640)],3,2,.34,((0,0),(200,600))),([(700,-90),(1290,-90),(1290,330),(1090,250),(860,120)],5,4,.34,((760,0),(1250,250))),([(-90,1080),(240,1180),(520,1420),(820,1500),(1290,1330),(1290,2090),(-90,2090)],6,1,.42,((200,1150),(700,2000))),([(300,980),(620,1100),(930,1010),(1290,1130),(1290,1620),(900,1560),(560,1640),(240,1400)],4,3,.32,((350,1000),(1100,1600))),([(-90,1420),(200,1360),(460,1560),(760,1610),(1010,1540),(1290,1600),(1290,2090),(-90,2090)],1,7,.30,((300,1400),(900,2080)))]: b(j(P,a),p[c1],p[c2],d,axis=ax,bloom=1)
def blossoms(b):         # manuka: petals drifting on the wind
    r,p=b.r,b.p; b.base()
    def bl(c,R):
        t=np.linspace(0,2*math.pi,100,endpoint=False); k=.66+.34*np.abs(np.cos(t*2.5+r.uniform(0,6)))**.8; k*=1+smooth1d(100,9,r)*.05; return np.c_[c[0]+np.cos(t)*R*k,c[1]+np.sin(t)*R*k]
    for i in range(46):
        t=r.random(); c=(-60+1300*t+r.normal()*170,2000-1750*t+r.normal()*250); R=r.uniform(60,230)*(1.1-.45*t); b(bl(c,R),p[1+int(r.integers(6))],p[2+int(r.integers(3))],r.uniform(.20,.40),sharp=True,jit=3,soft=1.+3*(r.random()<.3))
def strata(b):           # turmeric: warm earth, layer on layer
    r,p=b.r,b.p; b.base(.30); Y=np.linspace(330,1840,11)
    for i,y in enumerate(Y):
        x=np.linspace(-90,1290,70); f=lambda y0,am,k,s:y0+am*np.sin(x/k+s)+am*.5*np.sin(x/(k*.43)+s*2.1); s1,s2=r.uniform(0,6,2); th=r.uniform(150,330); A=np.c_[x,f(y+r.normal()*30,r.uniform(16,52),r.uniform(150,320),s1)]; Q=np.c_[x,f(y+th,r.uniform(12,44),r.uniform(130,300),s2)]; b(np.vstack([A,Q[::-1]]),p[[1,2,6,3,1,2,7,1,6,2,7][i]],p[[2,1,1,2,6,3,2,2,1,6,2][i]],.24+.022*i,sharp=True,axis=((0,y),(1200,y+th)))
    for i in range(9): c=(r.uniform(0,1200),r.uniform(1050,1900)); b(ell(c,r.uniform(36,100),r.uniform(18,46),r,.08,r.normal()*.2),p[1+int(r.integers(6))],None,.36,sharp=True,jit=2)
def smoke(b):            # frankincense: smoke going straight up, then wandering
    r,p=b.r,b.p; b.base(.34)
    for i in range(8):
        x0=r.uniform(260,940) if i%4 else 420; t=np.linspace(0,1,100); C=np.c_[x0+(r.uniform(120,330)*np.sin(t*r.uniform(4,6.5)+r.uniform(0,6))+r.uniform(-260,260))*t**1.1,2080-2250*t]; w0=r.uniform(50,120); w1=r.uniform(210,440); ph=r.uniform(0,6); L,Q=ribbon(C,lambda x:(w0+(w1-w0)*x)*.5*(1+.42*math.sin(x*8+ph))); b(np.vstack([L,Q[::-1]]),p[1+i%6],p[1+(i+2)%6],r.uniform(.44,.62),sharp=True,axis=((0,2050),(0,-50)),fade=.26,soft=1.+4*(i%2),edge=.9)
def comb(b):             # melissa: honeycomb
    r,p=b.r,b.p; b.base(); R=168; hx=lambda c,q:np.vstack([np.linspace([c[0]+q*math.sin(k*math.pi/3),c[1]-q*math.cos(k*math.pi/3)],[c[0]+q*math.sin((k+1)*math.pi/3),c[1]-q*math.cos((k+1)*math.pi/3)],14,endpoint=False) for k in range(6)]); cells=[(ci*R*1.74+(rj%2)*R*.87-60,rj*R*1.5-40) for rj in range(9) for ci in range(6)]
    for i in r.permutation(len(cells))[:33]: c=np.array(cells[i])+r.normal(size=2)*7; b(hx(c,R*r.choice([.94,1.02,1.30],p=[.55,.25,.20])),p[1+int(r.integers(6))],p[1+int(r.integers(4))],r.uniform(.24,.46),sharp=True,jit=2.4,bloom=int(r.random()<.18))
    for i in range(12): c=np.array(cells[int(r.integers(len(cells)))])+r.normal(size=2)*60; b(hx(c,r.uniform(44,86)),p[1+int(r.integers(6))],None,.34,sharp=True,jit=1.6)
def ripples(b):          # tea tree: rain on still water
    r,p=b.r,b.p; b.base()
    for i in range(9): x=r.uniform(0,1200); b(lens((x,r.uniform(200,900)),-1.22+r.normal()*.04,r.uniform(700,1300),r.uniform(26,64)),p[4+i%2],p[5],r.uniform(.26,.40),sharp=True,jit=2,fade=.4,axis=((x,0),(x,1200)))
    for cx,cy,n,s,o in [(430,1500,6,128,1),(980,1120,4,104,3),(150,960,3,92,2),(900,1860,4,100,4)]:
        c=(cx+r.normal()*50,cy+r.normal()*50)
        for k in range(n,0,-1): rx=s*k*1.28; b(ell(c,rx,rx*.42,r,.016),p[1+(k+o)%6],p[1+(k+o+2)%6],.40,hole=ell(c,rx-s*.62,(rx-s*.62)*.42,r,.016) if k>1 else None,sharp=True,jit=2.4)
def rings(b):            # sandalwood: growth rings
    r,p=b.r,b.p; b.base(); c=np.array([[790,1240],[420,980],[900,820],[560,1560],[300,1400]][b.f],float); N=13; k0=smooth1d(140,9,r)*.075; t=np.linspace(0,2*math.pi,140,endpoint=False); e=lambda R:np.c_[c[0]+np.cos(t)*R*(1+k0+smooth1d(140,14,r)*.012),c[1]+np.sin(t)*R*1.16*(1+k0+smooth1d(140,14,r)*.012)]; R=70.; rs=[]
    while R<1750: w=r.uniform(58,170)*(1+R/2600); rs.append((R,w)); R+=w*r.uniform(.86,1.25)
    b(e(80),p[7],p[2],.52,sharp=True,flip=False)
    for i,(R,w) in enumerate(rs): b(e(R+w),p[1+(i*2)%6],p[1+(i*2+1)%6],r.uniform(.30,.52),hole=e(R),sharp=True,jit=2.4,flip=False)
def wedges(b):           # Taiwan orange: segments opening from one point
    r,p=b.r,b.p; b.base(); c=np.array([[430,820],[640,1100],[380,1300],[700,700],[300,640]][b.f],float); n=13; a0=r.uniform(0,6.28)
    for i in r.permutation(n): a=a0+i*2*math.pi/n+r.normal()*.05; h=math.pi/n*r.uniform(.84,1.42); q=np.linspace(a-h,a+h,24); s=r.uniform(40,120); R=r.uniform(1300,2100) if i%3 else r.uniform(620,980); b(np.vstack([[c+np.array([math.cos(a),math.sin(a)])*s],np.c_[c[0]+np.cos(q)*R,c[1]+np.sin(q)*R]]),p[1+i%6],p[1+(i+1)%6],r.uniform(.34,.52),sharp=True,axis=(tuple(c),tuple(c+np.array([math.cos(a),math.sin(a)])*R)),flip=False)
    b(ell(c,240,240,r,.02),p[1],p[2],.40,sharp=True,flip=False)
def glimmer(b):          # Sama: small lights through dusk water
    r,p=b.r,b.p; S=b.S; z=wc.Z; m=np.zeros((S.h,S.w),np.float32); L=[(r.uniform(0,1200),r.uniform(60,1950),r.uniform(26,150)*(1 if r.random()<.75 else 1.9)) for _ in range(34)]
    for x,y,R in L: t=np.zeros((S.h,S.w),np.uint8); cv2.circle(t,(int(x*z),int(y*z)),max(2,int(R*z)),255,-1,cv2.LINE_AA); m=np.maximum(m,cv2.GaussianBlur(t,(0,0),max(1.2,R*r.uniform(.05,.30)*z)).astype(np.float32)/255.*r.uniform(.55,.95))
    S.occ=m; b(FULL,p[4],p[3],.74,flip=False,edge=.1,axis=((100,0),(1100,2000)),jit=2); b(FULL,p[2],p[6],.40,flip=False,edge=.1,axis=((1000,100),(200,1900)),jit=2); S.occ=m*0
    for i,(x,y,R) in enumerate(L[:15]): b(ell((x+r.normal()*60,y+r.normal()*60),R*1.35,R*1.35,r,.02),p[1+i%6],None,.26,sharp=True,soft=2+R*.10*(i%2),flip=False,edge=.5)
def peaks(b):            # Ollabae: ridges in mist
    r,p=b.r,b.p; b.base(.30); x0=r.uniform(260,900); b(ell((x0,520),190,190,r,.02),p[1],p[2],.36)
    for i in range(7):
        y=720+i*175; k=int(r.integers(4,7)); xs=np.sort(np.r_[-120,r.uniform(-60,1260,k*2-1),1320]); P=[]
        for j,x in enumerate(xs): P.append((x,y-(r.uniform(140,430)*(1-.07*i) if j%2 else r.uniform(-40,60))))
        P=np.vstack([np.linspace(P[j],P[j+1],14,endpoint=False) for j in range(len(P)-1)]+[[P[-1]],[(1320,2100)],[(-120,2100)]]); b(P,p[[5,4,2,3,4,6,7][i]],p[[4,5,4,2,6,4,6][i]],[.30,.33,.35,.36,.34,.27,.22][i],sharp=True,jit=3,axis=((600,y-300),(600,y+900)),fade=.62)
def melt(b):             # FloweryHours: ink dropped on wet paper, colours letting go
    r,p=b.r,b.p; b.base(.30)
    def blot(c,R):
        n=420; t=np.linspace(0,2*math.pi,n,endpoint=False); k=1+smooth1d(n,7,r)*.13+smooth1d(n,19,r)*.055+smooth1d(n,53,r)*.028+np.abs(smooth1d(n,110,r))*.022; return np.c_[c[0]+np.cos(t)*R*k,c[1]+np.sin(t)*R*k*r.uniform(.86,1.14)]
    C=[(300,360,330),(860,560,300),(560,860,380),(1080,1040,330),(130,980,300),(420,1380,340),(900,1520,350),(170,1700,300),(1130,1840,280),(620,1900,300),(700,150,210),(1130,200,230)]
    for i in r.permutation(len(C)):
        x,y,R=C[i]; c=(x+r.normal()*90,y+r.normal()*90); R*=r.uniform(.82,1.18); a,q=p[1+i%6],p[1+(i+3)%6]; ax=((c[0]-R*.8,c[1]-R*.6),(c[0]+R*.8,c[1]+R*.8)); b(blot(c,R),a,q,r.uniform(.34,.50),axis=ax,sharp=True,bloom=2,jit=3,soft=1.+9*(i%3==1),fine=2.4)
        if r.random()<.75: b(blot((c[0]+r.normal()*40,c[1]+r.normal()*40),R*r.uniform(.40,.66)),q,None,r.uniform(.20,.32),sharp=True,jit=3,soft=1.+12*(r.random()<.5),fine=2.4)
MOTIF=dict(petitgrain=leaves,ylang=ribbons,bergamot=discs,imm=dunes,manuka=blossoms,turmeric=strata,frankincense=smoke,melissa=comb,teatree=ripples,sandalwood=rings,orange=wedges,sama=glimmer,ollabae=peaks,flowery=melt)
if __name__=='__main__':
    import sys,time; from multiprocessing import Pool; import export as ex; from PIL import Image
    wc.Z=.70
    def one(a):
        n,i=a; wc.Z=.70; S=Sheet(); S.occ[:]=0; MOTIF[n](B(S,ex.pal(n,i),501+ex.ORDER.index(n)*13+i*97,i)); g=F.grain[:S.h,:S.w,None]; im=np.clip(hexc('#FBF6EA')/255.*(1+(g-.5)*.03)*S.T,0,1); im=cv2.resize(im,(660,1100),interpolation=cv2.INTER_AREA); Image.fromarray((im*255+.5).astype(np.uint8)).save(f'../app/img/b_{n}_{i}.webp',quality=76,method=6)
    t=time.time(); J=[(n,i) for n in ex.ORDER for i in (range(5) if len(sys.argv)<2 else map(int,sys.argv[1]))]
    with Pool(2) as P: P.map(one,J,chunksize=1)
    print(len(J),'backgrounds',round(time.time()-t),'s')
