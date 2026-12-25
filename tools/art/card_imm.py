import sys, time
from wc import *; import wc, plant_imm as pi
def glaze(S,P,c1,c2=None,dens=.4,edge=.5,axis=None,fade=0.,bloom=0,keep=.90,seed=0,jit=7,soft=1.0,gr=.62):
    """one transparent layer of colour over whatever is already on the sheet"""
    r=np.random.default_rng(seed); z=wc.Z; P=smoothpoly(P,150)*1.0; x0,y0,x1,y1=S.roi(P*z,int(60*z)); h,w=y1-y0,x1-x0; M=np.zeros((h,w),np.float32)
    for i in range(3):
        Q=resample(P,420); Q=deform(Q,jit*(.6+.5*i),r,k=11); Q=deform(Q,1.9,r,k=90); t=np.zeros((h,w),np.uint8); fill(t,Q*z,x0,y0); M+=t.astype(np.float32)/255./3
    M=cv2.GaussianBlur(M,(0,0),soft*z); small=cv2.resize(M,(w//6+1,h//6+1),interpolation=cv2.INTER_AREA); lo=cv2.resize(cv2.GaussianBlur(small,(0,0),3.0*z),(w,h),interpolation=cv2.INTER_LINEAR); E=np.clip(M-lo,0,1); E2=np.clip(M-cv2.GaussianBlur(M,(0,0),2.4*z),0,1)
    yy,xx=np.mgrid[0:h,0:w].astype(np.float32); fl=[(slice(None),slice(None)),(slice(None,None,-1),slice(None)),(slice(None),slice(None,None,-1)),(slice(None,None,-1),slice(None,None,-1))]; pick=lambda A:A[int(r.integers(len(A)))][fl[int(r.integers(4))]][int(0):h,int(0):w]; n=pick(F.los); m=pick(F.mids); g=F.grain[y0:y1,x0:x1]
    D=M*(.50+.62*n+.38*m)*(1+gr*(g-.5))+edge*(E*.75+E2*.55)
    if axis is not None:
        a,b=np.asarray(axis,float)*z; L=((b-a)**2).sum(); t=np.clip(((xx+x0-a[0])*(b[0]-a[0])+(yy+y0-a[1])*(b[1]-a[1]))/L,0,1)
    else: t=np.clip((n-.5)*2.4+.5,0,1)
    if fade: D=D*(1-fade*np.clip(t+(m-.5)*.35,0,1))
    for _ in range(bloom):      # where a wet drop pushed the pigment outward
        px,py=P[int(r.integers(len(P)))]*z*.55+P.mean(0)*z*.45; R=r.uniform(45,125)*z; dd=np.hypot(xx+x0-px,yy+y0-py)+(m-.5)*R*.75+(n-.5)*R*.5; D=D*(1-.42*np.clip((R-dd)/(R*.35),0,1))+M*.42*np.exp(-((dd-R)/(5.5*z))**2)*(.4+n)
    occ=S.occ[y0:y1,x0:x1]; D=dens*D*(1-keep*occ); K1=absorb(c1); K=K1 if c2 is None else K1*(1-t[...,None])+absorb(c2)*t[...,None]
    S.T[y0:y1,x0:x1]*=np.exp(-D[...,None]*K)
def background(S):
    HON,APR,ROS,SAG,MAU,HAY,SKY,OLI='#F5C95F','#F4AE82','#E9A9A6','#B4C792','#BFA6C6','#E3BD6C','#AFC8CC','#8C9158'
    G=lambda P,*a,**k:glaze(S,P,*a,**k)
    G([(-80,-80),(600,-90),(1290,-80),(1290,900),(1290,2090),(500,2090),(-90,2090),(-90,900)],'#F8E3B0','#F6D9BE',.42,edge=.1,axis=((200,0),(1000,1900)),bloom=2,seed=1,jit=2)
    G([(446-330,560),(446-240,330),(446,232),(446+250,330),(446+332,560),(446+240,800),(446,892),(446-236,800)],'#FBD98A','#F7C27A',.62,edge=.9,axis=((446,260),(446,900)),bloom=1,seed=2,jit=4)
    G([(-90,700),(180,470),(560,640),(900,980),(1080,1420),(700,1500),(260,1330),(-90,1290)],HON,APR,.46,edge=.8,axis=((-60,700),(1000,1450)),bloom=2,seed=3)
    G([(640,420),(980,560),(1290,500),(1290,1240),(1010,1380),(720,1130),(560,800)],ROS,MAU,.40,edge=.85,axis=((600,500),(1250,1250)),bloom=2,seed=4)
    G([(-90,-90),(420,-90),(330,240),(150,520),(-90,640)],APR,ROS,.34,edge=.8,axis=((0,0),(200,600)),bloom=1,seed=5)
    G([(700,-90),(1290,-90),(1290,330),(1090,250),(860,120)],SAG,SKY,.30,edge=.8,axis=((760,0),(1250,250)),bloom=1,seed=6)
    G([(-90,1080),(240,1180),(520,1420),(820,1500),(1290,1330),(1290,2090),(-90,2090)],SAG,HAY,.50,edge=.9,axis=((200,1150),(700,2000)),fade=.35,bloom=2,seed=7)
    G([(300,980),(620,1100),(930,1010),(1290,1130),(1290,1620),(900,1560),(560,1640),(240,1400)],MAU,ROS,.30,edge=.8,axis=((350,1000),(1100,1600)),bloom=1,seed=8)
    G([(-90,1420),(200,1360),(460,1560),(760,1610),(1010,1540),(1290,1600),(1290,2090),(-90,2090)],HAY,OLI,.40,edge=.9,axis=((300,1400),(900,2080)),fade=.45,bloom=0,seed=9)
    G([(-90,1640),(260,1600),(620,1700),(1000,1650),(1290,1710),(1290,2090),(-90,2090)],APR,HON,.30,edge=.8,axis=((0,1600),(1100,2050)),fade=.5,bloom=0,seed=10)
    G([(820,640),(1130,760),(1020,1080),(800,1180),(690,900)],HON,SAG,.26,edge=.9,axis=((800,650),(900,1150)),bloom=1,seed=11)
    G([(60,820),(330,900),(380,1180),(160,1330),(-60,1130)],ROS,MAU,.30,edge=.9,axis=((60,820),(200,1300)),bloom=0,seed=12)
def seal(S,x,y,w,h):
    r=np.random.default_rng(3); P=resample([(x,y),(x+w,y),(x+w,y+h),(x,y+h)],80); P=deform(P,1.6,r,k=26); S.occ[:]=0; S.wash(P,'#D9553A','#CC432E',.98,edge=.5,jit=.8,free=True)
if __name__=='__main__':
    t=time.time(); S=pi.draw(); keep=S.occ.copy()
    M=np.float32([[1,0,1.4],[0,1,-1.2]]); S.occ=cv2.GaussianBlur(cv2.warpAffine(keep,M,(S.w,S.h)),(0,0),.8)   # paint lands a hair off the line, as a brush does
    background(S)
    b=54; P=resample([(b,b),(1200-b,b),(1200-b,2000-b),(b,2000-b)],400); S.occ=cv2.dilate(keep,np.ones((9,9),np.uint8)); 
    for i in range(4):
        q=[(b,b),(1200-b,b),(1200-b,2000-b),(b,2000-b)]; A,B=np.array(q[i],float),np.array(q[(i+1)%4],float); u=(B-A)/np.hypot(*(B-A)); n=np.array([-u[1],u[0]]); t_=np.linspace(0,1,90); wv=np.random.default_rng(20+i); sm=np.interp(t_,np.linspace(0,1,9),wv.normal(size=9)*2.2); S.line(np.linspace(A-u*6,B+u*9,90)+n*sm[:,None],2.7,.60,.01,.01,wob=.35,gap=.0)
    seal(S,846,560,60,60); im=S.render(); cv2.imwrite('paint_imm.png',(im[...,::-1]*255).astype(np.uint8)); print('painted',round(time.time()-t,1),'s')
