# Gestes de Soixante-Deux (le nom « cycles » est réservé par le moteur de rendu). Exécuté dans l'espace de modele.py : les bras et les jambes sont résolus image par image
# (le poignet gauche ne lâche pas le registre, les semelles ne glissent pas, le régulateur du genou tourne 6 fois plus vite que le genou).
from anim import _repos_monde
def maj(): bpy.context.view_layer.update()
def liss(a, b, t): u = min(max((t-a)/(b-a), 0.), 1.); return u*u*(3-2*u)
def fen(t, a, b, c, d): return liss(a, b, t)*(1-liss(c, d, t))
def suit(p, q):
    """point du corps au repos p, emporté par le pivot q dans la pose courante"""
    maj(); return q.matrix_world@_repos_monde(q).inverted()@V3(p)
def vec(v, q): maj(); return (q.matrix_world@_repos_monde(q).inverted()).to_3x3()@V3(v)
LU = {s: (E[s]-S[s]).length for s in s_}; LV = {s: (W[s]-E[s]).length for s in s_}
def bras(s, but, pli, hd=None, hn=None):
    """poignet en but (monde), coude du côté pli ; hd, hn : direction des doigts et de la paume"""
    maj(); S1 = BRAS[s].parent.matrix_world@Matrix([list(r) for r in BRAS[s]['repos']]).translation
    E1 = cinematique2(S1, but, LU[s], LV[s], pli); W1 = E1+(V3(but)-E1).normalized()*LV[s]
    orienter(BRAS[s], S[s], E[s], S1, E1); orienter(AVB[s], E[s], W[s], E1, W1)
    if hd is not None:
        maj(); Q = base3((0,0,0), V3(hd).normalized(), V3(hn).normalized()).to_3x3()@MHG[s][0].to_3x3().inverted()
        MAIN[s].matrix_world = T4(W1)@Q.to_4x4()@T4(-W[s])@_repos_monde(MAIN[s]); maj()
def doigts(s, plis, bout=None):
    """plis : angle de la première phalange pour chacun des cinq doigts (le dernier est le pouce), la seconde suit"""
    for k, (q0, q1) in enumerate(DOI[s]): a = plis[k] if isinstance(plis, (list, tuple)) else plis; tourner(q0, z=a); tourner(q1, z=a*(1.1 if bout is None else bout))
# ---------------- registre
SP = L0.translation.copy()
def poser_livre(sp, psi):
    """dos du registre (son pied) en sp, tourné de psi degrés autour de la verticale"""
    LIVRE.matrix_world = T4(V3(sp))@Matrix.Rotation(rad(psi), 4, 'Z')@T4(-SP)@L0; maj()
def pt_livre(x, y_, z): maj(); return LIVRE.matrix_world@V3((x, y_, z))
def vl(v): maj(); return LIVRE.matrix_world.to_3x3()@V3(v)
def porter():
    """main gauche sur le plat du registre, où qu'il soit"""
    bras(1, pt_livre(*PRISE[0]), (1,.6,.1), vl(PRISE[1]), vl(PRISE[2])); doigts(1, 6, 2.2)
# ---------------- jambes
def angle_genou(h, k, a, o): t = (k-h).normalized(); b = (a-k).normalized(); return math.atan2(t.cross(b).dot(o), t.dot(b))
def jambe(s, A1=None, tang=0., pli=(0,-1,0), pointe=None):
    """cheville en A1 (monde), pied basculé de tang degrés (talon levé si positif). pointe : bout de sabot resté à plat"""
    A1 = A[s] if A1 is None else V3(A1); H1 = suit(H[s], BAS); lt, ls = (K[s]-H[s]).length, (A[s]-K[s]).length
    K1 = cinematique2(H1, A1, lt, ls, pli); orienter(CUI[s], H[s], K[s], H1, K1); A2 = K1+(A1-K1).normalized()*ls; orienter(TIB[s], K[s], A[s], K1, A2); maj()
    PIED[s].matrix_world = T4(A2)@Matrix.Rotation(rad(tang), 4, 'X')@T4(-A[s])@_repos_monde(PIED[s]); maj()
    if pointe is not None: ORT[s].matrix_world = T4(pointe)@T4(-O[s])@_repos_monde(ORT[s]); maj()
    o = AXJ[s]*s; d = angle_genou(H1, K1, A2, o)-angle_genou(H[s], K[s], A[s], o); tourner(REG[s], z=-6*math.degrees(d))
