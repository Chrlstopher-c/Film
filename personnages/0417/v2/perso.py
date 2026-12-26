import sys,os,math;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import bpy,numpy as np
bpy.ops.wm.read_factory_settings(use_empty=True)
import mats2,meca;meca.M.update(mats2.make());from meca import *
mn=lambda *a:np.minimum.reduce([np.broadcast_to(x,np.shape(a[0])) for x in a]);L_,F_=M['laiton'],M['noir']
sc=bpy.context.scene;sc.render.fps=24
def rect(a,b,ca,cb,wa,wb,r=1.2):   # distance signée à un rectangle arrondi (positif dedans)
    dx=np.abs(a-ca)-wa+r;dy=np.abs(b-cb)-wb+r;return r-np.hypot(np.maximum(dx,0),np.maximum(dy,0))-np.minimum(np.maximum(dx,dy),0)
# ================= BASSIN ET COLONNE =================
for s,m in((-1,L_),(1,F_)):
    plan('Bassin',[[(0,-7),(12,-9),(17,-6),(18,0),(15,6),(7,8),(0,6)],circ(12,-1.5,3.4)],1.1,basis((0,-7,93),(s,0,0),(0,-1,0)),m,.12);plan('Bassin',[[(0,-7),(12,-9),(17,-6),(18,0),(15,6),(7,8),(0,6)],circ(12,-1.5,3.4)],1.1,basis((0,7,93),(s,0,0),(0,-1,0)),m,.12)
    for y in(-7.7,7.7):
        for x,z in((3,97),(9,99),(16,95),(5,87)):vis((s*x,y,z),(0,np.sign(y),0),.42)
    cyl('Entretoise',(s*7,-7,96.5),(s*7,7,96.5),1.1,M['acier']);cyl('Entretoise',(s*16,-7,94),(s*16,7,94),1.,M['acier'])
for k in range(6):
    z=98+k*2.6;lathe('Vertebre',bev([(3.,-.9),(5.6,-.75),(6.,-.4),(6.,.4),(5.6,.75),(3.,.9)],.15),frame((0,3,z),(0,-.04*k,1)),M['fer'] if k%2 else M['acier'],56);lathe('Coussinet',[(4.6,-.5),(4.6,.5)],frame((0,3,z+1.3),(0,0,1)),M['bronze'],40)
for a in(35,145,215,325):
    a=math.radians(a);verin((9*math.cos(a),1+7*math.sin(a),97),(12*math.cos(a),1+9.5*math.sin(a),115),2.6,1.1,.35,ports=False)
flexible([(-5,-4,96),(-8,-8,104),(-5,-6,113)],.7);flexible([(4,-5,96),(6,-9,104),(6,-6,113)],.55,M['cuivre'])
# ================= TORSE =================
def torse(u,v):
    a=2*np.pi*u;z=110+v*45;pr=lambda k:np.interp(v,[0,.04,.16,.4,.66,.82,.92,1.],k)
    rx=pr([15,19,23,27.5,29.5,27.5,20,10.5]);ry=pr([11,14.5,17.5,20,19.5,17.5,14,9]);k=np.hanning(1)
    e=2/2.7;c,s=np.cos(a),np.sin(a);return np.stack([rx*np.sign(c)*np.abs(c)**e,ry*np.sign(s)*np.abs(s)**e+1.5-1.5*v,z],1)
P,N_,T=surface(torse,560,300)
for _ in range(14):    # lissage le long de v
    Q=P.reshape(560,300,3);Q[:,1:-1]=.25*Q[:,:-2]+.5*Q[:,1:-1]+.25*Q[:,2:];Q[:]=.25*np.roll(Q,1,0)+.5*Q+.25*np.roll(Q,-1,0);P=Q.reshape(-1,3)
