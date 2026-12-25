# shared botanical parts, all freehand: broad leaves, five-petal flowers, fruit, twigs, needles, stamens
from wc import *; import wc
from plant_imm import bract, paint_bract, blob, stalk, hairs, pk, SAGE, GRN, BRN, STRAW, GOLD, DEEP
CIT=(['#A9C878','#93B963','#7FA955'],['#C6DB95','#B4CF7F'],['#4F7F45','#5E8C49','#467248'])
GLO=(['#8FB582','#7BA672','#9CBE88'],['#B9D3A4','#A9C894'],['#45704F','#3F6A4C','#557F55'])
OLV=(['#A8B586','#98A877','#B5BF92'],['#C9D0A6','#BCC596'],['#64774E','#5B6E4B','#73835A'])
BLU=(['#A9C6BC','#97B8B0','#B7D0C2'],['#CFE0D2','#C2D7CB'],['#5F8A86','#6E9790','#547F80'])
def broad(S,c,a,L,w,r,pal=CIT,curl=.10,serr=0,veins=7,wide=None,tip=.75,base=.10,net=False,dens=.95,lw=1.9,fold=None,edge_wave=0.):
    """a leaf with body: two unequal halves, side veins, an unpainted glint"""
    c=np.asarray(c,float); u=np.array([math.cos(a),math.sin(a)]); v=np.array([-u[1],u[0]]); n=34
    P=curve(c,c+u*L*.5+v*curl*L,c+u*L+v*curl*L*r.uniform(-.25,.55),n); k=wide or r.uniform(.36,.52); hw=w*.5*r.uniform(.93,1.07)
    def wf(t): return hw*((base+(1-base)*math.sin(math.pi/2*(t/k)**.85)) if t<k else max(0,math.cos(math.pi/2*((t-k)/(1-k))**1.12))**tip)
    asym=r.uniform(-.10,.10); A,_=ribbon(P,lambda t:wf(t)*(1+asym)); _,B=ribbon(P,lambda t:wf(t)*(1-asym))
    if edge_wave:
        ph=r.uniform(0,6); q=np.sin(np.linspace(0,r.uniform(14,20),n)+ph)[:,None]*edge_wave*w; d=np.gradient(P,axis=0); m=np.hypot(d[:,0],d[:,1])[:,None]+1e-6; N=np.c_[-d[:,1],d[:,0]]/m; e=np.sin(np.linspace(0,math.pi,n))[:,None]; A=A+N*q*e; B=B-N*np.roll(q,3)*e
    if serr:
        def teeth(E,sg):
            Q=resample(E,serr*6,False); d=np.gradient(Q,axis=0); m=np.hypot(d[:,0],d[:,1])[:,None]+1e-6; N=np.c_[-d[:,1],d[:,0]]/m*sg; i=np.arange(len(Q)); saw=((i%6)/5.)**1.3; env=np.sin(np.linspace(0,math.pi,len(Q)))**.5; return Q+N*(saw*env*w*r.uniform(.050,.075)*(1+.35*np.repeat(r.normal(size=serr),6)))[:,None]
        A,B=teeth(A,1),teeth(B,-1)
    G=np.vstack([A,B[::-1]]); lite,tipc,dark=pal; gl=S.occ is not None
    S.wash(np.vstack([A,P[::-1]]),pk(r,lite),pk(r,tipc),dens*r.uniform(.72,1.05),edge=r.uniform(.5,.9),jit=1.3,axis=(P[0],P[-1]),off=r.normal(size=2)*.9)
    S.wash(np.vstack([B,P[::-1]]),pk(r,lite),pk(r,lite+tipc),dens*r.uniform(.85,1.2),edge=r.uniform(.5,.9),jit=1.3,axis=(P[0],P[-1]),off=r.normal(size=2)*.9)
    hs=B if r.random()<.72 else A; S.wash(np.vstack([hs,P[::-1]]),pk(r,dark),None,r.uniform(.42,.78),edge=.4,jit=1.4,soft=1.6)
    q0=r.uniform(.05,.35); i0,i1=int(q0*n),int(min(1,q0+r.uniform(.35,.6))*n); mid=(P[i0:i1]*.45+ (resample(A,n,False)[i0:i1])*.55)
    if len(mid)>4: S.wash(np.vstack([P[i0:i1],mid[::-1]]),pk(r,dark),None,r.uniform(.10,.28),edge=.2,jit=1.2,soft=2.2)
    ra,rb=resample(A,n,False),resample(B,n,False)
    for i in range(veins):       # side veins curve toward the tip and stop short of the edge
        for E in(ra,rb):
            if r.random()<.10: continue
            t=(i+.7+r.uniform(-.18,.18))/(veins+.8); p,h=along(P,t); j=min(n-1,int((t+r.uniform(.14,.22))*n)); e=E[j]; q=p+(e-p)*r.uniform(.74,.95); m=(p+q)/2+u*L*.012; S.line(curve(p,m,q,9),lw*.52,r.uniform(.32,.62),.05,.55,wob=.6,gap=.05)
            if net and r.random()<.75:
                z=p+(e-p)*r.uniform(.35,.6); S.line(curve(z,z+u*L*.03+r.normal(size=2)*2,z+u*L*r.uniform(.05,.08)+(e-p)*.08,6),lw*.36,r.uniform(.25,.42),.1,.6,wob=.5,gap=0)
    S.line(P[:int(n*r.uniform(.88,.98))],lw*.95,r.uniform(.6,.85),.03,.45,wob=.7,gap=.05); S.line(A,lw*r.uniform(.7,1.1),r.uniform(.6,.88),.05,.14,wob=.8 if not serr else .2,gap=.08); S.line(B,lw*r.uniform(.95,1.35),r.uniform(.7,.95),.05,.14,wob=.8 if not serr else .2,gap=.06)
    S.block(G,1.); return P
