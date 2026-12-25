"""Groot Arsenaal (1764, B.I. de Roy), Rijtuigweg 44, Bergen op Zoom - FreeCAD-model van de buitenkant.
Draaien: scripts/bouw.sh. Document in mm; hieronder maten in meters. x = langs de havengevel naar rechts (oostzuidoost), y = het gebouw in (noordnoordoost), z = 0 = maaiveld = NAP + 3,8 m. Oorsprong = midden van de havengevel.
[L] laserhoogte AHN + BAG-omtrek, [F] teruggerekend uit foto's (lokaal/fit2.py en gab.py), [O] luchtfoto, [A] aangenomen."""
import os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); NAAM='Groot_Arsenaal'
for f_ in('gereedschap','bekleding','hulp','beeldhouwwerk'): exec(compile(open(ROOT+'/scripts/%s.py'%f_).read(),f_+'.py','exec'))
G1='1 Havengevel'; G2='2 Kopgevels'; G3='3 Pleingevel'; G4='4 Muren'; G5='5 Dak'; G6='6 Terrein'; AR='Arsenaal'
XE,B,YN,ZN=30.80,15.69,7.845,19.33; HG=.9875; ZG=ZN-HG*YN; ST=4.608           # halve lengte, breedte, nok [L], helling, dakvlak boven de gevel, vensterafstand [F]
massa(AR,[(-XE,0),(XE,0),(XE,B),(-XE,B)],10.9,G4,-.4)
for n_,kl in(('pyl','pijler'),('sch','schoor'),('kad','muur')):
    for q,l in(('',208),('k',99.5)): STEEN[n_+q]=(l,l,9,9); TINT[n_+q]=['%s%d'%(kl,i) for i in(0,1,2)]; FASE[n_+q]=54.25 if q else 0
RJ=lambda n:[(-2400+i*60.,-2400+(i+1)*60.,(n+'k',n)[i%2]) for i in range(420)]
VG=[('haven',(-XE,0),(XE,0),G1,1),('plein',(XE,B),(-XE,B),G3,-1)]; MV={n:vlak(a,b)[0]*schuif(XE*1000,0,0) for n,a,b,_,_ in VG}         # assen met u=0 in het midden
# ================================================================ vensters: 1x getekend, oorsprong midden onder, y=0 gevelvlak
def seg(w,h,s,o=0.):                              # segmentboogopening: breedte, kruinhoogte, pijl; o = evenwijdig vergroot
    r=((w/2)**2+s*s)/(2*s); c=h-r; a=math.asin((w/2)/r); q=[((r+o)*math.sin(t),c+(r+o)*math.cos(t)) for t in np.linspace(a,-a,25)]; return Polygon([(-w/2-o,0),(w/2+o,0)]+([(w/2+o,q[0][1])] if o else [])+q+([(-w/2-o,q[-1][1])] if o else []))
def bogen(w,h,s,d,n):                             # n stenen in de ontlastingsboog
    r=((w/2)**2+s*s)/(2*s); c=h-r; a=math.asin(w/2/r)+.035; e=4.5/r; q=[]
    for i in range(n): t0,t1=[-a+2*a*k/n for k in(i,i+1)]; q.append(Polygon([(R_*math.sin(t),c+R_*math.cos(t)) for R_,t in((r+4,t0+e),(r+4,t1-e),(r+d,t1-e),(r+d,t0+e))]))
    return q
def raam(P,y,kd,m,rijen_,wissel,koz,ram,sch=42,boven=1):
    """schuifraam: P omtrek, y diepte, kd kozijnmaat, m ruiten naast elkaar, rijen_ (onder, boven), wissel = plaats van de middenregel als deel van de hoogte"""
    q=P.buffer(-kd,join_style=2); x0,z0,x1,z1=q.bounds; zw=z0+(z1-z0)*wissel; s=[q.difference(q.buffer(-sch,join_style=2)),sbox(x0,zw-24,x1,zw+24).intersection(q)]
    for (a,b),c in zip(((z0,zw),(zw,z1)),rijen_): s+=[sbox(x0,a+(b-a)*i/c-9,x1,a+(b-a)*i/c+9).intersection(q) for i in range(1,c)]
    s+=[sbox(x0+(x1-x0)*i/m-9,z0,x0+(x1-x0)*i/m+9,z1).intersection(q) for i in range(1,m)]; zo=box(-3e3,3e3,-9e3,9e3,-9e3,zw)
    return [('kozijn',comp([pp(P.difference(q),y,y+110)]),koz),('ramen',comp([pp(shapely.union_all(s),y+38,y+82)]),ram),('glas',pp(q,y+58,y+62),'glas')]
def steenraam():                                  # verdiepingsvenster met hardstenen omlijsting [F]
    w,h,s=1300,1840,240; O=seg(w,h,s); a=780; R_=seg(w,h,s,205); r=[]
    b=shapely.union_all([R_.intersection(sbox(-a,0,a,3e3)),sbox(-890,0,890,290),R_.buffer(0).union(sbox(-890,1340,890,1660)).intersection(sbox(-890,1340,890,3e3))]).difference(O); r_=((w/2)**2+s*s)/(2*s); c=h-r_
    bv=Polygon([(-890,1340),(890,1340),(890,1690)]+[((r_+215)*math.sin(t),c+(r_+215)*math.cos(t)) for t in np.linspace(.62,-.62,31)]+[(-890,1690)]); b=shapely.union_all([sbox(-a,0,a,1400),sbox(-890,0,890,290),bv]).difference(O)
    vg=shapely.union_all([sbox(-2e3,z-3,2e3,z+3) for z in(290,1340)]); st=[pp(b.difference(vg),-22,215),pp(sbox(-900,-140,900,0),-85,300)]
    return [('hardsteen',comp(st),'hardsteen')]+raam(O,225,62,3,(2,1),.62,'raamwit','raamwit')+[('kamer',pp(O.buffer(-8),338,344),'nacht')]
