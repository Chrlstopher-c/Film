# ================= COU ET TETE =================
CT=V3((0,-7,171))
for k in range(5):lathe('Bague_cou',bev([(4.6,-.8),(6.4,-.6),(6.4,.6),(4.6,.8)],.12),frame((0,-1.-k*.9,154+k*1.9),(0,-.35,1)),M['fer'] if k%2 else M['acier'],64)
lathe('Collerette',bev([(9.4,0),(11.6,0),(12.4,.8),(12.4,2.2),(11.2,3.),(9.4,2.6)],.2),Matrix.Translation((0,0,152.2))@Matrix.Diagonal((1.,.86,1,1)),M['bronze'],96)
cou=[(-150,.62,'cuivre'),(-128,.42,'fer'),(-106,.5,'laiton'),(-84,.34,'acier'),(-62,.66,'bronze'),(150,.6,'cuivre'),(118,.44,'fer'),(88,.36,'acier'),(60,.55,'laiton')]      # neuf conduites du cou, voir tuyauterie-du-cou.md
for a,r,m in cou:
    a=math.radians(a);d=V3((math.sin(a),-math.cos(a),0));p=[V3((0,0,152.5))+d*9.4,V3((0,-1.6,157))+d*(9.6+r),V3((0,-3.4,162))+d*7.6];(flexible if m=='fer' else conduite)(p,r,M[m])
def tete(u,v):
    a=2*np.pi*u;t=np.pi*(v*.998+.001);z=-np.cos(t);s=np.sin(t)**.72;zz=z*14.2
    rx=np.interp(z,[-1,-.75,-.4,0,.5,1],[5.5,7.6,9.6,10.6,10.9,10.9]);yf=np.interp(z,[-1,-.7,-.2,.25,.6,1],[11.,12.2,12.4,12.,11.6,10.]);yb=np.interp(z,[-1,-.5,0,.6,1],[6.,9.,12.4,13.2,12.]);c,s2=np.cos(a),np.sin(a);e=2/2.6;Y=np.sign(s2)*np.abs(s2)**e
    return np.stack([rx*s*np.sign(c)*np.abs(c)**e,np.where(Y<0,yf,yb)*s*Y,zz],1)+np.array(CT)
P,N_,T=surface(tete,620,420);Q=P.reshape(620,420,3)
for _ in range(16):Q[:,1:-1]=.25*Q[:,:-2]+.5*Q[:,1:-1]+.25*Q[:,2:];Q[:]=.25*np.roll(Q,1,0)+.5*Q+.25*np.roll(Q,-1,0)
P=Q.reshape(-1,3);N_=normals(P,T);x,y,z=(P-np.array(CT)).T
S=np.interp(z,[-14,-8,-4,0,5,14],[-.6,-.6,.2,.4,.2,1.2])-x;D,G=S-.42,-S-.42;g=.08
hub=np.where(x<-3,np.hypot(y-1.2,z-.6)-5.55,9.);oe=np.where(y<-4,np.hypot(x+5.1,z-1.9)-3.05,9.);og=np.where(y<-4,np.hypot(x-5.1,z-2.)-3.1,9.);nz_=np.where(y<-4,rect(x,z,-.1,-3.2,1.9,2.2,.7),-9)
gr=np.where(y<-3,rect(x,z,5.6,-6.6,3.6,2.9,.8),-9);md=np.where(y<-3,rect(x,z,-4.6,-7.4,3.1,1.9,.7),-9)
hd=lambda lo,hi:mn(z-lo-g,hi-z-g);yy=1.2
kw=dict(t=.26,r=.16,base=.1,bosse=.07,riv=(.34,1.15,.135))
tole('Front_D',P,N_,T,mn(D,hd(5.4,13.2),-y+1.-g,hub),L_,seed=3,**kw);tole('Calotte_D',P,N_,T,mn(D,hd(4.6,13.2),y-1-g,hub),M['bronze'],seed=4,**kw)
tole('Joue_D',P,N_,T,mn(D,hd(-4.9,5.4),-y+1.5,hub,oe,-nz_-.1),L_,seed=6,**kw);tole('Machoire_D',P,N_,T,mn(D,hd(-13,-4.9),6-y,hub,-md-g),M['fer'],seed=7,**kw);tole('Nuque_D',P,N_,T,mn(D,hd(-9,4.6),y-1.5,hub),M['bronze'],seed=9,**kw)
kg=dict(t=.34,r=.14,base=.1,bosse=.13,riv=(.45,1.05,.2),rmat=F_)
for k,(a,b) in enumerate([(-13,-9.9),(-9.9,-2.4),(-2.4,6.2),(6.2,10.2),(10.2,13.2)]):tole('Virole_tete',P,N_,T,mn(G,hd(a,b),og,-gr-g,-nz_-.1),F_,seed=30+k,**kg)
tole('Cimier_a',P,N_,T,mn(S,.4-S,-nz_-.1,z+11.6),L_,t=.95,r=.14,riv=None);tole('Cimier_b',P,N_,T,mn(-S,.4+S,-nz_-.1,z+11.6),F_,t=1.05,r=.14,riv=None)
for zz_ in np.arange(-9,13,2.2):
    i=np.where((np.abs(z-zz_)<.2)&(np.abs(S)<.2)&(y<2)&(nz_<-.6))[0]
    if len(i):i=i[np.abs(S[i]).argmin()];p=V3(P[i])+V3(N_[i])*.62;vis(p-UX*.45,-UX,.2);vis(p+UX*.45,UX,.2)
