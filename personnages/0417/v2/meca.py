"""Atelier mécanique : générateurs paramétriques. 1 unité = 1 cm. Rien ici n'est décoratif : chaque fonction pose un organe complet."""
import bpy,math,numpy as np
from mathutils import Matrix,Vector
from lib import *
M={}
V3=Vector; UX,UY,UZ=V3((1,0,0)),V3((0,1,0)),V3((0,0,1))
def basis(o,x,z):
    x=V3(x).normalized();z=V3(z);z=(z-x*z.dot(x)).normalized();y=z.cross(x);return Matrix.Translation(o)@Matrix((x,y,z)).transposed().to_4x4()
def plan(name,loops,th,Mx,mat,bev_=.05):
    c=bpy.data.curves.new(name,'CURVE');c.dimensions='2D';c.fill_mode='BOTH';c.extrude=max(th/2-bev_,.001);c.bevel_depth=bev_;c.bevel_resolution=2
    for p in loops:
        s=c.splines.new('POLY');s.points.add(len(p)-1);s.use_cyclic_u=True
        for q,x in zip(s.points,p):q.co=(x[0],x[1],0,1)
    o=link(bpy.data.objects.new(name,c),mat);o.matrix_world=Mx;return o
circ=lambda x,y,r,n=28:[(x+r*math.cos(a),y+r*math.sin(a)) for a in np.linspace(0,2*np.pi,n,endpoint=False)]
def rrect(w,h,r,n=6,x=0,y=0):
    return [(x+sx*(w/2-r)+r*math.cos(a),y+sy*(h/2-r)+r*math.sin(a)) for sx,sy,a0 in((1,1,0),(-1,1,90),(-1,-1,180),(1,-1,270)) for a in np.radians(np.linspace(a0,a0+90,n))]
def capsule(L,r0,r1,n=16):
    s=math.asin(max(-1,min(1,(r0-r1)/L)));return [(L+r1*math.cos(a),r1*math.sin(a)) for a in np.linspace(-np.pi/2+s,np.pi/2-s,n)]+[(r0*math.cos(a),r0*math.sin(a)) for a in np.linspace(np.pi/2-s,3*np.pi/2+s,n)]
def involute(m,z,pa=14.5,hole=0.,spokes=0,hub=0.,rim=0.,k=5):
    """contour d'une roue à développante, module m en cm (K-M01, K-M03)"""
    rp=m*z/2;rb=rp*math.cos(math.radians(pa));ra=rp+m;rr=rp-1.16*m;inv=lambda r:math.sqrt(max((r/rb)**2-1,0))-math.atan(math.sqrt(max((r/rb)**2-1,0)))
    half=math.pi/(2*z)*.97+inv(rp);p=[]
    rs=np.linspace(max(rb,rr),ra,k)
    for i in range(z):
        c=2*math.pi*i/z;g=math.pi/z
        p+=[(rr,c-g*.98)]+([(rr,c-half)] if rb>rr else [])+[(r,c-half+inv(r)) for r in rs]+[(r,c+half-inv(r)) for r in rs[::-1]]+([(rr,c+half)] if rb>rr else [])
    L=[[(r*math.cos(a),r*math.sin(a)) for r,a in p]]
    if hole:L.append(circ(0,0,hole,20))
    if spokes:
        ro=rim or rr-2.2*m;ri=hub or hole*2.4;w=.07*rp+.25*m
        for i in range(spokes):
            a0=2*np.pi*i/spokes;a1=a0+2*np.pi/spokes;L.append([(ro*math.cos(a),ro*math.sin(a)) for a in np.linspace(a0+w/ro,a1-w/ro,14)]+[(ri*math.cos(a),ri*math.sin(a)) for a in np.linspace(a1-min(w/ri,.9*np.pi/spokes),a0+min(w/ri,.9*np.pi/spokes),6)])
    return L