def winged(S,c,a,L,w,r,pal=CIT,curl=.1,**k):   # citrus leaf: a small wing sits below the blade
    z=r.random(); L=L*r.uniform(.80,1.12); w=w*(r.uniform(.46,.62) if z<.20 else r.uniform(.84,1.12)); curl=curl*(r.uniform(1.6,2.6) if z<.20 or z>.88 else r.uniform(.6,1.3)); k.setdefault('tip',r.uniform(.6,1.05)); k.setdefault('edge_wave',r.uniform(0,.035))
    c=np.asarray(c,float); u=np.array([math.cos(a),math.sin(a)]); l=L*r.uniform(.13,.18); broad(S,c+u*l,a,L-l,w,r,pal,curl,veins=k.pop('veins',7),**k); broad(S,c,a+r.normal()*.05,l*1.05,w*r.uniform(.26,.36),r,pal,0,veins=0,wide=.68,tip=.5,lw=1.6)
def flower5(S,c,s,rot,sq,r,petal,shade,n=5,wide=.62,lmin=.92,lmax=1.10,heart='star',hc=('#F2C64A','#D9912A'),blunt=.5,start=.12,gapw=0.,anth='#D98E22',nst=16,stl=.42,ink=1.9,vein=.6,cup=0.):
    """petals spread from the middle; sq is foreshortening, rot the way it tips"""
    c=np.asarray(c,float); ca,sa=math.cos(rot),math.sin(rot); M=lambda x,y:c+[x*ca-y*sq*sa,x*sa+y*sq*ca]; up=np.array([sa,-ca])*cup*s
    if heart=='star':         # a tuft of stamens
        o=blob(c+up*.3,s*.10,r,sq,rot,.25,20)
        for _ in range(nst):
            t=r.uniform(0,6.28); l=s*stl*r.uniform(.55,1.05); p=M(l*math.cos(t),l*math.sin(t))+up; q=M(l*.5*math.cos(t+.2),l*.5*math.sin(t+.2))+up*.6; d=blob(p,s*r.uniform(.028,.045),r,1,0,.3,10); S.wash(d,anth,None,1.3,edge=.4,jit=.3,soft=.4); S.line(d,1.1,.7,.1,.1,wob=.1,closed=True,gap=0); S.block(d,.3); S.line(curve(c,q,p,8),1.1,r.uniform(.45,.75),.1,.1,wob=.3,gap=0)
        S.wash(o,hc[0],hc[1],1.,edge=.6,jit=.6); S.line(o,1.5,.7,.1,.1,wob=.3,closed=True,gap=0); S.block(o,.5)
    elif heart=='cup':        # manuka: a dark dish ringed with stamens
        o=blob(c,s*.27,r,sq,rot,.06,30); S.wash(o,hc[0],hc[1],1.25,edge=.9,jit=.8,axis=(c+[-s*.2,-s*.2],c+[s*.25,s*.2])); S.wash(blob(c+[s*.02,s*.03],s*.13,r,sq,rot,.15,20),'#6E1F33',None,.7,edge=.2,soft=1.2,jit=.6); S.line(o,1.7,.8,.1,.1,wob=.35,closed=True,gap=0); z=blob(c,s*.045,r,1,0,.2,9); S.line(z,1.4,.8,0,0,wob=.1,closed=True,gap=0); S.block(o,.6)
        for i in range(nst):
            t=6.283*i/nst+r.normal()*.12; l0,l1=s*.26,s*r.uniform(.38,.52); p=M(l1*math.cos(t),l1*math.sin(t)); d=blob(p,s*.035,r,1,0,.3,9); S.wash(d,anth,None,1.4,edge=.3,jit=.2,soft=.3); S.block(d,.2); S.line(np.array([M(l0*math.cos(t),l0*math.sin(t)),p]),1.05,r.uniform(.5,.8),.05,.1,wob=.25,gap=0)
    elif heart=='eye':
        o=blob(c,s*.16,r,sq,rot,.12,22); S.wash(o,hc[0],hc[1],1.2,edge=.6,jit=.6); S.line(o,1.3,.6,.1,.1,wob=.3,closed=True,gap=.05); S.block(o,.4)
    idx=list(range(n)); r.shuffle(idx); th0=r.uniform(0,6.28)
    for i in idx:
        t=th0+6.283*i/n+r.normal()*.10; vx,vy=math.cos(t),math.sin(t)*sq; m=math.hypot(vx,vy); a=math.atan2(vy,vx)+rot; b=M(s*start*math.cos(t),s*start*math.sin(t)); paint_bract(S,b,a+r.normal()*.05,s*r.uniform(lmin,lmax)*(.35+.65*m),s*wide*2*r.uniform(.88,1.10)*(.72+.28*(1-abs(math.sin(t))*(1-sq))),r,pk(r,shade),pk(r,petal),.78,curl=r.normal()*.07,lw=ink,vein=vein,blunt=blunt,shade=pk(r,shade))