def baksteenraam(w,h,s,y,koz,ram,tral,rij=(2,1),wis=.64,kd=62):
    O=seg(w,h,s); n=round((w+150)/64); r=[('boog',comp([pp(q,-10,60) for q in bogen(w,h,s,215,n)]),'kerk1'),('dorpel',pp(sbox(-w/2-100,-110,w/2+100,0),-75,y+60),'hardsteen'),('dagkant',pp(O.buffer(1).difference(O.buffer(-3)),4,y+5),'kerk1')]+raam(O,y,kd,2,rij,wis,koz,ram)+[('kamer',pp(O.buffer(-8),338,344),'nacht')]
    if tral: P=O.buffer(-kd-20,join_style=2); x0,z0,x1,z1=P.bounds; r.append(('tralies',comp([pp(sbox(x-7,z0,x+7,z1).intersection(P),y+100,y+114) for x in np.linspace(x0+70,x1-70,9)]+[pp(sbox(x0,z-14,x1,z+14).intersection(P),y+98,y+110) for z in(z0+(z1-z0)*.3,z0+(z1-z0)*.72)]),'staallicht'))
    return r
def deur4():                                      # deur in de oostelijke kopgevel [F]
    w,h,s=1200,2900,170; O=seg(w,h,s); zk=2230; r=[('boog',comp([pp(q,-10,60) for q in bogen(w,h,s,215,21)]),'kerk1'),('dagkant',pp(seg(w,h,s).difference(sbox(-w/2+45,-10,w/2-45,h-190)),-18,330),'hardsteen'),('stoep',pp(sbox(-800,-60,800,0),-380,320),'hardsteen')]; q=sbox(-w/2+45,0,w/2-45,h-190)
    k=q.difference(q.buffer(-70,join_style=2)).union(sbox(-555,zk,555,zk+80)); dl=sbox(-485,20,485,zk); pn=[sbox(x0,z0,x1,z1) for x0,x1 in((-400,-45),(45,400)) for z0,z1 in((150,820),(960,1960))]; dr=[pp(dl.difference(shapely.union_all(pn)),285,325)]+[pp(p.difference(p.buffer(-45,join_style=2)),275,325) for p in pn]+[pp(p,300,325) for p in pn]
    return r+[('kozijn',pp(k,270,340),'raamwit'),('deur',comp(dr),'eikdonker'),('bovenlicht',pp(sbox(-485,zk+80,485,h-260),300,304),'glas'),('kruk',comp([buis((420,285,1040),(420,235,1040),10),buis((420,238,1040),(300,238,1040),10)]),'staal'),('kamer',pp(q,338,344),'nacht')]
def luik():                                       # hijsluik in de westelijke kopgevel [F]
    w,h,s=1150,3350,70; O=seg(w,h,s); q=O.buffer(-65,join_style=2); return [('boog',comp([pp(q_,-10,60) for q_ in bogen(w,h,s,215,20)]),'kerk1'),('dorpel',pp(sbox(-w/2-90,-110,w/2+90,0),-75,150),'hardsteen'),('kozijn',pp(O.difference(q),95,200),'raamwit'),('luiken',pp(q.difference(shapely.union_all([sbox(x-3,0,x+3,4e3) for x in np.linspace(-510,510,11)])),120,165),'raamdonker'),('kamer',pp(q,166,172),'raamdonker')]
SRT={'H':(1300,1840,240,steenraam),'G':(1260,2120,240,lambda:baksteenraam(1260,2120,240,170,'raamdonker','raamdonker',True)),
 'k1':(1300,2480,230,lambda:baksteenraam(1300,2480,230,95,'raamwit','raamdonker',True,(2,1),.66)),'k2':(1300,2330,230,lambda:baksteenraam(1300,2330,230,95,'raamwit','raamdonker',False,(2,1),.66)),'k4':(1300,2060,230,lambda:baksteenraam(1300,2060,230,95,'raamwit','raamdonker',False,(2,1),.64)),'k5':(1240,1720,230,lambda:baksteenraam(1240,1720,230,95,'raamwit','raamdonker',False,(1,1),.52)),'D':(1200,2900,170,deur4),'L':(1150,3350,70,luik)}
RM={}
def wand(M,P,ops,groep,vrij=()):
    """gevelvlak P (mm) met openingen ops=[(u,z,type)] in m"""
    g=list(vrij)
    for u,z,ty in ops:
        w,h,s,_=SRT[ty]; u,z=u*1000,z*1000; O=seg(w,h,s); GAT.setdefault(AR,[]).append(_tr(pp(shapely.affinity.translate(O,u,z),-300,345),M)); RM.setdefault((groep,ty),[]).append(M*schuif(u,0,z))
        if ty=='H': f=shapely.union_all([sbox(-780,0,780,1400),sbox(-890,0,890,290),sbox(-900,-140,900,0),steenraam_rand()])
        else: f=shapely.union_all([O]+([sbox(-w/2-100,-110,w/2+100,0)] if ty!='D' else [])+[shapely.union_all(bogen(w,h,s,215,round((w+150)/64))).convex_hull.difference(sbox(-9e3,-9e3,9e3,h-s-60)).union(O)])
        g.append(shapely.affinity.translate(f,u,z))
    bekleed(assen(M),P.difference(shapely.union_all(g)) if g else P,RB('bak'),groep)