def roue(name,m,z,th,Mx,mat,**k):return plan(name,involute(m,z,**k),th,Mx,mat,min(.02,m*.18,th*.2))
def turn(o,speed=None,fn=None):
    """rotation propre en tours/s, pilotée par l'image courante (24 i/s)"""
    o.rotation_mode='XYZ';b=o.rotation_euler[:];a=bpy.data.objects.new(o.name+'_axe',None);bpy.context.scene.collection.objects.link(a);a.matrix_world=o.matrix_world.copy();o.parent=a;o.matrix_world=a.matrix_world;o.matrix_basis=Matrix.Identity(4)
    d=o.driver_add('rotation_euler',2).driver;d.expression=fn or f'frame/24*{speed*2*math.pi:.8f}';return o
def vis(p,n,r=.3,mat=None,kind='carre'):
    """vis à tête carrée ou fendue (K-M05) avec rondelle"""
    F=frame(p,n,(p[0]*7+p[2]*13)%3.1);mat=mat or M['acier'];lathe('Rondelle',bev([(0,r*.3),(r*1.55,r*.3),(r*1.55,0)],r*.12,2),F,M['fer'],20)
    if kind=='carre':
        o=lathe('Vis',bev([(0,r*1.25),(r*.8,r*1.25),(r*1.25,r*1.0),(r*1.25,r*.3)],r*.1,2),F,mat,4,sharp=30)
    else:
        lathe('Vis',bev([(0,r*.95),(r*.7,r*.9),(r*1.1,r*.55),(r*1.15,r*.3)],r*.15,3),F,mat,20);plan('Fente',[rrect(r*2.1,r*.26,r*.05,2)],r*.2,F@Matrix.Translation((0,0,r*.9)),M['trou'],.005)
def couronne_vis(Mx,R,n,r,z=0,mat=None,kind='carre',a0=0.):
    R3=Mx.to_3x3();nn=R3@UZ
    for i in range(n):a=a0+i*2*np.pi/n;vis(Mx@V3((R*math.cos(a),R*math.sin(a),z)),nn,r,mat,kind)
def graisseur(p,n,r=.45):
    F=frame(p,n);lathe('Graisseur',bev([(r*.45,-.2),(r*.45,r*.5),(r*.9,r*.6),(r*.9,r*1.2),(r*1.05,r*1.3),(r*1.05,r*2.4),(r*.7,r*2.75),(0,r*2.8)],r*.14,2),F,M['laiton'],28)
def tourillon(p,axis,R,L,mat,cap=None,n=8,gr=True,vr=None):
    """articulation complète : moyeu, joues, axe, vis, graisseur"""
    p=V3(p);ax=V3(axis).normalized();h=L/2
    lathe('Moyeu',bev([(0,-h),(R*.62,-h),(R*.7,-h+.25),(R*.98,-h+.3),(R*.98,-h*.45),(R*.86,-h*.4),(R*.86,h*.4),(R*.98,h*.45),(R*.98,h-.3),(R*.7,h-.25),(R*.62,h),(0,h)],.1),frame(p,ax),mat,72)
    for s in(1,-1):
        F=frame(p+ax*s*h,ax*s);lathe('Axe',bev([(0,.55),(R*.26,.55),(R*.34,.4),(R*.34,0)],.08),F,M['acier'],32);couronne_vis(F,R*.5,n,vr or max(.16,R*.085),0,cap)
    if gr:graisseur(p+(UZ if abs(ax.z)<.8 else -UY)*R*.9,UZ if abs(ax.z)<.8 else -UY,max(.32,R*.11))
def longeron(p,q,axis,r0,r1,th,off,mat,holes=3):
    """joue ajourée entre deux articulations"""
    p,q=V3(p),V3(q);L=(q-p).length;Mx=basis(p+V3(axis).normalized()*off,q-p,axis);lp=[capsule(L,r0,r1),circ(0,0,r0*.42),circ(L,0,r1*.42)];a,b=r0*1.35,L-r1*1.35;s=(b-a)/max(holes,1)
    for i in range(holes):
        x0=a+s*i+s*.14;x1=a+s*(i+1)-s*.14;ra=lambda x:(r0+(r1-r0)*x/L)*.52;sg=1 if i%2 else -1
        lp.append([(x0,-ra(x0)*(1 if sg>0 else .35)),(x1,-ra(x1)*(.35 if sg>0 else 1)),(x1,ra(x1)*(1 if sg>0 else .35)*.9),(x0,ra(x0)*(.35 if sg>0 else 1)*.9)][::1])
    return plan('Longeron',lp,th,Mx,mat,.09)