N_=normals(P,T);x,y,z=P.T;fr=y<1
Sx=np.interp(z,[110,155],[3.,-1.5])-x     # couture K-C03 : positif à droite (laiton)
S=Sx/1.005;D,G=S-1.1,-S-1.1
baie=np.where(fr,rect(x,z,-13.5,125.5,7.6,9.,2.2),-9);baieG=np.where(fr,rect(x,z,14.5,124.5,7.8,7.6,1.),-9);dos=np.where(~fr,rect(x,z,0,133,17,17.5,3),-9)
ep=lambda s:np.hypot(y-0,z-143)-9.6;epD=np.where(x<-14,ep(-1),9.);epG=np.where(x>14,ep(1),9.)
g=.14;zc=137.5
hd=lambda lo,hi:mn(z-lo-g,hi-z-g)
tole('Plastron_D',P,N_,T,mn(D,hd(zc,152.5),epD,-dos-g,(7-y)),L_,seed=2);tole('Ventre_D',P,N_,T,mn(D,hd(113,zc),-baie-g,-dos-g,7-y,epD),L_,seed=5)
tole('Flanc_D',P,N_,T,mn(D,hd(113,152.5),y-7-g,-dos-g,epD),M['bronze'],seed=8);tole('Ceinture_D',P,N_,T,mn(D,hd(110.4,113)),M['bronze'],riv=(1.2,3.,.24))
for k,(a,b) in enumerate([(113,117.5),(117.5,131.6),(131.6,138.5),(138.5,146),(146,152.5)]):tole('Virole_G',P,N_,T,mn(G,hd(a,b),-baieG-g,-dos-g,epG),F_,seed=20+k,riv=(.7,1.5,.27),bosse=.2,t=.42,rmat=F_)
tole('Ceinture_G',P,N_,T,mn(G,hd(110.4,113)),F_,riv=(1.2,2.4,.3),rmat=F_)
tole('Couture_a',P,N_,T,mn(S,1.05-S,hd(110.4,153),-dos),L_,t=1.5,r=.25,riv=None);tole('Couture_b',P,N_,T,mn(-S,1.05+S,hd(110.4,153),-dos),F_,t=1.6,r=.25,riv=None)
for zz_ in np.arange(112.5,152,3.1):
    i=np.where((np.abs(z-zz_)<.25)&(np.abs(S)<.4)&fr)[0]
    if len(i):i=i[np.abs(S[i]).argmin()];p=V3(P[i])+V3(N_[i])*1.0;vis(p-UX*1.15,-UX,.42);vis(p+UX*1.15,UX,.42)
# doublure sombre
f=mn(-baie-.2,-baieG-.2,-dos-.2,epD-.2,epG-.2);v,n,t,ff=split(P,N_,T,f,0);v,n,t,ff=keep(v,n,t,ff,0);mesh('Doublure',v-n*.25,t,M['dark'])
for q,r in((baie,L_),(baieG,F_)):tole('Cadre',P,N_,T,mn(q+1.15,-q-.0),r,base=.35,t=.5,r=.3,riv=(.58,2.1,.2))
mesh('Cloison',*(lambda W:(W,[(0,1,2,3)]))([(-26,6,112),(26,6,112),(26,6,152),(-26,6,152)]),M['dark'],False)
# --- baie droite : multiplicateur 10:1 (piston vapeur Ø 70,8 -> plongeur Ø 22,4 mm : rapport des surfaces 10)
c=V3((-14.5,-8.5,0));lathe('Cyl_vapeur',bev([(0,116.2),(4.6,116.2),(4.6,117.),(4.05,117.2),(4.05,123.8),(4.6,124.),(4.6,124.9),(1.9,124.9),(1.9,125.7),(1.2,125.8)],.12),frame(c,UZ),M['laiton2'],72);couronne_vis(frame(c+UZ*124.9,UZ),3.6,8,.26)
o=cyl('Plongeur',c+UZ*124.5,c+UZ*130,1.12,M['chrome'],.03);o.driver_add('location',2).driver.expression='1.1*sin(frame/24*5.2)'
lathe('Cyl_huile',bev([(1.3,128.6),(2.6,128.6),(2.6,129.3),(2.2,129.5),(2.2,133.6),(1.2,134.4),(0,134.4)],.1),frame(c,UZ),M['acier'],48)
for dx in(-1,1):cyl('Colonne',c+V3((dx*3.9,0,124.9)),c+V3((dx*3.9,0,133.4)),.38,M['chrome']);vis(c+V3((dx*3.9,0,133.3)),UZ,.36)
plan('Traverse',[rrect(10,3.6,.8),circ(0,0,2.25),circ(-3.9,0,.36),circ(3.9,0,.36)],.7,Matrix.Translation(c+UZ*132.9),M['fer'],.08)
conduite([c+V3((3.9,-1,118)),c+V3((6,-2.2,121)),c+V3((5.6,-1.5,128)),c+V3((4,3,136))],.55,M['cuivre']);conduite([c+V3((0,-1.4,133.6)),c+V3((-2.5,-3,133)),c+V3((-5.6,-1,130)),c+V3((-7,4,134))],.32,L_);graisseur(c+V3((0,-2.2,131.5)),-UY,.3);tiroir=plan('Tiroir',[rrect(2.4,4.4,.4)],1.8,basis(c+V3((0,-4.6,120.4)),UX,-UY),M['fer'],.12);cyl('Tige_tiroir',c+V3((0,-5,122)),c+V3((0,-5,127)),.2,M['chrome'])
# --- baie gauche : treuil à chaînes de la série III
w=V3((14.5,-9.5,124.5))
for (dx,dz,zt,sp,rr) in((-2.6,-1.2,24,.12,M['laiton']),(3.6,.4,12,-.24,M['fer'])):o=roue('Roue_treuil',.2 if 0 else .2,zt*1 if 0 else zt,1.0,basis(w+V3((dx,0,dz)),UX,-UY),rr,hole=.55,spokes=5 if zt>20 else 0);o.scale=(1.0,1.0,1.0)
bpy.context.view_layer.update()
def paire(o1,o2,m,z1,z2,Mx1,al,sp):   # place o2 en prise exacte avec o1
    a=m*(z1+z2)/2;Mx2=Mx1@Matrix.Translation((a*math.cos(al),a*math.sin(al),0))@Matrix.Rotation(al+math.pi+math.pi/z2+al*z1/z2,4,'Z');o2.matrix_world=Mx2;return Mx2