def steenraam_rand(): r_=(650**2+240**2)/480; c=1840-r_; return Polygon([(-890,1340),(890,1340),(890,1690)]+[((r_+215)*math.sin(t),c+(r_+215)*math.cos(t)) for t in np.linspace(.62,-.62,31)]+[(-890,1690)])
# ================================================================ 1/3. lange gevels: dertien assen, poort in het midden [F]
PO=Polygon([(-2670,-400),(2670,-400),(2670,5100),(2960,5100),(2960,5520),(0,6800),(-2960,5520),(-2960,5100),(-2670,5100)])
for n,_,_,g,_ in VG:
    o=[(k*ST,z,'H') for k in range(-6,7) for z in(4.63,7.70) if k or z>6]+[(k*ST,.74,'G') for k in range(-6,7) if k]
    rg=[shapely.Point(x*1000,3470).buffer(210) for x in((-14.1,-10.3,-5.2) if n=='haven' else (6.,11.6,14.4))]
    wand(MV[n],sbox(-XE*1000,-60,XE*1000,10430),o,g,[PO]+rg)
    ro=[MV[n]*schuif(q.centroid.x,0,3470) for q in rg]; reeks('Ventilatiegat %s - ring'%n,comp([pp(Polygon([(R_*math.cos(t),R_*math.sin(t)) for R_,t in((125,a+.03),(207,a+.02),(207,a+.373),(125,a+.363))]),-10,40) for a in np.arange(17)*math.pi*2/17]),ro,g,'kerk1'); reeks('Ventilatiegat %s - rooster'%n,comp([Part.makeCylinder(124,8,V(0,-4,0),V(0,1,0))]),ro,g,'zwart')
log('lange gevels')
# ================================================================ poort in hardsteen, op beide lange gevels gelijk [F]
w0=1330; zb=1600; H_=[sbox(-4e3,i*262-5,4e3,i*262+5) for i in range(1,30)]; bg=Polygon([(-w0,-50),(w0,-50)]+[(w0*math.cos(t),zb+w0*math.sin(t)) for t in np.linspace(0,math.pi,49)])
kr_=Polygon([(-2670,0),(2670,0),(2670,5130),(2000,5130),(1950,5700),(0,6540),(-1950,5700),(-2000,5130),(-2670,5130)]).difference(bg)
vs=[]                                             # stralende voegen tot de lintvoeg, sluitsteen
R2=1950
for t in np.linspace(0,math.pi,16)[1:-1]: vs.append(shapely.LineString([(w0*.98*math.cos(t),zb+w0*.98*math.sin(t)),((R2-120*abs(math.cos(t)))*math.cos(t),min(3390,zb+(R2-120*abs(math.cos(t)))*math.sin(t)))]).buffer(5,cap_style=2))
bgz=Polygon([((R2-120*abs(math.cos(t)))*math.cos(t),min(3390,zb+(R2-120*abs(math.cos(t)))*math.sin(t))) for t in np.linspace(0,math.pi,31)]); lint=shapely.union_all([q for q in H_]).difference(bgz)
sl=Polygon([(-150,2900),(150,2900),(200,3400),(-200,3400)]); stv=shapely.union_all([sbox(x-4,i*262,x+4,(i+1)*262) for i in range(13,25) for x in((-1100,300,1300) if i%2 else (-500,900,-1500))]); velden=kr_.difference(shapely.union_all([lint]+vs+[stv,sl.buffer(6)]))
P1=[pp(kr_,-95,120),pp(velden,-120,-94),pp(sl.difference(bg),-185,120)]
def pil(e):                                       # vrijstaande pilaster met basement, kapiteel en omgekorniste lijst
    x0,x1=sorted((e*1745,e*2370)); f=lambda d,y,z0,z1:box(x0-d,x1+d,y,-90,z0,z1); q=[f(65,-420,0,280),f(0,-330,400,4170)]
    a=[(65,280),(60,300),(50,350),(25,375),(20,400)]
    for (d,z),(d1,z1) in zip(a,a[1:]): q.append(f((d+d1)/2,-330-(d+d1)/2,z,z1+.5))
    q+=[f(14,-344,4175,4215),f(0,-330,4215,4290),f(18,-348,4290,4325),f(38,-368,4325,4365),f(62,-392,4365,4470),f(-8,-322,4470,4600),f(16,-346,4600,4760),f(-8,-322,4760,5060)]
    for d,z,z1 in((10,5060,5100),(30,5100,5150),(75,5150,5195),(125,5195,5250),(165,5250,5330),(180,5330,5400),(215,5400,5450)): q.append(f(d,-330-d,z,z1+.5))
    # lijst boven de buitenste strook
    for d,z,z1 in((10,5060,5100),(30,5100,5150),(75,5150,5195),(125,5195,5250),(165,5250,5330),(180,5330,5400),(215,5400,5450)): xa,xb=sorted((e*2300,e*(2690+d*1.25))); q.append(box(xa,xb,-130-d*1.3,60,z,z1+.5))
    xa,xb=sorted((e*2300,e*2690)); q.append(box(xa,xb,-140,60,4600,4760)); return q
P1+=pil(1)+pil(-1); XH,ZH0,ZH1=2985,5445,6790
def schuin(d0,d1,yv,x=XH):                        # schuine kroonlijst: laag van d0 tot d1 (haaks op de helling) en uitsprong yv
    t=math.atan2(ZH1-ZH0,XH); c=1/math.cos(t); L_=lambda d:[(0,ZH1-d*c),(x,ZH0-d*c+(XH-x)*math.tan(t))]; a,b=L_(d0),L_(d1); q=Polygon([a[0],a[1],b[1],b[0]]).union(Polygon([(-a[0][0],a[0][1]),(-a[1][0],a[1][1]),(-b[1][0],b[1][1]),(-b[0][0],b[0][1])]).buffer(0)).buffer(.5).intersection(sbox(-x,5445,x,9e3)); return pp(q,yv,80)
