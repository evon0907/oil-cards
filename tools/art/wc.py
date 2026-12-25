# watercolour + pen toolkit (numpy / OpenCV)
import numpy as np, cv2, math
from scipy.spatial import Delaunay
W,H=1200,2000
Z=1.6      # painted larger than the card, so pen lines stay fine
LW=.66
def vnoise(h,w,cell,octv,seed,sx=1.0,sy=1.0):
    r=np.random.default_rng(seed); out=np.zeros((h,w),np.float32); amp=1.; tot=0.
    for o in range(octv):
        gh=max(4,int(h/(cell*sy)*2**o)+3); gw=max(4,int(w/(cell*sx)*2**o)+3)
        out+=amp*cv2.resize(r.random((gh,gw)).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC); tot+=amp; amp*=.5
    return np.clip(out/tot,0,1)
class Field:            # big noise sheets that shapes sample from at random offsets
    def __init__(s,h=3500,w=2200):
        s.h,s.w=h,w
        s.lo=vnoise(h,w,190,3,1); up=lambda c,o,k:cv2.resize(vnoise(h//4,w//4,c/4,o,k),(w,h),interpolation=cv2.INTER_CUBIC); s.los=[up(230,4,100+i) for i in range(6)]; s.mids=[up(60,4,200+i) for i in range(6)]; s.mid=vnoise(h,w,52,4,2); s.hi=vnoise(h,w,7,2,3)
        s.los=[(a-a.min())/(a.max()-a.min()) for a in s.los]; s.mids=[(a-a.min())/(a.max()-a.min()) for a in s.mids]
        for k in('lo','mid','hi'):
            a=getattr(s,k); a-=a.min(); a/=a.max(); 
        rr=np.random.default_rng(4); a0=cv2.GaussianBlur(rr.normal(size=(h,w)).astype(np.float32),(0,0),1.5); a1=cv2.GaussianBlur(rr.normal(size=(h,w)).astype(np.float32),(0,0),3.4); g=a0/a0.std()*.7+a1/a1.std()*.5; g=(g-g.mean())/g.std(); s.grain=np.clip(.5+g*.17,0,1).astype(np.float32)
    def cut(s,a,y,x,h,w): 
        y%=max(1,s.h-h-1); x%=max(1,s.w-w-1); return a[y:y+h,x:x+w]
F=Field()
def hexc(h): return np.array([int(h[i:i+2],16) for i in(1,3,5)],np.float32)
def absorb(h): return -np.log(np.clip(hexc(h),6,254)/255.)
def smooth1d(n,k,r):    # closed smooth random curve, k control values
    v=r.normal(size=k); v=np.concatenate([v,v[:3]]); x=np.linspace(0,k,n,endpoint=False); i=x.astype(int); t=x-i
    t=t*t*(3-2*t); return v[i]*(1-t)+v[i+1]*t
def resample(P,n,closed=True):
    P=np.asarray(P,np.float64); Q=np.vstack([P,P[:1]]) if closed else P
    d=np.r_[0,np.cumsum(np.hypot(*np.diff(Q,axis=0).T))]; u=np.linspace(0,d[-1],n,endpoint=not closed)
    return np.c_[np.interp(u,d,Q[:,0]),np.interp(u,d,Q[:,1])]
def smoothpoly(P,n=64,closed=True):   # Catmull-Rom through points
    P=np.asarray(P,np.float64); m=len(P); out=[]
    seg=m if closed else m-1; per=max(3,n//seg)
    for i in range(seg):
        p0,p1,p2,p3=[P[(i+j)%m] if closed else P[min(max(i+j,0),m-1)] for j in(-1,0,1,2)]
        t=np.linspace(0,1,per,endpoint=False)[:,None]
        out.append(.5*((2*p1)+(-p0+p2)*t+(2*p0-5*p1+4*p2-p3)*t*t+(-p0+3*p1-3*p2+p3)*t**3))
    out=np.vstack(out); return out if closed else np.vstack([out,P[-1:]])
def deform(P,amp,r,k=None):
    n=len(P); k=k or max(5,n//7); d=np.roll(P,-1,0)-np.roll(P,1,0); L=np.hypot(d[:,0],d[:,1])+1e-6
    nx,ny=-d[:,1]/L,d[:,0]/L; q=smooth1d(n,k,r)*amp; return np.c_[P[:,0]+nx*q,P[:,1]+ny*q]
def fill(mask,P,x0,y0,val=255):
    cv2.fillPoly(mask,[np.round((P-[x0,y0])*16).astype(np.int32)],val,cv2.LINE_AA,4)
class Sheet:            # a sheet of paper being painted, front shapes first
    def __init__(s,h=H,w=W,seed=0):
        h,w=int(h*Z),int(w*Z); s.h,s.w=h,w; s.T=np.ones((h,w,3),np.float32); s.occ=np.zeros((h,w),np.float32); s.ink=np.zeros((h,w),np.float32); s.white=np.zeros((h,w),np.float32); s.r=np.random.default_rng(seed)
    def roi(s,P,m):
        x0=int(max(0,math.floor(P[:,0].min())-m)); y0=int(max(0,math.floor(P[:,1].min())-m)); x1=int(min(s.w,math.ceil(P[:,0].max())+m)); y1=int(min(s.h,math.ceil(P[:,1].max())+m)); return x0,y0,x1,y1
    def wash(s,P,c1,c2=None,dens=1.,edge=.55,jit=1.6,soft=.7,axis=None,layers=4,off=(0,0),free=False,hole=None):
        r=s.r; P=(np.asarray(P)+np.array(off))*Z; jit*=Z; soft*=Z; axis=None if axis is None else (np.asarray(axis[0])*Z,np.asarray(axis[1])*Z); x0,y0,x1,y1=s.roi(P,int(14+3*soft))
        if x1-x0<3 or y1-y0<3: return
        M=np.zeros((y1-y0,x1-x0),np.float32)
        for i in range(layers):
            t=np.zeros(M.shape,np.uint8); fill(t,deform(P,jit*(.5+.5*i),r),x0,y0); M+=t.astype(np.float32)/255.
        M=cv2.GaussianBlur(M/layers,(0,0),soft)
        if not free: M=M*(1-s.occ[y0:y1,x0:x1])
        sz=max(4.,min(x1-x0,y1-y0)*.13); E=np.clip(M-cv2.GaussianBlur(M,(0,0),min(9*Z,sz)),0,1)
        oy,ox=int(r.integers(0,3000)),int(r.integers(0,2000)); h,w=M.shape
        n=F.cut(F.mid,oy,ox,h,w); nl=F.cut(F.lo,oy,ox,h,w); g=F.cut(F.grain,y0,x0,h,w)
        D=dens*(M*(.42+.55*n+.45*nl)*(1+.55*(g-.5))+edge*E*1.5)
        K1=absorb(c1)
        if c2 is not None:
            K2=absorb(c2)
            if axis is not None:
                (ax,ay),(bx,by)=axis; yy,xx=np.mgrid[y0:y1,x0:x1].astype(np.float32); L=(bx-ax)**2+(by-ay)**2+1e-6; t=((xx-ax)*(bx-ax)+(yy-ay)*(by-ay))/L
                t=np.clip(t+(n-.5)*.75,0,1)
            else: t=np.clip((n-.5)*2.6+.5,0,1)
            K=K1*(1-t[...,None])+K2*t[...,None]
        else: K=K1
        s.T[y0:y1,x0:x1]*=np.exp(-D[...,None]*K)
    def line(s,P,w,dens=.9,a=.2,b=.3,wob=.8,gap=.05,free=False,white=False,closed=False):
        r=s.r; P=np.asarray(P,np.float64)*Z; w=w*Z*LW; wob=wob*Z*.85
        if closed: P=np.vstack([P,P[:max(2,len(P)//14)]])
        L=np.hypot(*np.diff(P,axis=0).T).sum(); n=max(5,int(L/3.2)); P=resample(P,n,False)
        k=max(4,int(L/26)+3); P=P+np.c_[np.interp(np.linspace(0,k,n),np.arange(k+1),r.normal(size=k+1)),np.interp(np.linspace(0,k,n),np.arange(k+1),r.normal(size=k+1))]*wob
        u=np.linspace(0,1,n); pr=np.minimum(1,u/max(a,1e-3))*np.minimum(1,(1-u)/max(b,1e-3)); pr=.22+.78*np.clip(pr,0,1)**.7
        kk=max(4,int(L/40)+3); pr*=np.clip(1+np.interp(np.linspace(0,kk,n),np.arange(kk+1),r.normal(size=kk+1))*.26,.35,1.7); hw=w*.5*pr
        segs=[(0,n)]
        if gap and L>30 and r.random()<gap*6:
            c=int(r.uniform(.2,.85)*n); g=max(1,int(r.uniform(2,8)/3.2)); segs=[(0,c),(c+g,n)]
        x0,y0,x1,y1=s.roi(P,int(w+3)); 
        if x1-x0<2 or y1-y0<2: return
        t=np.zeros((y1-y0,x1-x0),np.uint8)
        for i,j in segs:
            if j-i<3: continue
            Q=P[i:j]; d=np.gradient(Q,axis=0); m=np.hypot(d[:,0],d[:,1])+1e-6; N=np.c_[-d[:,1]/m,d[:,0]/m]*hw[i:j,None]
            fill(t,np.vstack([Q+N,(Q-N)[::-1]]),x0,y0)
        m=t.astype(np.float32)/255.*dens
        if not free: m*=(1-s.occ[y0:y1,x0:x1])
        A=s.white if white else s.ink; A[y0:y1,x0:x1]=1-(1-A[y0:y1,x0:x1])*(1-m)
    def block(s,P,grow=1.2):   # reserve a finished shape so later (behind) shapes are painted around it
        P=np.asarray(P)*Z; grow*=Z; x0,y0,x1,y1=s.roi(P,int(8+grow)); 
        if x1-x0<2 or y1-y0<2: return
        t=np.zeros((y1-y0,x1-x0),np.uint8); fill(t,P,x0,y0)
        if grow>0: t=cv2.dilate(t,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(int(grow*2)+1,)*2))
        s.occ[y0:y1,x0:x1]=np.maximum(s.occ[y0:y1,x0:x1],t.astype(np.float32)/255.)
    def render(s,ink='#3B2A20',paper='#FBF6EA'):
        g=F.grain[:s.h,:s.w]; pap=hexc(paper)/255.*(1+(g[...,None]-.5)*.05)*(1+(F.lo[:s.h,:s.w,None]-.5)*.018)
        out=pap*s.T; a=(s.ink*np.clip(.55+.8*g,0,1.05))[...,None]; out=out*np.exp(-a*absorb(ink)*1.0)
        wa=(s.white*.9)[...,None]; out=out*(1-wa)+np.array([1,.985,.93],np.float32)*wa
        return np.clip(out,0,1)
def curve(a,c,b,n=30):
    t=np.linspace(0,1,n)[:,None]; a,c,b=map(np.asarray,(a,c,b)); return (1-t)**2*a+2*(1-t)*t*c+t*t*b
def ribbon(P,wf):
    d=np.gradient(P,axis=0); m=np.hypot(d[:,0],d[:,1])+1e-6; N=np.c_[-d[:,1]/m,d[:,0]/m]; w=np.array([wf(t) for t in np.linspace(0,1,len(P))])[:,None]; return P+N*w,P-N*w
def along(P,t):
    m=(len(P)-1)*min(max(t,0),1); i=min(len(P)-2,int(m)); f=m-i; p=P[i]*(1-f)+P[i+1]*f; d=P[i+1]-P[i]; return p,math.atan2(d[1],d[0])