f=mn(hub-.1,oe-.1,og-.1,-gr-.1,-md-.1,-nz_-.1);v,n,t,ff=split(P,N_,T,f,0);v,n,t,ff=keep(v,n,t,ff,0);mesh('Doublure_tete',v-n*.15,t,M['dark'])
snap2=lambda a,b,s_=-1:(lambda i:(V3(P[i]),V3(N_[i])))(np.where((y<0) if s_<0 else (y>=0),(x-a)**2+(z-b)**2,9e9).argmin())
# évent nasal à persiennes, au-dessus de la brosse de ramonage
for k in range(4):p,n=snap2(-.1,-1.6-k*1.05);plan('Persienne',[rrect(3.3,1.0,.2)],.16,basis(p-UY*.1,UX,V3((0,-.75,.65))),L_,.04)
# grille de foyer (gauche), battant à charnière
p,n=snap2(5.6,-6.6);B_=basis(p-n*.1,UZ.cross(n),n)
plan('Porte_grille',[rrect(7.4,6.2,.9)]+[rrect(.62,4.1,.3,4,x_,0) for x_ in np.linspace(-2.6,2.6,5)],.55,B_,F_,.09);plan('Lueur',[rrect(6,4.4,.5)],.05,B_@Matrix.Translation((0,0,-1.3)),M['braise'],.01)
for y_ in(-1.9,1.9):cyl('Charniere',B_@V3((3.9,y_-.7,.2)),B_@V3((3.9,y_+.7,.2)),.38,M['acier'])
cyl('Loquet',B_@V3((-3.5,.0,.3)),B_@V3((-3.5,0,1.)),.42,L_)
for a,b in((-3,2.5),(3,2.5),(-3,-2.5),(3,-2.5)):vis(B_@V3((a,b,.27)),n,.17)
# clapet de tirage de la mâchoire (droite) : trois volets orientables, la voix
p,n=snap2(-4.6,-7.4);B_=basis(p-n*.15,UZ.cross(n),n)
for k in range(3):o=plan('Volet',[rrect(5.8,1.15,.25)],.2,B_@Matrix.Translation((0,-1.2+k*1.2,0))@Matrix.Rotation(-.6,4,'X'),M['laiton2'],.05);cyl('Axe_volet',B_@V3((-3.1,-1.2+k*1.2,0)),B_@V3((3.1,-1.2+k*1.2,0)),.13,M['acier'],.02,12)
# ---------- œil droit : diaphragme 9 lames K-C04
p,n=snap2(-5.1,1.9);L=frame(p-n*1.6,V3((-.14,-1,.03)));k48=lambda a,k:np.where((k>3)&(k<20),.05*np.tanh(4*np.sin(a*40)),0.)
lathe('Oeil_bride',bev([(2.4,0),(3.05,0),(3.05,1.7),(3.5,1.8),(3.5,2.3),(3.1,2.45),(2.5,2.45)],.07),L,M['fer'],128);couronne_vis(L,3.28,10,.12,2.3,kind='fendue');lathe('Oeil_corps',bev([(2.65,2.),(2.65,3.2),(2.4,3.4),(2.2,3.4)],.07),L,L_,128)
pr=bev([(2.2,3.3),(2.4,3.4),(2.4,4.2),(2.2,4.3)],.05,3);lathe('Oeil_molette',pr,L,M['bronze'],320,k48);lathe('Oeil_nez',bev([(2.1,4.2),(2.1,4.8),(2.34,4.9),(2.34,5.5),(2.15,5.65),(1.95,5.55),(1.88,4.8),(1.88,3.6)],.06),L,M['laiton2'],128)
for k in range(9):
    a=k*2*np.pi/9;pp=[(1.95*math.cos(a+t),1.95*math.sin(a+t)) for t in np.linspace(0,1.25,9)]+[(.72*math.cos(a+1.9-t),.72*math.sin(a+1.9-t)) for t in np.linspace(0,1.9,9)];o=mesh('Diaphragme',[(q[0],q[1],3.95+.016*k+.12*(math.hypot(*q)-.7)) for q in pp],[tuple(range(len(pp)))],M['acier'],False);o.matrix_world=L