def verin(p,q,D=4.4,rod=1.8,course=.45,mat=None,ports=True):
    """vérin double effet à huile : chape, fût, presse-étoupe, tige polie, raccords. course = part de tige sortie"""
    p,q=V3(p),V3(q);d=(q-p).normalized();L=(q-p).length;R=D/2;b0=R*.9;b1=b0+(L-b0-R*1.1)*(1-course);F=frame(p,d);mat=mat or M['fer']
    lathe('Fut',bev([(0,b0-R*.2),(R*.8,b0-R*.2),(R*1.16,b0),(R*1.16,b0+R*.5),(R,b0+R*.6),(R,b1-R*.7),(R*1.2,b1-R*.6),(R*1.2,b1-R*.05),(R*.8,b1),(R*.8,b1+R*.3),(rod*.6,b1+R*.34),(rod*.5,b1+R*.1)],.07),F,mat,64)
    lathe('Presse_etoupe',bev([(rod*.52,b1+R*.2),(R*.92,b1+R*.2),(R*.92,b1+R*.55),(rod*.7,b1+R*.72),(rod*.52,b1+R*.72)],.05),F,M['laiton'],6,sharp=30);cyl('Tige',p+d*b1,q-d*R*.4,rod/2,M['chrome'],.02,40)
    ax=d.orthogonal().normalized()
    for c in(p,q):lathe('Chape',bev([(R*.34,-R*.55),(R*.72,-R*.55),(R*.8,-R*.45),(R*.8,R*.45),(R*.72,R*.55),(R*.34,R*.55)],.06),frame(c,ax),M['acier'],40)
    if ports:
        s=(-UY-d*(-UY).dot(d)).normalized();out=[]
        for t in(b0+R*.3,b1-R*.33):
            e=p+d*t+s*R*1.05;lathe('Raccord',bev([(0,-.2),(.5,-.2),(.5,.35),(.75,.4),(.75,1.),(.45,1.05),(.45,1.5)],.05),frame(e,s),M['laiton'],6,sharp=30);out.append(e+s*1.4)
        return out
def flexible(pts,r=.38,mat=None,colliers=True,pas=None):
    """gaine annelée"""
    mat=mat or M['fer'];o=tube('Flexible',[V3(p) for p in pts],r,mat,5);e=o.evaluated_get(bpy.context.evaluated_depsgraph_get());P=bez([V3(p) for p in pts],int(sum((V3(b)-V3(a)).length for a,b in zip(pts,pts[1:]))/(pas or r*.62)))
    pr=[(r*.95,-r*.24),(r*1.2,-r*.1),(r*1.2,r*.1),(r*.95,r*.24)];n=18;a=np.linspace(0,2*np.pi,n,endpoint=False);VV=[];FF=[];F0=np.array([[i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j] for i in range(3) for j in range(n)]);B=np.array([[x*math.cos(t),x*math.sin(t),z] for x,z in pr for t in a])
    for i in range(len(P)-1):
        R_=np.array((P[i+1]-P[i]).to_track_quat('Z','Y').to_matrix());VV.append(B@R_.T+np.array(P[i]));FF.append(F0+i*len(B))
    if VV:mesh('Anneaux',np.concatenate(VV),np.concatenate(FF),mat)
    if colliers:
        for a_,b_ in((P[0],P[1]),(P[-1],P[-2])):lathe('Collier',bev([(r*.8,-.1),(r*1.55,-.1),(r*1.55,r*1.9),(r*1.25,r*2.1),(r*.8,r*2.1)],.05),frame(a_,b_-a_),M['laiton'],6,sharp=30)
    return o
