import bpy,os
TEX=os.path.join(os.path.dirname(os.path.abspath(__file__)),'assets/tex/')
class N:
    def __init__(s,name):
        s.m=bpy.data.materials.new(name)
        try: s.m.use_nodes=True
        except Exception: pass
        s.t=s.m.node_tree; s.t.nodes.clear(); s.o=s.n('ShaderNodeOutputMaterial')
    def n(s,typ,inp=None,**kw):
        x=s.t.nodes.new(typ)
        for k,v in kw.items(): setattr(x,k,v)
        for k,v in (inp or {}).items(): s.set(x.inputs[k],v)
        return x
    def set(s,sock,v):
        if isinstance(v,bpy.types.NodeSocket): s.t.links.new(v,sock)
        else:
            if sock.type=='RGBA' and len(v)==3: v=(*v,1)
            sock.default_value=v
    def math(s,op,a,b=0.,c=0.,clamp=False):
        x=s.n('ShaderNodeMath',operation=op,use_clamp=clamp); s.set(x.inputs[0],a); s.set(x.inputs[1],b)
        if op in('MULTIPLY_ADD','SMOOTHSTEP'): s.set(x.inputs[2],c)
        return x.outputs[0]
    def ramp(s,v,a,b,lo=0.,hi=1.):
        x=s.n('ShaderNodeMapRange',interpolation_type='SMOOTHSTEP'); 
        for i,q in enumerate([v,a,b,lo,hi]): s.set(x.inputs[i],q)
        return x.outputs[0]
    def mix(s,f,a,b,mode='MIX'):
        x=s.n('ShaderNodeMix',data_type='RGBA',blend_type=mode); 
        s.set(x.inputs[0],f); s.set(x.inputs[6],a); s.set(x.inputs[7],b); return x.outputs[2]
    def attr(s,k): return s.n('ShaderNodeAttribute',attribute_name=k).outputs['Fac']
    def co(s,k='Object'): return s.n('ShaderNodeTexCoord').outputs[k]
    def geo(s): return s.n('ShaderNodeNewGeometry')
    def noise(s,co,sc,det=6,rough=.55,dist=0.): return s.n('ShaderNodeTexNoise',{'Vector':co,'Scale':sc,'Detail':det,'Roughness':rough,'Distortion':dist}).outputs[0]
    def voro(s,co,sc,f='F1'): return s.n('ShaderNodeTexVoronoi',{'Vector':co,'Scale':sc},feature=f).outputs[0]
    def bump(s,h,d,st=1.,nrm=None):
        x=s.n('ShaderNodeBump',{'Height':h,'Distance':d,'Strength':st}); 
        if nrm is not None: s.set(x.inputs['Normal'],nrm)
        return x.outputs[0]
    def img(s,f,co,data=True,blend=.3):
        im=bpy.data.images.load(TEX+f,check_existing=True)
        if data: im.colorspace_settings.name='Non-Color'
        return s.n('ShaderNodeTexImage',{'Vector':co},image=im,projection='BOX',projection_blend=blend).outputs[0]
    def scale(s,co,k): return s.n('ShaderNodeVectorMath',{0:co,1:(k,k,k)},operation='MULTIPLY').outputs[0]
    def pbr(s,**kw):
        p=s.n('ShaderNodeBsdfPrincipled')
        for k,v in kw.items(): s.set(p.inputs[k.replace('_',' ')],v)
        s.t.links.new(p.outputs[0],s.o.inputs[0]); return p