lathe('Oeil_feu',[(0,3.6),(1.1,3.6)],L,M['glow'],48);tube('Filament',[L@V3((.5*math.cos(t*2.2)*(.4+.1*t),.5*math.sin(t*2.2)*(.4+.1*t),3.75)) for t in np.linspace(0,6,40)],.045,M['glowhot'],3);lathe('Oeil_verre',[(1.9*math.sin(t),4.7+.55*math.cos(t)) for t in np.linspace(.001,1.57,24)],L,M['amberglass'],96)
# ---------- œil gauche série III : lentille simple, volet à charnière
p,n=snap2(5.1,2.);L=frame(p-n*1.3,V3((.12,-1,-.02)));lathe('Hublot_G',bev([(2.3,0),(3.3,0),(3.3,1.6),(3.75,1.7),(3.75,2.3),(3.3,2.5),(2.5,2.4),(2.3,1.6)],.1),L,F_,96);couronne_vis(L,3.42,6,.2,2.35);lathe('Fond_G',[(0,.4),(2.4,.4)],L,M['dark'],32);lathe('Braise_G',[(.9*math.sin(t),.4+.5*math.cos(t)) for t in np.linspace(.001,1.57,12)],L,M['braise'],32);lathe('Lentille_G',[(2.35*math.sin(t),1.5+.75*math.cos(t)) for t in np.linspace(.001,1.57,24)],L,M['glass'],64)
q=[(3.55*math.cos(a),3.55*math.sin(a)) for a in np.linspace(.18,np.pi-.18,24)];vo=basis(L@V3((0,0,2.75)),UX,L.to_3x3()@UZ);plan('Volet_G',[q+[(-3.2,1.05),(3.2,1.05)][::1]],.42,vo,F_,.1);cyl('Charniere_G',vo@V3((-2.4,3.6,.1)),vo@V3((2.4,3.6,.1)),.42,M['acier'])
# ---------- brosse de ramonage : 1500 crins d'acier
rnd=np.random.default_rng(4);p,n=snap2(.2,-5.9);n1=n;plan('Semelle_brosse',[rrect(8.2,1.15,.35)],.7,basis(p+n*.45,UX,n),M['fer'],.12);[vis(p+n*.8+UX*q,n,.17,kind='fendue') for q in(-3.4,3.4)]
nb=2600;bx=rnd.uniform(-3.95,3.95,nb);b0=np.stack([p.x+bx,p.y+n.y*.6-rnd.uniform(-.25,.35,nb),p.z-.35+rnd.uniform(-.15,.15,nb)],1);dr=np.stack([bx*.13+rnd.normal(0,.07,nb),-.42+rnd.normal(0,.08,nb),-1+0*bx],1);dr/=np.linalg.norm(dr,axis=1,keepdims=True);ln=rnd.uniform(2.3,2.9,nb)*(1+.12*np.abs(bx)/4)
c=bpy.data.hair_curves.new('Brosse');c.add_curves([4]*nb);tt=np.linspace(0,1,4)[None,:,None];pt=b0[:,None]+dr[:,None]*tt*ln[:,None,None]+np.array([0,0,-1.])*(tt**2)*.5+rnd.normal(0,.05,(nb,4,3))*tt;c.attributes['position'].data.foreach_set('vector',pt.astype('f4').ravel());a=c.attributes.get('radius') or c.attributes.new('radius','FLOAT','POINT');a.data.foreach_set('value',np.full(nb*4,.022,'f4'));c.materials.append(M['acier']);link(bpy.data.objects.new('Brosse',c))
# ---------- couronne de 5 échappements K-T03
for k,(a,b,h,r) in enumerate([(-4.2,-5,2.6,.62),(-5.2,-1.6,3.8,.72),(-5.4,2.2,4.8,.8),(-4.8,6,4.2,.74),(-3.6,9,3.1,.62)]):
    i=((x-a)**2+(y-b)**2+(z<5)*99).argmin();p,n=V3(P[i]),V3(N_[i]);e1=p+n*1.5;e2=e1+V3((-.1,.5,1)).normalized()*h*.6+n*.3;e3=e2+V3((-.05,.75,.75)).normalized()*h*.55;tube('Echappement',[p-n*.3,e1,e2,e3],r,M['cuivre' if k%2==0 else 'laiton'],8);F=frame(p+n*.25,n);lathe('Bride_e',bev([(r,0),(r*1.8,0),(r*1.8,.35),(r*1.25,.5),(r*1.25,.9),(r,.9)],.06),F,M['fer'],48);couronne_vis(F,r*1.52,5,.13,.32);dd=(e3-e2).normalized();lathe('Pavillon',bev([(r*.98,-1),(r*1.15,-.9),(r*1.15,-.6),(r,-.45),(r*1.38,.45),(r*1.46,.56),(r*1.3,.56),(r*.85,-.4),(r*.8,-1.6),(0,-1.65)],.05),frame(e3,dd),M['laiton2'],48)