ro=[o for o in bpy.data.objects if o.name.startswith('Roue_treuil')];mx=basis(w+V3((-2.4,-.4,-1.)),UX,-UY);ro[0].matrix_world=mx;m2=paire(ro[0],ro[1],.2,24,12,mx,.35,0);turn(ro[0],.12);turn(ro[1],-.24)
for q in(mx,m2):lathe('Axe_treuil',bev([(0,1.1),(.5,1.1),(.62,.9),(.62,-6)],.06),q,M['acier'],24)
P0=m2.translation;lathe('Tambour',bev([(1.1,-4),(1.9,-4),(1.9,-3.7),(1.35,-3.5),(1.35,-1.4),(1.9,-1.2),(1.9,-.8),(1.1,-.8)],.05),m2,M['fer'],40)
for k in range(5):plan('Barreau',[rrect(.75,15.6,.3)],.5,basis((8.1+k*3.2,-18.1+.035*(k*3.2-6.4)**2,124.5),UX,-UY),F_,.1)
# manomètre K-C07 et prise de pression
i=((P-np.array([-13,-19,144.6]))**2).sum(1).argmin();GM=frame(V3(P[i])+V3(N_[i])*.4,V3(N_[i])+V3((0,-.5,.1)));cadran(GM,4.1,20,16,11.5);q=GM@V3((0,0,1.));conduite([q-UZ*3.6,q+V3((-1.4,-.6,-6)),q+V3((-2.6,.4,-9.5))],.36,M['cuivre'])
v0=q+V3((-1.2,-1.3,-5.4));lathe('Vanne',bev([(0,.4),(.35,.4),(.45,-.6),(0,-.6)],.05),frame(v0,-UY),L_,20);o=lathe('Volant',bev([(.85,.5),(1.05,.4),(1.05,.7),(.85,.7),(.85,.5)],.05),frame(v0,-UY),M['redink'],32);cyl('Volant_b',v0-UY*.58-UX*.95,v0-UY*.58+UX*.95,.1,M['fer']);cyl('Volant_b',v0-UY*.58-UZ*.95,v0-UY*.58+UZ*.95,.1,M['fer'])
i=((P-np.array([13,-18,143]))**2).sum(1).argmin();plaque_id(V3(P[i])+V3(N_[i])*.62,N_[i],[('SERIE III',.95),('AN 52',.8)],8,3.2,F_)
i=((P-np.array([-3.5,-19,115.5]))**2).sum(1).argmin()
i=((P-np.array([-13,-19,114.8]))**2).sum(1).argmin();plaque_id(V3(P[i])+V3(N_[i])*.55,N_[i],[('PROPRIETE DE LA FONDERIE',.52)],9.6,1.2)
# ================= DOS =================
A=V3((-6.5,24,116));R=10.4   # accumulateur K-E07 sous 25 mm de laine de laitier
lathe('Accumulateur',bev([(0,-2.6),(5,-2.4),(8.4,-1),(R-.5,0),(R,.8),(R,40.5),(R-.5,41.5),(8.4,43),(5,44.4),(0,44.7)],.5,5),frame(A,UZ),M['fer'],96)
for h in(3,13,23,33,39.5):
    lathe('Cerclage',bev([(R,-.8),(R+.4,-.7),(R+.4,.7),(R,.8)],.08),frame(A+UZ*h,UZ),L_,96);q=np.arange(26)*2*np.pi/26;rivets(np.stack([A.x+(R+.4)*np.cos(q),A.y+(R+.4)*np.sin(q),q*0+A.z+h],1),np.stack([np.cos(q),np.sin(q),q*0],1),.22,M['acier'])
plan('Bac_batterie',[rrect(13,30,1.)],15,basis((12.5,23,131),UX,UY),F_,.3);
for k in range(2):
    for j in range(5):lathe('Borne',bev([(0,.9),(.5,.9),(.6,.7),(.6,0)],.06),frame((8.5+k*7,17.5+j*2.7,146),UZ),M['cuivre'],20);
    plan('Barrette',[rrect(1.1,11.8,.3)],.25,Matrix.Translation((8.5+k*7,22.9,146.65)),M['cuivre'],.04)
