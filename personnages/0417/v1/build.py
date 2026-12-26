import sys,os,math; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import bpy,numpy as np
from mathutils import Matrix,Vector
from lib import *; import mats
bpy.ops.wm.read_factory_settings(use_empty=True); M=mats.make(); G=np.load('geo.npz'); rnd=np.random.default_rng(11)
V=G['headV'].astype(float);T=G['headT'].astype(np.int64);Nn=normals(V,T)
def morph(V):
    X,Y,Z=V.T.copy();O=V.copy();b=lambda c,s:np.exp(-(((V-np.array(c))/np.array(s))**2).sum(1)/2);hd=ss(-13.,-10.,Z)
    nose=ss(2.6,1.0,np.abs(X))*ss(-13.2,-14.6,Y)*ss(-5.6,-4.4,Z)*ss(1.6,.2,Z)
    O[:,1]-=nose*(.42+.40*np.exp(-((Z+.9)/.7)**2));O[:,2]-=nose*ss(-1.5,-4,Z)*.42;O[:,0]+=nose*(.30*np.exp(-((Z+1.3)/1.1)**2)-.05)   # long hooked nose, once broken
    O[:,0]*=1+.10*b((0,-14,-3.9),(9,1.6,.8))*(np.abs(X)<3)
    low=ss(-5.,-11.,Z)*ss(-3.,-9.,Y)*hd;O[:,2]-=low*.75;O[:,1]-=b((0,-14,-10.4),(2.4,2.,1.4))*.55;O[:,0]*=1+.07*b((0,-10,-9.6),(9,3.5,1.9))   # long heavy jaw
    O[:,0]*=1+.05*b((0,-11.5,-1.9),(9,2.2,1.1));O[:,0]*=1-.05*b((0,-9,4.),(9,3.,1.8))
    O[:,1]-=b((0,-14,2.0),(4.,1.6,.7))*.35;O[:,2]-=b((3.4,-13.9,1.6),(1.6,1.3,.6))*.28;O[:,2]-=b((3.6,-13.6,.62),(1.1,.9,.28))*.16   # low brow, hooded lid
    m=b((3.2,-14.,-7.3),(.8,1.4,.7));O[:,2]-=m*.30;ear=ss(7.,8.2,np.abs(X))*b((8*1,-4,-2),(4,2.6,3.6))*(X>0);O[:,0]+=ear*.35;O[:,2]+=ear*(Z+2)*.12
    O[:,2]+=ss(4,11,Z)*.35;return O
V=morph(V);Nn=normals(V,T)
CZ=[-30,-14,-11,-9,-7.3,-5.5,-4,-2,0,1.5,3,5,8,12];CX=[-1.2,-1.4,-1.5,-2.7,-3.6,-3.4,-2.9,-1.75,-1.05,-1.,-.6,.4,1.2,1.6]
zz=np.linspace(-30,12,900);cc=np.interp(zz,CZ,CX);k=np.hanning(41);k/=k.sum();cc=np.convolve(np.pad(cc,20,'edge'),k,'valid');dc=np.gradient(cc,zz)
def Sf(P): return (np.interp(P[:,2],zz,cc)-P[:,0])/np.sqrt(1+np.interp(P[:,2],zz,dc)**2)
def snap(p,off=0.):
    i=((V-np.array(p))**2).sum(1).argmin(); return V[i]+Nn[i]*off,Nn[i]
g3=lambda P,c,s,a: a*np.exp(-(((P-np.array(c))/np.array(s))**2).sum(1)/2)
# ---------------- SKIN
S=Sf(V);sel=(S[T]<.6).any(1);u,i=np.unique(T[sel],return_inverse=True);P=V[u];N=Nn[u];TT=i.reshape(-1,3);S=S[u]
X,Y,Z=P.T; fr=ss(-8.,-10.5,Y); W=fbm(P*.55,3,5); D=np.zeros(len(P)); gr=np.zeros(len(P))
def groove(d,s,depth,mask,dark=.5,puff=.45):
    global D,gr
    a=np.exp(-(d/s)**2/2)*mask; D-=depth*a; D+=depth*puff*np.exp(-((np.abs(d)-2.4*s)/(1.3*s))**2/2)*mask; gr+=a*dark
for z0,dp,ph in [(3.55,.07,0),(4.45,.10,1.3),(5.4,.11,2.1),(6.35,.085,.4),(7.2,.05,3.)]:
    groove(Z-(z0+.32*np.cos((X-2.6)*.9)+.22*W+.1*np.sin(X*1.7+ph)),.10,dp,fr*ss(5.9,4.2,X)*ss(-1.2,0.,X)*(.55+.45*ss(-.3,.3,noise(P*.8,9))))
groove(X-(.95+.12*(Z-2)+.1*W),.10,.13,fr*ss(.7,1.5,Z)*ss(3.6,2.6,Z)); groove(X+(.15+.05*W),.09,.07,fr*ss(1.,1.6,Z)*ss(3.4,2.5,Z))
groove(Z-(.95+.05*W),.09,.07,fr*ss(1.5,.8,np.abs(X)))
E=np.array([4.75,-11.7,-.05]); du=(X-E[0])*.55+(Y-E[1])*.83; dv=Z-E[2]
for a,l,dp in [(.62,2.0,.05),(.32,2.7,.075),(.05,2.9,.085),(-.24,2.7,.075),(-.52,2.3,.055)]:
    groove(dv-(math.tan(a)*du+.10*W-.05*du**2),.07,dp,ss(.15,.7,du)*ss(l,l*.55,du)*ss(2.,3.2,X))
re=np.hypot((X-3.2)*.86,(Z+.05)*1.12); lo=ss(-.1,-.7,Z)*fr*ss(1.1,1.8,X)
groove(re-(1.62+.06*W),.09,.075,lo*ss(5.4,4.6,X)); groove(re-(2.25+.1*W),.15,.13,lo*ss(5.,4.2,X)); D+=.13*np.exp(-((re-1.95)/.25)**2)*lo*ss(5.,4.3,X)
groove(re-(1.25),.06,.05,lo*ss(4.9,4.5,X),.3)
def path(pts):
    p=np.array(pts,float);d=np.full(len(P),9e9);t=np.zeros(len(P));c=0;q=np.stack([X,Z],1)
    for a,b in zip(p[:-1],p[1:]):
        ab=b-a;s=np.clip(((q-a)@ab)/(ab@ab),0,1);r=q-a-s[:,None]*ab;dd=np.hypot(*r.T)*np.sign(ab[0]*r[:,1]-ab[1]*r[:,0]+1e-9);m=np.abs(dd)<np.abs(d);d[m]=dd[m];t[m]=(c+s)[m];c+=1
    return d,t/c
