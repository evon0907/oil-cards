# whole trees: every limb is part of one skin, so forks and roots grow into each other instead of looking stuck on
from flora import *
from plants1 import path
from plants2 import leaflet, tear
U=-math.pi/2; D=math.pi/2; LT=np.array([-.62,-.78])          # light from the upper left
def toward(a,b,k): d=(b-a+math.pi)%(2*math.pi)-math.pi; return a+d*k
def uv(a): return np.array([math.cos(a),math.sin(a)])
def limb(pts,rad,n=None):       # a limb: centre line and a radius that changes along it
    n=n or max(24,int(len(pts)*16)); P=path(pts,n); return P,np.interp(np.linspace(0,1,n),np.linspace(0,1,len(rad)),rad)
def ribs(P,R):
    d=np.gradient(P,axis=0); m=np.hypot(d[:,0],d[:,1])+1e-6; N=np.c_[-d[:,1]/m,d[:,0]/m]; return N,d/m[:,None]
def soften(a,s): 
    k=max(1,int(s/6)); 
    if k==1: return cv2.GaussianBlur(a,(0,0),s)
    q=cv2.resize(a,(a.shape[1]//k,a.shape[0]//k),interpolation=cv2.INTER_AREA); return cv2.resize(cv2.GaussianBlur(q,(0,0),s/k),(a.shape[1],a.shape[0]),interpolation=cv2.INTER_LINEAR)
def skin(S,limbs,lit,base,dark,tints,seed,fillet=5.,ink=1.,depth=1.):
    z=wc.Z; r=S.r; t=np.zeros((S.h,S.w),np.uint8)
    for li in limbs:
        P,R=li[:2]; foot=len(li)>2; q=r.normal(size=2); k=np.linspace(0,1,len(P)); w=R*(1+.05*np.sin(k*17+q[0]*3)+.035*np.sin(k*41+q[1]*3)); N,_=ribs(P,R); G=np.vstack([P+N*w[:,None],(P-N*w[:,None])[::-1]]); cv2.fillPoly(t,[np.round(G*z*16).astype(np.int32)],255,cv2.LINE_AA,4)
        for p,a in(((P[0],w[0]),)*(not foot)+((P[-1],w[-1]),)): cv2.circle(t,(int(p[0]*z*16),int(p[1]*z*16)),int(a*z*16),255,-1,cv2.LINE_AA,4)
    s=cv2.GaussianBlur(t,(0,0),fillet*z); hard=cv2.max((s>127).astype(np.uint8)*255,cv2.erode(t,np.ones((3,3),np.uint8))); ys,xs=np.where(hard>0); y0,y1,x0,x1=max(0,ys.min()-40),min(S.h,ys.max()+40),max(0,xs.min()-40),min(S.w,xs.max()+40); hard=hard[y0:y1,x0:x1]; m=cv2.GaussianBlur(hard,(0,0),1.1).astype(np.float32)/255.; occ=S.occ[y0:y1,x0:x1]
    sh=np.zeros_like(m)
    for sg,wt in((4,.26),(11,.34),(26,.30),(52,.22)):
        b=soften(m,sg*z); gy=cv2.Sobel(b,cv2.CV_32F,0,1,ksize=3)/8.; gx=cv2.Sobel(b,cv2.CV_32F,1,0,ksize=3)/8.; sh+=wt*(gx*LT[0]+gy*LT[1])*sg*z*2.5      # + on the side away from the light
    sh=np.clip(.40+sh*1.05,0,1); h,w=m.shape; rr=np.random.default_rng(seed); cut=lambda a:F.cut(a,int(rr.integers(0,900)),int(rr.integers(0,400)),h,w) if h<F.h-2 and w<F.w-2 else cv2.resize(a,(w,h)); n=cut(F.mid); nl=cut(F.lo); g=F.cut(F.grain,y0,x0,h,w)
    v=m*(1-occ); E=np.clip(m-cv2.GaussianBlur(m,(0,0),7*z),0,1); wet=(.62+.42*n+.34*nl)*(1+.55*(g-.5)); near=soften(occ,13*z)*depth
    DD=v*wet*(.50+.55*sh)+v*E*.55; k=np.clip((sh-.30)*1.5+(n-.5)*.7,0,1)[...,None]; A=DD[...,None]*(absorb(lit)*(1-k)+absorb(base)*k); A+=(v*np.clip((sh-.50)*1.9,0,1)*(.75+.5*n))[...,None]*absorb(dark)*.62; A+=(v*np.clip(near*1.5,0,1)*.55)[...,None]*absorb('#5A4350')
    for c,d in tints: q=np.clip((cut(F.lo)-.52)*4.2,0,1)*np.clip(.3+cut(F.mid),0,1); A+=(v*q*d)[...,None]*absorb(c)
    S.T[y0:y1,x0:x1]*=np.exp(-A)
    for c in cv2.findContours(hard,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE)[0]:
        c=c[:,0,:].astype(float); L=len(c)
        if L<70*z: continue
        c=np.c_[[np.convolve(np.r_[c[-6:,i],c[:,i],c[:6,i]],np.ones(9)/9,'same')[6:-6] for i in(0,1)]].T; i=int(r.integers(0,L)); end=i+L
        while i<end:
            l=int(r.uniform(60,210)*z); j=np.arange(i,min(i+l,end)+1,3)%L; q=c[j]; md=q[len(q)//2].astype(int); k=sh[min(h-1,md[1]),min(w-1,md[0])]
            if len(q)>4: S.line((q+[x0,y0])/z,(1.7+2.1*k)*ink*r.uniform(.85,1.15),r.uniform(.72,.95),.06,.10,wob=.55,gap=.03)
            i+=l-int(r.uniform(-3,9)*z)
    return (slice(y0,y1),slice(x0,x1)),m
def close(S,sk): sl,m=sk; S.occ[sl]=np.maximum(S.occ[sl],m)
def cracks(S,P,R,r,dens=1.,wmax=2.8,long=1.):      # splits running up the wood
    N,_=ribs(P,R); n=len(P); L=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; A=np.trapezoid(R*2,L)
    for _ in range(int(A/330*dens)):
        t=r.random(); i=int(t*(n-1)); 
        if R[i]<7: continue
        o=r.uniform(-.90,.90); l=r.uniform(16,70)*long*min(1.6,R[i]/34+.4); ii=np.interp(np.linspace(L[i],min(L[-1],L[i]+l),8),L,np.arange(n)); q=np.array([P[int(x)]+(P[min(n-1,int(x)+1)]-P[int(x)])*(x%1)+N[int(x)]*R[int(x)]*(o+.05*math.sin(x*.9+t*9)) for x in ii]); S.line(q,r.uniform(1.,wmax)*min(1.15,.5+R[i]/70),r.uniform(.42,.85),.25,.35,wob=.9,gap=0)
        if r.random()<.22: c=q[int(r.integers(2,6))]; S.line(np.array([c,c+[r.uniform(6,14)*r.choice([-1,1]),r.uniform(-7,7)]]),1.1,.5,.1,.4,wob=.6,gap=0)
def wrinkles(S,P,R,r,dens=1.):       # skin folds round the limb, tighter inside a bend, plus flecks
    N,T=ribs(P,R); n=len(P); L=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; an=np.unwrap(np.arctan2(T[:,1],T[:,0])); bend=cv2.GaussianBlur(np.gradient(an,L+np.arange(n)*1e-6).astype(np.float32)[:,None],(1,19),1,sigmaY=3).reshape(-1) if n>8 else np.zeros(n)
    f=lambda x:(P[int(x)],N[int(x)],T[int(x)],R[int(x)])
    for _ in range(int(L[-1]/11*dens)):
        x=r.random()*(n-1); p,nn,tt,R0=f(x); b=bend[int(x)]*R0
        if R0<8: continue
        s=np.sign(b) if abs(b)>.10 and r.random()<.75 else r.choice([-1,1]); o1=s*r.uniform(.72,.96); o2=o1-s*r.uniform(.28,1.15)*(1+min(1,abs(b))*.4); o=np.linspace(o1,o2,9); cu=r.uniform(.10,.26); S.line(np.array([p+nn*R0*q+tt*R0*cu*(1-q*q) for q in o]),r.uniform(.8,1.6)*min(1.2,.55+R0/80),r.uniform(.22,.56),.04,.7,wob=.7,gap=.06)
    for _ in range(int(np.trapezoid(R*2,L)/520*dens)):        # flecks and pores
        x=r.random()*(n-1); p,nn,tt,R0=f(x)
        if R0<9: continue
        c=p+nn*R0*r.uniform(-.88,.88); a=math.atan2(tt[1],tt[0])+r.choice([0,1.57])+r.normal()*.35; S.line(np.array([c,c+uv(a)*r.uniform(2.5,8)]),r.uniform(.9,1.8),r.uniform(.25,.6),.1,.4,wob=.4,gap=0)
def knot(S,c,a,s,r,open_=True):        # where a branch once broke off: a swollen ring round a woody centre
    c=np.asarray(c,float); sq=r.uniform(.55,.82); K=[(1.,2.,.8),(.80,1.2,.5),(.60,1.3,.55),(.40,1.1,.5),(.20,1.1,.55)]
    for k,w,d in K[:int(r.integers(3,6))]: S.line(blob(c+r.normal(size=2)*s*.06,s*k,r,sq,a+r.normal()*.12,.16,34),w,d,.05,.1,wob=.7,closed=True,gap=.12)
    for _ in range(int(r.integers(4,8))): t=r.uniform(0,6.28); e=uv(t)*[1,sq]; ca,sa=math.cos(a),math.sin(a); e=np.array([e[0]*ca-e[1]*sa,e[0]*sa+e[1]*ca]); S.line(np.array([c+e*s*r.uniform(1.05,1.2),c+e*s*r.uniform(1.3,1.9)]),1.1,r.uniform(.25,.5),.05,.6,wob=.7,gap=0)
    S.wash(blob(c,s*1.05,r,sq,a,.12,30),pk(r,['#A87A58','#9C7060','#B48A62']),None,.42,edge=.8,jit=.8); S.wash(blob(c+uv(a)*s*.1,s*r.uniform(.34,.55),r,sq,a,.25,24),pk(r,['#7D5641','#6E4C40','#8C6248']),None,.75 if open_ else .35,edge=.3,jit=1.,soft=2.2)
def ooze(S,c,s,r):        # resin bleeding from a cut in the bark: no two drips alike
    c=np.asarray(c,float); w=s*r.uniform(.35,.8); n=int(r.integers(1,4)); g=np.zeros((240,160),np.uint8); X=r.uniform(-w*.5,w*.5,n) if n>1 else [0.]; k=50/s
    for i,x in enumerate(X):
        l=s*r.uniform(.45,1.35); x0=80+x*k; y0=40+abs(r.normal())*4; x1=x0+r.normal()*5; y1=y0+l*k; a=r.uniform(4,8); b=r.uniform(9,16)
        for t in np.linspace(0,1,18): cv2.circle(g,(int(x0+(x1-x0)*t+math.sin(t*5+i)*2),int(y0+(y1-y0)*t)),int(a+(b-a)*t**1.6),255,-1,cv2.LINE_AA)
        if r.random()<.5: q=r.uniform(.25,.7); cv2.circle(g,(int(x0+r.choice([-1,1])*a*.9),int(y0+(y1-y0)*q)),int(r.uniform(6,10)),255,-1,cv2.LINE_AA)
    g=cv2.GaussianBlur(g,(0,0),2.6); q=max(cv2.findContours((g>120).astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0],key=len)[:,0,:].astype(float); G=deform(resample((q-[80,40])/k+c,64),s*.012,r,k=13); lo=G[np.argmax(G[:,1])]
    S.line(np.array([c+[-w*.75,r.normal()*3],c+[0,-s*.05],c+[w*.75,r.normal()*3]]),2.6,.85,.2,.2,wob=.9,gap=0); T=[('#FBE7AE','#EDB856','#C27C32'),('#FAF0CE','#EFCB7C','#C98F42'),('#F6D084','#DF9A3C','#A9622A')][int(r.integers(0,3))]
    old=S.occ.copy(); S.block(blob(lo+[-s*.07,-s*.20],s*.055,r,1.8,.2,.2,14),0); S.wash(G,T[0],T[1],1.05,edge=1.,jit=.7,axis=(c,lo)); S.wash(G[(G-c)@np.array([.6,.4])>s*.12] if ((G-c)@np.array([.6,.4])>s*.12).sum()>5 else G,T[2],None,.5,edge=.3,jit=.7,soft=1.6); S.occ=old; S.line(G,1.6,.85,.03,.03,wob=.4,closed=True,gap=.05); S.block(G,.8)
def flake(S,c,a,L,w,r,c1='#E9D2AC',c2='#D3B285',sd='#9A7350'): paint_bract(S,c,a,L,w,r,c1,c2,.85,curl=r.normal()*.12,lw=1.35,vein=.15,blunt=.42,shade=sd)
def rock(S,c,w,h,r,c1='#E3D7C2',c2='#C3B7AC',sd='#827684'):
    c=np.asarray(c,float); n=int(r.integers(7,10)); t=np.sort(np.linspace(0,2*math.pi,n,endpoint=False)+r.normal(size=n)*.16); K=np.c_[np.cos(t)*w*.5*r.uniform(.84,1.10,n),np.sin(t)*h*.5*r.uniform(.82,1.12,n)]; K[:,1]=np.minimum(K[:,1],h*.40); K+=c; G=resample(np.vstack([K]),90); G=deform(G,1.6,r,k=16); top=c+np.array([w*r.uniform(-.12,.10),-h*r.uniform(.06,.16)]); up=[k for k in K if k[1]<c[1]+h*.12]
    for k in K[::2]: m=(k+top)/2+r.normal(size=2)*3; S.line(curve(k,m,top+(k-top)*r.uniform(.06,.45),8),1.5,r.uniform(.45,.72),.05,.5,wob=.9,gap=.05)
    for _ in range(int(w/9)): q=c+[r.uniform(-.42,.42)*w,r.uniform(-.05,.34)*h]; S.line(np.array([q,q+uv(r.normal()*.5+.9)*r.uniform(6,18)]),1.1,r.uniform(.3,.6),.1,.5,wob=.5,gap=0)
    S.wash(G,c1,c2,.95,edge=.8,jit=1.4,axis=(c-[w*.4,h*.4],c+[w*.4,h*.4])); low=np.vstack([[top],K[(K-top)@np.array([.55,.83])>0],[top]])
    if len(low)>3: S.wash(low,sd,None,.55,edge=.3,jit=1.5,soft=2.)
    S.wash(blob(c+[r.uniform(-.2,.2)*w,-h*.1],h*.30,r,.7,0,.3,30),pk(r,['#D9B98A','#C9C49C','#DDB9A4']),None,.4,edge=.2,jit=2,soft=5.); S.line(G,2.1,.86,.02,.03,wob=.7,closed=True,gap=.05); S.block(G,1.)
def shadowpatch(S,G,c1,c2,dens,al,soft=5.,edge=.35):    # see-through ground colour under everything
    G=np.asarray(G,float); S.wash(G,c1,c2,dens,edge=edge,jit=3.,soft=soft); z=wc.Z; t=np.zeros((S.h,S.w),np.uint8); cv2.fillPoly(t,[np.round(G*z*16).astype(np.int32)],255,cv2.LINE_AA,4); S.occ[:]=np.maximum(S.occ,cv2.GaussianBlur(t,(0,0),soft*z).astype(np.float32)/255.*al)
def lump(S,c,R,r,tone=None,flat=False):       # one piece of frankincense resin: cloudy, honey-lit, dusty outside
    c=np.asarray(c,float); k=int(r.integers(0,4)); a=r.uniform(-.5,.5); T=tone or [('#FBF1CF','#F0CC7E','#D08F42'),('#FAE6B0','#EBB557','#BC7430'),('#F8F2DC','#E8D59C','#C2A15C'),('#F6D592','#DE9A3F','#A65F28')][int(r.choice(4,p=[.34,.28,.20,.18]))]; lob=[(0,0,1.)]
    if k==0: lob=[(-.34,.10,.72),(.40,.14,.62),(.05,-.36,.62)]
    elif k==1: lob=[(-.42,.20,.60),(.06,.08,.72),(.50,.22,.50),(.16,-.46,.46)]
    elif k==2: lob=[(-.18,.06,.80),(.46,-.10,.58)]
    else: lob=[(0,.12,.82),(.10,-.46,.50)]
    g=np.zeros((200,200),np.uint8)
    for x,y,q in lob: cv2.ellipse(g,(int(100+x*62),int(100+y*62)),(int(q*62*r.uniform(.92,1.1)),int(q*62*r.uniform(.80,1.0))),r.uniform(0,180),0,360,255,-1,cv2.LINE_AA)
    g=cv2.GaussianBlur(g,(0,0),4.5); q=max(cv2.findContours((g>127).astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0],key=len)[:,0,:].astype(float); q=(q-100)/62*R; ca,sa=math.cos(a),math.sin(a); G=resample(np.c_[q[:,0]*ca-q[:,1]*sa,q[:,0]*sa+q[:,1]*ca],72); G=deform(G,R*.035,r,k=17)+c; G[:,1]=np.minimum(G[:,1],c[1]+R*.72)
    P=lambda x,y:c+np.array([x*ca-y*sa,x*sa+y*ca])*R
    for (x,y,s) in lob[1:]:       # creases where two drops ran together
        t=np.linspace(2.4,5.2,12)+r.normal()*.3; S.line(np.array([P(x+math.cos(i)*s*.92,y+math.sin(i)*s*.80) for i in t]),1.4,r.uniform(.35,.6),.2,.4,wob=.7,gap=.1)
    for _ in range(int(3+R/9)): o=P(r.uniform(-.6,.6),r.uniform(-.5,.5)); S.line(np.array([o,o+r.normal(size=2)*R*.12,o+r.normal(size=2)*R*.24]),1.1,r.uniform(.25,.5),.1,.4,wob=.5,gap=0)
    old=S.occ.copy(); hl=P(-.34,-.34) if k else P(-.40,-.12); S.block(blob(hl,R*.17,r,.55,-.7,.2,18),0); S.block(blob(hl+[R*.30,-R*.14],R*.06,r,.8,0,.2,12),0)
    S.wash(G,T[0],T[1],1.05,edge=1.0,jit=1.,axis=(c-[R*.7,R*.7],c+[R*.7,R*.6])); S.wash(blob(c+[R*.12,-R*.02],R*.50,r,.8,a,.2,30),T[1],T[2],.55,edge=.1,jit=1.5,soft=R*.09); low=np.vstack([G[(G-c)@np.array([.5,.86])>R*.30]]) 
    if len(low)>5: S.wash(low,T[2],None,.75,edge=.3,jit=1.,soft=R*.045)
    S.occ=old; S.line(G,1.9,.88,.03,.04,wob=.45,closed=True,gap=.05); S.block(G,.8)
def leaf2(S,c,a,L,w,r,pal,dens=.9,vein=True,ink=1.):        # small leaf for a whole tree: fewer pen marks, so the crown stays light
    G,P,A,B=bract(c,a,L,w,r,r.normal()*.10,base=.30,blunt=r.uniform(.45,.75)); G=deform(G,w*.05,r,k=9); S.wash(G,pk(r,pal[0]),pk(r,pal[1]),dens*r.uniform(.8,1.15),edge=.75,jit=.8,layers=3,axis=(P[0],P[-1])); S.wash(np.vstack([B,P[::-1]]),pk(r,pal[2]),None,r.uniform(.28,.55),edge=.2,jit=.6,layers=2,soft=1.)
    S.line(P[:12],.85*ink,r.uniform(.35,.6),.05,.5,wob=.3,gap=0)
    if vein:
        for t in(.30,.52): 
            for E in(A,B): p=along(P,t)[0]; S.line(np.array([p,p+(E[min(14,int(t*14)+2)]-p)*.75]),.65*ink,r.uniform(.2,.38),.1,.5,wob=.2,gap=0)
    S.line(A,1.25*ink*r.uniform(.7,1.1),r.uniform(.5,.75),.06,.12,wob=.5,gap=.08); S.line(B,1.45*ink*r.uniform(.8,1.2),r.uniform(.6,.85),.06,.12,wob=.5,gap=.06); S.block(G,.6)