cyl('Verrou',(12.5,31,140),(12.5,33,140),2.2,L_);plan('Poignee',[rrect(6,1.3,.5)],1.,basis((12.5,33.6,140),(1,0,.5),UY),M['acier'],.15)
for x_,y_,z0,z1,r,m in((-19,17,130,186,2.7,'fer'),(-12.5,20,162,178,2.1,'cuivre'),(-25,18,124,169,1.7,'laiton')):   # K-C06
    lathe('Cheminee',bev([(r,z0),(r,z1-4),(r*1.35,z1-2),(r*1.35,z1-.2),(r*1.12,z1),(r*1.05,z1-1.6),(r*.84,z1-4),(r*.84,z1-12),(0,z1-12.1)],.14),frame((x_,y_,0),UZ),M[m],72)
    for h in np.arange(z1-8,z0+2,-8.5):lathe('Bride',bev([(r,-.6),(r*1.28,-.6),(r*1.28,-.06),(r*1.2,0),(r*1.28,.06),(r*1.28,.6),(r,.6)],.05),frame((x_,y_,h),UZ),M['laiton2'],64);couronne_vis(frame((x_,y_,h+.6),UZ),r*1.14,6,.2)
conduite([(-19,17,131),(-18,14,124),(-13,12,120)],1.3,M['fer']);conduite([(-12.5,20,163),(-10,21,161.5),(-7,24,160.5)],1.,M['cuivre'])
lathe('Soupape',bev([(0,5.2),(.6,5.2),(.6,4.4),(1.3,4.2),(1.3,1.),(1.7,.8),(1.7,0)],.1),frame((-2.5,25,160),UZ),M['laiton2'],32)
# ================= EPAULES, BRAS =================
SD,SG=V3((-35.5,-.5,143)),V3((35.5,-.5,143))
for s,C,m in((-1,SD,L_),(1,SG,F_)):
    X=V3((s,0,0));lathe('Rotule_epaule',bev([(0,-12),(8.8,-12),(9.2,-11),(9.2,-9.6),(7.6,-9.2),(7.6,-4.),(8.4,-3.6),(8.4,3.5),(7.8,4.2),(5.2,5.),(5.2,5.6),(0,5.7)],.25),frame(C,X),m,96);couronne_vis(frame(C+X*4.2,X),6.5,12,.42,.1);lathe('Capuchon',bev([(0,2.6),(2.2,2.4),(3.6,1.4),(4.2,0)],.3),frame(C+X*5.4,X),M['laiton2'] if s<0 else M['fer'],48);graisseur(C+X*7.9,X,.5)
# couronne dentée module 2 du rotor d'épaule (droite) et son pignon
mx=frame(SD-UX*-6.4,-UX);o1=roue('Couronne_epaule',.2,84,1.5,mx,M['acier'],hole=7.5);turn(o1,fn='0.10*sin(frame/24*1.1)')
o2=roue('Pignon_epaule',.2,14,1.9,mx,M['laiton2'],hole=.6);paire(o1,o2,.2,84,14,mx,math.radians(62),0);turn(o2,fn='-0.60*sin(frame/24*1.1)');q=o2.matrix_world.translation if 0 else mx@V3((.2*49*math.cos(math.radians(62)),.2*49*math.sin(math.radians(62)),0));cyl('Moteur_epaule',q-UX*1,q+UX*5,2.1,M['fer'],.2);cyl('Arbre',q-UX*2.2,q,.6,M['acier'])
# spallières
def spal(C,s,rows,mats_):
    ax=V3((s*.62,-.12,.78));F=frame(C+V3((s*1.5,0,-1.)),ax)
    for k,(a0,a1,R) in enumerate(rows):
        th=np.radians(np.linspace(a0+.01,a1,22));pr=[(R*math.sin(t),R*math.cos(t)) for t in th];e=pr[-1];ct,st=math.cos(th[-1]),math.sin(th[-1]);rim=[(e[0]+st*x_+ct*y_,e[1]+ct*x_-st*y_) for x_,y_ in((.0,.03),(.28,.08),(.4,.3),(.28,.55),(0,.6),(-.35,.45),(-.45,0))]
        lathe('Spalliere',pr+rim,F,mats_[k],160,sharp=50);n=int(2*np.pi*R*math.sin(math.radians(a1-5))/2.6);t=math.radians(a1-4.5);a=np.arange(n)*2*np.pi/n
        rivets([F@V3((R*math.sin(t)*math.cos(q),R*math.sin(t)*math.sin(q),R*math.cos(t))) for q in a],[F.to_3x3()@V3((math.sin(t)*math.cos(q),math.sin(t)*math.sin(q),math.cos(t))) for q in a],.3,M['laiton2'] if s<0 else F_)