# ---------------- visage, dos
def volets(haut=0., bas=0., g=None):
    """haut : degrés de fermeture des volets du dessus. g : valeur propre à l'œil gauche"""
    for i, q in enumerate(PAU): tourner(q, z=haut if (i or g is None) else g)
    for q in PAB: tourner(q, z=-bas)
def regard(x=0., z=0., x2=None, z2=None):
    """les objectifs pivotent. x : vers le bas si positif, z : de côté. Les deux yeux ne bougent pas tout à fait ensemble"""
    for i, q in enumerate(OEIL):
        n_ = q.matrix_world.to_3x3()@UZ; maj(); P_ = q.parent.matrix_world; c_ = q.matrix_world.translation.copy(); xx, zz = (x, z) if i != 1 or x2 is None else (x2, z2)
        q.matrix_world = T4(c_)@Matrix.Rotation(rad(zz), 4, P_.to_3x3()@V3((0,0,1)))@Matrix.Rotation(rad(xx), 4, 'X')@T4(-c_)@q.matrix_world
def sourcils(a, b=None, h=0.):
    """a : degrés d'inquiétude (coin intérieur levé), b : autre sourcil, h : haussement en cm"""
    for i, (q, s) in enumerate(SOU): placer(q, dz=h*.9, rz=-s*(a if i == 0 or b is None else b))
def aiguilles(a, b, c=0.):
    for q, v in zip(AIG, (a, b, c)): tourner(q, z=v)
def sangles(a, b=0.):
    for s in s_:
        for i, q in enumerate(SAN[s]): tourner(q, z=s*(a*(1+.3*i)), x=b*(1-.2*i))
def feuilles(t, amp):
    for i, q in enumerate(FEU): tourner(q, z=-amp*max(0., onde(t, 2, i*.13)))

# ================ repos : 5 s. Le poids passe d'une jambe à l'autre, elle relit sa propre couverture, cligne, la tête trop lourde retombe
def c_repos(t):
    w = onde(t); placer(BAS, dx=.7*w, dz=-.5-.3*onde(t,2)); tourner(LOM, y=1.6*w); tourner(TRO, x=1.+1.2*onde(t,2,.1), y=-1.2*w)
    lit = fen(t,.35,.45,.68,.78); sursaut = fen(t,.78,.81,.84,.9)
    tourner(COU, x=3*lit, z=8*lit); tourner(TETE, x=2+2.5*onde(t,1,.6)+11*lit-6*sursaut, y=7*fen(t,.05,.15,.28,.36)-3*w, z=26*lit)
    tourner(CPD, x=2.2*onde(t,1,.45)); tourner(MACH, x=2.5*max(0,onde(t,6))*lit)
    cl = fen(t,.2,.215,.23,.25)+fen(t,.86,.875,.885,.9)+fen(t,.91,.925,.935,.95); volets(44*cl+6*lit, 30*cl)
    sourcils(3*onde(t,1,.2)-10*lit+16*sursaut, None, .5*sursaut); regard(5*lit, 9*lit+2.5*lit*onde(t,9), 4*lit, 7*lit+2*lit*onde(t,9,.1)); aiguilles(30*onde(t,3), -22*onde(t,2,.3), 90*liss(.4,.5,t)-90*liss(.8,.9,t))
    poser_livre(SP, 0.); porter()
    for s in s_: jambe(s, pointe=O[s])
    bras(-1, suit(W[-1]+V3((.6*onde(t,1,.2),-1.*onde(t,2),.8*onde(t,1,.7))), TRO), (-.35,1,0))
    doigts(-1, [8+22*max(0,onde(t,4,-k*.09))*fen(t,.55,.6,.66,.72) for k in range(5)])
    sangles(2*onde(t,1,.3)); tourner(PB[0], z=1.5*onde(t,2)); tourner(MOL, z=36*(liss(.6,.63,t)-liss(.95,.98,t)))
cycle('repos', 5.0, c_repos)

