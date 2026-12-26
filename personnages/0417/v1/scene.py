import sys,os,math; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import argparse,bpy,numpy as np
from mathutils import Vector,Matrix
ap=argparse.ArgumentParser()
for k,d in dict(out='r.png',az=20.,el=2.,dist=152.,lens=85.,tx=-1.5,ty=-3.,tz=-10.5,w=1080,h=1350,s=64,scale=50,f=.075,bg=1,src='perso.blend',border='',exp=0.,save='',thr=0.03,steam=.035).items(): ap.add_argument('--'+k,type=type(d),default=d)
A=ap.parse_args()
bpy.ops.wm.open_mainfile(filepath=os.path.abspath(A.src)); sc=bpy.context.scene
import lib; from lib import *
M={m.name:m for m in bpy.data.materials}
a=math.radians(A.az); U=Vector((math.cos(a),-math.sin(a),0)); Dp=Vector((math.sin(a),math.cos(a),0)); up=Vector((0,0,1))
W=lambda u,d,z:U*u+Dp*d+up*z
import mats
def glow(n,c,s):
    N_=mats.N(n); N_.t.links.new(N_.n('ShaderNodeEmission',{'Color':(*c,1),'Strength':s}).outputs[0],N_.o.inputs[0]); return N_.m
if A.bg:
    r=np.random.default_rng(5)
    v=[W(-500,430,-260),W(500,430,-260),W(500,430,420),W(-500,430,420)]; mesh('Mur',v,[(0,1,2,3)],M['brick'],False)
    for u,d,z,R,n,mm in[(-78,330,38,62,36,'bronze'),(34,350,72,46,28,'iron'),(96,300,-10,40,24,'brass'),(-150,360,-20,50,30,'iron')]:
        gear('BG_roue',R,n,9,Matrix.Translation(W(u,d,z))@Matrix((U,up,-Dp)).transposed().to_4x4(),M[mm],spokes=6,bevel=.8)
        cyl('BG_axe',W(u,d-14,z),W(u,d+70,z),R*.1,M['steel'],1.)
    for k in range(22):
        u=r.uniform(-150,150);d=r.uniform(150,290);R=r.uniform(1.8,6.5);m=M[r.choice(['copper','iron','rust','bronze','iron'])];cyl('BG_tuyau',W(u,d,-260),W(u,d,260),R,m,.2,32)
        for z in np.arange(-90,120,r.uniform(28,50)):cyl('BG_bride',W(u,d,z),W(u,d,z+3),R*1.3,M['brass'],.4,32)
    for k in range(5):
        z=r.uniform(-60,95);d=r.uniform(170,300);cyl('BG_tuyauH',W(-260,d,z),W(260,d,z),r.uniform(1.6,5),M[r.choice(['copper','iron','rust'])],.2,24)
    lamp=glow('lampe',(1.,.50,.16),30.); 
    for u,d,z,R in[(-44,205,34,1.3),(58,230,22,1.4),(30,280,-34,2.),(-90,270,-8,2.2),(80,190,-46,1.8),(-20,300,70,2.4),(112,260,58,2.4),(-64,180,-48,1.6)]:
        bpy.ops.mesh.primitive_uv_sphere_add(radius=R,location=W(u,d,z)); bpy.context.object.data.materials.append(lamp)
    four=glow('fournaise',(1.,.26,.045),7.); o=mesh('Fournaise',[W(38,415,-120),W(150,415,-120),W(150,415,-18),W(38,415,-18)],[(0,1,2,3)],four,False)
if A.steam:
    n=mats.N('vapeur');co=n.geo().outputs['Position'];mp=n.n('ShaderNodeMapping',{'Vector':co,'Location':(0,0,-7)}).outputs[0];f=n.noise(mp,.085,6,.62,1.6);h=n.attr('h')
    x=n.n('ShaderNodeSeparateXYZ',{0:co});dn=n.math('MULTIPLY',n.ramp(f,.47,.72),A.steam)
    v=n.n('ShaderNodeVolumePrincipled',{'Color':(.85,.87,.9),'Density':dn,'Anisotropy':.35});n.t.links.new(v.outputs[0],n.o.inputs['Volume'])
    lathe('Vapeur',[(0,-2),(3,-2),(9,14),(17,34),(26,60),(0,62)],frame((-11,17,2),(-.12,.25,1)),n.m,40)
    lathe('Vapeur2',[(0,0),(1.6,0),(4,7),(8,18),(13,34),(0,35)],frame((-5,3.5,14.5),(-.05,.55,1)),n.m,32)