spal(SD,-1,[(0,33,13.4),(30,50,13.0),(47,66,12.6)],[L_,M['fer'],M['bronze']]);spal(SG,1,[(0,58,13.6)],[F_])
i=frame(SD+V3((-1.5,0,-1.)),V3((-.62,-.12,.78)));vis(i@V3((0,0,13.3)),i.to_3x3()@UZ,.9)
# --- bras droit hydraulique (R-M05)
ED,WD=V3((-43,-5,108)),V3((-40,-31,95));ax=V3((1,-.1,.12)).normalized()
u=(ED-SD).normalized();U0=SD+u*6-UX*3
for off in(-3.7,3.7):longeron(U0,ED,ax,4.6,3.9,.9,off,L_,4)
cyl('Arbre_bras',U0-u*2,ED,1.7,M['acier'],.1);tourillon(U0,ax,4.4,8.8,M['laiton2']);tourillon(ED,ax,4.7,9.6,M['laiton2'],n=10)
f=(WD-ED).normalized();lev=ED-f*0+ (V3((0,-1,0))*.9+UZ*-.2).normalized()*0
att=ED+f*5.5+UZ*.6                                                       # bras de levier 55 mm, K-H04
pp=verin(U0+V3((0,-6.4,-1.5)),att+V3((0,-1.4,1.6)),4.4,1.8,.42,M['fer']);pq=verin(U0+V3((0,5.6,-1.5)),ED+V3((0,6.2,1)),3.2,1.4,.3,M['fer'])
for off in(-3.,3.):longeron(ED,WD,ax,4.4,3.,.8,off,L_,3)
Mx=basis(ED,f,ax);o=plan('Secteur_dente',involute(.2,42,hole=2.2),1.1,Mx,M['acier'],.05);turn(o,fn='0.05*sin(frame/24*1.1)')
g0=ED+f*9;[lathe('Moteur_doigt',bev([(0,0),(1.05,0),(1.05,4.6),(.8,4.8),(.4,4.8),(.4,5.6)],.08),frame(g0+ax*dx+f.cross(ax)*dy,f),M['cuivre'] if (k%2) else M['fer'],28) for k,(dx,dy) in enumerate([(-1.3,2.9),(1.3,2.9),(-1.3,-2.9),(1.3,-2.9),(-1.4,.3),(1.4,.3)])]
for k,(dx,dy) in enumerate([(-1.3,2.9),(1.3,2.9),(-1.3,-2.9),(1.3,-2.9)]):lathe('Tambour_cable',bev([(0,0),(1.1,0),(1.1,.2),(.8,.3),(.8,1.1),(1.1,1.2),(1.1,1.4),(0,1.4)],.04),frame(g0+f*5.8+ax*dx+f.cross(ax)*dy,f),M['laiton2'],28)
flexible([SD+V3((3,-6,-7)),SD+V3((-3,-13,-14)),pp[0]+V3((-2,-3,3)),pp[0]],.5);flexible([SD+V3((3,-5,-9)),SD+V3((1,-13,-20)),pp[1]+V3((3,-3.4,2)),pp[1]],.5,M['laiton']);flexible([SD+V3((2,6,-8)),U0+V3((4,9,-8)),ED+V3((5.5,6,3)),ED+f*6+ax*4.6,g0+f*2+ax*3.4],.55,M['fer'])
tourillon(WD,ax,3.3,7.4,M['laiton2'],gr=True)
# poignet différentiel conique module 1
hd_=V3((.12,-.80,-.58)).normalized();mx=frame(WD+hd_*3.6,hd_);lathe('Bague_poignet',bev([(0,-1),(3.3,-1),(3.3,-.2),(3.7,0),(3.7,.9),(3.1,1.1),(0,1.1)],.1),mx,M['acier'],64);couronne_vis(mx,2.6,8,.2,1.05)
def main_droite(W,h,ax,sc_=1.):
    n=h.cross(ax).normalized();n=n if n.y<0 or n.z>0 else -n;B=lambda a,b,c:W+ax*a+h*b+n*c
    pl=[[(-4.2,0),(4.2,0),(4.8,3),(4.6,8.2),(-4.6,8.2),(-4.8,3)]];
    for c_,m in((1.35,L_),(-1.35,M['laiton2'])):plan('Paume',[pl[0],circ(0,3.7,1.5),circ(-2.7,3.4,.6),circ(2.7,3.4,.6)],.5,basis(B(0,0,c_),ax,n)if 0 else Matrix.Translation(B(0,0,c_))@Matrix((ax,h,ax.cross(h))).transposed().to_4x4(),m,.1)
    for x_ in(-3.6,3.6):cyl('Entretoise',B(x_,1.2,-1.4),B(x_,1.2,1.4),.4,M['acier']);vis(B(x_,1.2,1.6),n,.24);vis(B(x_,7,1.6),n,.2)
    fl=n*(-1)
    def doigt(base,d,ln,cur,r,axd):
        p=base
        for k,(l,c_) in enumerate(zip(ln,cur)):
            d=(Matrix.Rotation(c_,3,axd)@d).normalized();q=p+d*l
            lathe('Articulation',bev([(0,-r*1.25),(r*.8,-r*1.25),(r*1.05,-r*1.05),(r*1.05,r*1.05),(r*.8,r*1.25),(0,r*1.25)],.05),frame(p,axd),M['laiton2'],28);vis(p+axd*r*1.25,axd,r*.26,kind='fendue');vis(p-axd*r*1.25,-axd,r*.26,kind='fendue')
            for o in(-1,1):plan('Phalange',[capsule(l,r*.95,r*.82,8),circ(l*.5,0,r*.34,12)],r*.36,basis(p+axd*o*r*.72,d,axd),L_ if k<2 else M['acier'],.03)
            cyl('Tendon',p+d.cross(axd)*r*.75,q+d.cross(axd)*r*.65,.06,M['chrome'],.01,8);cyl('Tendon',p-d.cross(axd)*r*.75,q-d.cross(axd)*r*.65,.06,M['chrome'],.01,8);p=q
        lathe('Tampon',bev([(0,-r*.95),(r*.75,-r*.95),(r*.95,-r*.7),(r*.95,r*.7),(r*.75,r*.95),(0,r*.95)],.06),frame(p,axd),M['bronze'],28)
    sgn=1
    for k,x_ in enumerate((-3.6,-1.2,1.2,3.6)):doigt(B(x_,8.6,0),(h+ax*x_*.02),[4.6,3.4,2.5] if k in(1,2) else [4.2,3.0,2.3],[sgn*(.32+.07*k),sgn*(.42+.05*k),.35],.86,ax)
    doigt(B(4.6,3.,-.6),(h*.55+ax*.75-n*.1),[4.4,3.2],[.35,.4],1.0,(h*.7-ax*.6+n*.45).normalized())
    for x_ in(-2.4,0,2.4):flexible([B(x_*.6,-3.5,2.4),B(x_*.8,0,2.9),B(x_,5,2.3),B(x_,8,1.2)],.2,M['laiton'],False)