for a,b,y in((0,45,-560),(45,110,-530),(110,150,-505),(150,235,-455),(235,265,-400),(265,320,-300),(320,380,-190)): P1.append(schuin(a,b,y,XH-(0 if a<100 else 40)))
for n,_,_,g,_ in VG:
    gp=g+'/Poort'; m=[MV[n]]; GAT[AR].append(_tr(pp(bg,-300,345),MV[n]))
reeks('Poort - hardsteen',comp(P1),[MV['haven'],MV['plein']],'7 Poorten','hardsteen')
sc_=.975/212.8*1000; mesh('Poort - Beeldhouwwerk',beeldhouwwerk(930,1618,3392,sc_,sc_*.62)+np.array([0,-120.,0]),'7 Poorten','hardsteen',[MV['haven'],MV['plein']])
fp=FontProperties(fname=ROOT+'/scripts/lettertype/DejaVuSerifCondensed-Bold.ttf')
def letters(t,h,x,z):
    P=Polygon()
    for p in TextPath((0,0),t,size=100,prop=fp).to_polygons():
        if len(p)>3: P=P.symmetric_difference(Polygon(p).buffer(0))
    a=P.bounds; k=h/(a[3]-a[1]); return shapely.affinity.translate(shapely.affinity.scale(P,k,k,origin=(a[0],a[1])),x-a[0]-(a[2]-a[0])*k/2,z-a[1])
zet('Sluitsteen plein - 1764',_tr(pp(letters('1764',62,0,3170),-189,-184),MV['plein']),'7 Poorten','steendonker'); zet('Sluitsteen haven - B.I. de Roy',_tr(comp([pp(letters(t,h,0,z),-189,-184) for t,h,z in(('B.I.DE ROY',40,3270),('DIR.ET INVENT',30,3195),('1764',42,3105))]),MV['haven']),'7 Poorten','steendonker')
db=bg.buffer(-6).intersection(sbox(-3e3,30,3e3,4e3)); kl=[sbox(x-3,170,x+3,4e3) for x in np.arange(-1275,1276,102)]; kg=sbox(-1080,230,-345,1820); d_=[pp(db.difference(shapely.union_all(kl+[sbox(-5,0,5,4e3),kg.buffer(5).difference(kg.buffer(-4))])),330-70,330),pp(sbox(-1260,40,-8,170).union(sbox(8,40,1260,170)),240,262),pp(sbox(-38,170,38,2880),236,262)]
reeks('Poort - deuren',comp(d_),[MV['haven'],MV['plein']],'7 Poorten','eiken'); reeks('Poort - naden',pp(db,328,340),[MV['haven'],MV['plein']],'7 Poorten','donker')
bt=[(x,z) for x in np.arange(-1160,1170,145) for z in(1970,105)]+[(e*1235,z) for e in(-1,1) for z in range(330,1600,190)]+[(x,z) for x in(-250,-130,130,250,480,600) for z in(960,1060)]+[(x,z) for x in(-1020,-405) for z in(330,420,1640,1740)]
reeks('Poort - bouten',comp([Part.makeSphere(17,V(x,258,z)) for x,z in bt]+[box(-440,-400,232,262,820,1220),buis((-420,235,1080),(-420,185,1080),10),buis((-420,190,1080),(-530,190,1080),10)]),[MV['haven'],MV['plein']],'7 Poorten','zwart'); reeks('Poort - schampijzer',comp([box(e*1560-28,e*1560+28,-190,-120,0,900) for e in(-1,1)]),[MV['haven'],MV['plein']],'7 Poorten','ijzer'); log('poorten')
# ================================================================ 2. kopgevels [F]
KY=[1.79,3.84,6.49,9.20,11.85,13.90]; MK={}
for nm,A_,B_,oost in(('Oostgevel',(XE,0),(XE,B),1),('Westgevel',(-XE,B),(-XE,0),0)):
    M,L,_=vlak(A_,B_); MK[nm]=M; ky=KY if oost else [B-y for y in KY[::-1]]
    o=[(y,.46,'D' if oost and i==3 else 'k1') for i,y in enumerate(ky)]; o=[(u,0. if t=='D' else z,t) for u,z,t in o]+[(y,z,'k2') for y in ky for z in(4.30,7.55)]+[(y,10.96,'k4') for i,y in enumerate(ky) if 0<i<5 and (oost or i!=3)]+[(y,14.54,'k5') for y in ky[2:4]]+([] if oost else [(ky[3],10.30,'L')])
    zs=lambda y:ZG+HG*min(y,B-y)-.05; P=Polygon([(0,-60),(L,-60),(L,zs(0)*1000),(YN*1000,zs(YN)*1000),(0,zs(0)*1000)]); wand(M,P,o,G2+'/'+nm)
    MAS[AR][1].append(_tr(pp(Polygon([(0,10500),(L,10500),(L,ZG*1000-60),(YN*1000,ZN*1000-60),(0,ZG*1000-60)]),2,350),M))
    # witte windveren
    t=math.atan(HG); c=1/math.cos(t); q=[]
    for e in(-1,1):
        f=lambda y,d,e=e:((YN+e*y)*1000,(ZN-HG*y-d*c)*1000)
        for d0,d1,y0 in((-.06,.10,-105),(.10,.34,-70)): q.append(pp(Polygon([f(0,d0),f(YN+.10,d0),f(YN+.10,d1),f(0,d1)]).buffer(0),y0,25))
    zet(nm+' - windveren',_tr(comp(q),M),G2+'/'+nm,'raamwit')