# ---------- matricule
from mathutils.bvhtree import BVHTree as BT_
bv=BT_.FromPolygons(P.tolist(),T.tolist())
def frappe(txt,cx,cz,h):
    o=grave(txt,Matrix.Identity(4),h);bpy.context.view_layer.update();me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()));bpy.data.objects.remove(o)
    for w in me.vertices:hh=bv.ray_cast(V3((cx+w.co.x,-60,cz+w.co.y)),UY);w.co=hh[0]+hh[1]*(.1+.26+.05+.03+(w.co.z)*.3) if hh[0] else w.co
    link(bpy.data.objects.new('Matricule',me),M['ink'])
frappe('0417',-5.4,CT.z+8.3,2.3);frappe('SERIE VII',-5.4,CT.z+10.6,.7);
# ---------- hublot du régulateur : train réel de train-de-rouage.md (module 0,3 mm)
C=V3((CT.x-10.1,CT.y+1.2,CT.z+.6));H=basis(C,(0,-1,0),(-1,0,0))
lathe('Lunette',bev([(4.7,-1.6),(4.7,.85),(4.85,1.15),(5.,1.15),(5.05,1.4),(5.75,1.4),(5.95,1.15),(5.95,.3),(5.6,.1),(5.6,-1.)],.08),H,M['laiton2'],160);couronne_vis(H,5.4,12,.17,1.35,kind='fendue');lathe('Platine',[(0,-1.4),(4.75,-1.4)],H,M['bronze'],96)
for r in(1.2,2.2,3.2,4.2):lathe('Guilloche',bev([(r-.05,-1.4),(r-.03,-1.36),(r+.03,-1.36),(r+.05,-1.4)],.01),H,M['laiton2'],96)
lathe('Lueur_h',[(4.3,-1.36),(4.6,-1.36)],H,M['glowdim'],64)
m=.03;ax_=[(-1.4,-1.2)]
for d,al in((2.34,60),(2.205,-20),(1.68,-110),(1.125,195)):a=math.radians(al);ax_.append((ax_[-1][0]+d*math.cos(a),ax_[-1][1]+d*math.sin(a)))
AL=[60,-20,-110,195];Zr=[144,135,100,60];Zp=[12,12,12,15];sp=[600/3600/4500,1.6/3600,18/3600,150/3600,600/3600];sg=[1,-1,1,-1,1];lay=[-1.15,-.92,-.69,-.46];phi=0.
mt=[M['laiton2'],M['laiton'],M['cuivre'],M['laiton2']]
for k in range(4):
    A0=H@Matrix.Translation((*ax_[k],lay[k]));o=roue(f'Mobile_{k+1}_roue_{Zr[k]}',m,Zr[k],.10,A0@Matrix.Rotation(phi,4,'Z'),mt[k],hole=.06,spokes=5,hub=.22,k=3);turn(o,sg[k]*sp[k])
    al=math.radians(AL[k]);ph2=al+math.pi+math.pi/Zp[k]+(al-phi)*Zr[k]/Zp[k];o=roue(f'Mobile_{k+2}_pignon_{Zp[k]}',m,Zp[k],.2,H@Matrix.Translation((*ax_[k+1],lay[k]))@Matrix.Rotation(ph2,4,'Z'),M['acier'],hole=.05,k=4);turn(o,sg[k+1]*sp[k+1]);phi=ph2