def fruit(S,c,R,r,cols,dark,rim,sx=1.,nub=.0,tilt=0.,spots=70,leafcap=True,stem=None):
    """round fruit with oil-gland dots, soft shadow, a glint of bare paper"""
    c=np.asarray(c,float); t=np.linspace(0,2*math.pi,72,endpoint=False); k=1+smooth1d(72,8,r)*.018; X=np.cos(t)*R*sx*k; Y=np.sin(t)*R*k; Y=Y+np.where(Y>0,nub*R*np.exp(-(X/(R*.22))**2),0); Y=Y+np.where(Y<0,.05*R*np.exp(-(X/(R*.35))**2),0); ca,sa=math.cos(tilt),math.sin(tilt); G=np.c_[c[0]+X*ca-Y*sa,c[1]+X*sa+Y*ca]
    gl=blob(c+[-R*.36,-R*.42],R*.15,r,1.5,.7,.25,30); old=S.occ.copy(); x0,y0,x1,y1=S.roi(G*wc.Z,60); t0=np.zeros((y1-y0,x1-x0),np.uint8); fill(t0,G*wc.Z,x0,y0); inside=t0.astype(np.float32)/255.; t0[:]=0; fill(t0,gl*wc.Z,x0,y0); shine=cv2.GaussianBlur(t0,(0,0),3.2*wc.Z).astype(np.float32)/255.; S.occ[y0:y1,x0:x1]=np.maximum(old[y0:y1,x0:x1],np.maximum(1-inside,shine*.92)); 
    S.wash(G,cols[0],cols[1],.95,edge=.75,jit=2.0,axis=(c+[-R*.7,-R*.8],c+[R*.7,R*.8]))
    S.wash(blob(c+[R*.26,R*.24],R*.76,r,1.,.3,.07),cols[2],None,.48,edge=.15,jit=3,soft=9.); S.wash(blob(c+[R*.46,R*.36],R*.50,r,1.05,.6,.12),dark,None,.42,edge=.1,jit=3,soft=10.); S.occ=old
    for _ in range(spots):
        a,m=r.uniform(0,6.28),math.sqrt(r.uniform(.0,.86)); x,y=m*math.cos(a),m*math.sin(a); p=c+np.array([x*R*sx,y*R]); 
        if math.hypot(x+.36,y+.42)<.24: continue
        z=R*r.uniform(.012,.022); q=np.linspace(0,r.uniform(2.6,5.4),6)+r.uniform(0,6); S.line(np.c_[p[0]+np.cos(q)*z,p[1]+np.sin(q)*z],1.05,r.uniform(.28,.62)*(1 if x+y>-.2 else .7),.1,.2,wob=.1,gap=0)
    for _ in range(15):          # short hatching on the shadow side
        a=r.uniform(-.25,1.35); m=r.uniform(.80,.95); a2=a+r.uniform(.10,.24); q=np.linspace(a,a2,6); S.line(np.c_[c[0]+np.cos(q)*R*sx*m,c[1]+np.sin(q)*R*m],1.2,r.uniform(.25,.5),.3,.4,wob=.4,gap=0)
    S.line(G,2.3,.86,.02,.02,wob=.7,closed=True,gap=.05); S.block(G,1.)
    return G
