import bpy,numpy as np
bpy.ops.wm.read_factory_settings(use_empty=True)
with bpy.data.libraries.load('assets/human/human-base-meshes-bundle-v1.4.1/human_base_meshes_bundle.blend') as (a,b): b.objects=['GEO-body_male_realistic']
o=b.objects[0];bpy.context.scene.collection.objects.link(o)
for m in o.modifiers: m.levels=1
bpy.context.view_layer.update();me=o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh()
V=np.array([v.co[:] for v in me.vertices]);M=np.array(o.matrix_world);V=V@M[:3,:3].T+M[:3,3]
bx=(V[:,0].max()+V[:,0].min())/2;V=(V-[bx,0,1.5736957])*100
F=[tuple(p.vertices) for p in me.polygons];import pickle;pickle.dump((V,F),open('body1.pkl','wb'));print(len(V),len(F),set(map(len,F)))
