import bpy,numpy as np,math
from mathutils import Matrix,Vector
rng=np.random.default_rng(3)
def _hash(i,s):
    h=(i[...,0]*374761393+i[...,1]*668265263+i[...,2]*2147483647+s*1274126177).astype(np.int64)&0xffffffff
    h=((h^(h>>13))*1274126177)&0xffffffff; return ((h^(h>>16))&0xffff)/65535.
def noise(P,s=0):
    i=np.floor(P).astype(np.int64); f=P-i; f=f*f*(3-2*f); r=0
    for a in (0,1):
        for b in (0,1):
            for c in (0,1):
                w=(f[:,0] if a else 1-f[:,0])*(f[:,1] if b else 1-f[:,1])*(f[:,2] if c else 1-f[:,2])
                r=r+w*_hash(i+np.array([a,b,c]),s)
    return r*2-1
def fbm(P,o=4,s=0): 
    r=0;a=1;t=0
    for k in range(o): r=r+a*noise(P*2**k+k*17.3,s+k);t+=a;a*=.5
    return r/t
def ss(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def normals(V,T):
    n=np.cross(V[T[:,1]]-V[T[:,0]],V[T[:,2]]-V[T[:,0]]); N=np.zeros_like(V)
    for k in range(3): 
        for c in range(3): N[:,c]+=np.bincount(T[:,k],n[:,c],len(V))
    return N/np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-12)
def split(V,A,T,f,lev):
    """insert exact iso-line f=lev. A: per-vertex attribute matrix."""
    s=f-lev; s=np.where(np.abs(s)<1e-6,1e-6,s); p=s>0; pt=p[T]; c=pt.sum(1); mix=(c==1)|(c==2)
    K=T[~mix]; M=T[mix]; pm=pt[mix]; lone=np.where((pm.sum(1)==1)[:,None],pm,~pm).argmax(1)
    r=np.arange(len(M)); a=M[r,lone];b=M[r,(lone+1)%3];d=M[r,(lone+2)%3]
    E=np.concatenate([np.stack([a,b],1),np.stack([a,d],1)]); Es=np.sort(E,1); u,inv=np.unique(Es,axis=0,return_inverse=True); inv=inv.ravel()
    t=(s[u[:,0]]/(s[u[:,0]]-s[u[:,1]]))[:,None]
    L=lambda X:np.concatenate([X,X[u[:,0]]*(1-t)+X[u[:,1]]*t]) if X.ndim==2 else np.concatenate([X,(X[u[:,0]]*(1-t[:,0])+X[u[:,1]]*t[:,0])])
    n=len(V); ab=inv[:len(M)]+n; ad=inv[len(M):]+n
    T2=np.concatenate([K,np.stack([a,ab,ad],1),np.stack([ab,b,d],1),np.stack([ab,d,ad],1)])
    f2=L(f); f2[n:]=lev
    return L(V),L(A),T2,f2
def keep(V,A,T,f,lev=0):
    T=T[(f[T]>=lev-1e-5).all(1)]; u,i=np.unique(T,return_inverse=True); return V[u],A[u],i.reshape(-1,3),f[u]
def bedges(T):
    E=np.concatenate([T[:,[0,1]],T[:,[1,2]],T[:,[2,0]]]); S=np.sort(E,1); _,i,c=np.unique(S,axis=0,return_index=True,return_counts=True); return E[i[c==1]]
def link(o,mat=None,par=None):
    bpy.context.scene.collection.objects.link(o)
    if mat: o.data.materials.append(mat)
    return o
def mesh(name,V,F,mat=None,smooth=True,attrs=None):
    m=bpy.data.meshes.new(name); V=np.asarray(V,float)
    if isinstance(F,np.ndarray):
        k=F.shape[1]; m.vertices.add(len(V)); m.vertices.foreach_set('co',V.ravel().astype('f4')); m.loops.add(F.size); m.loops.foreach_set('vertex_index',F.ravel().astype('i4')); m.polygons.add(len(F)); m.polygons.foreach_set('loop_start',np.arange(len(F),dtype='i4')*k); m.update(calc_edges=True)
    else: m.from_pydata(V.tolist(),[],F)
    if smooth: m.shade_smooth()
    for k,v in (attrs or {}).items():
        a=m.attributes.new(k,'FLOAT','POINT'); a.data.foreach_set('value',np.asarray(v,'f4'))
    return link(bpy.data.objects.new(name,m),mat)
def frame(loc,z,roll=0):
    z=Vector(z).normalized(); return Matrix.Translation(loc)@z.to_track_quat('Z','Y').to_matrix().to_4x4()@Matrix.Rotation(roll,4,'Z')
def lathe(name,prof,M,mat,n=96,mod=None,sharp=35):
    prof=np.asarray(prof,float); a=np.linspace(0,2*np.pi,n,endpoint=False); k=len(prof)
    r=prof[:,0][:,None]*np.ones(n); 
    if mod is not None: r=r+mod(a[None,:],np.arange(k)[:,None])
    V=np.stack([r*np.cos(a),r*np.sin(a),prof[:,1][:,None]*np.ones(n)],2).reshape(-1,3)
    i=np.arange(k-1)[:,None]; j=np.arange(n)[None]; q=np.stack([i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j],2).reshape(-1,4)
    o=mesh(name,V,q,mat); o.matrix_world=M; o.data.set_sharp_from_angle(angle=math.radians(sharp)); return o