def calyx(S,p,R,a,r,pal=CIT):
    for i in range(5): t=a+(i-2)*.62+r.normal()*.08; paint_bract(S,p,t,R*r.uniform(.17,.23),R*.15,r,pk(r,pal[0]),pk(r,pal[2]),1.,lw=1.5,vein=.2,blunt=.6)
def twig(S,P,w0,w1,r,bark=False,cols=None):
    cols=cols or (['#A98B5E','#97794E','#B89A6C'] if bark else ['#A5B878','#93A868','#B3BF84']); A,B=ribbon(P,lambda t:(w0+(w1-w0)*t)*.5*(1+.09*math.sin(t*13+w0)+.05*math.sin(t*31))); G=np.vstack([A,B[::-1]])
    S.wash(G,pk(r,cols),pk(r,cols),r.uniform(.9,1.15),edge=.6,jit=1.); S.wash(np.vstack([B,P[::-1]]),'#7A5F3E' if bark else '#6F8752',None,.62,edge=.3,jit=.9,soft=1.1)
    L=np.hypot(*np.diff(P,axis=0).T).sum()
    if bark:
        for _ in range(int(L*.13)):
            t=r.random(); p,a=along(P,t); o=r.uniform(-.75,.75)*(w0+(w1-w0)*t)*.5; l=r.uniform(6,22); q=p+np.array([-math.sin(a),math.cos(a)])*o; S.line(np.array([q,q+np.array([math.cos(a),math.sin(a)])*l*.5+r.normal(size=2)*.8,q+np.array([math.cos(a),math.sin(a)])*l]),1.2,r.uniform(.3,.65),.2,.4,wob=.5,gap=0)
    S.line(A,1.8*r.uniform(.8,1.1),r.uniform(.65,.9),.03,.06,wob=1.1,gap=.06); S.line(B,2.4*r.uniform(.9,1.2),r.uniform(.8,.95),.03,.06,wob=1.1,gap=.04); S.block(G,.9)
def oval(S,c,a,L,w,r,c1,c2,shade=None,lw=1.8,seams=2):   # closed buds and berries
    c=np.asarray(c,float); u=np.array([math.cos(a),math.sin(a)]); v=np.array([-u[1],u[0]]); t=np.linspace(0,2*math.pi,40,endpoint=False); G=c+u*(L*.5)+np.outer(np.cos(t)*L*.5,u)+np.outer(np.sin(t)*w*.5*(1-.16*np.cos(t)),v); G=deform(G,w*.03,r,k=6)
    S.wash(G,c1,c2,.9,edge=.8,jit=.9,axis=(c,c+u*L)); 
    if shade: S.wash(blob(c+u*L*.5+v*w*.17,w*.30,r,1.5,a,.15,24),shade,None,.45,edge=.1,soft=2.4,jit=1)
    for i in range(seams): o=r.uniform(-.5,.5)*w*.5; S.line(curve(c+u*L*.96,c+u*L*.55+v*o*1.7,c+u*L*r.uniform(.1,.3)+v*o,10),1.1,r.uniform(.4,.65),.1,.5,wob=.4,gap=0)
    S.line(G,lw,.82,.05,.05,wob=.35,closed=True,gap=.06); S.block(G,1.)

def budstalk(S,p,q,r,w=4.6,cols=None,bend=.16):
    """thin stalk from a bud's base p back to the twig at q"""
    p,q=np.asarray(p,float),np.asarray(q,float); d=q-p; m=(p+q)/2+np.array([-d[1],d[0]])*bend*r.choice([-1,1])*r.uniform(.5,1.2); twig(S,curve(q,m,p,16),w,w*.62,r,cols=cols)