for k,(a,b) in enumerate(ax_):cyl('Arbre_mobile',H@V3((a,b,-1.4)),H@V3((a,b,.02)),.06,M['chrome'],.01,16);lathe('Rubis',bev([(0,.05),(.1,.04),(.17,0),(.18,-.08)],.02),H@Matrix.Translation((a,b,.05)),M['redink'],20)
E_=H@Matrix.Translation((*ax_[4],-.2));R=.6;pl=[]
for i in range(15):
    for da,r in((-.5,.8),(-.12,.8),(.12,1.),(.2,1.),(.3,.8)):a=2*np.pi*(i+da)/15;pl.append((R*r*math.cos(a),R*r*math.sin(a)))
o=plan('Roue_echappement_15',[pl,circ(0,0,.05,12)]+[circ(.28*math.cos(a),.28*math.sin(a),.11,12) for a in np.arange(5)*1.2566],.05,E_,M['acier'],.008);turn(o,600/3600)
bc=(ax_[4][0]-1.35,ax_[4][1]+.15);BM=H@Matrix.Translation((*bc,.15));osc='2.6*sin(2*pi*2.5*frame/24)'
o=plan('Balancier',[circ(0,0,1.62,64),circ(0,0,1.42,64)],.16,BM,M['laiton2'],.03);turn(o,fn=osc);o=plan('Bras_balancier',[rrect(2.95,.16,.05)],.08,BM,M['laiton2'],.02);turn(o,fn=osc)
for i in range(10):a=i*.6283;p=BM@V3((1.62*math.cos(a),1.62*math.sin(a),0));
tube('Spiral',[BM@V3(((.14+.095*t/1.57)*math.cos(t*1.57),(.14+.095*t/1.57)*math.sin(t*1.57),.16)) for t in np.linspace(0,16,90)],.014,M['acier'],3)
plan('Coq',[capsule(2.9,.42,.3,10),circ(0,0,.12,12)],.16,basis(H@V3((*bc,.45)),H.to_3x3()@V3((-.75,-.66,0)),(-1,0,0)),M['laiton'],.04);vis(H@V3((*bc,.5)),(-1,0,0),.12,kind='fendue')
plan('Ancre',[[(0,.62),(.5,.75),(.42,.5),(.12,.3),(.09,-.5),(-.09,-.5),(-.12,.3),(-.42,.5),(-.5,.75)]],.06,basis(H@V3(((ax_[4][0]+bc[0])/2+.1,(ax_[4][1]+bc[1])/2,-.15)),H.to_3x3()@V3((0,1,0)),(-1,0,0)),M['acier'],.01)
lathe('Verre_hublot',[(4.75*math.sin(t),.72+.42*math.cos(t)) for t in np.linspace(.001,1.57,20)],H,M['glass'],96)