d,t=path([(1.95,-3.2),(2.5,-4.),(3.1,-5.1),(3.65,-6.5),(3.95,-7.9)]);groove(d+.08*W,.17,.20,fr*ss(0,.12,t)*ss(1,.75,t),.55,.55)
d,t=path([(3.45,-8.1),(3.55,-9.),(3.3,-10.)]);groove(d+.05*W,.13,.10,fr*ss(0,.2,t)*ss(1,.7,t))
d,t=path([(1.2,-8.75),(0,-8.95),(-1.2,-8.75)]);groove(d+.05*W,.16,.09,fr*ss(0,.3,t)*ss(1,.7,t),.3)
d,t=path([(5.9,-1.6),(5.2,-3.),(4.75,-4.6),(3.9,-6.0)]);sc=ss(0,.08,t)*ss(1,.92,t)*fr;groove(d+.12*W,.09,.055,sc,.12,.9);scar=np.exp(-(d/.28)**2)*sc
d,t=path([(4.1,3.6),(4.35,2.4),(4.3,1.5)]);sc=ss(0,.1,t)*ss(1,.9,t)*fr;groove(d+.05*W,.08,.09,sc,.1,.6);scar+=np.exp(-(d/.22)**2)*sc;browcut=np.exp(-(d/.2)**2)
fade=ss(.2,-1.2,S)
D+=fade*(g3(P,(6.3,-9.8,-5.8),(1.5,2.6,2.),-.62)+g3(P,(6.9,-9.8,2.8),(1.2,1.8,1.8),-.35)+g3(P,(3.4,-14,1.9),(1.7,1.6,.55),.30)+g3(P,(5.6,-10.6,-2.2),(1.4,1.8,.9),.30)+g3(P,(0,-14.6,.2),(.7,1.5,1.1),.15)+g3(P,(.35,-15.9,-1.2),(.55,.8,.6),.17))
D+=.10*fbm(P*.35,3,2)+.022*fbm(P*1.8,3,7)*ss(-14,-12,-np.abs(Z)-9)
D+=.17*np.exp(-((S+.42)/.26)**2)*(1+.6*noise(P*1.5,4))-.12*ss(-.25,.1,S)      # swollen scar tissue where metal enters
lips=ss(1.15,.8,np.hypot(X/2.95,(Z+7.45)/.98))*ss(-12.6,-13.2,Y)
D+=lips*-.05*np.abs(np.sin(X*7+3*W)); gr+=lips*.25*np.abs(np.sin(X*7+3*W))**6
P2=P+N*D[:,None]
red=g3(P,(0,-16.6,-3.4),(1.3,1.2,1.1),.8)+g3(P,(5,-12,-3),(2,2.5,1.5),.45)+g3(P,(8.2,-4,-2),(1.2,2.5,3),.75)+.75*np.exp(-((re-1.15)/.33)**2)*fr*ss(1.,1.8,X)+scar*.55
seam=1.1*np.exp(-((S+.12)/.3)**2)+.35*np.exp(-((S+.5)/.5)**2)
soot=np.clip(.20+.75*ss(-.1,.5,fbm(P*.28,4,21))+.7*np.exp(-((S+.5)/1.3)**2)+.45*g3(P,(4.6,-13,1.),(1.6,2,1.4),1)+.5*ss(-8,-12,Z)+.55*np.clip(gr,0,1)-.55*g3(P,(1.4,-15.5,-2),(1.3,1.6,1.8),1),0,1)
hl=np.interp(Z,[-8,-4.5,-2.6,-1.5,1.5,2.6,4,5.5,7,8.6,10.2],[1.,-1.5,-6.5,-7.2,-7.4,-8.6,-9.2,-8.6,-9.2,-11.4,-11.])+.35*fbm(P*.9,3,31)
ear=ss(1.2,.9,np.hypot((Y+4.2)/2.0,(Z+2.)/3.1))
scalp=ss(-.5,.7,Y-hl)*ss(-8.5,-6.5,Z)*(1-ear)
ub=np.interp(X,[0,2.4,3.4,4.8,6.3,7.2],[-4.9,-4.9,-5.6,-5.1,-3.6,-2.2])
beard=ss(.35,-.6,Z-ub+.4*fbm(P*.8,3,41))*ss(-14.5,-12,Z)*ss(-4.6,-6.4,Y)*(1-ss(.05,.5,lips))*(1-ear)*(1-np.clip(scar*1.3,0,1))
hs=ss(-.15,-.55,S); scalp*=hs;beard*=hs
A=np.stack([red,soot,lips,np.clip(gr,0,1),seam,np.clip(beard+.85*scalp,0,1),scalp,beard,browcut],1)
V1,A1,T1,f1=split(P2,A,TT,-S,-.32);V1,A1,T1,f1=keep(V1,A1,T1,f1,-.32)
names=['red','soot','lip','groove','seam','stub']
skin=mesh('Peau',V1,T1,M['skin'],attrs={k:A1[:,i] for i,k in enumerate(names)})
# ---------------- HAIR
n1=normals(V1,T1)
def scatter(w,dens):
    a=np.linalg.norm(np.cross(V1[T1[:,1]]-V1[T1[:,0]],V1[T1[:,2]]-V1[T1[:,0]]),axis=1)/2*w[T1].mean(1);n=int(a.sum()*dens);t=T1[rnd.choice(len(T1),n,p=a/a.sum())]
    b=rnd.random((n,2));b[b.sum(1)>1]=1-b[b.sum(1)>1];b=np.c_[1-b.sum(1),b][...,None];q=(V1[t]*b).sum(1);m=(n1[t]*b).sum(1);return q,m/np.linalg.norm(m,axis=1,keepdims=True)
def hair(name,q,d0,d1,L,r,mat,seg=5):
    n=len(q);c=bpy.data.hair_curves.new(name);c.add_curves([seg]*n);t=np.linspace(0,1,seg)[None,:,None];L=np.broadcast_to(L,(n,))[:,None,None]
    pts=q[:,None]-d0[:,None]*.03+L*(d0[:,None]*(t-.5*t*t)+d1[:,None]*(.5*t*t));c.attributes['position'].data.foreach_set('vector',pts.astype('f4').ravel())
    a=c.attributes.get('radius') or c.attributes.new('radius','FLOAT','POINT');a.data.foreach_set('value',(r*(1-.75*np.linspace(0,1,seg)[None]**2)*np.ones((n,1))).astype('f4').ravel())
    o=link(bpy.data.objects.new(name,c));c.materials.append(mat);return o