SS=[(g,ty,m) for (g,ty),m in RM.items()]; GT={}
for g,ty,m in SS: GT.setdefault(ty,[]).append((g,m))
NM=dict(H='Verdiepingsvenster',G='Venster begane grond',k1='Kopgevelvenster begane grond',k2='Kopgevelvenster verdieping',k4='Kopgevelvenster zolder',k5='Kopgevelvenster vliering',D='Deur oostgevel',L='Hijsluik westgevel')
for ty,l in GT.items():
    for q,s,kl in SRT[ty][3](): reeks('%s - %s'%(NM[ty],q),s,sum([m for _,m in l],[]),'8 Vensters en deuren','%s'%kl)
log('vensters')
# ================================================================ kroonlijst en goot [F]
prof=[(10,10430),(-38,10430),(-38,10700),(-55,10715),(-70,10760),(-95,10800),(-95,10845),(-330,10860),(-330,10985),(-350,11000),(-350,11030),(-375,11050),(-410,11120),(-452,11190),(-470,11225),(-470,11285),(-430,11300),(-420,11235),(-90,11235),(-90,11330),(10,11330)]
for n,_,_,g,_ in VG: zet('Kroonlijst en goot - '+n,_tr(profiel(prof,-XE*1000-45,XE*1000+45),MV[n]),g,'raamwit'); zet('Goot %s - zinken bak'%n,_tr(box(-XE*1000,XE*1000,-425,-90,11236,11242),MV[n]),g,'zink')
pj=dict(haven=(-30.58,-20.8,-11.55,-3.42,11.5,20.8,30.5),plein=(-30.55,-16.1,-3.4,3.0,15.6,30.55)); pb=comp([buis((0,-85,40),(0,-85,10250),42),buis((0,-85,10250),(0,-260,10420),42),buis((0,-260,10420),(0,-260,11235),42)]+[Part.makeCylinder(52,80,V(0,-85,z)) for z in range(1900,10000,1950)]+[box(-13,13,-80,5,z+20,z+48) for z in range(1900,10000,1950)])
reeks('Regenpijp',pb,[MV[n]*schuif(x*1000,0,0) for n in pj for x in pj[n]],'8 Vensters en deuren','zinkdonker')
# ================================================================ 5. dak [L]
STEEN['lei']=(250,250,4,9); DAKRIJ['lei']=[(i*150.,(i+1)*150.,'lei') for i in range(90)]; XD=XE+.03; yo=-.09; zd=lambda y:ZG+HG*min(y,B-y)
zet('Dak - kap',_tr(Part.Face(Part.makePolygon([V(0,y*1000,z*1000) for y,z in((yo,zd(yo)-.02),(YN,ZN-.02),(B-yo,zd(yo)-.02),(B-.35,10.9),(.35,10.9),(yo,zd(yo)-.02))])).extrude(V((2*XE-.7)*1000,0,0)),schuif((-XE+.35)*1000,0,0)),G5,'leidonker')
zet('Dak - overstek',comp([_tr(pp(Polygon([(yo*1000,zd(yo)*1000-20),(YN*1000,ZN*1000-20),((B-yo)*1000,zd(yo)*1000-20),((B-yo)*1000,zd(yo)*1000-85),(YN*1000,ZN*1000-90),(yo*1000,zd(yo)*1000-85)]),0,390),MK[n_]*schuif(0,-40,0)) if n_=='Oostgevel' else _tr(pp(shapely.affinity.scale(Polygon([(yo*1000,zd(yo)*1000-20),(YN*1000,ZN*1000-20),((B-yo)*1000,zd(yo)*1000-20),((B-yo)*1000,zd(yo)*1000-85),(YN*1000,ZN*1000-90),(yo*1000,zd(yo)*1000-85)]),1,1),0,390),MK[n_]*schuif(0,-40,0)) for n_ in MK]),G5,'leidonker')
DK=dict(haven=(-6,-5,-4,-3,0,3,4,5,6),plein=(-6,-4,-2,-1,0,1,2,4,6))         # dakkapellen per vensteras [F][O]
YV,ZD,ZT=.05,12.78,13.50; hd=.84                  # voorvlak, dakvoet en nok van de dakkapel, halve breedte
def kap_uit(x):                                   # uitsparing in het leien dak, in vlakcoordinaten (u,v)
    k=math.hypot(1,HG); y1=(ZD-ZG)/HG; y2=(ZT-ZG)/HG; return Polygon([(x-hd,-.5),(x+hd,-.5),(x+hd,y1*k),(x,y2*k),(x-hd,y1*k)])
for n,_,_,g,_ in VG:
    n_=V(0,-HG,1); n_.normalize(); u=V(1,0,0); w=n_.cross(u); R3=lambda v,M=MV[n]:V(M.A11*v.x+M.A12*v.y,M.A21*v.x+M.A22*v.y,v.z); o=MV[n].multVec(V(0,0,ZG*1000)); k=math.hypot(1,HG)*1000
    P=sbox(-XD*1000-40,yo*k,XD*1000+40,YN*k).difference(shapely.union_all([shapely.affinity.scale(kap_uit(i*ST),1000,1000,origin=(0,0)) for i in DK[n]])); bekleed((o,R3(u),R3(w),R3(n_)),P,DAKRIJ['lei'],G5+'/Leien')