def bev(pts,b=.05,s=4):
    """round the corners of a lathe profile"""
    P=[np.array(p,float) for p in pts]; out=[P[0]]
    for i in range(1,len(P)-1):
        u=P[i-1]-P[i];w=P[i+1]-P[i];lu=np.linalg.norm(u);lw=np.linalg.norm(w)
        if lu<1e-9 or lw<1e-9: continue
        d=min(b,lu*.45,lw*.45);A=P[i]+u/lu*d;B=P[i]+w/lw*d
        for t in np.linspace(0,1,s+1): out.append((1-t)**2*A+2*t*(1-t)*P[i]+t*t*B)
    out.append(P[-1]); return out
def gear(name,R,nt,th,M,mat,hub=.18,spokes=5,rim=.72,bevel=.02,tooth=.0):
    c=bpy.data.curves.new(name,'CURVE'); c.dimensions='2D'; c.fill_mode='BOTH'; c.extrude=th/2; c.bevel_depth=bevel; c.bevel_resolution=2
    def poly(p):
        s=c.splines.new('POLY'); s.points.add(len(p)-1); s.use_cyclic_u=True
        for q,x in zip(s.points,p): q.co=(x[0],x[1],0,1)
    h=tooth or 2.1*R/nt; p=[]
    for i in range(nt):
        for da,r in [(-.27,R-h*.55),(-.23,R-h*.45),(-.13,R+h*.4),(-.1,R+h*.45),(.1,R+h*.45),(.13,R+h*.4),(.23,R-h*.45),(.27,R-h*.55)]:
            a=(i+da)*2*np.pi/nt; p.append((r*np.cos(a),r*np.sin(a)))
    poly(p)
    if spokes:
        ro=R*rim;ri=R*(hub+.14); w=.085*R
        for i in range(spokes):
            a0=2*np.pi*i/spokes;a1=a0+2*np.pi/spokes; q=[]
            for a in np.linspace(a0+w/ro,a1-w/ro,14): q.append((ro*np.cos(a),ro*np.sin(a)))
            for a in np.linspace(a1-w/ri,a0+w/ri,7): q.append((ri*np.cos(a),ri*np.sin(a)))
            poly(q)
    r=R*hub*.45; poly([(r*np.cos(a),r*np.sin(a)) for a in np.linspace(0,2*np.pi,20,endpoint=False)])
    o=link(bpy.data.objects.new(name,c),mat); o.matrix_world=M; return o
def tube(name,pts,r,mat,res=6,radii=None,cyc=False):
    c=bpy.data.curves.new(name,'CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=res; c.use_fill_caps=True; c.resolution_u=16
    s=c.splines.new('BEZIER'); s.bezier_points.add(len(pts)-1); s.use_cyclic_u=cyc
    for b,p in zip(s.bezier_points,pts): b.co=p; b.handle_left_type=b.handle_right_type='AUTO'
    if radii: 
        for b,x in zip(s.bezier_points,radii): b.radius=x
    return link(bpy.data.objects.new(name,c),mat)
def cyl(name,a,b,r,mat,bv=.04,n=48):
    a=Vector(a);b=Vector(b);L=(b-a).length
    return lathe(name,bev([(0,0),(r,0),(r,L),(0,L)],bv),frame(a,b-a),mat,n)
_riv={}
def rivets(P,N,r,mat,h=.55,name='rivets'):
    n=14; pr=[(math.sin(t)*r,math.cos(t)*r*h) for t in np.linspace(0.02,np.pi/2,6)]+[(r*1.02,-r*.4)]
    a=np.linspace(0,2*np.pi,n,endpoint=False); B=np.array([[q[0]*np.cos(x),q[0]*np.sin(x),q[1]] for q in pr for x in a]); k=len(pr)
    F=np.array([[i*n+j,(i+1)*n+j,(i+1)*n+(j+1)%n,i*n+(j+1)%n] for i in range(k-1) for j in range(n)]); VV=[];FF=[]
    for i,(p,d) in enumerate(zip(P,N)):
        R=np.array(Vector(d).to_track_quat('Z','Y').to_matrix()); VV.append(B@R.T+p); FF.append(F+i*len(B))
    if VV: return mesh(name,np.concatenate(VV),np.concatenate(FF),mat)
def isopoints(V,N,T,f,lev,step):
    """evenly spaced points along iso-line"""
    V2,N2,T2,f2=split(V,N,T,f,lev); V3,N3,T3,f3=keep(V2,N2,T2,f2,lev); E=bedges(T3); E=E[(np.abs(f3[E]-lev)<1e-4).all(1)]
    nxt={a:b for a,b in E.tolist()}; seen=set(); P=[];Q=[]
    starts=[a for a in nxt if a not in set(nxt.values())]+list(nxt)
    for a in starts:
        if a in seen: continue
        ch=[a]; seen.add(a)
        while ch[-1] in nxt and nxt[ch[-1]] not in seen: ch.append(nxt[ch[-1]]); seen.add(ch[-1])
        if len(ch)<8: continue
        X=V3[ch]; d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(X,axis=0),axis=1))]; L=d[-1]; k=int(L/step)
        if k<2: continue
        for t in (np.arange(k)+.5)*L/k:
            i=min(np.searchsorted(d,t),len(ch)-1); P.append(X[i]);n=N3[ch[i]];Q.append(n/np.linalg.norm(n))
    return np.array(P),np.array(Q)