nz=lambda v:v/np.linalg.norm(v,axis=1,keepdims=True)
Vb=V1
q,m=scatter(A1[:,6],230);cl=np.stack([fbm(q*1.1,2,60),fbm(q*1.1,2,61),fbm(q*1.1,2,62)],1)
fl=np.stack([np.full(len(q),.35),np.full(len(q),1.),np.interp(q[:,2],[-6,0,5,11],[-1.1,-.6,-.25,.12])],1);fl=nz(fl-m*(m*fl).sum(1)[:,None]);L=rnd.uniform(.75,1.05,len(q))*np.interp(q[:,2],[-6,-1,3,8],[.7,1.3,2.6,3.6])
side=ss(.5,-.6,(q[:,1]-np.interp(q[:,2],[-4,1,5,10],[-6.4,-6.6,-8.4,-10.6])));L=L*(1-.35*side)
d=nz(m*.42+fl+cl*.35+rnd.normal(0,.10,q.shape));hair('Cheveux',q,d,nz(fl-m*.30+cl*.5+rnd.normal(0,.12,q.shape)),L,.0045,M['hair'],7)
# stubble everywhere on the beard zone, then moustache + mutton chop cut dead straight by the brass
q,m=scatter(A1[:,7],70);fl=np.array([.1,.1,-1.]);fl=fl-m*(m@fl)[:,None];d=nz(m*.75+fl*.7+rnd.normal(0,.3,q.shape));hair('Barbe',q,d,nz(d+fl*.7),rnd.gamma(3,.07,len(q))+.06,.005,M['beard'])
xx,yy,zc=V1.T;cz=-A1[:,2]+1
chop=ss(4.2,5.2,xx-.22*(zc+7))*ss(-11.2,-9.6,zc)*ss(.6,-.8,zc+(yy+7.)*.9)*ss(-5.0,-6.0,yy)
q,m=scatter(chop,230);cl=np.stack([fbm(q*1.6,2,70),fbm(q*1.6,2,71),fbm(q*1.6,2,72)],1);fl=np.tile([.25,-.42,-1.],(len(q),1));fl=nz(fl-m*(m*fl).sum(1)[:,None]*.8);d=nz(m*.75+fl*.8+cl*.5+rnd.normal(0,.18,q.shape));hair('Rouflaquette',q,d,nz(fl+m*.15+cl*.9+rnd.normal(0,.22,q.shape)),rnd.uniform(.7,1.9,len(q)),.0055,M['beard'],7)
mo=ss(-7.15,-6.75,zc+.10*np.abs(xx))*ss(-5.05,-5.45,zc+.22*np.maximum(np.abs(xx)-1.2,0))*ss(3.5,2.9,xx)*(yy<-12.5)*ss(.25,.6,xx+3.2)
q,m=scatter(mo,480);cl=np.stack([fbm(q*2.,2,80),fbm(q*2.,2,81),fbm(q*2.,2,82)],1);sg=np.tanh((q[:,0]-.15)*4);fl=nz(np.stack([sg*(.95),-.05+0*sg,-.62+0*sg],1));d=nz(m*.75+fl*.8+cl*.25+rnd.normal(0,.12,q.shape));e2=nz(np.stack([sg*1.,.35*np.abs(sg),-.55-.12*np.abs(q[:,0])],1)+m*.05+cl*.4+rnd.normal(0,.12,q.shape))
Lm=np.where(q[:,0]>0,rnd.uniform(1.3,2.5,len(q)),np.minimum(rnd.uniform(1.0,1.8,len(q)),np.maximum(.35,(q[:,0]+3.15)*1.0)));hair('Moustache',q,d,e2,Lm,.006,M['beard'],8)
xx,yy,zc=V1.T;bz=np.interp(xx,[1.1,2.2,3.6,4.8,5.6],[1.55,1.85,2.2,2.0,1.45]);bw=np.interp(xx,[1.,1.5,3.6,5.7],[0,.42,.36,.08]);w=np.exp(-((zc-bz)/np.maximum(bw,.01))**2)*(yy<-9.5)*(xx>1.)*(1-.95*A1[:,8])
q,m=scatter(w,330);fl=np.stack([.9*np.ones(len(q)),.25*np.ones(len(q)),np.interp(q[:,0],[1,2.2,4,5.6],[1.1,.45,-.1,-.6])],1);fl=nz(fl);d=nz(m*.55+fl+rnd.normal(0,.2,q.shape));hair('Sourcil',q,d,nz(fl+m*.1+rnd.normal(0,.22,q.shape)),rnd.uniform(.45,1.05,len(q)),.0055,M['brow'])
qs=[];ds=[]
for up,nn in((1,130),(-1,70)):
    for x in rnd.uniform(1.95,4.65,nn):
        e=math.sqrt(max(0,1-((x-3.25)/1.5)**2));z=(.62 if up>0 else -.42)*e;j=((V1[:,0]-x)**2+(V1[:,2]-z)**2+.15*(V1[:,1]+13.6)**2+(V1[:,1]>-12.3)*9).argmin();qs.append(V1[j]);ds.append([(x-3.2)*.35,-1,.25*up])
qs=np.array(qs);ds=nz(np.array(ds)+rnd.normal(0,.12,(len(qs),3)));up=np.zeros_like(ds);up[:130,2]=1.1;up[130:,2]=-.5;hair('Cils',qs,ds,nz(ds+up),np.r_[rnd.uniform(.5,.85,130),rnd.uniform(.25,.45,70)],.0048,M['brow'])
# ---------------- EYE
def eye(c,look):
    n=128;k=110;th=np.linspace(0,np.pi*.75,k)**1.;ph=np.linspace(0,2*np.pi,n,endpoint=False);r=1.2*np.sin(th);z=1.2*np.cos(th)
    F=np.array([[i*n+j,(i+1)*n+j,(i+1)*n+(j+1)%n,i*n+(j+1)%n] for i in range(k-1) for j in range(n)]);Mx=frame(c,look)
    dip=.06*ss(.6,.45,r)*(th<1.);VV=np.stack([np.outer(r,np.cos(ph)),np.outer(r,np.sin(ph)),np.outer(z-dip,np.ones(n))],2).reshape(-1,3);rr=np.where(th<1.5,r,2.)
    o=mesh('Oeil',VV,F,M['eye'],attrs={'r':np.repeat(rr,n),'ang':np.tile(ph,k)});o.matrix_world=Mx
    b=.075*ss(.72,.25,r)*(th<1.)+.012;VV=np.stack([np.outer(r*1.01,np.cos(ph)),np.outer(r*1.01,np.sin(ph)),np.outer(z+b,np.ones(n))],2).reshape(-1,3);o=mesh('Cornee',VV,F,M['tear']);o.matrix_world=Mx
