import time
from wc import *; import wc; from card_imm import glaze
CX,CY,SY=600,1000,1.30
def petal(th,R,w,r0=46):
    R=R*(1+.34*math.cos(th)**2); X=np.array([0,.36,.74,.97,.99,.76,.40,.15,0]); Y=np.array([0,.12,.27,.44,.58,.76,.90,.972,1.02]); pts=[(x*w,-(r0+(R-r0)*y)) for x,y in zip(X,Y)]+[(-x*w,-(r0+(R-r0)*y)) for x,y in list(zip(X,Y))[-2:0:-1]]
    c,s=math.cos(th),math.sin(th); return np.array([(CX+x*c-y*s,CY+x*s+y*c) for x,y in pts])
def sprig(S,p,a,L,r):
    p=np.array(p,float); u=np.array([math.cos(a),math.sin(a)]); v=np.array([-u[1],u[0]]); P=curve(p,p+u*L*.5+v*L*.10,p+u*L,20); S.line(P,2.2,.8,.05,.3,wob=.7,gap=0,white=True)
    for i,t in enumerate(np.linspace(.18,.92,7)):
        q=1 if i%2 else -1; b,h=along(P,t); g=h+q*r.uniform(.6,.95); l=L*r.uniform(.17,.25)*(1.1-.4*t); A,B=ribbon(curve(b,b+np.array([math.cos(g),math.sin(g)])*l*.5+v*q*3,b+np.array([math.cos(g+q*.15),math.sin(g+q*.15)])*l,12),lambda x:l*.15*math.sin(math.pi*min(1,x*.95+.05))**.8); S.line(np.vstack([A,B[::-1]]),1.8,.8,.05,.1,wob=.35,gap=.04,white=True,closed=True)
    b,h=along(P,1); S.line(np.vstack([b+[math.cos(x)*5,math.sin(x)*5] for x in np.linspace(0,6.2,12)]),2,.8,0,0,wob=.3,gap=0,white=True)