def area(n,loc,tgt,size,e,c,sy=None):
    l=bpy.data.lights.new(n,'AREA');l.energy=e;l.color=c;l.size=size
    if sy:l.shape='RECTANGLE';l.size_y=sy
    o=bpy.data.objects.new(n,l);o.location=loc;o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler();sc.collection.objects.link(o);return o
T=(0,-5,-6)
area('Key',W(-62,-78,58),T,46,150000,(1.,.86,.70))
area('Fill',W(80,-95,-2),T,90,26000,(.55,.70,1.))
area('RimForge',W(66,62,16),T,34,95000,(1.,.42,.13),70)
area('RimFroid',W(-70,66,46),T,30,110000,(.50,.72,1.),60)
area('Contre',W(10,70,75),T,30,50000,(1.,.7,.45))
area('FondChaud',W(20,240,130),W(0,400,0),120,95000,(1.,.5,.22))
area('FondFroid',W(-160,200,120),W(-60,400,20),120,300000,(.35,.6,.8))
w=bpy.data.worlds.new('W');sc.world=w
try:w.use_nodes=True
except Exception:pass
t=w.node_tree;bgn=t.nodes.get('Background') or t.nodes.new('ShaderNodeBackground');e=t.nodes.new('ShaderNodeTexEnvironment');e.image=bpy.data.images.load(os.path.abspath('assets/tex/industrial_workshop_foundry.hdr'));mp=t.nodes.new('ShaderNodeMapping');tc=t.nodes.new('ShaderNodeTexCoord');mp.inputs['Rotation'].default_value[2]=2.2
t.links.new(tc.outputs['Generated'],mp.inputs[0]);t.links.new(mp.outputs[0],e.inputs[0]);t.links.new(e.outputs[0],bgn.inputs[0]);bgn.inputs[1].default_value=.3
c=bpy.data.cameras.new('Cam');co=bpy.data.objects.new('Cam',c);sc.collection.objects.link(co);sc.camera=co;c.lens=A.lens;c.sensor_width=36;c.clip_end=5000
z=math.radians(A.az);el=math.radians(A.el);tg=Vector((A.tx,A.ty,A.tz));co.location=tg+Vector((-math.sin(z)*math.cos(el),-math.cos(z)*math.cos(el),math.sin(el)))*A.dist;co.rotation_euler=(tg-co.location).to_track_quat('-Z','Y').to_euler()
c.dof.use_dof=A.f>0;c.dof.aperture_fstop=max(A.f,.001);fp=Vector((0,-14.2,-.5));q=co.rotation_euler.to_matrix()@Vector((0,0,-1));c.dof.focus_distance=(fp-co.location).dot(q);c.dof.aperture_blades=8
sc.render.engine='CYCLES';cy=sc.cycles;cy.device='CPU';cy.samples=A.s;cy.use_adaptive_sampling=True;cy.adaptive_threshold=A.thr;cy.use_denoising=True;cy.denoiser='OPENIMAGEDENOISE';cy.volume_bounces=1;cy.max_bounces=7;cy.diffuse_bounces=3;cy.glossy_bounces=4;cy.transparent_max_bounces=12;cy.sample_clamp_indirect=6.;cy.caustics_reflective=cy.caustics_refractive=False
sc.render.resolution_x=A.w;sc.render.resolution_y=A.h;sc.render.resolution_percentage=A.scale;sc.view_settings.view_transform='AgX'
try:sc.view_settings.look='AgX - Medium High Contrast'
except Exception as x:print(x)
sc.view_settings.exposure=A.exp
if A.border:
    b=[float(x) for x in A.border.split(',')];r_=sc.render;r_.use_border=r_.use_crop_to_border=True;r_.border_min_x,r_.border_max_x,r_.border_min_y,r_.border_max_y=b
sc.render.image_settings.file_format='PNG';sc.render.filepath=os.path.abspath(A.out)
if A.save:bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(A.save),compress=True)
bpy.ops.render.render(write_still=True)
