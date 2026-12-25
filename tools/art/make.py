import sys,time,importlib
from wc import *; import wc
from card_imm import glaze
def veils(S,pal,seed,sun=(446,560,330),lay=0):
    """layered transparent colour; pal = 8 hues: base, sun, warm, second, cool, corner, ground, deep"""
    r=np.random.default_rng(seed); j=lambda P,a=46:[(x+r.normal()*a,y+r.normal()*a) for x,y in P]; m=lambda P:[(1200-x,y) for x,y in P][::-1] if lay%2 else P; B,SU,WA,SE,CO,CR,GR,DE=pal; G=lambda P,*a,**k:glaze(S,P,*a,seed=int(r.integers(1e6)),**k); x,y,R=sun
    G([(-80,-80),(600,-90),(1290,-80),(1290,900),(1290,2090),(500,2090),(-90,2090),(-90,900)],B,WA,.34,edge=.1,axis=((200,-900),(1000,4200)),jit=2,bloom=1)
    G([(x+math.cos(a)*R*r.uniform(.97,1.03),y+math.sin(a)*R*r.uniform(.97,1.03)) for a in np.linspace(0,6.283,9)[:-1]],SU,WA,.58,edge=.9,axis=((x,y-R),(x,y+R)),jit=4,bloom=1)
    G(m(j([(-90,700),(180,470),(560,640),(900,980),(1080,1420),(700,1500),(260,1330),(-90,1290)])),WA,SE,.44,edge=.8,axis=((-60,700),(1000,1450)),bloom=2)
    G(j([(640,440),(980,590),(1290,540),(1290,1240),(1010,1380),(720,1130),(560,800)],36),SE,CO,.38,edge=.85,axis=((600,500),(1250,1250)),bloom=1)
    G(j([(-90,-90),(420,-90),(330,240),(150,520),(-90,640)]),SE,WA,.32,edge=.8,axis=((0,0),(200,600)),bloom=1)
    G(j([(700,-90),(1290,-90),(1290,330),(1090,250),(860,120)],34),CR,CO,.28,edge=.8,axis=((760,0),(1250,250)))
    G(m(j([(-90,1080),(240,1180),(520,1420),(820,1500),(1290,1330),(1290,2090),(-90,2090)])),GR,SU,.46,edge=.9,axis=((200,1150),(700,2000)),fade=.35,bloom=1)
    G(m(j([(300,980),(620,1100),(930,1010),(1290,1130),(1290,1620),(900,1560),(560,1640),(240,1400)])),CO,SE,.30,edge=.8,axis=((350,1000),(1100,1600)),bloom=1)
    G(m(j([(-90,1420),(200,1360),(460,1560),(760,1610),(1010,1540),(1290,1600),(1290,2090),(-90,2090)],30)),SU,DE,.36,edge=.9,axis=((300,1400),(900,2080)),fade=.45)
    G(j([(-90,1640),(260,1600),(620,1700),(1000,1650),(1290,1710),(1290,2090),(-90,2090)],24),WA,SU,.26,edge=.8,axis=((0,1600),(1100,2050)),fade=.5)
    G(j([(820,660),(1130,780),(1020,1080),(800,1180),(690,900)],40),SU,GR,.24,edge=.9,axis=((800,650),(900,1150)))
    G(m(j([(60,820),(330,900),(380,1180),(160,1330),(-60,1130)],40)),SE,CO,.28,edge=.9,axis=((60,820),(200,1300)))
def frame(S,keep):
    S.occ=keep; b=54; q=[(b,b),(1200-b,b),(1200-b,2000-b),(b,2000-b)]
    for i in range(4):
        A,B=np.array(q[i],float),np.array(q[(i+1)%4],float); u=(B-A)/np.hypot(*(B-A)); n=np.array([-u[1],u[0]]); t_=np.linspace(0,1,90); sm=np.interp(t_,np.linspace(0,1,9),np.random.default_rng(20+i).normal(size=9)*2.2); S.line(np.linspace(A-u*6,B+u*9,90)+n*sm[:,None],2.7,.60,.01,.01,wob=.35,gap=0)