eye((3.214,-12.56,0),(-.20,-1,.0))
# ---------------- PLATES
S=Sf(V);sel=(S[T]>-.6).any(1)&(V[T][:,:,2]>-14).all(1);u,i=np.unique(T[sel],return_inverse=True);P=V[u];N=Nn[u];TT=i.reshape(-1,3);S=S[u];X,Y,Z=P.T
win=np.where(X<-1.5,np.hypot(Y+4.3,Z+1.)-4.7,9.);eyh=np.where(Y<-6,np.hypot(X+3.2,Z)-2.02,9.);g=.07;zb=2.75-.05*(X+3)**2*.5;zj=-6.3-.53*(X+3.6);zl=np.interp(Y,[-14,-11,-8,-6,-4],[-12.1,-11.9,-10.1,-7.8,-5.9]);yc=-6.2+.12*Z
mn=lambda *a:np.minimum.reduce(a)
plates=dict(front=(mn(S,Z-zb-g,yc-Y-g,win),'brass'),crane=(mn(S,Y-yc-g,Z-3.2-g,win),'bronze'),joue=(mn(S,zb-Z-g,eyh,win,(Z-zj)*.88-g,yc-Y+1.),'brass'),
 machoire=(mn(S,(zj-Z)*.88-g,win,Z-zl,-4.-Y),'iron'),nuque=(mn(S,3.2-Z-g,win,Z+6.5,Y+1.),'bronze'))
def plate(name,f,mat,base=.13,t=.26,r=.16):
    m=f>-.3;s=m[TT].any(1);u,i=np.unique(TT[s],return_inverse=True);v,n,tt,ff=P[u],N[u],i.reshape(-1,3),f[u]
    if len(tt)==0:return
    v0,nn0,t0,f0=v,n,tt,ff
    for l in (0,r*.12,r*.35,r*.65,r):v,n,tt,ff=split(v,n,tt,ff,l)
    v,n,tt,ff=keep(v,n,tt,ff,0);n=nz(n);q=np.clip(ff/r,0,1);dent=.05*fbm(v*.5,3,hash(name)%50 if 0 else len(name))-.05*ss(.55,.8,noise(v*1.1,len(name)+3))
    lip=.06*ss(.62,.5,ff)                                    # raised edge band
    h=base+(t+lip)*np.sqrt(1-(1-q)**2)+dent*q;o=v+n*h[:,None];E=bedges(tt);b=np.unique(E);mp={a:len(o)+i for i,a in enumerate(b)};sk=v[b]+n[b]*(base-.45)
    F=[];[F.extend([(a,mp[a],mp[c]),(a,mp[c],c)]) for a,c in E.tolist()];mesh('Plaque_'+name,np.r_[o,sk],np.r_[tt,np.array(F)],M[mat])
    pp,pn=isopoints(v0,nn0,t0,f0,.33,1.12)
    if len(pp):rivets(pp+pn*(base+t+.05),pn,.135,M['brass2' if mat!='brass' else 'bronze'],name='Rivets_'+name)
for k,(f,mm) in plates.items():plate(k,f,mm)
f=mn(S+.2,win+.1,eyh+.1,Z-zl+.1);v,n,tt,ff=split(P,N,TT,f,0);v,n,tt,ff=keep(v,n,tt,ff,0);mesh('Coque',v-n*.1,tt,M['dark'])
# engraved filigree lines on the brow plate
f=plates['front'][0]
for lev in(.95,1.12):
    pp,pn=isopoints(P,N,TT,f,lev,.05)
# ---------------- CLOCKWORK PORTHOLE
ax=(-1,0,0);C=lambda y,z,x:frame((x,y,z),ax)
lathe('Lunette',bev([(4.2,-.6),(4.2,2.15),(4.32,2.45),(4.45,2.45),(4.5,2.7),(5.0,2.7),(5.18,2.5),(5.18,1.9),(4.9,1.7),(4.9,.4)],.07),C(-4.3,-1,-5.25),M['brass2'],160)
a=np.arange(14)*2*np.pi/14;rivets(np.stack([np.full(14,-7.95),-4.3+4.75*np.cos(a),-1+4.75*np.sin(a)],1),np.tile([-1.,0,0],(14,1)),.15,M['steel'],name='Vis_lunette')
lathe('Platine',[(0,0),(4.3,0)],C(-4.3,-1,-5.1),M['bronze'],96)
for r in(1.,1.9,2.8,3.7):lathe('Guilloche',bev([(r-.05,0),(r-.03,.05),(r+.03,.05),(r+.05,0)],.01),C(-4.3,-1,-5.1),M['brass2'],96)
gs=[(-5.6,-2.6,-5.75,2.05,44,.22,'brass2',5),(-3.0,-1.05,-6.0,1.30,28,.2,'copper',4),(-5.55,.95,-5.95,1.72,36,.2,'brass',5),(-3.1,1.35,-5.6,1.0,22,.25,'steel',0),(-2.35,-3.35,-5.7,1.45,30,.22,'brass2',5),(-7.45,-.75,-6.35,.95,20,.22,'steel',4),(-5.6,-2.6,-6.5,.85,14,.35,'steel',0),(-5.55,.95,-6.5,.55,12,.35,'copper',0),(-4.35,-3.95,-6.45,.75,16,.25,'bronze',0),(-3.0,-1.05,-6.45,.45,10,.4,'brass2',0)]
for j,(y,z,x,R,nt,th,mm,sp) in enumerate(gs):
    gear(f'Engrenage_{j}',R,nt,th,C(y,z,x)@Matrix.Rotation(j*.37,4,'Z'),M[mm],spokes=sp);cyl('Axe',(-5.1,y,z),(x-.42,y,z),.13,M['steel'],.03,20)
    lathe('Rubis',bev([(0,.1),(.1,.08),(.2,0),(.24,-.1)],.02),C(y,z,x-.36),M['copper'],24)
