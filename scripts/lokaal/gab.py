import numpy as np
from scipy.optimize import least_squares
def P(h,x,z): d=h[6]*x+h[7]*z+1; return np.array([(h[0]*x+h[1]*z+h[2])/d,(h[3]*x+h[4]*z+h[5])/d])
S=np.array([1e2,1e1,1e3,1e1,1e2,1e3,1e-2,1e-2]); B=15.69
k=lambda X,Y:(X/.95+800,Y/.95+250)
E={2:{1:(114,1510,219,1508),2:(257,1508,367,1503),5:(902,1482,1037,1478),6:(1086,1476,1232,1472)},3:{1:(115,1227,222,1216),2:(258,1214,368,1205),3:(457,1194,574,1182),4:(667,1177,794,1165),5:(904,1156,1040,1142),6:(1088,1140,1231,1127)},4:{2:(262,925,371,912),3:(461,900,577,885),4:(668,872,795,854),5:(906,841,1040,825)},5:{3:(468,563,583,541),4:(672,521,797,500)}}
E={r:{c:(*k(*q[:2]),*k(*q[2:])) for c,q in d.items()} for r,d in E.items()}
W={2:{1:(290,1638,347,1623),2:(375,1621,438,1607),3:(493,1608,574,1588),4:(645,1580,746,1560),5:(828,1550,950,1524),6:(1007,1522,1158,1489)},3:{1:(290,1404,350,1386),2:(375,1375,440,1347),3:(495,1332,576,1300),4:(648,1278,748,1238),5:(828,1214,950,1167),6:(1008,1151,1159,1097)},4:{2:(378,1130,443,1095),3:(498,1063,577,1020),4:(652,1025,748,975),5:(835,881,957,812)},5:{3:(503,758,580,700),4:(657,640,753,570)}}
HK={'E':[(0,None,(848,1500)),(B,None,(2212,1500)),(B/2,19.3,(1474,352)),(-.15,11.2,(838,1243)),(B+.15,11.2,(2233,1052))],
'W':[(0,None,(260,1500)),(B,None,(1283,1500)),(B/2,19.3,(615,232)),(-.15,11.2,(255,1175)),(B+.15,11.2,(1284,585))]}
def un(v): return v[:8]*S,v[8:16]*S,v[16:22]*10,v[22:26],v[26],v[27:31]
def res(v,w0=1):
    he,hw,u,z,b,zw=un(v); r=[]
    for h,D,nm,q in((he,E,'E',1),(hw,W,'W',2)):
        for row,d in D.items():
            for c,p in d.items():
                U=u[c-1] if nm=='E' else B-u[6-c]; Z=z[row-2] if nm=='E' else zw[row-2]
                if nm=='W' and row==4 and c==4: continue
                r+=[(P(h,U-b,Z)-p[:2])/2*q,(P(h,U+b,Z)-p[2:])/2*q]
        for U,Z,p in HK[nm]:
            if Z is None:
                zz=np.linspace(0,10,30); y=[P(h,U,t) for t in zz]; j=np.argmin([abs(t[1]-p[1]) for t in y]); r.append(np.array([(y[j][0]-p[0])/4*q,0]))
            else: r.append((P(h,U,Z)-p)/4*q)
    r.append((z-zw)*3); return np.concatenate(r)
u0=np.array([1.5,3.2,5.5,7.9,10.4,12.8])/10
def dlt(L):
    A=[]
    for X,Z,(p,q) in L: A+=[[X,Z,1,0,0,0,-p*X,-p*Z,-p],[0,0,0,X,Z,1,-q*X,-q*Z,-q]]
    h=np.linalg.svd(np.array(A,float))[2][-1]; return h[:8]/h[8]
he=dlt([(0,11.2,(838,1243)),(B,11.2,(2233,1052)),(B/2,19.3,(1474,352)),(0,4.5,(848,1840)),(B,4.5,(2212,1800))]); hw=dlt([(0,11.2,(255,1175)),(B,11.2,(1284,585)),(B/2,19.3,(615,232)),(0,4.5,(260,1640)),(B,4.5,(1283,1470))])
v0=np.r_[he/S,hw/S,u0,4.5,7.5,10.5,14,.8,4.5,7.5,10.5,14]
s=least_squares(res,v0,x_scale='jac',max_nfev=5000,loss='soft_l1'); he,hw,u,z,b,zw=un(s.x); print('rms',np.sqrt((s.fun**2).mean()),abs(s.fun).max()); print('kolommen y',u.round(2),'halve dorpel',b.round(2),'z oost',z.round(2),'z west',zw.round(2))
I=lambda h:np.linalg.inv(np.array([[*h[:3]],[*h[3:6]],[h[6],h[7],1]]))
def X(h,p): q=I(h)@[*p,1]; return tuple(float(t) for t in (q[:2]/q[2]).round(2))
for n,p in dict(r1w1top=(172,1612),r1w6top=(1165,1592),r2w1top=(175,1300),r2w6top=(1165,1230),r3w1=(177,1025),r3w6=(1165,910),r4w2=(322,740),r4w5=(980,632),r5w3=(530,402),r5w4=(742,360),oplw6l=(1100,1350),oplw6r=(1227,1350),r1sill=(1165,1845),r1sill1=(160,1825),dakBrickL=(50,945),apexBrick=(640,137),apexbuiten=(640,97),brickR=(1335,770),schl=(623,40),schr=(700,60),schvoet=(700,148),poortpL=(690,1600),deurl=(672,1700),deurr=(745,1700),deurtop=(700,1595)).items(): print(n,X(he,k(*p)),end='; ')
print('\nWEST (y vanaf noord)')
for n,p in dict(luikl=(672,850),luikr=(746,850),luiktop=(708,672),luikond=(700,1010),r1top6=(1090,1645),r1top1=(325,1717),r1sill=(1085,1935),voet=(1275,2015),apexsteen=(612,275)).items(): print(n,X(hw,p),end='; ')