# ================ marche : la trottine. 20 images, appui court, le contrepoids en retard de 4, le registre tenu à bout de bras qui tangue
FOULEE, APPUI = 13., .6
def c_marche(t):
    dz = -2.3-.9*math.cos(4*math.pi*(t-.02)); placer(BAS, dx=.9*onde(t,1,.05), dz=dz); tourner(BAS, z=4*onde(t,1,.25)) if False else None
    tourner(LOM, y=-2.4*onde(t,1,.05)); tourner(TRO, x=7+1.6*onde(t,2,.1), z=-4*onde(t,1,.25), y=-1.5*onde(t,1,.05))
    tourner(COU, x=-3+2*onde(t,2,-.1)); tourner(TETE, x=-4+3.5*onde(t,2,-.2), y=3.5*onde(t,1,-.15)); tourner(CPD, x=6*onde(t,2,-.4))
    volets(3, 0); sourcils(3+3*onde(t,2)); regard(2*onde(t,2), 3*onde(t,1)); aiguilles(25*onde(t,4), -30*onde(t,4,.2)); tourner(MACH, x=1.5*max(0,onde(t,2,.3)))
    for s in s_:
        u = (t+(0 if s > 0 else .5)) % 1.
        if u < APPUI: y = FOULEE*(u/APPUI-.5); z = 0.; r = 0.
        else: k = (u-APPUI)/(1-APPUI); y = FOULEE*(.5-liss(0,1,k)); z = 4.2*math.sin(math.pi*k); r = 17*math.sin(math.pi*k)*(1-1.6*k)
        jambe(s, A[s]+V3((0,y,z+max(0.,r)*.06)), r, pointe=None)
        tourner(ORT[s], x=-max(0.,r)*.6)
    poser_livre(SP+V3((.5*onde(t,1,.05), 1.4*onde(t,2,.3), 2.6+1.1*onde(t,2,-.15))), 3*onde(t,1,.1)); porter()
    bras(-1, suit(W[-1]+V3((-1.8, 6.5*onde(t,1,.0), 2.2+1.5*abs(onde(t,1)))), TRO), (-.35,1,0)); doigts(-1, 28)
    sangles(7*onde(t,2,-.3), 10*onde(t,2,-.25)); tourner(PB[0], z=4*onde(t,2,-.3)); tourner(PB[1], z=-5*onde(t,2,-.4))
cycle('marche', .84, c_marche, avance=round(FOULEE/APPUI/100, 3))

# ================ travail : 9 s. Elle tourne le registre devant elle, l'ouvre, suit une ligne du doigt des yeux, puis compte sur ses doigts trop courts et recommence
def c_travail(t):
    k = fen(t,.02,.16,.88,.99); ouv = fen(t,.15,.25,.82,.9)
    placer(BAS, dz=-.6-1.4*k); tourner(TRO, x=1+8*k, z=8*k)
    compte = fen(t,.44,.5,.76,.82); doute = fen(t,.7,.72,.76,.8)
    ligne = onde(t,7)*ouv*(1-compte)
    tourner(COU, x=5*k, z=8*k*(1-compte)); tourner(TETE, x=2+5*k+4*compte*(1-doute)-7*doute, z=38*k*(1-compte)-9*compte+4*ligne, y=12*doute-3*k)
    tourner(CPD, x=-4*k); volets(10*k-16*doute, 8*k, g=10*k+10*doute); sourcils(-9*k*(1-doute)+20*doute, -9*k*(1-doute)-6*doute, .4*doute); regard(9*k, 8*ligne-7*compte, 7*k, 6*ligne-6*compte)
    aiguilles(130*liss(.3,.45,t)-130*liss(.82,.92,t)+20*ligne, -100*liss(.46,.74,t)+100*liss(.84,.94,t), 180*liss(.5,.75,t)-180*liss(.85,.95,t))
    tourner(MACH, x=3.5*max(0,onde(t,22))*compte)
    for s in s_: jambe(s, pointe=O[s])
    poser_livre(SP+V3((1., 5., -10.6))*k+V3((0,0,2.5*math.sin(math.pi*k))), 208*k)
    tourner(COUV, z=-158*ouv); feuilles(t, 30*fen(t,.26,.3,.4,.44))
    # prise : du plat de la couverture au chant supérieur du dos
    g = liss(.02,.13,t)*(1-liss(.9,.98,t))
    p0 = pt_livre(*PRISE[0]); p1 = pt_livre(4.5, LT/2+1.4, LH+1.8); arcp = V3((3.5,0,3))*math.sin(math.pi*g)
    d0 = vl(PRISE[1]); n0 = vl(PRISE[2]); d1 = V3((.6,-.6,-.4)); n1 = V3((0,-.2,-1))
    bras(1, p0.lerp(p1, g)+arcp, (1,.5,-.2), d0.lerp(d1, g), n0.lerp(n1, g)); doigts(1, 6+34*g, 1.4)
    # main droite : suit la ligne, puis monte devant le masque et déplie un doigt à la fois
    r0 = suit(W[-1], TRO); r1 = V3((2.+1.5*ligne, -18.+3*ligne, 60.-1.5*onde(t,2))); r2 = suit((-23.5,-15.,77.), TRO)
    a = fen(t,.2,.28,.8,.9); c = fen(t,.42,.5,.78,.86)
    but = r0.lerp(r1, a).lerp(r2, c)
    hd = DM[-1].lerp(V3((.45,-.85,-.3)), a).lerp(V3((.2,-.15,1)), c); hn = NM[-1].lerp(V3((.1,-.35,-1)), a).lerp(V3((.15,1,.05)), c)
    bras(-1, but, V3((-1,.5,-.3)), hd, hn)
    ordre = (4, 0, 1, 2, 3); pl = [0.]*5
    for i, j in enumerate(ordre): pl[j] = 8*(1-c)+c*(68*(1-fen(t,.51+.04*i,.53+.04*i,.74,.77)))
    if a > 0 and c < .5: pl = [45*a, 4, 45*a, 50*a, 30*a]
    doigts(-1, pl, .95); sangles(1.5*onde(t,3)); tourner(MOL, z=36*(liss(.5,.52,t)+liss(.58,.6,t)+liss(.66,.68,t))-108*liss(.9,.96,t))