PAL={ # base sun warm second cool corner ground deep
 'petitgrain':['#F6F0CC','#F2E39A','#CFE0A0','#F4DDB0','#A9CDB6','#DCE8C4','#A7C585','#6F9468'],
 'bergamot':['#F7F2CC','#F4E283','#DCE59A','#F6D5A6','#A8D3C0','#CFE6D6','#A9CC8A','#7A9E6A'],
 'orange':['#FBEBCB','#FBD27C','#F7B679','#F4A48C','#E7B7C4','#CFE0B8','#C9CF8A','#A98A4C'],
 'teatree':['#F2F5E2','#E6EBB4','#CFE2C0','#F0DDC2','#A9D2D0','#CFE3EA','#A8C8A8','#6E9688'],
 'sandalwood':['#F8EDDD','#F4D3A2','#EDBE98','#DDA79E','#C3AECB','#D9D7BE','#CBB38A','#8E7552'],
 'sama':['#F6F0EE','#F8E0D6','#F3C6CF','#C9BDEA','#A9C9E6','#CDE6DE','#A9CFC0','#7088A8'],
 'ollabae':['#EEF4EE','#DDEBCB','#B9DCD2','#C9D3EC','#9CCBDc','#CFE6E4','#97BFA8','#5C8890'],
 'flowery':['#F9EFE6','#F9DDB4','#F3C3B6','#DDB4D3','#B9B9E6','#D3E3C6','#B9C99A','#8A8472'],
 'ylang':['#FBF3D2','#F9E08A','#F6D78E','#F2BFA0','#D9BCD8','#D3E6BE','#C6D38C','#8E9A5A'],
 'turmeric':['#FCEFD2','#FBCF7A','#F8B26A','#F3A08C','#E6B6C6','#D6E3B4','#CDBB72','#A07E40'],
 'frankincense':['#F8F0E2','#F6DFB0','#EFC9A0','#E2B7AE','#C4BBD6','#D5DCCB','#CDBE9C','#94866A'],
 'melissa':['#F8F6D2','#F5EA8E','#DDEB9A','#F7DDAE','#A9DCC8','#CDEBD0','#A6D08A','#6FA068'],
 'manuka':['#FAEDE6','#F8D5C2','#F2B9BE','#E2A6C2','#B9B6DC','#CFE0CC','#B4C49A','#7F8E6C'],
}
def make(name,fn,seed=7,sun=None,pal=None,lay=0,bseed=11):
    t=time.time(); S=Sheet(seed=seed); fn(S); keep=S.occ.copy(); S.occ=cv2.GaussianBlur(cv2.warpAffine(keep,np.float32([[1,0,1.4],[0,1,-1.2]]),(S.w,S.h)),(0,0),.8); veils(S,pal or PAL[name],bseed,sun or (446,560,330),lay); frame(S,cv2.dilate(keep,np.ones((7,7),np.uint8)))
    a=(S.render()[...,::-1]*255).astype(np.uint8); a=cv2.resize(a,(1200,2000),interpolation=cv2.INTER_AREA); cv2.imwrite(f'pv_{name}.png',a); print(name,round(time.time()-t,1),'s',flush=True); return a
def sheet(names,out,w=600):
    ims=[cv2.resize(cv2.imread(f'pv_{n}.png'),(w,int(w*5/3)),interpolation=cv2.INTER_AREA) for n in names]; cv2.imwrite(out,np.hstack(ims))
if __name__=='__main__':
    import plants1 as p, plants2 as q, plants3 as t; J={'teatree':(t.teatree,(450,640,330)),'sandalwood':(t.sandalwood,(490,620,330)),'sama':(t.sama,(452,560,350)),'ollabae':(t.ollabae,(520,640,340)),'flowery':(t.flowery,(452,600,350)),'petitgrain':(p.petitgrain,(560,560,320)),'bergamot':(p.bergamot,(330,800,330)),'orange':(p.orange,(420,760,340)),'manuka':(p.manuka,(410,560,330)),'ylang':(q.ylang,(420,700,350)),'turmeric':(q.turmeric,(480,820,340)),'frankincense':(q.frankincense,(450,640,330)),'melissa':(q.melissa,(440,640,330))}
    for n in (sys.argv[1:] or J): make(n,J[n][0],sun=J[n][1],lay=list(J).index(n),bseed=11+list(J).index(n)*7)
    a=sys.argv[1:]; 
    for i in range(0,len(a)-1,2): sheet(a[i:i+2],f's{i//2+1}.png')