by,bz=-3.55,-.05   # balance wheel + hairspring
lathe('Balancier',bev([(1.38,-.09),(1.55,-.09),(1.55,.09),(1.38,.09),(1.38,-.09)],.03),C(by,bz,-7.0),M['brass2'],96)
for an in(0,2.09,4.19):cyl('Rayon',(-7.0,by,bz),(-7.0,by+1.42*math.cos(an),bz+1.42*math.sin(an)),.06,M['brass2'],.01,12)
tube('Spiral',[(-7.14,by+(.15+.1*t)*math.cos(t*1.57),bz+(.15+.1*t)*math.sin(t*1.57)) for t in np.linspace(0,10.5,60)],.018,M['steel'],3)
def bar(p,q,w,th,mat):
    p=Vector(p);q=Vector(q);L=(q-p).length;c=bpy.data.curves.new('Pont','CURVE');c.dimensions='2D';c.fill_mode='BOTH';c.extrude=th/2;c.bevel_depth=.035;s=c.splines.new('POLY');pts=[(L+w*math.cos(a),w*math.sin(a)) for a in np.linspace(-1.57,1.57,12)]+[(-w*math.cos(a),-w*math.sin(a)) for a in np.linspace(-1.57,1.57,12)]
    s.points.add(len(pts)-1);s.use_cyclic_u=True
    for a,b in zip(s.points,pts):a.co=(*b,0,1)
    o=link(bpy.data.objects.new('Pont',c),mat);x=(q-p).normalized();z=Vector(ax);y=z.cross(x);o.matrix_world=Matrix.Translation(p)@Matrix((x,y,z)).transposed().to_4x4()
    for e in(p,q):lathe('Vis',bev([(0,.12),(.24,.12),(.26,0)],.04),frame(e+z*(th/2+.03),z),M['steel'],24)
bar((-7.35,by,bz),(-7.35,-1.0,1.6),.34,.16,M['brass']);bar((-6.85,-7.3,-3.0),(-6.85,-5.6,-2.6),.33,.16,M['steel']);bar((-6.75,-6.5,2.0),(-6.75,-5.0,.7),.3,.14,M['bronze'])
lathe('Lueur',[(0,0),(3.9,0)],C(-4.3,-1,-5.02),M['glowdim'],48)
# ---------------- OPTIC EYE
L=frame((-3.25,-11.9,0),(-.20,-1,.02));at=lambda r,a,z:L@Vector((r*math.cos(a),r*math.sin(a),z))
kn=lambda idx:(lambda a,k:np.where(np.isin(k,idx),.035*np.sign(np.sin(a*48)),0.))
lathe('Oeil_bride',bev([(1.6,0),(2.05,0),(2.05,1.35),(2.32,1.45),(2.32,1.85),(2.1,1.95),(1.7,1.95)],.05),L,M['iron'],128)
lathe('Oeil_corps',bev([(1.78,1.6),(1.78,2.5),(1.6,2.6),(1.5,2.6)],.05),L,M['brass'],128)
p=bev([(1.5,2.55),(1.62,2.62),(1.62,3.1),(1.5,3.18)],.03,3);lathe('Oeil_molette',p,L,M['bronze'],288,lambda a,k:np.where((k>3)&(k<len(p)-4),.045*np.tanh(4*np.sin(a*36)),0.))
lathe('Oeil_nez',bev([(1.4,3.1),(1.4,3.55),(1.56,3.62),(1.56,4.),(1.44,4.08),(1.28,4.02),(1.24,3.5),(1.24,2.7)],.04),L,M['brass2'],128)
rivets([at(2.2,a,1.9) for a in np.arange(10)*.6283],[L.to_3x3()@Vector((0,0,1))]*10,.09,M['brass2'],name='Vis_oeil')
for k in range(9):    # aperture blades
    a=k*2*np.pi/9;pp=[(1.3*math.cos(a+t),1.3*math.sin(a+t)) for t in np.linspace(0,1.25,9)]+[(.50*math.cos(a+1.9-t),.50*math.sin(a+1.9-t)) for t in np.linspace(0,1.9,9)]
    o=mesh('Diaphragme',[(x,y,3.0+.012*k+.10*(math.hypot(x,y)-.5)) for x,y in pp],[tuple(range(len(pp)))],M['steel'],False);o.matrix_world=L
lathe('Oeil_feu',[(0,2.75),(.75,2.75)],L,M['glow'],48);tube('Filament',[L@Vector((.36*math.cos(t*2.2)*(.4+.6*t/6),.36*math.sin(t*2.2)*(.4+.6*t/6),2.86)) for t in np.linspace(0,6,40)],.03,M['glowhot'],3)
lathe('Oeil_verre',[(1.26*math.sin(t),3.42+.42*math.cos(t)) for t in np.linspace(.001,1.57,24)],L,M['amberglass'],96)
# exhaust crown along the skull plate
for k,(y0,z0,Lh,r) in enumerate([(-7.6,9,2.3,.44),(-5.2,10,3.3,.52),(-2.7,10,4.1,.58),(-.3,9,3.7,.54),(1.8,7,2.8,.46)]):
    p0,n0=snap((-3.7,y0,z0),0.);p0=Vector(p0);n0=Vector(n0);bk=Vector((-.12,.55,.85)).normalized();e1=p0+n0*1.0;e2=e1+bk*Lh*.55+n0*.35;e3=e2+(bk+Vector((0,.35,.1))).normalized()*Lh*.6
    tube('Echappement',[p0-n0*.3,e1,e2,e3],r,M['copper' if k%2==0 else 'brass'],8);lathe('Bride',bev([(r,.0),(r*1.75,0),(r*1.75,.28),(r*1.2,.4),(r*1.2,.62),(r,.62)],.05),frame(p0+n0*.22,n0),M['iron'],48)
    rivets([p0+n0*.5+frame(p0,n0).to_3x3()@Vector((r*1.5*math.cos(q),r*1.5*math.sin(q),0)) for q in np.arange(6)*1.047],[n0]*6,.085,M['brass2'],name='Boulon');dd=(e3-e2).normalized();lathe('Pavillon',bev([(r*.98,-.7),(r*1.12,-.65),(r*1.12,-.4),(r*1.0,-.3),(r*1.35,.35),(r*1.42,.42),(r*1.3,.42),(r*.85,-.3),(r*.8,-1.2),(0,-1.25)],.04),frame(e3,dd),M['brass2'],48)
