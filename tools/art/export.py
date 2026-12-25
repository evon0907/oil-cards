import sys,time
from multiprocessing import Pool
import make as mk, wc
from wc import *
import plants1 as p, plants2 as q, plants3 as t, plant_imm as pi, boswellia as bo, santalum as sa
from PIL import Image
ORDER=['petitgrain','ylang','bergamot','imm','manuka','turmeric','frankincense','melissa','teatree','sandalwood','orange','sama','ollabae','flowery']
FN={'petitgrain':(p.petitgrain,(560,560,320)),'bergamot':(p.bergamot,(330,800,330)),'orange':(p.orange,(420,760,340)),'manuka':(p.manuka,(410,560,330)),'ylang':(q.ylang,(420,700,350)),'turmeric':(q.turmeric,(480,820,340)),'frankincense':(bo.tree,(450,640,330)),'melissa':(q.melissa,(440,640,330)),'teatree':(t.teatree,(450,640,330)),'sandalwood':(sa.tree,(490,620,330)),'sama':(t.sama,(452,560,350)),'ollabae':(t.ollabae,(520,640,340)),'flowery':(t.flowery,(452,600,350)),'imm':(None,(446,562,330))}
BASE=dict(mk.PAL); BASE['imm']=['#FBE9BE','#F9CE72','#F6B686','#EDA9A8','#C6AACB','#C6D7A4','#D9BE72','#A08F52']; BASE['flowery']=['#F9EFE6','#F8CF92','#F1AFA6','#C9A2D8','#A3AFE6','#B4D3AE','#E8B9CF','#8A8472']
LAY={'petitgrain':0,'bergamot':1,'orange':2,'manuka':3,'ylang':4,'turmeric':5,'frankincense':6,'melissa':7,'teatree':0,'sandalwood':1,'sama':2,'ollabae':3,'flowery':4,'imm':2}
LIGHT={1:(.62,['#FDEFE8','#FBD6C2','#F8C6BA','#F2B6CA','#C9C6EC','#DDEBE0','#EAD3BC','#B09A8C']),2:(.60,['#FCE6D2','#F9B585','#F19A80','#DE869E','#B092D0','#EBC7AE','#DCA170','#8F6658']),3:(.66,['#E4E9F8','#F6F0CF','#B3BFEC','#A09DDC','#86A4DC','#B4C8E8','#97AAD2','#55649A']),4:(.60,['#F4F5EF','#EFEDDD','#DAE3D8','#D8D0E0','#BFD2DB','#DAE6E2','#C2CCBE','#87958C'])}
def pal(n,i):
    b=BASE[n]
    if not i: return b
    k,l=LIGHT[i]; return ['#%02x%02x%02x'%tuple(int(round(u*(1-k)+v*k)) for u,v in zip(hexc(x),hexc(y))) for x,y in zip(b,l)]
def plant(n):
    t0=time.time()
    if n=='imm': S=pi.draw()
    else: S=Sheet(seed=7); FN[n][0](S)
    occ=cv2.GaussianBlur(S.occ,(0,0),.9); im=S.render(); a=np.clip(S.ink*(1-occ)*.92,0,1); A=1-(1-occ)*(1-a); C=(im*occ[...,None]+(hexc('#3B2A20')/255.)*((1-occ)*a)[...,None])/np.maximum(A,1e-4)[...,None]
    P=np.dstack([C*A[...,None],A]).astype(np.float32); P=cv2.resize(P,(1080,1800),interpolation=cv2.INTER_AREA); A=P[...,3]; C=np.clip(P[...,:3]/np.maximum(A,1e-4)[...,None],0,1); out=np.dstack([C,A]); Image.fromarray((np.clip(out,0,1)*255+.5).astype(np.uint8),'RGBA').save(f'../app/img/p_{n}.webp',quality=84,alpha_quality=90,method=6); print('plant',n,round(time.time()-t0,1),flush=True)
def bg(a):
    n,i=a; wc.Z=.70; mk.wc.Z=.70; S=Sheet(); S.T[:]=1; S.occ[:]=0; k=ORDER.index(n); mk.veils(S,pal(n,i),11+k*7+i*101,FN[n][1],LAY[n]+i); pap=hexc('#FBF6EA')/255.; g=F.grain[:S.h,:S.w,None]; im=np.clip(pap*(1+(g-.5)*.03)*S.T,0,1); im=cv2.resize(im,(660,1100),interpolation=cv2.INTER_AREA); Image.fromarray((im*255+.5).astype(np.uint8)).save(f'../app/img/b_{n}_{i}.webp',quality=74,method=6)
if __name__=='__main__':
    t0=time.time(); jobs=[(n,i) for n in ORDER for i in range(5)]
    with Pool(2) as P: P.map(plant,ORDER,chunksize=1); P.map(bg,jobs,chunksize=4)
    print('all',round(time.time()-t0),'s')