kb=[];zz=11.36; post=Polygon([(.70,zz),(1.0,zz),(1.0,11.62),(.97,11.72),(.90,11.80),(.86,11.90),(.86,ZD),(.70,ZD)])      # stijlen met uitgezwenkte voet
P_=shapely.union_all([post,shapely.affinity.scale(post,-1,1,origin=(0,0)),sbox(-.71,zz,.71,11.44),sbox(-.86,ZD-.06,.86,ZD+.02)]); km=lambda P:shapely.affinity.scale(P,1000,1000,origin=(0,0))
fr=Polygon([(-.86,ZD+.02),(.86,ZD+.02),(0,ZT-.03)]); y0=YV*1000; hs=(ZT-ZD)/.98; sc=lambda y:ZT-hs*abs(y)
kb=[pp(km(P_),y0,y0+70),pp(km(fr),y0+22,y0+60)]+[pp(km(sbox(-.9,z,.9,z+.008).intersection(fr)),y0+14,y0+24) for z in(12.94,13.10,13.26)]
for e in(-1,1): kb.append(pp(km(Polygon([(0,ZT+.03),(e*1.0,ZT+.03-hs*1.0),(e*1.0,ZT-.06-hs),(0,ZT-.06)]).buffer(0)),y0-90,y0+30))
q=km(sbox(-.70,11.44,.70,ZD-.06)); rk=raam(q,y0+20,38,3,(1,1),.5,'raamdonker','raamdonker',sch=30)
wg=[];zd_=[]                                      # zijwangen en zinken dak
for e in(-1,1):
    X=e*.84*1000; y1=(ZD-ZG)/HG*1000; f=[(X,y0+60,11600),(X,y0+60,ZD*1000),(X,y1+20,ZD*1000)]; wg.append(Part.Face(Part.makePolygon([V(*p) for p in f+f[:1]])).extrude(V(-e*40,0,0)))
    a=(0,y0-100,ZT*1000+30); b=(e*1010,y0-100,(ZT-hs*1.01)*1000+30); ya=lambda z:(z-ZG)/HG*1000; c_=(e*1010,ya(ZT-hs*1.01)+60,(ZT-hs*1.01)*1000+30); d1=(0,ya(ZT)+60,ZT*1000+30); F=Part.Face(Part.makePolygon([V(*p) for p in(a,b,c_,d1,a)])); nn=F.normalAt(0,0); nn=nn if nn.z>0 else nn*-1; zd_.append(F.extrude(nn*14))
    for i in range(1,5):                          # staande naden
        yy=y0-100+i*430; zb_=max(ZT-hs*1.01,ZG+HG*(yy-70)/1000); t_=(ZT-zb_)/hs*1000
        if t_>90: zd_.append(staaf((0,yy,ZT*1000+48),(e*t_,yy,zb_*1000+48),14,24))
zd_.append(buis((0,y0-100,ZT*1000+44),(0,ya(ZT)+60,ZT*1000+44),24)); md=[MV[n]*schuif(i*ST*1000,0,0) for n in DK for i in DK[n]]
reeks('Dakkapel - voorkant',comp(kb),md,G5+'/Dakkapellen','raamwit'); reeks('Dakkapel - wangen',comp(wg),md,G5+'/Dakkapellen','dakzink'); reeks('Dakkapel - zinken dak',comp(zd_),md,G5+'/Dakkapellen','dakzink')
for n__,s,kl in rk: reeks('Dakkapel - '+n__,s,md,G5+'/Dakkapellen',kl)
reeks('Dakkapel - kamer',box(-690,690,y0+150,y0+156,11440,ZD*1000-60),md,G5+'/Dakkapellen','nacht')
zet('Nok - zink',comp([_tr(pp(Polygon([(-190,-190*HG+22),(0,40),(190,-190*HG+22),(190,-190*HG),(0,18),(-190,-190*HG)]),0,(2*XE+.1)*1000),App.Matrix(0,1,0,(-XE-.05)*1000,1,0,0,YN*1000,0,0,1,ZN*1000,0,0,0,1)),buis(((-XE-.05)*1000,YN*1000,ZN*1000+45),((XE+.05)*1000,YN*1000,ZN*1000+45),34)]),G5,'dakzink')
for x,b,d in((-30.28,.72,.72),(-15.7,1.30,.80),(-11.1,.66,.66),(6.65,1.22,1.0),(15.86,.92,.80),(24.77,.96,.72),(30.30,.72,.72)):    # schoorstenen [O]
    zt=20.62; h=[(x-b/2,YN-d/2),(x+b/2,YN-d/2),(x+b/2,YN+d/2),(x-b/2,YN+d/2)]; nm='Schoorsteen x=%.1f'%x
    for i in range(4): M,L,_=vlak(h[i],h[(i+1)%4]); lo=(ZN-HG*d/2-.03); P=sbox(0,lo*1000,L,(zt-.24)*1000) if i%2==0 else Polygon([(0,lo*1000),(L/2,ZN*1000),(L,lo*1000),(L,(zt-.24)*1000),(0,(zt-.24)*1000)]); bekleed(assen(M),P,RJ('sch'),G5+'/Schoorstenen')
    r=lambda o,z0,z1:box((x-b/2-o)*1000,(x+b/2+o)*1000,(YN-d/2-o)*1000,(YN+d/2+o)*1000,z0*1000,z1*1000); zet(nm+' - kern',r(-.003,ZN-.8,zt-.24),G5+'/Schoorstenen','bakvoeg'); zet(nm+' - kop',comp([r(.035,zt-.24,zt-.17),r(.07,zt-.166,zt-.10),r(.035,zt-.096,zt-.03)]),G5+'/Schoorstenen','schoor1'); m_=max(1,round(b/.38)); zet(nm+' - potten',comp([box((x-b/2+b*(i+.5)/m_)*1000-95,(x-b/2+b*(i+.5)/m_)*1000+95,YN*1000-95-130*(d>.75),YN*1000+95+130*(d>.75),(zt-.03)*1000,(zt+.05)*1000) for i in range(m_)]),G5+'/Schoorstenen','donker')