def bez(P,n):
    P=[V3(p) for p in P];out=[];Q=[P[0]*2-P[1]]+P+[P[-1]*2-P[-2]]
    for t in np.linspace(0,len(P)-1-1e-6,max(n,2)):
        i=int(t);u=t-i;a,b,c,d=Q[i:i+4];out.append(.5*((2*b)+(c-a)*u+(2*a-5*b+4*c-d)*u*u+(3*b-a-3*c+d)*u**3))
    return out
def conduite(pts,r=.45,mat=None,ecrous=True):
    mat=mat or M['cuivre'];P=bez(pts,len(pts)*6);tube('Conduite',P,r,mat,7)
    if ecrous:
        for a,b in((P[0],P[1]),(P[-1],P[-2])):lathe('Ecrou',bev([(r*.8,-.05),(r*1.7,-.05),(r*1.7,r*1.5),(r*1.25,r*1.7),(r*1.25,r*2.4),(r*.8,r*2.4)],.05,2),frame(a,b-a),M['laiton'],6,sharp=30)
def chaine(pts,pas=1.27,w=.75,ferme=True):
    """chaîne à rouleaux, plaques alternées"""
    P=bez(list(pts)+([pts[0]] if ferme else []),900);d=np.r_[0,np.cumsum([(b-a).length for a,b in zip(P,P[1:])])];n=int(d[-1]/pas);n-=n%2;q=[V3([np.interp(t,d,[p[k] for p in P]) for k in range(3)]) for t in np.linspace(0,d[-1],n+1)];ax=(P[len(P)//3]-P[0]).cross(P[2*len(P)//3]-P[0]).normalized()
    for i in range(n):
        a,b=q[i],q[i+1];o=w/2 if i%2 else w/2-.13
        L=(b-a).length;pt=[(L/2+(-L/2 if t<0 else L/2)*1.+.0,0) for t in()]
        for s in(1,-1):plan('Maillon',[capsule(L,.44,.44,7)],.12,basis(a+ax*o*s,b-a,ax),M['acier'],.02)
        lathe('Rouleau',[(0,-w/2-.12),(.17,-w/2-.12),(.17,-w/2),(.3,-w/2+.14),(.3,w/2-.14),(.17,w/2),(.17,w/2+.12),(0,w/2+.12)],frame(a,ax),M['chrome'],14)
def ressort(p,q,R,r,n,mat=None):
    p,q=V3(p),V3(q);F=frame(p,q-p);L=(q-p).length;return tube('Ressort',[F@V3((R*math.cos(t),R*math.sin(t),L*(t/(2*np.pi*n)))) for t in np.linspace(0,2*np.pi*n,int(n*14))],r,mat or M['acier'],4)
def cadran(Mx,R,maxi,rouge,val,texte=''):
    """manomètre complet, gradué, avec zone rouge et aiguille"""
    lathe('Boitier',bev([(R*.9,0),(R*1.05,.1),(R*1.05,R*.42),(R*1.13,R*.46),(R*1.13,R*.6),(R*1.02,R*.66),(R*.94,R*.62),(R*.92,R*.45)],R*.03),Mx,M['laiton2'],96);z=R*.42;lathe('Email',[(0,z),(R*.95,z)],Mx,M['email'],64)
    lathe('Verre',[(R*.94*math.sin(t),R*.55+R*.1*math.cos(t)) for t in np.linspace(.001,1.57,14)],Mx,M['glass'],48);up=Mx.to_3x3().inverted()@UZ;au=math.atan2(up.y,up.x);an=lambda v:au+math.radians(135-270*v/maxi)
    N=40;VV=[];W=[]
    for k in range(N+1):
        a=an(maxi*k/N);b=k%5==0;r0,r1,w=R*(.66 if b else .76),R*.86,R*(.016 if b else .008);c,s=math.cos(a),math.sin(a);(W if maxi*k/N>rouge+1e-6 else VV).append([(r0*c-w*s,r0*s+w*c,z+.02),(r1*c-w*s,r1*s+w*c,z+.02),(r1*c+w*s,r1*s-w*c,z+.02),(r0*c+w*s,r0*s-w*c,z+.02)])
    for L,m in((VV,'ink'),(W,'redink')):
        if L:o=mesh('Graduation',np.array(L).reshape(-1,3),np.arange(len(L)*4).reshape(-1,4),M[m],False);o.matrix_world=Mx
    a=an(val);c,s=math.cos(a),math.sin(a);o=mesh('Aiguille',[(-.25*R*c-.04*R*s,-.25*R*s+.04*R*c,z+.08),(.76*R*c,.76*R*s,z+.08),(-.25*R*c+.04*R*s,-.25*R*s-.04*R*c,z+.08)],[(0,1,2)],M['ink'],False);o.matrix_world=Mx;lathe('Pivot',bev([(0,z+.2),(R*.09,z+.18),(R*.1,z)],.02),Mx,M['laiton'],24);couronne_vis(Mx,R*1.09,6,R*.035,R*.6,kind='fendue')
def tole(name,P,N,T,f,mat,base=.1,t=.35,r=.2,riv=(.5,1.8,.16),seed=3,bosse=.08,rmat=None):
    """plaque découpée dans une surface par un champ de distance f>0 : bord arrondi, lèvre, bosses, rivets au pas K-M06"""
    s=(f[T]>-.4).any(1)
    if not s.any():return
    u,i=np.unique(T[s],return_inverse=True);v,n,tt,ff=P[u],N[u],i.reshape(-1,3),f[u];v0,n0,t0,f0=v,n,tt,ff
    for l in(0,r*.12,r*.35,r*.65,r):v,n,tt,ff=split(v,n,tt,ff,l)
    v,n,tt,ff=keep(v,n,tt,ff,0)
    if not len(tt):return
    n=n/np.linalg.norm(n,axis=1,keepdims=True);q=np.clip(ff/r,0,1);h=base+(t+.05*ss(.8,.6,ff))*np.sqrt(1-(1-q)**2)+q*bosse*(fbm(v*.22,3,seed)-ss(.5,.85,noise(v*.45,seed+9)));o=v+n*h[:,None];E=bedges(tt);b=np.unique(E);mp=dict(zip(b.tolist(),range(len(o),len(o)+len(b))));F=[]
    for a,c in E.tolist():F+=[(a,mp[a],mp[c]),(a,mp[c],c)]
    ob=mesh(name,np.r_[o,v[b]+n[b]*(base-.4)],np.r_[tt,np.array(F)],mat)
    if riv:
        pp,pn=isopoints(v0,n0,t0,f0,riv[0],riv[1])
        if len(pp):rivets(pp+pn*(base+t+.03),pn,riv[2],rmat or M['bronze'],name='Rivets')
    return ob
def surface(fn,nu,nv):
    """surface fermée en u : fn(u[0..1],v[0..1]) -> P ; renvoie P,N,T"""
    u,v=np.meshgrid(np.linspace(0,1,nu,endpoint=False),np.linspace(0,1,nv),indexing='ij');P=fn(u.ravel(),v.ravel());i,j=np.meshgrid(np.arange(nu),np.arange(nv-1),indexing='ij');a=(i*nv+j).ravel();b=(((i+1)%nu)*nv+j).ravel();T=np.concatenate([np.stack([a,b,b+1],1),np.stack([a,b+1,a+1],1)]);N=normals(P,T)
    c=P.mean(0)
    if ((P-c)*N).sum()<0:T=T[:,::-1];N=-N
    return P,N,T
def grave(txt,Mx,h,mat=None):
    c=bpy.data.curves.new('Texte','FONT');c.body=txt;c.size=h;c.align_x='CENTER';c.align_y='CENTER';c.extrude=.02;c.offset=.006*h;o=link(bpy.data.objects.new('Texte',c),mat or M['ink']);o.matrix_world=Mx;return o
def plaque_id(p,n,txts,w,h,mat=None):
    F=basis(p,UZ.cross(V3(n)),n);plan('Plaque_id',[rrect(w,h,.2)],.14,F,mat or M['laiton2'],.03);k=len(txts)
    for i,(t,s) in enumerate(txts):grave(t,F@Matrix.Translation((0,h*(.5-(i+.5)/k)*.82,.075)),s)
    for sx in(-1,1):vis(F@V3((sx*(w/2-.32),0,.07)),n,.11,kind='fendue')