cycle('travail', 9.0, c_travail)

# ================ parle : 3 s, débit de compteur, la mâchoire bat, la main tient le compte
def c_parle(t):
    placer(BAS, dz=-.6-.4*onde(t,2)); tourner(TRO, x=2+2*onde(t,2), z=-3*onde(t))
    tourner(COU, x=-3); tourner(TETE, x=-5+4*onde(t,3)*onde(t,1,.1), y=8*onde(t,1,.15), z=6*onde(t)); tourner(CPD, x=3*onde(t,3,-.2))
    tourner(MACH, x=10*abs(onde(t,6))*(.45+.55*abs(onde(t,1,.2))))
    volets(-7+9*max(0,onde(t,2,.3)), 0); sourcils(6+8*onde(t,2), None, .3*max(0,onde(t,3))); regard(-3, 3*onde(t,2)); aiguilles(70*onde(t,2)*abs(onde(t,1)), -55*onde(t,3), 40*onde(t,6))
    poser_livre(SP, 0.); porter()
    for s in s_: jambe(s, pointe=O[s])
    bras(-1, suit((-13.+2*onde(t,2), -16.+1.5*onde(t,1,.25), 66.+3.5*onde(t,3)), TRO), (-1,.5,-.4), (.15,-1,.25+.3*onde(t,3)), (.2,.1,1))
    doigts(-1, [10+25*max(0,onde(t,3,-k*.08)) for k in range(5)]); sangles(3*onde(t,2)); tourner(PB[2], z=8*onde(t,3))
cycle('parle', 3.0, c_parle)

# ================ froid : genoux serrés, tête rentrée, le registre contre elle en paravent, frisson des tirants
def c_froid(t):
    fr = onde(t,19)*(.4+.6*max(0,onde(t,2))); so = onde(t)
    placer(BAS, dz=-6.6+.4*so, dy=.8); tourner(LOM, x=5); tourner(TRO, x=13+1.5*so, y=.7*fr)
    placer(TETE, dz=-1.6, rx=8+1.5*onde(t,1,.2), rz=-9+1.1*fr, ry=-8); tourner(COU, x=7); tourner(CPD, x=-7+fr)
    volets(27+4*so, 16); sourcils(12+fr, None, -.3); regard(6, -4); aiguilles(-65+3*fr, -80+3*fr, -70); tourner(MACH, x=2.5+2.5*onde(t,19,.25))
    for s in s_: jambe(s, A[s]+V3((-s*1.4, .0, 0)), pli=(-s*.45,-1,0), pointe=O[s]+V3((-s*1.4,0,0))); tourner(ORT[s], z=-s*0)
    poser_livre(SP+V3((-4.,-1.5,0)), 24); porter()
    bras(-1, suit((2.5+.25*fr, -13.5, 66.5), TRO), (-1,-.2,-.6), (1,-.1,.35), (0,1,0)); doigts(-1, 62+4*fr)
    sangles(-5+1.5*fr); tourner(PB[0], x=2*fr)