reeks('Ontluchtingspijp',comp([Part.makeCylinder(55,560,V(0,0,-160)),Part.makeCone(95,25,60,V(0,0,440)),Part.makeCylinder(90,25,V(0,0,415))]),[schuif(x*1000,y*1000,zd(y)*1000) for x,y in((1.6,1.75),(2.3,1.15),(6.1,1.55),(9.3,1.6),(-6.0,6.5),(-6.0,9.0))],G5+'/Schoorstenen','staallicht'); log('dak')
# ================================================================ 6. terrein [O][L]
def vl(nm,P,z0,z1,kl): zet(nm,comp([Part.Face([Part.makePolygon([V(x*1000,y*1000,z0*1000) for x,y in q.coords]) for q in[g.exterior]+list(g.interiors)]).extrude(V(0,0,(z1-z0)*1000)) for g in getattr(P,'geoms',[P]) if g.geom_type=='Polygon' and g.area>.05]),G6,kl)
huis=sbox(-XE,0,XE,B).buffer(-.2); XF=40.3; KD=[(-38,-25.4),(-31.5,-23.8),(-20,-22.2),(0,-20.45),(14,-20.1),(29.7,-20.0)]; gr=Polygon(KD+[(XF-.2,-19.4),(XF-.2,-7.6),(31,-6.5),(-34,-6.3),(-34,-24.4)]); gr=gr.intersection(sbox(-34,-30,60,0)); vl('Pad naast het gazon',Polygon(KD+[(30,-6.4),(-38,-6.4)]).intersection(sbox(-38,-30,-34,-6.5)),-.6,-.02,'klinker'); vl('Gazon langs de haven',gr,-.6,.04,'gras')
ber=sbox(37.1,-2.6,XF-.2,14.0); vl('Berm achter het hek',ber,-.6,.04,'gras'); vl('Bestrating',sbox(-38,-6.5,XF,24).difference(shapely.union_all([huis,gr,ber])),-.6,-.02,'klinker'); st_=sbox(-XE-.55,-.55,XE+.55,B+.55).difference(huis.buffer(.1)).difference(shapely.union_all([sbox(-2.2,-2,2.2,1),sbox(-2.2,14,2.2,18)])); vl('Grindstrook langs de gevels',st_,-.3,.0,'halfverharding'); vl('Opsluitband',sbox(-XE-.65,-.65,XE+.65,B+.65).difference(sbox(-XE-.55,-.55,XE+.55,B+.55)).difference(shapely.union_all([sbox(-2.2,-2,2.2,1),sbox(-2.2,14,2.2,18)])),-.3,.03,'hardsteen')
vl('Trottoir Rijtuigweg',sbox(XF,-24,43.6,24),-.6,-.08,'trottoir'); vl('Trottoirband',sbox(43.6,-24,43.75,24),-.6,-.06,'hardsteen'); vl('Rijbaan Rijtuigweg',sbox(43.75,-24,50.2,24),-.6,-.2,'asfalt')
wt=Polygon([(-38,-25.7),(-31.5,-24.1),(-20,-22.5),(0,-20.75),(14,-20.4),(30.2,-20.3),(30.2,-42),(-38,-42)]); vl('Oude haven - water',wt,-2.6,-1.75,'water'); KW=G6+'/Kademuur'
kk=[]
for a,b in list(zip(KD,KD[1:]))+[((30.2,-20.3),(30.2,-42))]:
    if a[0]<30: a,b=(a[0],a[1]-.3),(b[0],b[1]-.3); M,L,_=vlak(a,b); zt=640
    else: M,L,_=vlak(b,a); M,L,_=vlak(a,b); M,L,_=vlak((30.2,-42),(30.2,-20.3)); M,L,_=vlak(a,b); zt=-60
    if a[0]>=30: M,L,_=vlak(b,a); M=vlak((30.2,-20.3),(30.2,-42))[0]
    bekleed(assen(M),sbox(0,-2300,L,zt),RJ('kad'),KW); kk.append(_tr(box(0,L,1,470,-2600,zt),M)); zet('Kademuur - dekzerken %d'%len(kk),_tr(comp([box(x+3,min(L,x+1200)-3,-50,520,zt,zt+110) for x in np.arange(0,L,1200)]),M),KW,'hardsteen')
    if zt>0: M2=vlak((b[0],b[1]+.47),(a[0],a[1]+.47))[0]; bekleed(assen(M2),sbox(0,-50,L,zt),RJ('kad'),KW)
for i_,(a,b) in enumerate((((-38,-42),(-38,-25.4)),((30.2,-42),(-38,-42)))):    # westkop en overkant van het havenbekken [L]
    M,L,_=vlak(a,b); bekleed(assen(M),sbox(0,-2300,L,-60),RJ('kad'),KW); kk.append(_tr(box(0,L,1,470,-2600,-60),M)); zet('Kademuur - dekzerken kop %d'%i_,_tr(comp([box(x+3,min(L,x+1200)-3,-50,520,-60,50) for x in np.arange(0,L,1200)]),M),KW,'hardsteen')
vl('Kade aan de westkop',shapely.union_all([sbox(-41.5,-45,-38.4,24),sbox(-38.5,-25.3,-37.99,24)]),-.6,-.02,'klinker'); vl('Kade aan de overkant',sbox(-38.4,-45,43.6,-42.4),-.6,-.06,'bestrating')
zet('Kademuur - kern',comp(kk),KW,'bakvoeg'); vl('Kade aan de kop van de haven',sbox(30.2,-42,43.6,-19.4).difference(gr).difference(sbox(XF,-24,43.6,-19.4)),-.6,-.08,'bestrating')
# hek met pijlers aan de Rijtuigweg [F][O]
HK=G6+'/Hek aan de Rijtuigweg'
def zuil(x,y,h,z0,z1,n='pyl'):
    for A_,B_ in(((x-h,y-h),(x+h,y-h)),((x+h,y-h),(x+h,y+h)),((x+h,y+h),(x-h,y+h)),((x-h,y+h),(x-h,y-h))): M,L,_=vlak(A_,B_); bekleed(assen(M),sbox(0,z0*1000,L,z1*1000),RJ(n),HK)
    return box((x-h+.004)*1000,(x+h-.004)*1000,(y-h+.004)*1000,(y+h-.004)*1000,z0*1000-60,z1*1000)