def metal(name,base,dark,patina,rough=(.22,.5),pat=.35,grime=.75,ao_d=.6,scr=1.,sc=1.):
    s=N(name); co=s.geo().outputs['Position']
    ao=s.n('ShaderNodeAmbientOcclusion',{'Distance':ao_d},samples=6).outputs['AO']
    edge=s.n('ShaderNodeBevel',{'Radius':.05},samples=4).outputs[0]
    g=s.geo(); dot=s.n('ShaderNodeVectorMath',{0:edge,1:g.outputs['Normal']},operation='DOT_PRODUCT').outputs['Value']
    wear=s.ramp(dot,.995,.90)
    n1=s.noise(co,.55*sc,8,.62,.6); n2=s.noise(co,3.2*sc,8,.7,.3); n3=s.noise(co,14*sc,5,.6)
    cav=s.ramp(ao,.85,.35)
    gr=s.math('MULTIPLY',s.math('ADD',s.math('MULTIPLY',cav,1.1),s.ramp(n1,.46,.72)),s.ramp(n2,.3,.62),clamp=True)
    gr=s.math('MULTIPLY',gr,grime)
    col=s.mix(s.ramp(n2,.35,.7),base,tuple(c*.62 for c in base))
    col=s.mix(gr,col,dark)
    pm=s.math('MULTIPLY',s.math('MULTIPLY',s.ramp(s.noise(co,.9*sc,8,.7,1.),.52,.66),s.ramp(ao,.98,.6)),pat)
    col=s.mix(pm,col,patina)
    w=s.math('MULTIPLY',wear,s.ramp(n2,.35,.6)); col=s.mix(w,col,tuple(min(1,c*1.25+.05) for c in base))
    # streaked micro scratches
    st=s.n('ShaderNodeMapping',{'Vector':co,'Scale':(1,1,14)}).outputs[0]
    sr=s.noise(st,3,6,.75); 
    ro=s.math('ADD',s.ramp(n2,.3,.7,rough[0],rough[1]),s.math('MULTIPLY',s.math('SUBTRACT',sr,.5),.35*scr))
    ro=s.math('ADD',ro,s.math('MULTIPLY',gr,.35),clamp=True); ro=s.math('SUBTRACT',ro,s.math('MULTIPLY',w,.12),clamp=True)
    me=s.math('SUBTRACT',1.,s.math('MULTIPLY',s.math('ADD',gr,pm,clamp=True),.75),clamp=True)
    h=s.math('ADD',s.math('MULTIPLY',n2,.6),s.math('MULTIPLY',n3,.25)); h=s.math('ADD',h,s.math('MULTIPLY',s.voro(co,1.3*sc,'SMOOTH_F1'),.55))
    s.pbr(Base_Color=col,Metallic=me,Roughness=ro,Normal=s.bump(h,.035)); return s.m
