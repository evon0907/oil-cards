from trees import *
GR=(['#BACC86','#ABBF78','#C9D697'],['#E0E6B2','#D3DDA2'],['#86A05A','#7A9452']); OL=(['#A9BD90','#9AB083','#B8C99F'],['#CFDAB6','#C2D1A8'],['#738C66','#7F9675']); GD=(['#E6C46B','#DCB455','#EDD286'],['#F4E2A6','#ECD490'],['#B78C40','#AB8039']); PL=(['#BFCBAE','#B2C1A2'],['#D8E0CB','#CDD7BE'],['#8C9C82','#97A68C'])
def pinnate(S,p,a,L,n,r,pal,dn=.95):        # one feathered leaf, drooping a little at the end
    p=np.asarray(p,float); u=uv(a); v=np.array([-u[1],u[0]]); P=curve(p,p+u*L*.5+v*L*r.normal()*.10,p+u*L*.95+np.array([0,L*r.uniform(.08,.26)]),26); e,h=along(P,1); leaf2(S,e,h,L*r.uniform(.21,.26),L*r.uniform(.095,.115),r,pal,dn,False)
    for i in range(n-1,-1,-1):
        t=.22+.72*i/(n-1); q,h=along(P,t)
        for z in(-1,1):
            if r.random()<.05: continue
            leaf2(S,q,h+z*r.uniform(.78,1.15),L*r.uniform(.20,.27)*(1.06-.34*abs(t-.55)*2),L*r.uniform(.088,.115),r,pal,dn,False)
    S.line(P,2.6,.8,.02,.25,wob=.5,gap=0)
