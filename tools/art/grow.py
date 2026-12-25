# limbs that grow towards the light: space colonisation, then a pipe model for thickness (many fine twigs, a firm trunk)
from trees import *
from scipy.spatial import cKDTree
def grow(seeds,targets,r,step=13.,kill=40.,infl=420.,inertia=.62,wig=.30,maxit=400):
    """seeds: list of (points, index of the node they leave from or None). Returns node positions and parents."""
    P=[]; par=[]; dr=[]; tips=[]; start=[]
    for pts,fro in seeds:
        q=resample(smoothpoly(pts,60,False),max(3,int(np.hypot(*np.diff(np.asarray(pts,float),axis=0).T).sum()/step)),False); last=None
        if fro is not None: d=[np.hypot(*(p-q[0])) for p in P]; last=int(np.argmin(d)); q=q[1:]
        for p in q: d=(p-P[last]) if last is not None else np.array([0,-1.]); P.append(np.array(p,float)); par.append(-1 if last is None else last); dr.append(d/(np.hypot(*d)+1e-6)); last=len(P)-1
        start.append(last)
    n0=len(P); A=np.asarray(targets,float); live=np.ones(len(A),bool); block=set(range(0,0)); ph=r.uniform(0,6.28,4000)
    for it in range(maxit):
        if not live.any(): break
        T=cKDTree(np.array(P)); ds,ix=T.query(A[live]); idx=np.where(live)[0]; ok=ds<infl; 
        if not ok.any(): break
        S={}
        for k,i in zip(idx[ok],ix[ok]): S.setdefault(int(i),[]).append(A[k]-P[int(i)])
        new=0
        for i,v in S.items():
            u=sum(x/(np.hypot(*x)+1e-6) for x in v); L=np.hypot(*u)
            if L<1e-3: u=v[0]
            u=u/(np.hypot(*u)+1e-6); q=u*(1-inertia)+dr[i]*inertia; t=ph[i%4000]*.0+it*.55+ph[start_of(par,i)%4000]; q+=np.array([-q[1],q[0]])*wig*math.sin(t); q/=np.hypot(*q)+1e-6; z=P[i]+q*step
            if T.query(z)[0]<step*.42: q=u+r.normal(size=2)*.5; q/=np.hypot(*q); z=P[i]+q*step
            P.append(z); par.append(i); dr.append(q); new+=1
        T=cKDTree(np.array(P)); ds,_=T.query(A); live&=ds>kill
        if not new: break
    return np.array(P),np.array(par),n0
def start_of(par,i,_c={}):
    k=0
    while par[i]>=0 and k<14: i=par[i]; k+=1
    return i
def limbs_of(P,par,tip=3.2,trunk=58.,ex=2.,minlen=3,taper=.0):
    n=len(P); ch=[[] for _ in range(n)]
    for i,p in enumerate(par):
        if p>=0: ch[p].append(i)
    m=np.zeros(n)          # number of tips carried, counted from the ends
    for i in range(n-1,-1,-1): m[i]=1. if not ch[i] else sum(m[c] for c in ch[i])
    M=m[0]; k=math.log(trunk/tip)/math.log(M) if M>1 else 1.; R=tip*m**k; dep=np.zeros(n)
    for i in range(n-1,-1,-1): dep[i]=0 if not ch[i] else 1+max(dep[c] for c in ch[i])
    R=R*(1+taper*np.minimum(1,dep/40.)); out=[]; stack=[(0,None)]
    while stack:
        i,f=stack.pop(); c=[i] if f is None else [f,i]
        while ch[i]:
            j=max(ch[i],key=lambda q:(m[q],dep[q])); [stack.append((q,i)) for q in ch[i] if q!=j]; i=j; c.append(i)
        if len(c)<minlen: continue
        Q=P[c].copy(); W=R[c].copy(); 
        if f is not None: W[0]=min(W[0],W[1]*1.35)
        for _ in range(3): Q[1:-1]=.25*Q[:-2]+.5*Q[1:-1]+.25*Q[2:]; W[1:-1]=.25*W[:-2]+.5*W[1:-1]+.25*W[2:]
        for _ in range(6): W[1:-1]=.25*W[:-2]+.5*W[1:-1]+.25*W[2:]
        k=max(8,len(c)*3); S0=resample(smoothpoly(Q,k*2,False),k,False); out.append((S0,np.interp(np.linspace(0,1,k),np.linspace(0,1,len(W)),W)))
    ends=[(P[i],math.atan2(*(P[i]-P[par[i]])[::-1])) for i in range(n) if not ch[i] and par[i]>=0]
    return out,ends