def draw():
    S=Sheet(seed=5); r=S.r; z=wc.Z
    HON,APR,ROS,MAU,SKY,SAG,PCH='#F3C152','#F09F6E','#E5979A','#B093C4','#93BFC6','#A9C27F','#F6B98F'
    outer=[HON,ROS,APR,MAU,HON,ROS,APR,MAU]; inner=[SAG,PCH,SKY,HON,SAG,PCH,SKY,HON]; polys=[]
    for k in range(8):
        P=petal(k*math.pi/4,430,158 if k%2==0 else 146); polys.append(P); glaze(S,P,outer[k],outer[(k+1)%8],.74,edge=.9,axis=(P[8],P[0]),seed=30+k,jit=4)
    for k in range(8):
        P=petal(k*math.pi/4+math.pi/8,318,108); polys.append(P); glaze(S,P,inner[k],None,.60,edge=.9,seed=50+k,jit=3)
    for k in range(8):
        P=petal(k*math.pi/4,196,62); glaze(S,P,[ROS,HON][k%2],None,.46,edge=.9,seed=70+k,jit=2)
    m=np.zeros((S.h,S.w),np.uint8)
    for P in polys: fill(m,smoothpoly(P,150)*z,0,0)
    cv2.circle(m,(int(CX*z),int(CY*z)),int(60*z),255,-1,cv2.LINE_AA); S.occ=cv2.GaussianBlur(m,(0,0),1.1).astype(np.float32)/255.
    G=lambda P,*a,**k:glaze(S,P,*a,keep=.94,gr=.40,**k); full=[(-90,-90),(600,-95),(1290,-90),(1290,1000),(1290,2090),(600,2095),(-90,2090),(-90,1000)]
    G(full,'#93CDBE','#A8B3E2',1.12,edge=.1,axis=((150,0),(1050,2000)),seed=90,jit=2)
    G([(-90,-90),(760,-90),(560,330),(160,640),(-90,800)],'#86BDBE','#9CC9D8',.62,edge=.8,axis=((0,0),(420,620)),seed=91); G([(1290,2090),(440,2090),(640,1670),(1040,1360),(1290,1200)],'#A79FDB','#9CC0DC',.60,edge=.8,axis=((1200,2000),(780,1380)),seed=92)
    G([(1290,-90),(1290,700),(1010,560),(800,230),(620,-90)],'#A6D0A2','#8FCBBE',.60,edge=.8,axis=((1200,0),(900,560)),seed=93); G([(-90,2090),(-90,1300),(190,1440),(400,1770),(580,2090)],'#A6D0A2','#8FCBBE',.60,edge=.8,axis=((0,2000),(300,1440)),seed=94)
    G([(-90,560),(180,700),(260,1000),(170,1290),(-90,1440)],'#A9ACDF',None,.50,edge=.8,seed=95); G([(1290,1440),(1020,1300),(940,1000),(1030,710),(1290,560)],'#A9ACDF',None,.50,edge=.8,seed=96)
    S.occ[:]=0; W_=dict(white=True)
    for k in range(8):      # white pen: veins and dots, each drawn freehand
        for th,R,n in((k*math.pi/4,432,3),(k*math.pi/4+math.pi/8,300,2)):
            c,s=math.cos(th),math.sin(th); R=R*(1+.34*c*c); T=lambda x,y:(CX+x*c-y*s,CY+x*s+y*c)
            S.line(np.array([T(0,-R*u) for u in np.linspace(.46,.90,12)]),1.7,.75,.2,.5,wob=.9,gap=0,**W_)
            for q in(-1,1):
                for j in range(n): u0=.52+.12*j; S.line(np.array([T(q*R*.13*t*(1-.15*j),-R*(u0+.10*t)) for t in np.linspace(0,1,8)]),1.3,.62,.1,.6,wob=.5,gap=0,**W_)
        th=k*math.pi/4+math.pi/8; Q=388*(1+.30*math.cos(th)**2); p=np.array([CX+math.sin(th)*Q,CY-math.cos(th)*Q]); S.line(np.vstack([p+[math.cos(x)*4.4,math.sin(x)*4.4] for x in np.linspace(0,6.2,10)]),4.2,.8,0,0,wob=.2,gap=0,**W_)
    d=np.array([(CX,CY-74),(CX+15,CY-36),(CX+37,CY+6),(CX+30,CY+44),(CX,CY+60),(CX-30,CY+44),(CX-37,CY+6),(CX-15,CY-36)]); D=smoothpoly(d,80); S.wash(D,'#E9A93A','#C46F22',1.15,edge=.8,axis=((CX,CY-70),(CX,CY+60)),free=True); S.line(D,2.6,.85,.05,.05,wob=.5,closed=True,gap=0); S.line(curve((CX-20,CY+14),(CX-19,CY+34),(CX-4,CY+42),10),3.4,.95,.2,.4,wob=.2,gap=0,**W_)
    for x,y,a in((112,112,.86),(1088,112,math.pi-.86),(1088,1888,math.pi+.86),(112,1888,-.86)): sprig(S,(x,y),a,215,r)
    for b,wd,al in((54,2.7,.80),(72,1.5,.55)):
        q=[(b,b),(1200-b,b),(1200-b,2000-b),(b,2000-b)]
        for i in range(4):
            A,B=np.array(q[i],float),np.array(q[(i+1)%4],float); u=(B-A)/np.hypot(*(B-A)); n=np.array([-u[1],u[0]]); t_=np.linspace(0,1,90); sm=np.interp(t_,np.linspace(0,1,9),np.random.default_rng(40+i+b).normal(size=9)*2.); S.line(np.linspace(A-u*5,B+u*7,90)+n*sm[:,None],wd,al,.01,.01,wob=.35,gap=0,**W_)
    return S
if __name__=='__main__':
    t=time.time(); S=draw(); a=(S.render()[...,::-1]*255).astype(np.uint8); a=cv2.resize(a,(1200,2000),interpolation=cv2.INTER_AREA); cv2.imwrite('back.png',a); cv2.imwrite('out/牌背示範.jpg',a,[cv2.IMWRITE_JPEG_QUALITY,93]); cv2.imwrite('bs.png',cv2.resize(a,(600,1000),interpolation=cv2.INTER_AREA)); print(round(time.time()-t,1),'s')