PY=[-8.75,-7.15,-2.65,14.1,15.75,20.35]; ke=[]
for y in PY:
    ke+=[zuil(XF,y,.475,-.08,.72),box((XF-.40)*1000,(XF+.40)*1000,(y-.40)*1000,(y+.40)*1000,700,3150)]+[zuil(XF,y,.43,.84+i*.385,.84+i*.385+.345) for i in range(6)]
zet('Hekpijlers - kern',comp(ke),HK,'bakvoeg')
dk=[Part.makeLoft([Part.makePolygon([V(e*a,f*a,z) for e,f in((-1,-1),(1,-1),(1,1),(-1,1),(-1,-1))]) for a,z in((485,720),(430,840))],True,True),box(-450,450,-450,450,3150,3200),box(-500,500,-500,500,3200,3245),box(-545,545,-545,545,3245,3300)]
fp_=Polygon([(-560,3300),(560,3300),(0,3560)]); a_=pp(fp_,-560,560); b_=_tr(a_,kwart(1)); dk.append(a_.fuse(b_)); reeks('Hekpijler - natuursteen',comp(dk),[schuif(XF*1000,y*1000,0) for y in PY],HK,'steendonker')
vk=[(-19.4,-9.2),(-2.2,13.65),(20.8,24.0)]; mu=[];ps=[];ch=[]
for a,b in vk:
    for M in(vlak((XF+.17,a),(XF+.17,b))[0],vlak((XF-.17,b),(XF-.17,a))[0]): bekleed(assen(M),sbox(0,-80,(b-a)*1000,420),RJ('pyl'),HK)
    mu.append(box((XF-.166)*1000,(XF+.166)*1000,a*1000,b*1000,-200,420)); s=Part.Face(Part.makePolygon([V((XF+x)*1000,a*1000,z) for x,z in((-.21,420),(.21,420),(.21,470),(0,560),(-.21,470),(-.21,420))])).extrude(V(0,(b-a)*1000,0)); ch.append(s); m_=max(1,round((b-a)/2.7)); ps+=[a+(b-a)*i/m_ for i in range(m_+1)]
    n_=int((b-a)/.13); reeks('Hek - spijlen %.0f'%a,comp([buis((0,0,540),(0,0,2300),9),Part.makeCone(12,0,80,V(0,0,2300))]),[schuif(XF*1000,(a+(b-a)*(i+.5)/n_)*1000,0) for i in range(n_)],HK,'hekdonker'); reeks('Hek - korte spijlen %.0f'%a,buis((0,0,540),(0,0,1500),8),[schuif(XF*1000,(a+(b-a)*i/n_)*1000,0) for i in range(1,n_)],HK,'hekdonker'); zet('Hek - liggers %.0f'%a,comp([box(XF*1000-9,XF*1000+9,a*1000,b*1000,z,z+42) for z in(720,1380,2130)]),HK,'hekdonker')
zet('Hekmuur - kern',comp(mu),HK,'bakvoeg'); zet('Hekmuur - afdekking',comp(ch),HK,'pijler1'); reeks('Hek - stijlen',comp([box(-24,24,-24,24,500,2420)]),[schuif(XF*1000,y*1000,0) for y in ps],HK,'hekdonker')
def vleugel(L):                                   # poortvleugel, scharnier in de oorsprong, langs +x
    n=int(L/140); g=[box(0,50,-25,25,40,2900),box(L-50,L,-25,25,40,2900)]+[box(0,L,-12,12,z,z+45) for z in(880,1010,1950,2650)]+[buis((50+(L-100)*(i+.5)/n,0,900),(50+(L-100)*(i+.5)/n,0,2830),9) for i in range(n)]; return [('hek',comp(g+[staaf((60,0,2600),(L-300,0,960),40,16)]),'hekdonker'),('plaat',box(20,L-20,-8,8,60,880),'poortgroen')]
def dr(x,y,h): c,s=math.cos(math.radians(h)),math.sin(math.radians(h)); return App.Matrix(c,-s,0,x*1000,s,c,0,y*1000,0,0,1,0,0,0,0,1)
for q,s,kl in vleugel(1780): reeks('Inrijpoort - '+q,s,[dr(XF-.1,-6.68,172),dr(XF-.1,-3.12,-172),dr(XF,16.22,90),dr(XF,19.88,-90)],HK,kl)    # zuidelijke poort open, noordelijke dicht
for q,s,kl in vleugel(720): reeks('Looppoort - '+q,s,[dr(XF,-8.31,90),dr(XF,14.57,90)],HK,kl)
log('terrein')
for nm,(g,l) in MAS.items(): s=fuse(l); c=GAT.get(nm,[]); zet(nm+' - muren',s.cut(comp(c)) if c else s,g,'bakvoeg')
BD=0
for (g,kl),l in sorted(BUF.items()): t=np.concatenate([x for x in l if len(x)] or [np.zeros((0,3,3))]); BD+=len(t); mesh('%s - %s'%(g.split(' ',1)[1].replace('/',' '),kl),t,g,kl)
log('%d driehoeken bekleding'%BD)
_dub=[(round(p_.intersection(t_).area/1e6,2),tuple(round(k/1000,1) for k in a__[0])) for i_,(a__,p_) in enumerate(VLK) for b__,r__ in VLK[:i_] for t_ in[invlak(a__,b__,r__)] if t_ is not None and p_.intersection(t_).area>5e4]; log('DUBBEL: %d %s'%(len(_dub),_dub[:9]))
opslaan()
