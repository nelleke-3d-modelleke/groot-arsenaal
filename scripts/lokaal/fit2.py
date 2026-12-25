exec(open('fit.py').read().split('ZB=')[0])
k5=lambda X,Y:(80+X/1.9,430+Y/1.9); k6=lambda X,Y:(1020+X/1.9,430+Y/1.9)
# NNO-gevel: X = -x (rechts gezien van buiten); venster i telt vanaf links
n3=[(k5(167,487),k5(289,486)),(k5(481,487),k5(602,486)),(k5(799,486),k5(921,484)),(k5(1121,484),k5(1245,483)),(k5(1446,483),k5(1571,482)),None,(k6(310,483),k6(437,482)),(k6(638,486),k6(763,485)),(k6(960,489),k6(1085,488)),None]
n2=[(k5(167,701),k5(288,700)),(k5(480,700),k5(603,700)),(k5(799,700),k5(920,700)),(k5(1119,700),k5(1244,699)),(k5(1446,699),k5(1571,699)),None,None,(k6(638,703),k6(764,703)),(k6(960,707),k6(1085,706)),None]
def un(v): return v[:8]*[1e2,1e1,1e3,1,1e2,1e3,1e-3,1e-3],v[8:16]*[1e2,1e1,1e3,1,1e2,1e3,1e-3,1e-3],v[16:]
xs=np.arange(-6,7)
def res(v):
    h,g,e=un(v); st,x0,b,z1,z2,z3,zb,bg,y0=e; x=xs*st+x0; r=[]
    A=lambda H,X,z,q,w=1: r.append((P(H,X,z)-np.array(q))*w)
    for i,q in enumerate(s3): A(h,x[i]-b,z3,q[:2]);A(h,x[i]+b,z3,q[2:])
    for i,q in s2.items(): A(h,x[i]-b,z2,q[:2]);A(h,x[i]+b,z2,q[2:])
    for i,q in s1.items(): A(h,x[i]-bg,z1,q[:2]);A(h,x[i]+bg,z1,q[2:])
    A(h,-30.8,zb,(166,1045.9));A(h,30.8,zb,(2986,866.5));A(h,2.,zb,(1445,970),np.array([0,1])) if 0 else None
    for L,z in((n3,z3),(n2,z2)):
        for i,q in enumerate(L):
            if q: A(g,xs[i]*st+y0-b,z,q[0],1.7);A(g,xs[i]*st+y0+b,z,q[1],1.7)
    A(g,-30.8,8,(90.5,622),np.array([1.7,0]))
    A(g,-2.6,0,(1122,966),np.array([0,1.7]));A(g,2.6,0,(1318,967),np.array([0,1.7]))
    A(g,x[5]+y0-x0-bg,z1,k6(-10,972),np.array([0,1.7]));A(g,x[5]+y0-x0+bg,z1,k6(105,971),1.7)
    A(g,-14,zb,(630,577.5),np.array([0,1.7]));A(g,-3,zb,k6(147,279),np.array([0,1.7]));A(g,10,zb,k6(960,284),np.array([0,1.7])); 
    r.append(np.array([(zb-10.42)*60,0])); return np.concatenate(r)
v0=np.r_[.45,0,1.4,-.3,-.45,1.51,-3,0, .36,0,1.2,0,-.37,.967,0,0, 4.6,0,.9,.6,4.5,7.5,10.4,.8,0]
s=least_squares(res,v0,x_scale='jac',max_nfev=6000); h,g,e=un(s.x); print('rms',np.sqrt((s.fun**2).mean()).round(2),abs(s.fun).max().round(1)); print(dict(zip('st x0 b z1 z2 z3 zb bg y0'.split(),e.round(3))))
HH=[np.linalg.inv(np.array([[a[0],a[1],a[2]],[a[3],a[4],a[5]],[a[6],a[7],1]])) for a in(h,g)]
def W(I,p): q=I@[*p,1]; return tuple((q[:2]/q[2]).round(2))
exec("k1=lambda X,Y:(120+X/1.7,950+Y/1.7); k2=lambda X,Y:(1150+X/1.7,880+Y/1.7); k3=lambda X,Y:(2200+X/1.7,650+Y/1.7)")
src=open('fit.py').read(); D=eval('dict('+src.split('in dict(')[1].split(').items()')[0]+')')
for n,p in D.items(): print(n,W(HH[0],p),end='; ')
print('\nNNO'); 
N=dict(top=k6(376,540),kroonl=k6(168,632),kroonr=k6(586,632),kapl=k6(205,712),pl=k6(188,800),pr=k6(566,800),boogtop=k6(372,810),bl=k6(276,960),br=k6(470,960),pil_l=k6(212,850),pil_r=k6(254,850),pil2l=k6(498,850),pil2r=k6(542,850),voet=k6(230,990),gat1=k6(192,1210-1210+803),kr3top=k5(1507,328),gl3top=k5(1510,349),kr3l=k5(1446,400),dag3l=k5(1465,420),dag3r=k5(1557,420),raam3ond=k5(1510,470),wis=k5(1510,398),kr2top=k5(1507,546),gl2top=k5(1510,563),raam2ond=k5(1510,688),kr1top=k5(1508,803),gl1top=k5(1508,816),gl1l=k5(1465,900),gl1r=k5(1553,900),goottop=k6(500,217),gootond=k6(500,240),dakTop=k5(1528,65),dakL=k5(1465,214),dakR=k5(1600,214),dakrL=k5(1481,122),dakrR=k5(1578,122),dakronder=k5(1530,211),dakzij=k5(1468,115),dk1=k5(228,85),dk2=k5(852,72),dk4=k6(60,66),dk5=k6(370,65),dk6=k6(693,66),dk7=k6(1020,68),pijp1=k5(1036,400),pijp2=k6(145,400),pijp3=k6(597,400),pijp4=k6(1498,400),lamp=k5(1007,345),g1=k6(810,775),g2=k6(1210,775),g3=k6(1412,775),
 sch=[263,365],sch2=[429,362],sch3=[694,358],sch4=[976,358],pijpje=[1368,385],sch5=[1509,358],sch6=[1648,362],r2=[976,336],nok=[800,378],sch2l=[413,362],sch2r=[446,362],sch4l=[959,358],sch4r=[994,358],sch5l=[1500,358],sch5r=[1520,358],sch6l=[1625,362],sch6r=[1671,362],s3l=[680,358],s3r=[709,358])
for n,p in N.items(): print(n,W(HH[1],p),end='; ')
np.save('H.npy',HH)