# factory serial number, stamped on the forehead plate
from mathutils.bvhtree import BVHTree as BT_
_h=BT_.FromPolygons(V[::1].tolist(),T.tolist())
def stamp(txt,cx,cz,h,mat,tilt=0.):
    c=bpy.data.curves.new('t','FONT');c.body=txt;c.size=h;c.align_x='CENTER';c.extrude=0;c.offset=.012*h;c.resolution_u=4;o=bpy.data.objects.new('t',c);link(o);bpy.context.view_layer.update();me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()));bpy.data.objects.remove(o)
    import bmesh;b=bmesh.new();b.from_mesh(me);bmesh.ops.triangulate(b,faces=b.faces);bmesh.ops.subdivide_edges(b,edges=[e for e in b.edges if e.calc_length()>.25],cuts=2);b.to_mesh(me)
    for w in me.vertices:
        x,z=w.co.x*1.05,w.co.y;hh=_h.ray_cast(Vector((cx+x,-40,cz+z+tilt*x)),Vector((0,1,0)));w.co=hh[0]+hh[1]*(.13+.26+.055)
    m_=bpy.data.objects.new('Matricule',me);link(m_,mat);return m_
stamp('0417',-3.3,5.6,1.55,M['ink'],-.02);stamp('PROPRIETE DE LA FONDERIE',-3.3,4.75,.33,M['ink'],-.02);stamp('SERIE  VII',-3.3,7.35,.42,M['ink'],-.02)
# ---------------- JAW PISTON
p1,_=snap((-6.9,-10.4,-2.9),.85);p2,_=snap((-4.6,-13.,-9.3),.85);p1=Vector(p1);p2=Vector(p2);d=(p2-p1).normalized();Lp=(p2-p1).length
for p in(p1,p2):
    q,n=snap(p,-.1);lathe('Rotule',bev([(0,1.35),(.38,1.35),(.55,1.15),(.55,.35),(.72,.25),(.72,0)],.08),frame(q,n),M['brass'],48)
cyl('Verin',p1+d*.35,p1+d*Lp*.58,.36,M['iron'],.06);cyl('Verin_bague',p1+d*(Lp*.58-.35),p1+d*(Lp*.58+.12),.44,M['brass2'],.05);cyl('Verin_tige',p1+d*.4,p2-d*.2,.19,M['steel'],.02)
tube('Durite',[p1+d*.9+Vector((-.3,0,0)),p1+d*1.6+Vector((-.9,-.2,-.5)),p1+Vector((-.1,2.2,-4.2)),(-4.9,-5.6,-10.),(-4.2,-4.6,-14.)],.15,M['copper'])
# ---------------- NECK
ctr=lambda z:np.array([0,np.interp(z,[-22,-18,-13,-8],[1.,0,-2.4,-3.6])]);
def np_(phi,z,r): c=ctr(z);return(c[0]-r*math.sin(phi),c[1]-r*math.cos(phi),z)
tube('Colonne',[(-.4,ctr(z)[1],z) for z in(-6,-10,-15,-23)],3.7,M['dark'],10)
for k in range(12):lathe('Vertebre',bev([(3.6,-.32),(4.05,-.25),(4.05,.25),(3.6,.32)],.08),frame((-.4,ctr(-7.5-1.15*k)[1],-7.5-1.15*k),(0,.35,1)),M['iron'],64)
pipes=[(14,.62,'copper',0),(30,.36,'iron',1),(44,.80,'brass',0),(62,.42,'steel',1),(78,.70,'copper',0),(95,.42,'iron',1),(112,.78,'bronze',0),(132,.5,'copper',0),(152,.65,'iron',1)]
for k,(ph,r,mm,hose) in enumerate(pipes):
    f=math.radians(ph);w=.25*math.sin(k*2.1);pts=[np_(f+w*.3,-8.2,4.3),np_(f,-10.6,4.9),np_(f+w,-14,5.15+.3*(k%2)),np_(f+w*.5,-18,5.6),np_(f,-23,6.2)];o=tube('Tuyau',pts,r,M[mm],8)
    if hose:
        c=[Vector(np_(f+w*np.interp(z,[-18,-14,-10.6],[.5,1,0]),z,np.interp(z,[-18,-14,-10.6],[5.6,5.15+.3*(k%2),4.9]))) for z in np.arange(-10.8,-19,-.24)]
        for i in range(len(c)-1):lathe('Anneau',bev([(r*.9,-.09),(r*1.22,-.05),(r*1.22,.05),(r*.9,.09)],.03,2),frame(c[i],c[i+1]-c[i]),M[mm],24)
    else:
        for za,n in((-11.3,6),(-15.6,6)):
            wA=lambda z:Vector(np_(f+w*np.interp(z,[-18,-14,-10.6],[.5,1,0]),z,np.interp(z,[-18,-14,-10.6],[5.6,5.15+.3*(k%2),4.9])));q=wA(za);lathe('Ecrou',bev([(r*.8,-.5),(r*1.42,-.5),(r*1.42,.35),(r*1.15,.42),(r*1.15,.7),(r*.8,.7)],.05,2),frame(q,wA(za+.3)-q),M['brass2'],6 if 1 else 24,sharp=30)
