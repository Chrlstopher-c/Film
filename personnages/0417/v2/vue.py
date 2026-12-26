import sys,os,math;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import argparse,bpy,numpy as np
from mathutils import Vector,Matrix
ap=argparse.ArgumentParser()
for k,d in dict(src='0417-v2.blend',out='v.png',az=28.,el=6.,dist=640.,lens=100.,tx=0.,ty=0.,tz=95.,w=720,h=1080,s=20,f=0.,thr=.05,exp=0.,frame=1,mode='studio',foc=0.,key=1.).items():ap.add_argument('--'+k,type=type(d),default=d)
A=ap.parse_args();bpy.ops.wm.open_mainfile(filepath=os.path.abspath(A.src));sc=bpy.context.scene;sc.frame_set(A.frame)
from lib import *;M={m.name:m for m in bpy.data.materials}
T=Vector((A.tx,A.ty,A.tz));z=math.radians(A.az)
def area(n,az,el,d,size,e,c,tgt=T,sy=None):
    a=math.radians(az)+z;l=bpy.data.lights.new(n,'AREA');l.energy=e*A.key;l.color=c;l.size=size;l.shape='RECTANGLE';l.size_y=sy or size;o=bpy.data.objects.new(n,l);q=tgt+Vector((-math.sin(a)*math.cos(math.radians(el)),-math.cos(a)*math.cos(math.radians(el)),math.sin(math.radians(el))))*d;o.location=q;o.rotation_euler=(tgt-q).to_track_quat('-Z','Y').to_euler();sc.collection.objects.link(o)
if A.mode=='studio':
    mesh('Sol',[(-900,-900,0),(900,-900,0),(900,900,0),(-900,900,0)],[(0,1,2,3)],M.get('brick'),False)
    C=Vector((0,0,100));area('Key',35,38,330,150,1.5e6,(1.,.86,.70),C);area('Fill',-50,10,380,260,3.2e5,(.55,.70,1.),C);area('Rim',-150,25,330,90,1.7e6,(1.,.48,.17),C,260);area('Rim2',150,35,330,90,1.1e6,(.5,.7,1.),C,260);area('Top',180,75,320,140,5e5,(1.,.8,.6),C)
w=bpy.data.worlds.new('W');sc.world=w
try:w.use_nodes=True
except Exception:pass
t=w.node_tree;b=t.nodes.get('Background') or t.nodes.new('ShaderNodeBackground');e=t.nodes.new('ShaderNodeTexEnvironment');e.image=bpy.data.images.load(os.path.abspath('assets/tex/industrial_workshop_foundry.hdr'));lp=t.nodes.new('ShaderNodeLightPath');mx=t.nodes.new('ShaderNodeMix');mx.data_type='RGBA';t.links.new(lp.outputs['Is Camera Ray'],mx.inputs[0]);t.links.new(e.outputs[0],mx.inputs[6]);mx.inputs[7].default_value=(.012,.013,.016,1);t.links.new(mx.outputs[2],b.inputs[0]);b.inputs[1].default_value=.55
c=bpy.data.cameras.new('Cam');co=bpy.data.objects.new('Cam',c);sc.collection.objects.link(co);sc.camera=co;c.lens=A.lens;c.clip_end=9000;el=math.radians(A.el);co.location=T+Vector((-math.sin(z)*math.cos(el),-math.cos(z)*math.cos(el),math.sin(el)))*A.dist;co.rotation_euler=(T-co.location).to_track_quat('-Z','Y').to_euler()
if A.f:c.dof.use_dof=True;c.dof.aperture_fstop=A.f;c.dof.focus_distance=A.dist-A.foc
sc.render.engine='CYCLES';cy=sc.cycles;cy.device='CPU';cy.samples=A.s;cy.use_adaptive_sampling=True;cy.adaptive_threshold=A.thr;cy.use_denoising=True;cy.max_bounces=5;cy.diffuse_bounces=2;cy.glossy_bounces=4;cy.transparent_max_bounces=10;cy.sample_clamp_indirect=6.;cy.caustics_reflective=cy.caustics_refractive=False
sc.render.resolution_x=A.w;sc.render.resolution_y=A.h;sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';sc.view_settings.exposure=A.exp;sc.render.filepath=os.path.abspath(A.out);bpy.ops.render.render(write_still=True)
