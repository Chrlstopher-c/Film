import mats
from mats import N,metal
def make():
    M=mats.make();vd=(.10,.23,.19)
    M['laiton']=M['brass'];M['laiton2']=M['brass2'];M['cuivre']=M['copper'];M['fer']=M['iron'];M['acier']=M['steel'];M['email']=M['enamel']
    M['noir']=metal('fer_noir',(.075,.07,.068),(.012,.009,.007),(.16,.05,.018),(.30,.55),.8,.8,.9)      # fonte noircie série III, rouille
    M['chrome']=metal('acier_frotte',(.62,.61,.60),(.05,.035,.02),(.2,.12,.06),(.10,.2),.05,.25,.2,.5)
    s=N('trou');s.pbr(Base_Color=(.004,.003,.003),Roughness=.8);M['trou']=s.m
    s=N('toile_goudronnee');co=s.co();n=s.noise(co,.12,8,.65,.6);n2=s.noise(co,1.8,8,.75);c=s.mix(s.ramp(n,.38,.68),(.030,.024,.019),(.085,.066,.048));c=s.mix(s.math('MULTIPLY',s.ramp(n2,.55,.75),.5),c,(.13,.11,.09))
    w=s.n('ShaderNodeTexVoronoi',{'Vector':co,'Scale':3.2},feature='F1',distance='CHEBYCHEV').outputs[0]
    s.pbr(Base_Color=c,Roughness=s.ramp(n,.35,.65,.42,.85),Normal=s.bump(s.math('ADD',s.math('MULTIPLY',w,.35),n2),.06),Specular_IOR_Level=.35);M['toile']=s.m
    M['braise']=M['emit']('braise',(1.,.10,.012),7.)
    return M
