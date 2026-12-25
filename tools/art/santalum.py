from trees import *
SUN=(['#C6D698','#B8CB89','#D2DEA6'],['#E6EDC0','#DCE6B2'],['#8FA868','#84A05F']); MID=(['#AFC58A','#A0B97C','#BCCF98'],['#D3E0B2','#C7D7A4'],['#728F58','#688651']); SHD=(['#93AE84','#85A277','#A1B991'],['#B8CCA4','#ABC297'],['#5A7A54','#64835C']); FAR=(['#BFCEB8','#B3C5AE','#CAD7C2'],['#DAE4D0','#CFDCC7'],['#8FA68F','#9AAF98'])
def tree(S):
    r=S.r; GY=1586.
    T=limb([(556,GY+12),(548,1500),(556,1400),(580,1300),(586,1210),(566,1120)],[104,72,64,60,57,50])+('foot',)
    A=limb([(574,1220),(514,1110),(430,1020),(330,966),(236,950),(160,980)],[44,38,30,22,14,6]); B=limb([(566,1170),(532,1040),(462,924),(396,810),(322,724),(276,640)],[46,38,31,24,15,6]); C=limb([(570,1160),(596,1020),(574,890),(596,760),(552,640),(520,540)],[46,37,30,22,14,6]); E=limb([(584,1230),(664,1110),(716,990),(796,900),(842,810)],[42,34,27,18,7]); G=limb([(590,1290),(694,1210),(800,1150),(904,1128),(1000,1156)],[36,29,22,14,6])
    main=[T,A,B,C,E,G]
    for pts,rad in [([(498,1480),(430,1546),(340,1580),(258,1602)],[46,30,17,6]),([(608,1480),(684,1548),(776,1578),(868,1600)],[46,30,17,6]),([(530,1530),(494,1584),(430,1610)],[38,22,7]),([(580,1530),(620,1586),(690,1612)],[38,22,7])]: main.append(limb(pts,rad))
    sub=[]
    for K,t,o,l in [(A,.36,-.8,150),(A,.55,.55,120),(A,.70,-.7,130),(A,.84,.5,90),(B,.34,-.75,150),(B,.48,.7,150),(B,.64,-.7,150),(B,.78,.65,120),(C,.36,-.65,150),(C,.50,.7,160),(C,.64,-.7,150),(C,.80,.65,110),(E,.40,-.6,140),(E,.58,.75,150),(E,.76,-.5,110),(E,.88,.7,90),(G,.36,-.75,140),(G,.54,.45,120),(G,.68,-.7,130),(G,.84,.5,90)]:
        P,R=K[:2]; p,h=along(P,t); R0=np.interp(t,np.linspace(0,1,len(R)),R); a=toward(h+o,U,.12); l*=r.uniform(.9,1.15); e=p+uv(a)*l+[0,l*.10]; sub.append((curve(p-uv(h)*5,p+uv(a)*l*.55+r.normal(size=2)*8,e,22),np.linspace(R0*.62,4.,22)))
    # rounded heaps of leaves around the branch ends, with sky between them
    H=[(170,962,104),(292,880,112),(244,690,104),(386,742,116),(330,590,96),(478,618,118),(560,508,92),(630,664,108),(486,832,92),(716,800,104),(842,836,100),(770,948,88),(934,968,92),(1000,1112,92),(872,1090,86),(404,960,84),(640,900,74)]
    fr=[]; bk=[]
    for x,y,R in H:
        c=np.array([x,y],float); m=int(R/6.2)
        for i in range(m):
            a=U+(-1+2*(i+r.random())/m)*2.45; s=c+uv(a)*R*r.uniform(.05,.42)*[1,.8]; L=R*r.uniform(.62,.86); e=s+uv(a)*L*.85+[0,L*.30]
            if (e[0]>752 and e[1]<690) or e[1]<398 or not 78<e[0]<1122: continue
            k=.5+.62*float(((e-c)/R)@np.array([-.55,-.80]))+r.normal()*.13; d=r.random(); (fr if d<.60 else bk).append((d+.25*k,s,a,L,SUN if k>.72 else MID if k>.36 else SHD))
    fr.sort(key=lambda q:-q[0]); bk.sort(key=lambda q:-q[0])
    def spray(s,a,L,pal,dn,far=False,end=0):
        P=curve(s,s+uv(a)*L*.55,s+uv(a)*L*.85+[0,L*.30],22); e,h=along(P,1); n=int(r.integers(3,6))
        if end==1:        # tiny dark-red flowers in a loose bunch
            for i in range(int(r.integers(6,10))):
                z=e+uv(toward(h,U,.2)+r.normal()*.6)*r.uniform(6,34); b=blob(z,r.uniform(4.4,6.6),r,r.uniform(.75,1),r.uniform(0,3),.22,14); S.wash(b,pk(r,['#D27A70','#C45F62','#DD9180']),'#A9485A',1.05,edge=.7,jit=.5,soft=.4,layers=3); S.line(b,1.,.7,.05,.05,wob=.2,closed=True,gap=.08); S.block(b,.4); S.line(np.array([z,(z+e)/2+r.normal(size=2)*2,e]),1.,.5,.1,.1,wob=.3,gap=0)
        elif end==2:      # ripe berries, half hidden
            for i in range(int(r.integers(3,6))): z=e+[r.uniform(-17,17),r.uniform(6,34)]; b=blob(z,r.uniform(6.2,8.8),r,1,0,.07,20); S.wash(b,pk(r,['#A8647E','#8D5074','#B5777F']),'#66395E',1.15,edge=.9,jit=.5,soft=.5,layers=3,axis=(z-[6,7],z+[6,7])); S.line(b,1.25,.82,.03,.03,wob=.3,closed=True,gap=.04); S.block(b,.5); S.line(np.array([z-[0,7],(z+e)/2,e]),1.3,.7,.05,.05,wob=.3,gap=0)
        l=r.uniform(44,58); leaf2(S,e,toward(h,D,.10),l,l*r.uniform(.40,.48),r,pal,dn,not far,.8 if far else 1.)
        for i in range(n-1,-1,-1):
            t=.10+.78*i/max(1,n-1); q,h=along(P,t)
            for z in(-1,1):
                if r.random()<.08: continue
                l=r.uniform(42,58); leaf2(S,q,toward(h+z*r.uniform(.70,1.15),D,r.uniform(.04,.22)),l,l*r.uniform(.38,.48),r,pal,dn*r.uniform(.85,1.1),not far,.8 if far else 1.)
        S.line(P,2.1,.75,.02,.2,wob=.4,gap=0)
    for i,(_,s,a,L,pal) in enumerate(fr): spray(s,a,L,pal,.95,end=1 if i%6==2 else 2 if i%13==5 else 0)
    for x,y,s in [(566,1452,20),(604,1256,13),(520,1340,12)]: knot(S,(x,y),r.uniform(0,3),s,r,False)
    for li in main: cracks(S,li[0],li[1],r,1.0,2.3,1.5)
    TI=[('#C97F66',.42),('#B4A68C',.34),('#A98295',.30)]
    close(S,skin(S,main+sub,'#D6AC8C','#A87A60','#5C3A30',TI,9,fillet=6.,ink=1.05,depth=.8))
    for i,(_,s,a,L,pal) in enumerate(bk): spray(s,a,L,FAR if r.random()<.62 else pal,.78,True)
    # ground: grass, a few dropped leaves and berries
    for _ in range(70): x=float(np.clip(570+r.normal()*170,230,900)); y=1602+r.uniform(-10,12)-abs(x-570)*.015; h=r.uniform(14,38); b=r.normal()*11; S.line(curve((x,y),(x+b*.2,y-h*.6),(x+b,y-h),9),r.uniform(1.,1.8),r.uniform(.35,.65),.05,.6,wob=.4,gap=0)
    for x,y,a in [(300,1598,.2),(792,1606,2.8),(706,1612,-.2),(896,1594,.5),(470,1610,2.9)]: leaf2(S,(x,y),a,r.uniform(40,52),18,r,(['#DDBB78','#CFA367'],['#EBD39C','#E1C184'],['#A57A48','#96703F']))
    shadowpatch(S,blob((570,1604),330,r,.10,0.,.16,80),'#C9CB94','#D6BE92',.80,.62,soft=13.,edge=.15)
if __name__=='__main__':
    import time,export as ex
    t0=time.time(); ex.FN['sandalwood']=(tree,(490,620,330)); ex.plant('sandalwood'); print(round(time.time()-t0,1))