main_droite(WD+hd_*5.2,hd_,ax)
# --- bras gauche série III : chaînes, contrepoids, pince à trois mors
EG,WG=V3((45,-4,107)),V3((46,-24,86));axg=V3((1,.12,0)).normalized();u=(EG-SG).normalized();U1=SG+u*6+UX*3
for off in(-4.1,4.1):longeron(U1,EG,axg,5.2,4.4,1.2,off,F_,3)
tourillon(U1,axg,5.,10.4,F_,n=6);tourillon(EG,axg,5.2,11.2,F_,n=6)
def pignon_chaine(p,ax_,z_,ep_=.6):
    r=.635/math.sin(math.pi/z_);Lp=[]
    for i in range(z_):
        for da,rr in((-.5,-.32),(-.28,-.18),(-.13,.38),(.13,.38),(.28,-.18)):a=2*np.pi*(i+da)/z_;Lp.append(((r+rr)*math.cos(a),(r+rr)*math.sin(a)))
    return plan('Pignon_chaine',[Lp]+[circ(r*.58*math.cos(a),r*.58*math.sin(a),r*.19,16) for a in np.arange(5)*1.2566],ep_,frame(p,ax_),M['acier'],.04),r
_,r1=pignon_chaine(U1+axg*5.9,axg,18);_,r2=pignon_chaine(EG+axg*6.3,axg,18);n_=axg.cross(u).normalized();a_=U1+axg*5.9;b_=EG+axg*6.3;rr=r1
arc=lambda c_,s0:[c_+n_*rr*math.cos(t)*s0+u*rr*math.sin(t)*(1) for t in()]
pts=[a_+n_*rr]+[a_+n_*rr*math.cos(t)-u*rr*math.sin(t) for t in np.linspace(.5,2.64,5)]+[a_-n_*rr]+[a_-n_*rr+(b_-a_)*t for t in(.25,.5,.75)]+[b_-n_*rr]+[b_-n_*rr*math.cos(t)+u*rr*math.sin(t) for t in np.linspace(.5,2.64,5)]+[b_+n_*rr]+[b_+n_*rr+(a_-b_)*t for t in(.25,.5,.75)];chaine(pts)
fg=(WG-EG).normalized()
for off in(-3.2,3.2):longeron(EG,WG,axg,4.8,3.8,1.1,off,F_,2)
lathe('Contrepoids',bev([(0,-3.8),(3.8,-3.8),(4.2,-3.2),(4.2,3.2),(3.8,3.8),(0,3.8)],.3),frame(EG-fg*7.6,axg),M['fer'],56);longeron(EG,EG-fg*7.6,axg,3,2.4,.9,-4.6,F_,0);longeron(EG,EG-fg*7.6,axg,3,2.4,.9,4.6,F_,0);ressort(EG+fg*4+UZ*4.2,WG-fg*4+UZ*3.2,1.15,.22,11);cyl('Bielle',EG+fg*3+V3((0,-3.4,-1)),WG-fg*2.6+V3((0,-3.,-1)),.65,M['chrome'])
tourillon(WG,axg,4.,8.6,F_,n=6);hg=V3((0,-.42,-.91)).normalized();mx=frame(WG+hg*4.2,hg);lathe('Tete_pince',bev([(0,-1.6),(3.6,-1.6),(4.4,-.6),(4.4,2.2),(3.6,3.2),(0,3.2)],.2),mx,F_,64);couronne_vis(mx,3.6,9,.3,2.75)
SH=mx@V3((0,0,9.5))
for k in range(3):
    a=k*2*np.pi/3+.5;e=mx.to_3x3()@V3((math.cos(a),math.sin(a),0));t=hg.cross(e);p0=mx@V3((3.7*math.cos(a),3.7*math.sin(a),2.4));p1=p0+hg*4.6+e*2.9;p2=p1+hg*5.6-e*2.7
    for o in(-1,1):plan('Mors',[capsule((p1-p0).length,1.35,1.2,10)],.6,basis(p0+t*o*.95,p1-p0,t),F_,.08)
    for q,r in((p0,1.2),(p1,1.15)):lathe('Pivot_mors',bev([(0,-1.6),(r*.7,-1.6),(r*.8,-1.3),(r*.8,1.3),(r*.7,1.6),(0,1.6)],.06),frame(q,t),M['acier'],28)
    plan('Mors_bout',[[(0,1.),(3,1.2),(6.4,.5),(6.9,-.4),(6.0,-1.2),(3,-1.3),(0,-1.)]],1.5,basis(p1,p2-p1,t),M['fer'],.16);cyl('Biellette',mx@V3((1.6*math.cos(a),1.6*math.sin(a),3.)),p0+hg*2.6+e*1.6,.3,M['chrome'])