cycle('froid', 4.0, c_froid)

# ================ recharge : la lance est réglée trop haut pour elle. Talons décollés, sur les bouts de sabot, elle tend le dos et surveille la jauge par-dessus l'épaule
def c_recharge(t):
    h = fen(t,.08,.3,.78,.94); pousse = 1+.14*math.sin(math.pi*min(max((t-.28)/.2, 0), 1)); tr = onde(t,13)*fen(t,.55,.65,.74,.82)
    ang = 26*h*pousse+1.6*tr
    lev = 0.
    for s in s_:
        d = A[s]-O[s]; a_ = rad(ang); d1 = V3((d.x, d.y*math.cos(a_)-d.z*math.sin(a_), d.y*math.sin(a_)+d.z*math.cos(a_))); lev = d1.z-d.z
    placer(BAS, dz=-.5+lev*.93, dy=-.6*h); tourner(TRO, x=1+7*h); tourner(COU, z=-10*h)
    tourner(TETE, x=2-8*h+10*fen(t,.55,.62,.72,.8), z=-34*h*(1-.5*fen(t,.55,.62,.72,.8)), y=-9*h); tourner(CPD, x=8*h); sourcils(12*h-18*fen(t,.6,.66,.7,.76))
    volets(-10*h+44*fen(t,.6,.66,.7,.76), 26*fen(t,.6,.66,.7,.76)); regard(3*h, -12*h); aiguilles(160*liss(.3,.75,t)-160*liss(.9,1,t), -20*h+6*tr, 0)
    for s in s_:
        a_ = rad(ang); d = A[s]-O[s]; A1 = O[s]+V3((d.x, d.y*math.cos(a_)-d.z*math.sin(a_), d.y*math.sin(a_)+d.z*math.cos(a_))); jambe(s, A1, ang, pointe=O[s])
    poser_livre(SP, -4*h); porter()
    r0 = suit(W[-1], TRO); r1 = suit((-27.,-6.,62.), TRO); bras(-1, r0.lerp(r1, h), (-.3,1,-.3)); doigts(-1, 8-6*h+10*abs(tr))
    sangles(9*h+2*tr, -6*h)
cycle('recharge', 6.0, c_recharge)

# ================ peur : elle plante le registre devant elle et se cache derrière, les deux mains au chant ; seuls le front et les yeux dépassent
def c_peur(t):
    tr = onde(t,17); guette = fen(t,.45,.55,.75,.85)
    placer(BAS, dz=-9.+1.8*guette+.25*tr, dy=2.6); tourner(LOM, x=4); tourner(TRO, x=9-3*guette, y=.8*tr)
    tourner(COU, x=-5); placer(TETE, dz=-1.2+1.4*guette, rx=5-9*guette, rz=14*fen(t,.55,.62,.7,.78)-6, ry=1.2*tr); tourner(CPD, x=2*tr)
    volets(-17+3*tr, -2); sourcils(20+2*tr, None, .9); regard(2, 12*onde(t,2)*(1-guette)+2*tr, 1, 12*onde(t,2,.06)*(1-guette)); aiguilles(110+12*tr, -100+15*onde(t,23), 150*onde(t,5)); tourner(MACH, x=5+3.5*onde(t,17,.3))
    for s in s_: jambe(s, A[s]+V3((-s*1., 0, 0)), pli=(-s*.3,-1,0), pointe=O[s]+V3((-s*1.,0,0)))
    poser_livre((-15.+.3*tr, -20.5, .9+.25*abs(tr)), -58.+1.2*tr)
    for s in s_:
        p = V3((s*10.+.3*tr, -18.6, .9+LH+3.)); bras(s, p, (s,.4,-.7), (-s*.15,-1,-.5), (0,.5,-1)); doigts(s, 52+5*tr, 1.3)
    sangles(12*onde(t,17,.2)); tourner(PB[0], x=3*tr); tourner(PB[1], z=8*tr)
cycle('peur', 2.6, c_peur)
