import bpy,numpy as np,pickle,time
from lib import *
V,F=pickle.load(open('body1.pkl','rb'));F=np.array(F);sc=bpy.context.scene
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene
T=np.concatenate([F[:,[0,1,2]],F[:,[0,2,3]]]);N=normals(V,T);K=.1
bf=(V[F][:,:,2]>-85).all(1);u,i=np.unique(F[bf],return_inverse=True);body=mesh('b',(V[u]+N[u]*.35)*K,i.reshape(-1,4))
body.modifiers.new('c','COLLISION');body.collision.thickness_outer=.03;body.collision.cloth_friction=12
x,y,z=V.T
f=np.minimum.reduce([-16.3-z,np.sqrt(x**2+(y-.5)**2+((z+17)*1.1)**2)-8.2,z+72])
op=np.where(y<-1,np.abs(x+1.2)-(1.6+np.clip(-z-19,0,100)*.07),9.)
k=(np.minimum(f,op)[F]>0).all(1);u,i=np.unique(F[k],return_inverse=True);P=V[u]+N[u]*1.7;F2=i.reshape(-1,4)
P[:,2]+=.4
c=mesh('coat',P*K,F2);print('coat',len(P))
g=c.vertex_groups.new(name='pin');r=np.sqrt(P[:,0]**2+(P[:,1]-.5)**2);
for j in np.where((r<10.2)&(P[:,2]>-23))[0]:g.add([int(j)],1.,'REPLACE')
E=F2[:,[0,1,1,2,2,3,3,0]].reshape(-1,2);
q0=c.modifiers.new('ss','SUBSURF');q0.levels=q0.render_levels=1
m=c.modifiers.new('cl','CLOTH');s=m.settings;s.quality=5;s.mass=.45;s.tension_stiffness=s.compression_stiffness=40;s.shear_stiffness=14;s.bending_stiffness=9;s.tension_damping=s.compression_damping=12;s.shear_damping=10;s.bending_damping=.8;s.air_damping=2
s.vertex_group_mass='pin';s.shrink_min=-.055;q=m.collision_settings;q.collision_quality=3;q.distance_min=.03;q.use_self_collision=True;q.self_distance_min=.025
sc.gravity=(0,0,-9.81);m.point_cache.frame_end=26;t=time.time()
for fr in range(1,27):
    sc.frame_set(fr)
    if fr%8==0:print(fr,round(time.time()-t),flush=True)
e=c.evaluated_get(bpy.context.evaluated_depsgraph_get());me=e.to_mesh();R=np.empty(len(me.vertices)*3);me.vertices.foreach_get('co',R);R=R.reshape(-1,3)/K;np.savez('coat.npz',V=R,F=np.array([tuple(p.vertices) for p in me.polygons]));print('coat2',R.shape)
pass