# pelle de chauffeur tenue dans la pince
d=V3((.05,.0,1)).normalized();q0=SH;sh=q0-d*(q0.z-34);cyl('Manche',sh,q0+d*46,1.45,M['fer'],.2);lathe('Pommeau',bev([(0,0),(2,.2),(2.6,1.6),(2,3),(0,3.3)],.4),frame(q0+d*45,d),M['laiton2'],32)
for h in(4,24,38):lathe('Bague_manche',bev([(1.45,0),(1.9,.1),(1.9,1.6),(1.45,1.7)],.08),frame(sh+d*h,d),L_,32)
gu=np.linspace(-1,1,29);gv=np.linspace(0,1,36);VV=[(13.5*a*(1-.12*b**6-.18*(1-b)**3),-3.2*(1-a*a)*(.35+.65*(1-b))+4.*(a**4)*(1-.75*b)-2.+3*b*b,-32*b) for a in gu for b in gv];FF=[(i*36+j,i*36+j+1,(i+1)*36+j+1,(i+1)*36+j) for i in range(28) for j in range(35)];o=mesh('Pelle',VV,FF,M['chrome'] if 0 else M['acier']);o.location=sh;m=o.modifiers.new('s','SOLIDIFY');m.thickness=.5;m=o.modifiers.new('b','BEVEL');m.width=.12;m.segments=2;lathe('Douille',bev([(1.5,3),(2.1,2.8),(2.6,-3),(1.,-9),(0,-9.2)],.2),frame(sh,d),M['fer'],32)
# ================= JAMBES =================
HD,KD,AD=V3((-14,-1,91)),V3((-18,-8,50)),V3((-17,1,15));HG,KG,AG=V3((14,-1,91)),V3((18,-3,49)),V3((21,8,15))
def jambe(H,K,A_,m,m2,s,serie):
    a=V3((1,0,0));tourillon(H,a,6.2,11,m,n=10);tourillon(K,a,5.4,11.4,m,n=8);tourillon(A_,a,4.2,10.4,m,n=6)
    for off in(-4.,4.):longeron(H,K,a,5.8,4.9,1.1,off,m,4);longeron(K,A_,a,4.9,3.6,1.,off,m,4)
    if serie==7:
        q=verin(H+V3((0,-6.5,-7)),K+V3((0,-6.6,1.5)),4.8,2.,.3);w_=verin(K+V3((0,6.6,-3)),A_+V3((0,6,2.5)),4.,1.7,.4);flexible([H+V3((-6,-3,5)),H+V3((-9,-9,-6)),q[0]],.55);flexible([H+V3((-6,2,3)),H+V3((-10,-4,-16)),q[1]+V3((-1,-3,1)),q[1]],.55,M['cuivre']);flexible([H+V3((-6,5,0)),H+V3((-8,9,-22)),K+V3((-6.5,7,4)),K+V3((-5,3,-9))],.55)
        cm=frame(K+a*-6.6,-a);o=roue('Roue_genou',.2,36,.9,cm,M['laiton2'],hole=.9,spokes=5);turn(o,fn='0.12*sin(frame/24*1.1)');plan('Cremaillere',[[(-1,-7),(-.2,-7)]+[p for i in range(22) for p in((-.2,-6.9+i*.628),(.2,-6.75+i*.628),(.2,-6.55+i*.628),(-.2,-6.4+i*.628))]+[(-.2,7),(-1,7)]],.8,basis(K+V3((-6.6,-4.05-.0,0)),(0,1,0),(-1,0,0)) if 0 else Matrix.Translation(K+V3((-6.6,-3.85,0)))@Matrix((V3((0,1,0)),V3((0,0,1)),V3((1,0,0)))).transposed().to_4x4(),M['acier'],.03)
    else:
        ressort(H+V3((0,-7,-9)),K+V3((0,-6.4,3)),2.5,.5,11,M['fer']);cyl('Guide_ressort',H+V3((0,-7,-6)),K+V3((0,-6.4,2)),1.1,M['chrome']);cyl('Bielle_jambe',H+V3((5.9,4,-2)),K+V3((6.2,5,2)),1.,M['chrome']);cyl('Bielle_mollet',K+V3((0,6.2,-2)),A_+V3((0,5.6,3)),1.1,M['chrome']);ressort(K+V3((0,6.2,-9)),A_+V3((0,5.8,5)),1.9,.4,9,M['fer'])
        for q,r in((H+V3((5.9,4,-2)),1.9),(K+V3((6.2,5,2)),1.8)):lathe('Tete_bielle',bev([(0,-1.1),(r,-1.1),(r*1.1,-.8),(r*1.1,.8),(r,1.1),(0,1.1)],.08),frame(q,a),M['bronze'],32)
    # tôles de cuisse et de tibia
    for (p,q,r0,r1,sg) in((H,K,8.2,7.2,.72),(K,A_,7.,5.6,.8)):
        L=(q-p).length;Mx=basis(p,q-p,a);pt=[(L*x_,y_) for x_,y_ in((.2,-.5),(.75,-.5))]
        for off in(-5.6 if s<0 else 5.6,):
            plan('Tole_jambe',[[(L*.24,-r0*.55),(L*.34,-r0*.72),(L*.7,-r1*.62),(L*.8,-r1*.4),(L*.8,r1*.4),(L*.7,r1*.62),(L*.34,r0*.72),(L*.24,r0*.55)]],.6,Mx@Matrix.Translation((0,0,off)),m2,.12)
            for x_,y_ in((.29,-.45),(.29,.45),(.74,-.36),(.74,.36),(.5,-.55),(.5,.55)):vis(Mx@V3((L*x_,r0*y_,off+np.sign(off)*.3)),a*np.sign(off),.34)
    # sabot ferré : semelle, lames, crampons
    F0=V3((A_.x,A_.y-5,0));sole=[(-6.4,-15),(-3.5,-19),(3.5,-19),(6.4,-15),(7.2,-4),(6.2,8),(4.2,12),(-4.2,12),(-6.2,8),(-7.2,-4)]
    plan('Semelle',[sole],1.7,Matrix.Translation(F0+UZ*2.),m,.25);plan('Fer',[[(x_*1.06,y_*1.04) for x_,y_ in sole],[(x_*.72,y_*.76) for x_,y_ in sole]],1.,Matrix.Translation(F0+UZ*.65),M['acier'],.15)
    for x_ in(-4.6,-1.6,1.6,4.6):plan('Lame',[[(-17.5,0),(-17.5,.7),(-9,2.6),(0,5.9),(8,8.6),(8.6,7.9),(1,4.8),(-9,1.6)]],2.3,Matrix.Translation(F0+V3((x_,0,3.)))@Matrix((V3((0,1,0)),V3((0,0,1)),V3((1,0,0)))).transposed().to_4x4(),M['acier'] if abs(x_)>2 else M['fer'],.1)
    plan('Bride_lames',[rrect(13.4,2.4,.4)],.8,basis(F0+V3((0,-9,6.1)),UX,V3((0,-.32,.95))),m,.12);[vis(F0+V3((x_,-9.2,6.5)),V3((0,-.32,.95)),.42) for x_ in(-5.6,5.6)]
    for off in(-4.2,4.2):longeron(A_,F0+V3((0,6,4.)),a,3.4,3.,1.,off,m,0)
    for x_,y_ in((-5,-12),(5,-12),(-5.6,-1),(5.6,-1),(-4,7),(4,7)):vis(F0+V3((x_,y_,2.8)),UZ,.4)
jambe(HD,KD,AD,L_,M['bronze'],-1,7);jambe(HG,KG,AG,F_,F_,1,3)
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'tete.py')).read())
for m_ in bpy.data.materials:m_.use_fake_user=True
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('0417-v2.blend'),compress=True);print('OBJETS',len(bpy.data.objects))