# ---------------- SCARF / COLLAR / COAT
def sweep(name,n,k,fn,mat,closed=True):
    th=np.linspace(0,2*np.pi,n,endpoint=not closed) if closed else np.linspace(0,1,n);U=np.linspace(0,1,k);VV=np.array([[fn(t,u) for u in U] for t in th]).reshape(-1,3);F=np.array([[i*k+j,((i+1)%n)*k+j,((i+1)%n)*k+j+1,i*k+j+1] for i in range(n if closed else n-1) for j in range(k-1)])
    o=mesh(name,VV,F,mat);uv=o.data.uv_layers.new(name='UVMap');I=F.ravel();uv.data.foreach_set('uv',np.stack([(I//k)/n*6,(I%k)/k],1).astype('f4').ravel());return o
def scarf(z0,R,r,s,tw):
    a=np.linspace(0,2*np.pi,420,endpoint=False);b=np.linspace(0,2*np.pi,90,endpoint=False);aa,bb=np.meshgrid(a,b,indexing='ij');q=np.stack([np.cos(aa)*2.2,np.sin(aa)*2.2,0*aa],2).reshape(-1,3)
    fold=np.sin(bb.ravel()*5+aa.ravel()*tw+4*noise(q*.8,s))*.5+np.sin(bb.ravel()*9-aa.ravel()*tw*1.7+5*noise(q*1.1,s+1))*.25;rr=r*(1+.16*fold+.18*noise(q*.9+3,s+2));A_=aa.ravel();B_=bb.ravel();Rr=R+rr*np.cos(B_);z=z0+1.3*np.cos(A_)*1.3+rr*1.05*np.sin(B_)+.6*noise(q*.6,s+5)
    VV=np.stack([Rr*np.sin(A_),1.-.2-Rr*1.02*-np.cos(A_),z],1);n,k=420,90;F=np.array([[i*k+j,((i+1)%n)*k+j,((i+1)%n)*k+(j+1)%k,i*k+(j+1)%k] for i in range(n) for j in range(k)]);o=mesh('Echarpe',VV,F,M['cloth']);uv=o.data.uv_layers.new(name='UVMap');I=F.ravel();uv.data.foreach_set('uv',np.stack([(I//k)/n*8,(I%k)/k*2.4],1).astype('f4').ravel())
scarf(-16.9,6.9,1.5,60,3);scarf(-19.6,7.9,1.9,70,-4)
def col(t,u):   # t 0..1 around, opening in front
    a=math.radians(38+284*t);b=abs(t-.5)*2;h=11.5*(1-.42*b**2);fl=u**2*(1.2+1.8*b**3);w=.35*math.sin(a*5+u*2)*u;R=9.6+fl+w*.6;return(-R*1.02*math.sin(a),.8-R*math.cos(a),-22.8-1.8*b**2*1.5+h*u+.25*w)
o=sweep('Col',260,40,col,M['leather'],False);m=o.modifiers.new('s','SOLIDIFY');m.thickness=.42;m.offset=1;m=o.modifiers.new('b','BEVEL');m.width=.12;m.segments=3;m.limit_method='ANGLE'
tube('Col_jonc',[np.array(col(t,1.))+[0,0,.05] for t in np.linspace(0,1,40)],.2,M['brass2'],5)
pp=np.array([col(t,.87) for t in np.linspace(.01,.99,46)]);nn=nz(np.c_[pp[:,0],pp[:,1]-.8,pp[:,2]*0]);rivets(pp+nn*.42,nn,.2,M['brass'],name='Clous_col')
B=G['bodyV'].astype(float);BT=G['bodyT'].astype(np.int64);BN=normals(B,BT);x,y,z=B.T
f=mn(-16.5-z,np.sqrt(x**2+(y-.5)**2+((z+17)*1.1)**2)-8.6,z+75);
def layer(name,f,off,mat,folds):
    v,n,t,ff=split(B,BN,BT,f,0);v,n,t,ff=keep(v,n,t,ff,0);n=nz(n);q=v*np.array([.10,.10,.17])
    h=off+folds*(.9*np.abs(fbm(q+.8*fbm(q*.7,2,3)[:,None],4,8))**.8*1.6-.5+.35*fbm(v*.3,3,12));o=mesh(name,v+n*h[:,None],t,mat);return o
layer('Gilet',f,.5,M['cloth'],.35)
ct=np.load('coat.npz');o=mesh('Manteau',ct['V'],ct['F'],M['leather']);m=o.modifiers.new('su','SUBSURF');m.levels=m.render_levels=1;m=o.modifiers.new('s','SOLIDIFY');m.thickness=.45;m.offset=1
bk=bpy.context.evaluated_depsgraph_get
from mathutils.bvhtree import BVHTree
co_=o;dg=bk();me=co_.evaluated_get(dg).to_mesh();bv=BVHTree.FromPolygons([w.co[:] for w in me.vertices],[p.vertices[:] for p in me.polygons])
def cast(x,z,yy=-60):
    h=bv.ray_cast(Vector((x,yy,z)),Vector((0,1,0)));return (h[0],h[1]) if h[0] else (Vector((x,-9,z)),Vector((0,-1,0)))
def taut(Pp):
    d=np.r_[0,np.cumsum(np.hypot(np.diff(Pp[:,0]),np.diff(Pp[:,2])))];h=[]
    for i in range(len(d)):
        while len(h)>1 and (Pp[h[-1],1]-Pp[h[-2],1])*(d[i]-d[h[-2]])>=(Pp[i,1]-Pp[h[-2],1])*(d[h[-1]]-d[h[-2]]):h.pop()
        h.append(i)
    Q=Pp.copy();Q[:,1]=np.interp(d,d[h],Pp[h,1])-.12;return Q
def strap(pts,w=1.5,name='Sangle'):
    pp=[cast(x,z) for x,z in pts];Pp=np.array([p[0]+p[1]*.42 for p in pp]);Nn_=nz(np.array([p[1] for p in pp]));Pp=taut(Pp);t=np.gradient(Pp,axis=0)
    for _ in range(4):Pp[1:-1]=.25*Pp[:-2]+.5*Pp[1:-1]+.25*Pp[2:];Nn_[1:-1]=nz(.25*Nn_[:-2]+.5*Nn_[1:-1]+.25*Nn_[2:])
    Nn_=nz(np.cross(np.cross(np.gradient(Pp,axis=0),[0,0,1.]),[0,0,1.])*0+np.c_[-np.gradient(Pp[:,1])/(np.gradient(Pp[:,0])+1e-6)*-1,-np.ones(len(Pp)),np.zeros(len(Pp))]+.3*Nn_)
    s=nz(np.cross(nz(t),Nn_));n=len(Pp);VV=np.stack([Pp-s*w/2,Pp-s*w*.42+Nn_*.05,Pp+s*w*.42+Nn_*.05,Pp+s*w/2],1).reshape(-1,3);F=np.array([[i*4+j,(i+1)*4+j,(i+1)*4+j+1,i*4+j+1] for i in range(n-1) for j in range(3)]);o=mesh(name,VV,F,M['strap']);m=o.modifiers.new('s','SOLIDIFY');m.thickness=.3;m.offset=0;m=o.modifiers.new('b','BEVEL');m.width=.07;m.segments=2
    return Pp,Nn_,s
def buckle(p,n,s,w=1.5):
    p=Vector(p);n=Vector(n).normalized();s=Vector(s);t=s.cross(n);h=[p+n*.3+s*a*w*.72+t*b*.95 for a,b in((-1,-1),(-1,1),(1,1),(1,-1))]
    for i in range(4):cyl('Boucle',h[i],h[(i+1)%4],.17,M['brass2'],.08,20)
    for q in h:rivets([q],[n],.19,M['brass2'],h=1.,name='Boucle_coin')
    cyl('Ardillon',p+n*.35-t*.95,p+n*.45+t*.95,.1,M['steel'],.04,12)
for z0 in(-27.5,-33.5):
    a,b,s=strap([(x,z0+.25*math.sin(x)) for x in np.linspace(-9.5,7.,46)]);buckle(a[26],b[26],s[26]);rivets(a[[2,5,40,43]]+b[[2,5,40,43]]*.2,b[[2,5,40,43]],.24,M['brass'],name='Clou_sangle')
strap([(x,-20.5-.62*(x+13.5)) for x in np.linspace(-14.5,17,90)][8:],2.,'Baudrier')
for z in(-24.2,-30.6,-37.,-43.):
    p,n=cast(-1.3,z);lathe('Bouton',bev([(0,.42),(.35,.42),(.42,.55),(.62,.55),(.7,.4),(.7,0)],.06),frame(p,n),M['brass2'],40)
# chest manometer
gp,gn=cast(-10.8,-30.5);GM=frame(gp-gn*.2,(gn+Vector((0,-.6,.25))),0)
lathe('Mano',bev([(2.3,0),(2.6,.1),(2.6,1.1),(2.75,1.2),(2.75,1.55),(2.5,1.7),(2.3,1.6),(2.25,1.2)],.07),GM,M['brass2'],128);lathe('Mano_cadran',[(0,1.05),(2.3,1.05)],GM,M['enamel'],64);lathe('Mano_verre',[(2.28*math.sin(t),1.45+.25*math.cos(t)) for t in np.linspace(.001,1.57,16)],GM,M['glass'],64)
upv=GM.to_3x3().inverted()@Vector((0,0,1));a_up=math.atan2(upv.y,upv.x)
for k in range(41):
    a=a_up+math.radians(135-270*k/40)*1.;big=k%5==0;r0=1.55 if big else 1.75;w=.045 if big else .02;c,s=math.cos(a),math.sin(a);o=mesh('Graduation',[(r0*c-w*s,r0*s+w*c,1.07),(1.95*c-w*s,1.95*s+w*c,1.07),(1.95*c+w*s,1.95*s-w*c,1.07),(r0*c+w*s,r0*s-w*c,1.07)],[(0,1,2,3)],M['redink' if k>32 else 'ink'],False);o.matrix_world=GM
a=a_up-math.radians(88);c,s=math.cos(a),math.sin(a);o=mesh('Aiguille',[(-.5*c-.09*s,-.5*s+.09*c,1.16),(1.75*c,1.75*s,1.16),(-.5*c+.09*s,-.5*s-.09*c,1.16)],[(0,1,2)],M['ink'],False);o.matrix_world=GM;lathe('Moyeu',bev([(0,1.28),(.2,1.26),(.24,1.1)],.04),GM,M['brass2'],32)
gq=GM@Vector((0,0,.4));tube('Tuyau_mano',[gq,gq+Vector((-3.4,-.3,1.4)),Vector(cast(-14.2,-25.5)[0])+Vector((0,-.8,0)),Vector(cast(-11.6,-21.8)[0])+Vector((0,-1.1,.6)),(-8.6,-6.8,-17.6),(-5.4,-3.6,-17.)],.36,M['copper']);tube('Tuyau_mano2',[gq,gq+Vector((.2,-.4,-3.8)),Vector(cast(-10.3,-39.)[0])+Vector((0,-.8,0)),Vector(cast(-10.,-50.)[0])+Vector((0,-.8,0))],.34,M['copper'])
# ---------------- PAULDRON
pc=Vector((-18.6,1.,-27.5));pa=Vector((-.80,-.22,.56));PM=frame(pc,pa)
for k,(a0,a1,mm,R) in enumerate([(0,34,'brass',10.6),(31,52,'iron',10.25),(49,69,'bronze',9.95),(66,86,'iron',9.65)]):
    th=np.radians(np.linspace(a0+.01,a1,26));pr=[(R*math.sin(t),R*math.cos(t)) for t in th];e=pr[-1];tdir=(math.cos(th[-1]),-math.sin(th[-1]));nr=(math.sin(th[-1]),math.cos(th[-1]))
    rim=[(e[0]+nr[0]*x_+tdir[0]*y_,e[1]+nr[1]*x_+tdir[1]*y_) for x_,y_ in[(.0,.02),(.2,.05),(.3,.2),(.2,.38),(0,.42),(-.25,.3),(-.3,0)]];lathe('Spalliere',pr+rim,PM,M[mm],192,sharp=50)
    n=[0,20,26,30][k] if k else 16;ang=np.arange(n)*2*np.pi/n;t=math.radians(a1-3.4);rivets([PM@Vector((R*math.sin(t)*math.cos(q),R*math.sin(t)*math.sin(q),R*math.cos(t))) for q in ang],[PM.to_3x3()@Vector((math.sin(t)*math.cos(q),math.sin(t)*math.sin(q),math.cos(t))) for q in ang],.27,M['brass2'],name='Rivets_sp')
gear('Engrenage_epaule',3.3,28,.5,PM@Matrix.Translation((0,0,10.75)),M['steel'],spokes=6,bevel=.05);lathe('Moyeu_epaule',bev([(0,2.),(.6,1.95),(1.,1.4),(1.,.6),(1.5,.4),(1.5,0)],.12),PM@Matrix.Translation((0,0,10.4)),M['brass2'],64)
# ---------------- BACK CHIMNEYS
for x,y,z1,r,mm in[(-15.5,12.5,-3.,2.1,'copper'),(-10.2,14.,3.5,2.7,'iron'),(-20.,13.,-9.,1.5,'brass')]:
    lathe('Cheminee',bev([(r,-60),(r,z1-3),(r*1.0,z1-2.6),(r*1.35,z1-1.2),(r*1.35,z1),(r*1.15,z1+.1),(r*1.1,z1-1.),(r*.85,z1-3),(r*.85,z1-9)],.12),frame((x,y,0),(0,0,1)),M[mm],96)
    for zz_ in np.arange(z1-6,-40,-6.5):
        lathe('Bague',bev([(r,-.55),(r*1.16,-.5),(r*1.16,.5),(r,.55)],.1),frame((x,y,zz_),(0,0,1)),M['brass2'],96);q=np.arange(12)*.5236;rivets(np.stack([x+r*1.16*np.cos(q),y+r*1.16*np.sin(q),q*0+zz_],1),np.stack([np.cos(q),np.sin(q),q*0],1),.2,M['steel'],name='Rivets_bague')
tube('Collecteur',[(-15.5,12.5,-18),(-14,8,-15.5),(-9.5,5.5,-15.5),(-5.5,4.,-18)],.9,M['copper'],8)
for m_ in bpy.data.materials: m_.use_fake_user=True
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('perso.blend'),compress=True);print('OBJETS',len(bpy.data.objects))