def tree(S):
    r=S.r; GY=1590.
    trunk=limb([(520,GY+14),(516,1520),(522,1440),(532,1360),(540,1290)],[196,166,150,140,118])+('foot',)
    L1=limb([(470,1410),(396,1290),(322,1200),(296,1090),(222,1000),(204,900),(150,820)],[96,84,68,56,42,31,16]); L1a=limb([(316,1186),(232,1166),(170,1092),(122,1096)],[42,34,24,13]); L1b=limb([(292,1084),(338,980),(302,886),(330,790),(300,706)],[40,35,28,21,11])
    L2=limb([(532,1380),(500,1240),(536,1130),(482,1020),(490,900),(428,800),(434,696),(396,604)],[96,80,66,54,43,34,25,12]); L2b=limb([(488,904),(560,826),(546,720),(592,634),(570,548)],[40,34,27,20,10]); L2c=limb([(432,710),(486,622),(470,530)],[21,17,9])
    L3=limb([(580,1390),(664,1276),(760,1186),(842,1126),(872,1024),(952,966),(980,884),(1040,832)],[104,88,72,60,46,35,24,12]); L3a=limb([(756,1190),(756,1074),(812,978),(784,884),(812,806)],[46,39,30,22,11]); L3b=limb([(844,1124),(940,1126),(1006,1072),(1064,1090)],[40,31,22,11]); L3c=limb([(952,966),(1020,976),(1076,930)],[23,18,9])
    W1=[trunk,L1,L1a,L1b,L2,L2b,L2c,L3,L3a,L3b,L3c]; ends=[]
    for (P,R),t,z,l,w in [(L1,.30,-1,20,23),(L2,.40,1,12,17),(L3,.27,-1,26,25),(L3,.56,1,10,14),(L2b,.5,1,12,11)]: i=int(t*(len(P)-1)); N,T=ribs(P,R); d=N[i]*z*.9+T[i]*.5; d/=np.hypot(*d); q=P[i]+N[i]*z*R[i]*.55; W1.append((np.linspace(q,q+d*(l+R[i]*.45),14),np.linspace(w*1.25,w*.84,14))); ends.append((q+d*(l+R[i]*.45+w*.30),math.atan2(d[1],d[0]),w))
    for pts,rad in [([(430,1470),(350,1556),(262,1580),(176,1606)],[80,48,28,9]),([(610,1470),(690,1552),(790,1578),(900,1600)],[84,50,30,9]),([(470,1540),(424,1586),(350,1612)],[66,36,10]),([(566,1540),(606,1590),(672,1616)],[62,34,10])]: W1.append(limb(pts,rad))
    B1=limb([(570,1350),(626,1220),(670,1100),(632,990),(676,880),(642,780),(680,706)],[70,60,50,40,31,22,11]); B1a=limb([(634,996),(584,980),(600,908)],[25,19,10]); B1b=limb([(674,890),(730,820),(716,744)],[25,19,10]); B2=limb([(470,1350),(414,1206),(424,1076),(378,976),(396,866),(338,816)],[62,50,40,32,24,11]); B2a=limb([(380,976),(270,916),(246,800),(196,744)],[28,23,17,9]); B3=limb([(620,1340),(730,1250),(890,1216),(990,1206),(1050,1236)],[48,40,29,20,10]); W2=[B1,B1a,B1b,B2,B2a,B3]
    # each limb ends in a few thin twigs, and the leaves sit on those
    front=[]; back=[]; tw1=[]; tw2=[]
    for (P,R),fr in [(L1,1),(L1a,1),(L1b,1),(L2,1),(L2b,1),(L2c,1),(L3,1),(L3a,1),(L3b,1),(L3c,1),(B1,0),(B1b,0),(B2,0),(B2a,0),(B3,0),(B1a,0)]:
        S0=[(1.,o) for o in ((-.75,.15,.85) if fr else (-.6,.5))]+[(r.uniform(.70,.86),r.choice([-1,1])*r.uniform(.7,1.1))]
        for t,o in S0:
            p,h=along(P,t); R0=np.interp(t,np.linspace(0,1,len(R)),R); a=toward(h+o+r.normal()*.12,U,.28); l=r.uniform(56,98); e=p+uv(a)*l
            if (e[0]>742 and e[1]<700) or not 96<e[0]<1092 or e[1]<452: a=toward(a,D,.40); l*=.6; e=p+uv(a)*l
            q=curve(p-uv(h)*4,p+uv(a)*l*.5+r.normal(size=2)*9,e,18); (tw1 if fr else tw2).append((q,np.linspace(min(R0*.80,11),4.2,18)))
            h2=toward(math.atan2(*(q[-1]-q[-4])[::-1]),U,.30); m=int(r.integers(4,6)); A=np.linspace(-1.55,1.55,m)+r.normal(size=m)*.16
            for i in r.permutation(m):
                b=h2+A[i]; L=r.uniform(88,136); f=e+uv(b)*L
                if (f[0]>758 and f[1]<676) or f[1]<388 or not 74<f[0]<1128: b=toward(b,D,.5); L*=.74; f=e+uv(b)*L
                if (f[0]>758 and f[1]<664) or not 66<f[0]<1136: continue
                tone=GD if r.random()<.17 else GR if r.random()<.62 else OL; (front if (fr and r.random()<.55) else back).append((e+r.normal(size=2)*3,b,L,int(r.integers(5,8)),tone if fr else (PL if r.random()<.6 else tone)))
    # gathered resin at the foot, larger pieces in front
    for x,y,R in [(742,1590,60),(852,1600,48),(650,1612,40),(946,1616,36),(800,1632,30),(706,1638,26),(1006,1628,23),(884,1640,21),(608,1636,20),(760,1650,16),(960,1648,15),(1046,1640,13)]: lump(S,(x,y),R,r)
    for x,y,R in [(798,1540,46),(904,1562,36),(700,1548,30),(846,1500,27)]: lump(S,(x,y),R,r)
    for x,y,s in [(452,1330,62),(566,1430,84),(500,1500,50),(716,1238,56),(372,1262,44),(510,1168,40),(628,1330,46),(336,1118,34),(826,1132,34),(470,1010,30)]: ooze(S,(x,y),s*r.uniform(.9,1.1),r)
    for q in front: pinnate(S,*q[:4],r,q[4])
    for c,a,w in ends: knot(S,c,a+1.57,w*.86,r)
    for (P,R),t,o,s in [(trunk[:2],.50,-.42,30),(L2,.34,.25,17),(L3,.42,-.15,18),(L1,.44,.25,15),(L1,.16,-.1,21)]: i=int(t*(len(P)-1)); N,_=ribs(P,R); knot(S,P[i]+N[i]*R[i]*o,r.uniform(0,3),s,r,False)
    for li in W1:       # papery bark lifting here and there
        P,R=li[:2]
        for _ in range(int(np.hypot(*np.diff(P,axis=0).T).sum()/95)):
            i=int(r.uniform(.05,.92)*(len(P)-1))
            if R[i]<20: continue
            N,T=ribs(P,R); a=math.atan2(T[i][1],T[i][0]); flake(S,P[i]+N[i]*R[i]*r.uniform(-.8,.8),a+r.choice([0,math.pi])+r.normal()*.5,r.uniform(12,24),r.uniform(6,10),r)
    for li in W1: wrinkles(S,li[0],li[1],r,.85); cracks(S,li[0],li[1],r,.10,1.8,.7)
    TI=[('#D98F7A',.34),('#A9A877',.40),('#B79AB0',.30)]
    close(S,skin(S,W1+tw1,'#E2C69E','#B58C68','#6A4539',TI,3,fillet=7.,ink=1.05))
    for li in W2: wrinkles(S,li[0],li[1],r,.6)
    close(S,skin(S,W2+tw2,'#D3BCA0','#A88A76','#745A52',TI,5,fillet=6.,ink=.82))
    for q in back: pinnate(S,*q[:4],r,q[4],.80)
    for x,y,w,h in [(250,1610,150,44),(1080,1622,120,46)]: rock(S,(x,y),w,h,r)
    shadowpatch(S,blob((620,1612),400,r,.085,0.,.14,80),'#D9BF97','#BFA693',.75,.62,soft=13.,edge=.15)
if __name__=='__main__':
    import time,export as ex
    t0=time.time(); ex.FN['frankincense']=(tree,(450,640,330)); ex.plant('frankincense'); print(round(time.time()-t0,1))