def make():
    M={}
    vd=(.10,.23,.19)
    M['brass']=metal('brass',(.72,.44,.17),(.035,.022,.012),vd,(.2,.42),.4)
    M['brass2']=metal('brass_polished',(.86,.58,.25),(.05,.03,.015),vd,(.12,.3),.15,.55)
    M['bronze']=metal('bronze',(.42,.21,.09),(.022,.014,.009),vd,(.26,.5),.45)
    M['copper']=metal('copper',(.72,.29,.15),(.035,.016,.01),(.12,.30,.25),(.2,.45),.55)
    M['iron']=metal('iron',(.23,.215,.2),(.02,.015,.012),(.17,.055,.02),(.32,.6),.75)
    M['steel']=metal('steel',(.6,.59,.57),(.03,.025,.02),(.17,.06,.025),(.12,.32),.2,.5)
    M['dark']=metal('dark',(.09,.08,.075),(.01,.008,.006),(.1,.03,.012),(.4,.7),.5)
    # --- skin
    s=N('skin'); co=s.co(); red=s.attr('red');soot=s.attr('soot');lip=s.attr('lip');groove=s.attr('groove');seam=s.attr('seam');stub=s.attr('stub')
    base=s.mix(s.ramp(s.noise(co,.8,5,.6),.3,.7),(.50,.285,.19),(.40,.21,.135))
    base=s.mix(s.math('MULTIPLY',s.ramp(s.noise(co,5,6,.7),.5,.72),.5),base,(.40,.15,.10))
    base=s.mix(s.math('MULTIPLY',s.ramp(s.voro(co,1.6),.16,.07),.55),base,(.17,.075,.045))
    base=s.mix(s.math('MULTIPLY',red,.75,clamp=True),base,(.43,.115,.075))
    base=s.mix(s.math('MULTIPLY',stub,.38),base,(.13,.115,.11))
    base=s.mix(s.math('MULTIPLY',lip,.8),base,(.30,.105,.085))
    base=s.mix(s.math('MULTIPLY',seam,.8,clamp=True),base,(.16,.03,.025))
    base=s.mix(s.math('MULTIPLY',groove,.6,clamp=True),base,(.10,.045,.03))
    sg=s.math('MULTIPLY',soot,s.ramp(s.noise(co,2.6,9,.72,.4),.36,.66),clamp=True)
    base=s.mix(s.math('MULTIPLY',sg,.88),base,(.022,.017,.014))
    pores=s.ramp(s.voro(co,11.),.0,.42); pores2=s.voro(co,19.)
    h=s.math('ADD',s.math('MULTIPLY',pores,.7),s.math('MULTIPLY',pores2,.45)); h=s.math('ADD',h,s.math('MULTIPLY',s.noise(co,7,8,.7),1.1))
    nr=s.bump(h,.028,.85)
    ro=s.math('ADD',s.ramp(s.noise(co,1.7,5),.35,.7,.34,.52),s.math('MULTIPLY',sg,.35),clamp=True); ro=s.math('SUBTRACT',ro,s.math('MULTIPLY',lip,.08))
    s.pbr(Base_Color=base,Roughness=ro,Normal=nr,Subsurface_Weight=s.math('SUBTRACT',1.,s.math('MULTIPLY',sg,.8)),Subsurface_Radius=(1.,.32,.16),Subsurface_Scale=.22,Specular_IOR_Level=.5,Coat_Weight=.10,Coat_Roughness=.28)
    M['skin']=s.m
    # --- eye
    s=N('eyeball'); r=s.attr('r'); a=s.attr('ang'); co=s.co()
    vec=s.n('ShaderNodeCombineXYZ',{0:s.math('MULTIPLY',s.n('ShaderNodeMath',{0:a},operation='COSINE').outputs[0],7.),1:s.math('MULTIPLY',s.n('ShaderNodeMath',{0:a},operation='SINE').outputs[0],7.),2:s.math('MULTIPLY',r,1.6)}).outputs[0]
    fib=s.noise(vec,2.,6,.7)
    iris=s.mix(s.ramp(fib,.3,.7),(.10,.17,.19),(.42,.50,.47)); iris=s.mix(s.ramp(r,.36,.24),iris,(.34,.20,.07)); iris=s.mix(s.ramp(r,.50,.585),iris,(.02,.03,.035)); 
    v=s.ramp(s.noise(s.n('ShaderNodeMapping',{'Vector':co,'Scale':(1,1,1)}).outputs[0],4.5,8,.75,2.5),.49,.515); v2=s.ramp(s.noise(co,4.5,8,.75,2.5),.545,.515)
    scl=s.mix(s.math('MULTIPLY',s.math('MULTIPLY',v,v2),s.ramp(r,.6,1.1)),(.62,.55,.49),(.45,.06,.04)); scl=s.mix(s.ramp(r,.8,1.2,0,.6),scl,(.50,.25,.19))
    c=s.mix(s.ramp(r,.55,.63),iris,scl); c=s.mix(s.ramp(r,.225,.2),c,(.001,.001,.001))
    s.pbr(Base_Color=c,Roughness=.35,Subsurface_Weight=s.ramp(r,.6,.7,0,.6),Subsurface_Scale=.08,Coat_Weight=1.,Coat_Roughness=.02); M['eye']=s.m
    def glass(name,tint=(1,1,1),rough=.02,dirt=.0):
        s=N(name); fr=s.n('ShaderNodeFresnel',{'IOR':1.45}).outputs[0]; g=s.n('ShaderNodeBsdfGlossy',{'Roughness':rough,'Color':(1,1,1,1)}).outputs[0]; t=s.n('ShaderNodeBsdfTransparent',{'Color':(*tint,1)}).outputs[0]
        x=s.n('ShaderNodeMixShader',{0:fr,1:t,2:g}).outputs[0]
        if dirt:
            co=s.geo().outputs['Position']; d=s.n('ShaderNodeBsdfDiffuse',{'Color':(.12,.09,.06,1)}).outputs[0]
            x=s.n('ShaderNodeMixShader',{0:s.ramp(s.noise(co,1.6,9,.75),.48,.85,0,dirt),1:x,2:d}).outputs[0]
        s.t.links.new(x,s.o.inputs[0]); return s.m
    M['glass']=glass('glass',(.97,.95,.9),.03,.45); M['tear']=glass('tear',(1,1,1),.01)
    M['amberglass']=glass('amberglass',(1.,.62,.25),.03,.25)
    def emit(name,c,st):
        s=N(name); s.t.links.new(s.n('ShaderNodeEmission',{'Color':(*c,1),'Strength':st}).outputs[0],s.o.inputs[0]); return s.m
    M['glow']=emit('glow',(1.,.36,.06),28.); M['glowhot']=emit('glowhot',(1.,.62,.25),110.); M['glowdim']=emit('glowdim',(1.,.25,.04),5.)
    M['emit']=emit
    # --- leather
    def leather(name,tint,sc,wear):
        s=N(name); co=s.co(); c2=s.scale(co,1/sc); d=s.img('brown_leather_Diffuse.jpg',c2,False); 
        ao=s.n('ShaderNodeAmbientOcclusion',{'Distance':2.},samples=6).outputs['AO']
        c=s.mix(1.,d,tint,'MULTIPLY'); n1=s.noise(co,.35,8,.65,.5); 
        c=s.mix(s.math('MULTIPLY',s.ramp(n1,.5,.7),wear),c,(.15,.095,.06)); c=s.mix(s.ramp(ao,.75,.3,0,.85),c,(.008,.006,.005))
        r=s.math('ADD',s.math('MULTIPLY',s.img('brown_leather_Rough.jpg',c2),.55),s.ramp(n1,.35,.7,.08,.3),clamp=True)
        h=s.math('ADD',s.math('MULTIPLY',s.img('brown_leather_Displacement.jpg',c2),1.),s.math('MULTIPLY',s.noise(co,2.2,8,.7),.6))
        s.pbr(Base_Color=c,Roughness=r,Normal=s.bump(h,.09),Specular_IOR_Level=.45); return s.m
    M['leather']=leather('leather',(.30,.20,.15),14.,.55); M['strap']=leather('strap',(.75,.42,.24),9.,.35)
    # --- cloth (rough linen scarf)
    s=N('cloth'); co=s.co(); n=s.noise(co,.5,7,.65)
    w=s.n('ShaderNodeTexWave',{'Vector':s.co('UV'),'Scale':60.,'Distortion':1.5,'Detail':2.},bands_direction='X').outputs[1]; w2=s.n('ShaderNodeTexWave',{'Vector':s.co('UV'),'Scale':60.,'Distortion':1.5,'Detail':2.},bands_direction='Y').outputs[1]
    c=s.mix(s.ramp(n,.35,.7),(.115,.085,.062),(.045,.035,.028)); s.pbr(Base_Color=c,Roughness=.92,Normal=s.bump(s.math('ADD',s.math('MULTIPLY',w,w2),s.noise(co,6,6,.7)),.05),Sheen_Weight=.25,Sheen_Roughness=.5); M['cloth']=s.m
    # --- gauge face
    s=N('enamel'); co=s.co(); c=s.mix(s.ramp(s.noise(co,1.2,8,.7),.42,.75),(.66,.58,.42),(.22,.13,.06)); s.pbr(Base_Color=c,Roughness=.4); M['enamel']=s.m
    s=N('ink'); co=s.geo().outputs['Position']; s.pbr(Base_Color=(.012,.01,.01),Roughness=.6,Alpha=s.ramp(s.noise(co,3.2,8,.75),.40,.50)); M['ink']=s.m
    s=N('redink'); s.pbr(Base_Color=(.35,.015,.01),Roughness=.5); M['redink']=s.m
    # --- hair
    def hair(name,c,m):
        s=N(name); inf=s.n('ShaderNodeHairInfo').outputs['Random']; h=s.n('ShaderNodeBsdfHairPrincipled',model='CHIANG',parametrization='COLOR'); s.set(h.inputs['Color'],s.mix(s.ramp(inf,1-m,1-m+.15),c,(.36,.34,.31))); s.set(h.inputs['Roughness'],.35); s.t.links.new(h.outputs[0],s.o.inputs[0]); return s.m
    M['hair']=hair('hair',(.03,.022,.017),.22); M['beard']=hair('beard',(.045,.03,.021),.38); M['brow']=hair('brow',(.03,.02,.014),.12)
    # --- bg
    def pbrtex(name,t,sc,tint,met=0.):
        s=N(name); co=s.scale(s.geo().outputs['Position'],1/sc); s.pbr(Base_Color=s.mix(1.,s.img(t+'_Diffuse.jpg',co,False),tint,'MULTIPLY'),Roughness=s.img(t+'_Rough.jpg',co),Metallic=met,Normal=s.bump(s.img(t+'_Displacement.jpg',co),sc*.03)); return s.m
    M['brick']=pbrtex('brick','factory_brick',90.,(.42,.36,.32)); M['rust']=pbrtex('rust','rusty_metal_02',60.,(.6,.5,.45),.5)
    return M
