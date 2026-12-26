import bpy,numpy as np
from mathutils import Matrix
bpy.ops.wm.read_factory_settings(use_empty=True)
f='assets/human/human-base-meshes-bundle-v1.4.1/human_base_meshes_bundle.blend'
with bpy.data.libraries.load(f) as (a,b): b.objects=['GEO-head_sculpting_realistic','GEO-body_male_realistic','GEO-head_sculpting_realistic.sclera.R','GEO-head_sculpting_realistic.sclera.L','GEO-body_male_realistic.eye.R']
sc=bpy.context.scene
for o in b.objects: sc.collection.objects.link(o)
out={}
def grab(o,key,extra):
    for m in o.modifiers:
        if m.type=='MULTIRES': m.levels=m.total_levels if key=='head' else 2; m.render_levels=m.levels
    if extra:
        s=o.modifiers.new('s','SUBSURF'); s.levels=extra
    bpy.context.view_layer.update()
    e=o.evaluated_get(bpy.context.evaluated_depsgraph_get()); me=e.to_mesh(); me.calc_loop_triangles()
    V=np.empty(len(me.vertices)*3,'f4'); me.vertices.foreach_get('co',V); V=V.reshape(-1,3)
    M=np.array(o.matrix_world); V=V@M[:3,:3].T+M[:3,3]
    T=np.empty(len(me.loop_triangles)*3,'i4'); me.loop_triangles.foreach_get('vertices',T)
    out[key+'V']=V; out[key+'T']=T.reshape(-1,3); print(key,V.shape,V.min(0),V.max(0))
for o,k,e in zip(b.objects,['head','body','scR','scL','bEye'],[3,0,0,0,0]): grab(o,k,e)
# cm units, origin between the eyes at centre of head
cL=out['scL'+'V'].mean(0);cR=out['scRV'].mean(0); O=np.array([(cL[0]+cR[0])/2,0,(cL[2]+cR[2])/2]); print('eyes',cL-O,cR-O)
for k in ['headV','scRV','scLV']: out[k]=(out[k]-O)*100
be=(out['bEyeV'].min(0)+out['bEyeV'].max(0))/2; print('body eye',be)
bx=(out['bodyV'][:,0].max()+out['bodyV'][:,0].min())/2
out['bodyV']=(out['bodyV']-np.array([bx,0,be[2]]))*100
print('body',out['bodyV'].min(0),out['bodyV'].max(0), 'bodyeye y',be[1]*100)
np.savez('geo.npz',**out)
