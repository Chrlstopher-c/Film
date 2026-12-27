"""Dame-pendule (BES-NOB-DAME) en visite au belvédère des Presses : porcelaine, laiton poli, robe-cage et mouvement à nu."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
demarrer('dame_pendule', 'creature', tol=.11)
import meca, base
from base import ENGRENAGES
_vis = meca.vis
def vis(p, n, r=.3, mat='acier', tete='carree', rondelle=False):
    F = repere(p, n, (p[0]*7+p[2]*13) % 1.5); a = r*1.05; h = r*1.1
    o = maillage('Vis', [(a,0,-.25*r), (0,a,-.25*r), (-a,0,-.25*r), (0,-a,-.25*r), (a*.8,0,h), (0,a*.8,h), (-a*.8,0,h), (0,-a*.8,h)], [(0,1,5,4), (1,2,6,5), (2,3,7,6), (3,0,4,7), (4,5,6,7)], mat, lisse=30.); o.matrix_world = F
meca.vis = vis
def roue(nom, m, z, ep, Mx, mat, tours=0., parent=None, trou=0., bras=0, moyeu=0., jante=0.):
    """roue a dents trapezoidales sans biseau (registre du controle tenu) : quatre fois plus legere, meme cinematique"""
    rp = m*z/2; ra = rp+m; rr = rp-1.16*m; k = 2 if z >= 30 else 4
    if k == 4: A = np.array([2*math.pi*(i+d)/z for i in range(z) for d in (-.36,-.17,.17,.36)]); R_ = np.tile([rr, ra, ra, rr], z)
    else: A = np.array([2*math.pi*(i+d)/z for i in range(z) for d in (-.25,.25)]); R_ = np.tile([ra, rr], z)
    ri = jante if bras else max(trou, .02); ri = ri or rr-2.6*m; n = len(A); c, sn = np.cos(A), np.sin(A); V = []
    for r, h in ((R_, ep/2), (np.full(n, ri), ep/2), (np.full(n, ri), -ep/2), (R_, -ep/2)): V.append(np.stack([r*c, r*sn, np.full(n, h)], 1))
    V = np.concatenate(V); i = np.arange(n); j = (i+1) % n; F = np.concatenate([np.stack([a*n+i, a*n+j, b*n+j, b*n+i], 1) for a, b in (((1,0), (3,2), (0,3)) if z > 200 else ((1,0), (2,1), (3,2), (0,3)))])
    o = maillage(nom, V, F, mat, lisse=30.); o.matrix_world = Mx
    ENGRENAGES.append(dict(o=o, m=m, z=z, ep=ep, tours=tours, M=Mx.copy()))
    import anim
    piv = anim.rotor(o, tours, parent=parent) if tours or parent else None
    if bras:
        hub = moyeu or max(trou*2.2, ri*.22); deco = [tour('Moyeu_roue', [(max(trou,.08),-ep*.7), (hub,-ep*.7), (hub,ep*.7), (max(trou,.08),ep*.7)], Mx, mat, 12)]
        for q in range(bras):
            a = 2*math.pi*q/bras*1; deco.append(pave('Bras_roue', (ri-hub+.3, max(ri*.11,.18), ep*.8), mat, Mx@Matrix.Rotation(a, 4, 'Z')@Matrix.Translation(((hub+ri)/2,0,0))))
        if piv: bpy.context.view_layer.update(); attacher(deco, piv)
    return piv or o
meca.roue = roue
def perle(p, r, mat='porcelaine'):
    o = maillage('Perle', [(r,0,0), (0,r,0), (-r,0,0), (0,-r,0), (0,0,r), (0,0,-r)], [(0,1,4), (1,2,4), (2,3,4), (3,0,4), (1,0,5), (2,1,5), (3,2,5), (0,3,5)], mat, lisse=80.); o.matrix_world = Matrix.Translation(V3(p)); return o
def barre(nom, a, b, r, mat, bv=.04, n=None):
    a, b = V3(a), V3(b)
    if r >= 1.3: return base.barre(nom, a, b, r, mat, bv, n)
    L = (b-a).length; return tour(nom, [(0,0), (r,0), (r,L), (0,L)], repere(a, b-a), mat, n or (8 if r > .7 else 6 if r > .25 else 4))
rad = math.radians
def pol(r, a, z): return V3((r*math.cos(rad(a)), r*math.sin(rad(a)), z))      # a = -90 : devant
def plaque(nom, contours, ep, Mx, mat, biseau=0.): return base.plaque(nom, contours, ep, Mx, mat, 0.)
def pave(nom, dims, mat, Mx):
    h = np.array(dims)/2; V = [(x*h[0], y*h[1], z*h[2]) for x in (-1,1) for y in (-1,1) for z in (-1,1)]
    o = maillage(nom, V, [(0,1,3,2), (4,6,7,5), (0,4,5,1), (2,3,7,6), (0,2,6,4), (1,5,7,3)], mat, lisse=30.); o.matrix_world = Mx; return o
def anneau(nom, r0, r1, z0, z1, mat, n=None):
    b = min((z1-z0), (r1-r0))*.25
    return tour(nom, [(r0,z0), (r1-b,z0), (r1,z0+b), (r1,z1-b), (r1-b,z1), (r0,z1), (r0,z0)], Matrix.Translation((0,0,0)), mat, n)

# ====================== 1. chassis de glisse : trois galets de bronze, couronne, ourlet ======================
GAL = [(0,-27.5), (-23.5,16.5), (23.5,16.5)]; galets = []
for i, (x, y) in enumerate(GAL):
    g = pivot(f'galet_{i}', (x,y,4), None, None); galets.append(g)
    with pris(g):
        tour('Galet', arrondir([(2.6,-1.3), (3.7,-1.3), (4.0,-.9), (4.0,.9), (3.7,1.3), (2.6,1.3), (2.6,-1.3)], .18), repere((x,y,4), UX), 'bronze', 10)
        tour('Moyeu_galet', arrondir([(0,-1.7), (.95,-1.7), (.95,1.7), (0,1.7)], .2), repere((x,y,4), UX), 'laiton', 12)
        for k in range(5):
            a = k*72+i*20; barre('Rai', (x,y,4), (x, y+2.9*math.cos(rad(a)), 4+2.9*math.sin(rad(a))), .42, 'bronze', n=6)
    for s in (1,-1):
        plaque('Fourche', [[(-1.7,0), (1.7,0), (2.6,6.4), (-2.6,6.4)]], .7, base3((x+s*2.0,y,3.5), UY, UX), 'fer_noir', .12)
        vis((x+s*2.4,y,4), UX*s, .5, 'laiton', 'fendue')
    barre('Essieu_galet', (x-2.4,y,4), (x+2.4,y,4), .45, 'acier_poli')
    boite('Semelle_galet', (x,y,9.6), (6.4,5.6,1.2), 'fer_noir', .25)
plaque('Couronne', [cercle(0,0,34.6), cercle(0,0,26.5)], 2.0, Matrix.Translation((0,0,10.6)), 'fonte', .3)
for x, y in GAL[1:]: barre('Traverse', (x,y,10.4), (0,0,10.4), 1.0, 'fonte')
for x in (-3.8, 3.8): barre('Traverse', (x,-29,10.4), (x,-12,10.4), .7, 'fonte')
barre('Traverse', (-25,-12,10.4), (25,-12,10.4), .9, 'fonte')
# ceinture d'or et ourlet festonne
anneau('Ceinture', 35.0, 37.0, 9.2, 13.6, 'laiton', 48); anneau('Jonc_haut', 36.6, 37.4, 13.2, 14.0, 'laiton_mat', 48)
anneau('Joint_amiante', 33.6, 35.4, 11.4, 13.3, 'toile', 48)
N_F = 18
for k in range(N_F):
    a = -90+360*k/N_F+9; c = pol(36.3, a, 9.6); t = V3((-math.sin(rad(a)), math.cos(rad(a)), 0)); no = V3((math.cos(rad(a)), math.sin(rad(a)), 0))
    creux = 3.6 if k % 2 else 4.6
    prof = [(-5.6,0)]+[(5.6*math.cos(u), -creux*math.sin(u)) for u in np.linspace(math.pi, 0, 5)][1:-1]+[(5.6,0)]
    mat = 'laiton_mat' if k != 7 else 'cuivre'
    plaque('Feston', [prof[::-1], cercle(0,-creux*.45, creux*.24, 8)], .35, base3(c, t, no), mat, .08)
    vis(pol(36.7, a, 11.4), no, .38, 'acier', 'fendue', rondelle=False)
    perle(pol(36.4, a, 9.6-creux-.55), .62, 'porcelaine' if k != 13 else 'bronze')
# vis de calage et niveau a bulle
for a in (-55, 65, 185):
    p = pol(31, a, 11.6); barre('Vis_calage', p, p+UZ*5, .55, 'acier'); tour('Molette', [(0,0), (1.7,0), (1.7,1.0), (0,1.0)], Matrix.Translation(p+UZ*3.6), 'laiton', 14, mod=None); vis(p+UZ*4.9, UZ, .4)
boite('Niveau', (-13,-27.6,12.6), (9,3,2), 'laiton', .5); barre('Fiole', (-16,-27.6,13.8), (-10,-27.6,13.8), .75, 'verre'); perle((-12.6,-27.6,13.9), .45, 'email_blanc')

# ====================== 2. cloche de verre et robe-cage ======================
PROF = [(34.6,12.6), (34.4,19), (32.6,28), (29.6,40), (25.4,56), (20.6,74), (16.6,90), (14.0,104), (13.0,117.5)]
tour('Cloche', PROF, Matrix.Identity(4), 'verre', 40)
def r_cloche(z): return float(np.interp(z, [p[1] for p in PROF], [p[0] for p in PROF]))
for k in range(6):
    a = -60+60*k
    pts = [pol(36.0, a, 13)]+[pol(r_cloche(z)+1.25, a, z) for z in (36, 68, 100)]+[pol(14.2, a, 118)]
    tuyau('Baleine', pts, .52, 'laiton', rayons=[1.35, 1.1, .95, .85, .85], n=5)
    for z in (42, 78):
        perle(pol(r_cloche(z)+1.9, a, z), .85, 'porcelaine'); vis(pol(r_cloche(z)+2.35, a, z), pol(1, a, 0), .28, 'laiton', 'fendue', rondelle=False)
    # entretoise en accolade, une travee sur deux
    if k not in (4, 5):
        tuyau('Guirlande', [pol(r_cloche(z)+1.2, a+da, z) for da, z in ((0,42), (15,36.5), (30,34), (45,36.5), (60,42))], .28, 'laiton_mat', n=4)
        perle(pol(r_cloche(33)+1.25, a+30, 33.6), .8)
for z, r in ((42, .55), (78, .5)):
    R_ = r_cloche(z)+1.25; tour('Cercle_cage', [(R_-r,z), (R_,z-r*1.3), (R_+r,z), (R_,z+r*1.3), (R_-r,z)], Matrix.Identity(4), 'laiton', 44)
# felure reparee au fil d'or
felure = [pol(r_cloche(z)+.15, a, z) for a, z in ((-118,20), (-113,27), (-117,33), (-108,40), (-110,47))]
tuyau('Couture', felure, .22, 'laiton', lisse=False, n=4)
for i in (1,2,3): 
    p = felure[i]; barre('Agrafe', p+V3((-1.4,.6,.2)), p+V3((1.4,-.4,-.2)), .22, 'laiton', n=5)

# ====================== 3. train de glisse : barillet, fusee, roues, arbre conique ======================
def XZ(x, y, z): return base3((x,y,z), UX, -UY)
D = V3((0,-13,15.6))
def coax(Mx, dz): return Mx@Matrix.Translation((0,0,dz))
F0 = XZ(*D)
B_, ph = engrener(F0, .05, 12, 84, rad(130)); A_, ph2 = engrener(B_, .1, 12, 96, rad(142))
w0 = .03; roue('Pignon_fin', .05, 12, .8, F0, 'acier', -w0*56)
roue('Roue_84', .05, 84, .35, B_@Matrix.Rotation(ph, 4, 'Z'), 'laiton', w0*8, trou=.35, bras=5)
roue('Pignon_12', .1, 12, 1.6, coax(B_, .9), 'acier', w0*8)
roue('Roue_96', .1, 96, .45, coax(A_, .9)@Matrix.Rotation(ph2, 4, 'Z'), 'laiton', -w0, trou=.6, bras=6)
a_pos = A_.translation; b_pos = B_.translation
for p in (a_pos, b_pos, D): barre('Arbre_train', (p.x, -15.5, p.z), (p.x, -3.6, p.z), .3, 'acier_poli')
# fusee : cone rainure, et barillet, relies par la chaine
FUS = V3((a_pos.x-2.5, 17.5, a_pos.z+6)); FUS = V3((a_pos.x, 17.5, a_pos.z))
prof = [(0,0), (7.4,0)]
for i in range(7): prof += [(6.9-i*.55, .5+i*1.0), (6.3-i*.55, 1.0+i*1.0)]
prof += [(2.6,7.6), (0,7.6)]
tour('Fusee', prof[::1], repere((a_pos.x, -11.6, a_pos.z), UY), 'laiton', 28)
BAR = V3((17.5, -8.4, 29))
# barillet ouvert sur le devant : la lame enroulee se voit, sous une barrette vissee
tb = tour('Barillet', [(0,3.2), (7.8,3.2), (7.8,-4.2), (8.6,-4.2), (9.2,-3.6), (8.6,-3.0), (8.6,3.0), (9.2,3.6), (8.6,4.2), (0,4.2)], repere(BAR, UY), 'laiton', 32)
piv_bar = rotor(tb, w0*.4)
spi = [BAR+V3((r_*math.cos(u), -1.6, r_*math.sin(u))) for u, r_ in ((u, 1.7+5.9*u/(2*math.pi*4.5)) for u in np.linspace(0, 2*math.pi*4.5, 68))]
ressort = tuyau('Lame_ressort', spi, .34, 'acier_poli', lisse=False, n=4)
bpy.context.view_layer.update(); attacher(ressort, piv_bar)
barre('Arbre_barillet', (BAR.x,-13.8,BAR.z), (BAR.x,-4.4,BAR.z), 1.1, 'acier', n=10)
boite('Barrette_bar', (BAR.x,-13.2,BAR.z), (21,.8,2.2), 'laiton_mat', .3)
for s_ in (-1,1):
    barre('Plot_barrette', (BAR.x+s_*9.9,-13.2,BAR.z), (BAR.x+s_*9.9,-3.4,BAR.z), .55, 'laiton'); vis((BAR.x+s_*9.9,-13.6,BAR.z), -UY, .55, 'acier', 'fendue')
vis((BAR.x,-13.8,BAR.z), -UY, .8, 'acier', 'carree')
plaque_id(BAR+V3((-5.2,-5.25,0)), -UY, [('2,2 kJ', 1.0)], 6, 2.0)
chaine([(BAR.x, -9, BAR.z+8.9), (BAR.x+8.9, -9, BAR.z), (BAR.x, -9, BAR.z-8.8), (a_pos.x+1, -9, a_pos.z-5.6), (a_pos.x-5.8, -9, a_pos.z-.5), (a_pos.x-1.5, -9, a_pos.z+5.8)], pas=3.4, w=.9, mat='acier')
# platine basse du mouvement de glisse, entre le train et le pendule
plaque('Platine_glisse', [[(-12,0), (26,0), (26,22), (20,22), (12,8), (-3,8), (-8,14), (-12,14)], cercle(-8,4,2.4), cercle(5,4,2.6), cercle(19,7,4), cercle(13,3.6,2)], .7, base3((0,-3.6,10.5), UX, -UY), 'laiton_mat', .15)
for x, z in ((-10.5,12.5), (-10.5,22.5), (24,12.5), (24,30.5), (9,12.5)):
    barre('Pilier', (x,-5.6,z), (x,-3.3,z), .7, 'laiton'); vis((x,-5.6,z), -UY, .48, 'acier', 'fendue')
barre('Palier_bar', (BAR.x,-4.6,BAR.z), (BAR.x,-3.4,BAR.z), 1.6, 'bronze'); barre('Flasque_bar', (BAR.x,-3.6,11), (BAR.x,-3.6,BAR.z), 1.0, 'fonte')
boite('Pied_platine', (4,-3.6,10.6), (40,2.4,1.6), 'fonte', .3)
# arbre de renvoi et couple conique sur le galet avant
barre('Arbre_renvoi', (0,-12.4,15.6), (0,-20.6,15.6), .42, 'acier_poli')
barre('Arbre_renvoi', (0,-19.0,6.6), (0,-26.2,6.6), .42, 'acier_poli')
renvoi = []; M_ = XZ(0,-20,15.6)
for i in range(4):
    if i: P_, ph_ = engrener(M_, .1, 30, 30, rad(-90)); M_ = P_@Matrix.Rotation(ph_, 4, 'Z')
    z_ = 15.6-3*i; pv = pivot(f'renvoi_{i}', (0,-20,z_), None, None); renvoi.append(pv)
    with pris(pv):
        roue('Roue_renvoi', .1, 30, .9, M_, 'laiton' if i % 2 == 0 else 'laiton_mat', trou=.4, bras=4)
        barre('Canon_renvoi', (0,-20.8,z_), (0,-19.3,z_), .5, 'acier', n=8)
    barre('Tourillon', (0,-21.0,z_), (0,-18.6,z_), .24, 'acier_poli')
boite('Joue_renvoi', (0,-18.8,11.1), (1.4,.6,11), 'fer_noir', .2)
barre('Traverse', (-3.8,-18.8,10.4), (3.8,-18.8,10.4), .6, 'fonte')
def conique(p, d, r0, r1, h, z_, mat):
    tour('Conique', [(0,0), (r0,0), (r1,h), (0,h)], repere(p, d), mat, z_*2, mod=lambda a, k: np.where((k == 1) | (k == 2), .22*np.sign(np.sin(a*z_)), 0))
conique((0,-23.8,6.6), -UY, 1.0, .55, 1.3, 12, 'acier'); conique((2.3,-27.5,4), -UX, 2.6, 1.5, 1.2, 24, 'laiton')
barre('Traverse', (-26,8,10.4), (26,8,10.4), .9, 'fonte'); barre('Traverse', (-30,-4,10.4), (30,-4,10.4), .8, 'fonte'); barre('Traverse', (-26,-18,10.4), (26,-18,10.4), .8, 'fonte')
# veilleuse : batterie de nuit et ampoule
lampe_ampoule((-20,-13,11.5), (0,0,1), 2.0, cage=False, puissance=14., portee=2.5)
tour('Socle_veilleuse', arrondir([(0,0), (2.6,0), (2.6,1.2), (1.8,1.8), (0,1.8)], .2), Matrix.Translation((-20,-13,9.8)), 'laiton', 14)
for i, x in enumerate((17.5, 23.5)):
    boite('Accumulateur', (x,-3,15), (5,7,8), 'verre', .6); boite('Plomb', (x,-3,13.6), (5.3,5.6,5), 'fer_noir', .3); boite('Couvercle', (x,-3,19.4), (5.6,7.6,1.2), 'peinture_noire', .3)
    for y in (-5,-1): barre('Borne', (x,y,19.8), (x,y,21.4), .55, 'cuivre')
tuyau('Cable_accu', [(17.5,-1,21.2), (20.5,-1,23), (23.5,-5,21.2)], .3, 'peinture_noire', n=6)
tuyau('Cable_montant', [(23.5,-1,21.2), (22,6,30), (13,7,62), (8.5,8,100), (8,8.5,121)], .42, 'toile', n=6)
tuyau('Cable_lampe', [(17.5,-5,21.2), (8,-9,13), (-6,-2,11.5), (-19.5,-12,10.5)], .3, 'toile', n=6)

# ====================== 4. pendule a gril ======================
ZS, ZD = 135.0, 35.6
axe_p = barre('Lame_suspension_axe', (0,.01,ZS), (0,-.01,ZS), .12, 'acier')
pend = oscillant(axe_p, rad(4), .5)
def pp(o): attacher(o, pend); return o
pp(boite('Lame', (0,0,ZS-2), (1.5,.14,4.4), 'email_bleu', .03)); pp(boite('Sabot', (0,0,ZS-4.6), (7.8,1.4,1.4), 'acier', .2))
pp(barre('Tige_haute', (0,0,112), (0,0,ZS-4.6), .5, 'acier_poli'))
for i in range(9):
    x = (i-4)*1.5; pair = i % 2 == 0
    pp(barre('Tige_gril', (x,0,52 if pair else 57), (x,0,112 if pair else 107), .46 if pair else .56, 'acier_poli' if pair else 'laiton', n=8))
for z, w in ((112,13.6), (107,11), (82,13.4), (57,11), (52,13.6)): pp(boite('Peigne', (0,0,z), (w,1.5,1.5), 'acier' if z in (112,52) else 'laiton_mat', .25))
pp(barre('Tige_disque', (0,0,21.0), (0,0,52), .6, 'acier_poli'))
pp(tour('Disque', arrondir([(0,-1.5), (4,-1.5), (8.6,-1.35), (10.4,-.9), (11,0), (10.4,.9), (8.6,1.35), (4,1.5), (0,1.5)], .1), repere((0,0,ZD), UY), 'laiton', 36))
for s in (1,-1):
    F = repere((0,1.2*s,ZD), UY*s)
    for r in (8.4, 5.2): pp(tour('Filet_disque', [(r+.35,0), (r+.2,.3), (r-.2,.3), (r-.35,0)], F, 'laiton_mat', 40))
    pp(tour('Bossette', [(2.6,0), (2.2,.6), (1.0,.9), (0,1.0)], F, 'laiton', 16))
    for k in range(8):
        a = rad(45*k); pp(barre('Rayon_disque', F@V3((2.9*math.cos(a), 2.9*math.sin(a), .27)), F@V3((4.8*math.cos(a), 4.8*math.sin(a), .27)), .2, 'laiton_mat', n=5))
pp(tour('Ecrou_reglage', [(0,0), (1.7,0), (1.7,1.8), (0,1.8)], Matrix.Translation((0,0,22.2)), 'acier', 12))
pp(tour('Pointe', [(0,0), (.9,1.8), (0,1.8)], Matrix.Translation((0,0,19.6)), 'acier_poli', 10))
# fourchette d'ancre
pp(boite('Fourchette', (0,-1.3,127), (1.6,2.2,.6), 'acier', .1))
# limbe gradue sous le disque
lim = [V3((19*math.sin(rad(a)), -1, 36-19*math.cos(rad(a)))) for a in np.linspace(-24,24,9)]
tuyau('Limbe', lim, .45, 'laiton_mat', n=4)
for i, a in enumerate(range(-20, 21, 4)):
    barre('Trait', (19*math.sin(rad(a)), -1.36, 36-19*math.cos(rad(a))), ((19+(1.6 if a % 20 == 0 else .9))*math.sin(rad(a)), -1.36, 36-(19+(1.6 if a % 20 == 0 else .9))*math.cos(rad(a))), .12, 'encre', n=4)
for p in (lim[0], lim[-1]): barre('Pied_limbe', p, (p.x*1.5, -4, 11), .4, 'laiton')

# ====================== 5. taille : col de la cloche, colonne, cage du mouvement ======================
anneau('Col_cloche', 8.5, 15.4, 116.6, 119.6, 'laiton', 40); anneau('Col_porcelaine', 9, 14.2, 119.4, 121.6, 'porcelaine', 40)
couronne_vis(Matrix.Translation((0,0,119.6)), 14.8, 8, .32)
for x in (-5.4, 5.4):
    barre('Colonne_guide', (x,5.6,119), (x,5.6,170), .85, 'acier_poli'); barre('Embase_guide', (x,5.6,119), (x,5.6,123), 1.5, 'laiton')
boite('Entretoise', (0,5.6,169.6), (13,2.4,2), 'laiton_mat', .5)
# platines ajourees
contour_p = [(-10,0), (10,0), (10.6,9), (8,16), (9,22), (4,26), (-4,26), (-9,22), (-8,16), (-10.6,9)]
plaque('Platine_av', [contour_p, [(-8.6,1.6), (-1.2,1.6), (-1.2,9), (-4,12), (-8.8,9)], [(1.2,1.6), (8.6,1.6), (8.8,9), (4,12), (1.2,9)], [(-8,12.4), (-4,14), (-1.4,12), (-1.4,21), (-6,24), (-7.4,21.4), (-6.8,16)], [(8,12.4), (4,14), (1.4,12), (1.4,21), (6,24), (7.4,21.4), (6.8,16)]], .45, base3((0,-5.6,120.5), UX, -UY), 'laiton', .1)
plaque('Platine_ar', [contour_p, cercle(-5,8,2.6), cercle(5,8,2.6), cercle(0,19,3)], .6, base3((0,5.2,120.5), UX, -UY), 'fer_noir', .12)
for x, z in ((-8.6,122.5), (8.6,122.5), (-7,141.5), (7,141.5), (-9.4,132), (9.4,132)):
    barre('Pilier_platine', (x,-6,z), (x,5.4,z), .62, 'laiton'); vis((x,-6,z), -UY, .46, 'acier', 'fendue')
# rouage d'heure : deux mobiles puis roue d'echappement
C0 = XZ(-5.6,-2.6,123.6)
axes, w = train('Rouage', C0, [(.1,64,12,rad(58)), (.1,48,12,rad(-4))], -(1/60)/(64*48/144), ep=.32, pas_z=.55)
E = axes[-1].translation
for o_ in [o_ for o_ in bpy.data.objects if o_.name.split('.')[0] == 'Arbre']: bpy.data.objects.remove(o_)
for A in axes: a = A.translation; barre('Arbre_rouage', (a.x,-5.8,a.z), (a.x,5.3,a.z), .24, 'acier_poli')
ech = [( (3.0 if i % 2 == 0 else 2.35)*math.cos(2*math.pi*(i+(.35 if i % 2 == 0 else 0))/60), (3.0 if i % 2 == 0 else 2.35)*math.sin(2*math.pi*(i+(.35 if i % 2 == 0 else 0))/60)) for i in range(60)]
o = plaque('Roue_echappement', [ech]+[[( r*math.cos(a), r*math.sin(a)) for r, a in ((.7,i*1.2566+.15), (1.9,i*1.2566+.15), (1.9,i*1.2566+1.1), (.7,i*1.2566+1.1))] for i in range(5)], .28, XZ(E.x,-4.1,E.z), 'laiton', .05); rotor(o, -1/60)
barre('Arbre_ech', (E.x,-6.4,E.z), (E.x,5.2,E.z), .2, 'acier_poli')
anc = plaque('Ancre_ech', [[(-3.3,-2.6), (-2.2,-2.9), (-2.0,-.9), (-.6,.2), (.6,.2), (2.0,-.9), (2.2,-2.9), (3.3,-2.6), (2.9,.2), (.8,1.5), (-.8,1.5), (-2.9,.2)]], .34, XZ(E.x,-4.1,E.z+4.4), 'acier', .07); oscillant(anc, .09, .5, .25)
barre('Axe_ancre', (E.x,-6.4,E.z+4.4), (E.x,-1.3,E.z+4.4), .26, 'acier_poli')
for s in (-1,1): boite('Pierre_verre', (E.x+s*2.75,-4.1,E.z+1.75), (.6,.5,.45), 'verre_ambre', .1)
boite('Coq_ancre', (E.x,-6.2,E.z+4.4), (6,.5,1.6), 'laiton_mat', .25)
for s in (-1,1): vis((E.x+s*2.3,-6.45,E.z+4.4), -UY, .32, 'acier', 'fendue')
# rouage de sonnerie : grande roue et volant moderateur
SR = XZ(3.6,-2.4,130.2); roue('Roue_sonnerie', .1, 72, .34, SR, 'laiton', .02, trou=.35, bras=5)
PS_, phs = engrener(SR, .1, 72, 14, rad(112)); roue('Pignon_volant', .1, 14, .6, PS_@Matrix.Rotation(phs, 4, 'Z'), 'acier', -.02*72/14)
PSp = PS_.translation
for q_ in (SR.translation, PSp): barre('Arbre_sonnerie', (q_.x,-5.8,q_.z), (q_.x,5.3,q_.z), .24, 'acier_poli')
vm = pave('Volant_air', (4.6,1.5,.16), 'cuivre', repere((PSp.x,-3.6,PSp.z), -UY)); rotor(vm, -.02*72/14)
# pont de suspension
boite('Pont_susp', (0,2.6,ZS+.9), (7,5.2,1.5), 'laiton', .35); boite('Machoire', (0,0,ZS+.9), (2.6,1.6,2.0), 'acier', .3)
for s in (-1,1): vis((s*2.6,2.0,ZS+1.65), UZ, .48)
vis((0,-.85,ZS+.9), -UY, .42, 'laiton', 'fendue')

# ====================== 6. roue d'echeances, marteau, timbre, tube ======================
RE = V3((22.5,3.5,138.5))
FR = XZ(*RE)
roue('Roue_echeances', .05, 400, .55, FR, 'bronze', -.004, trou=1.3, bras=1, moyeu=2.0, jante=7.9)
plaque('Ame_roue', [cercle(0,0,8.2,40)]+[cercle(4.6*math.cos(rad(60*i+30)), 4.6*math.sin(rad(60*i+30)), 1.5, 12) for i in range(6)], .3, FR, 'laiton_mat')
PI_, php = engrener(FR, .05, 400, 12, rad(215))
roue('Doigt_jour', .05, 12, .9, PI_@Matrix.Rotation(php, 4, 'Z'), 'acier', .004*400/12)
barre('Arbre_doigt', (PI_.translation.x,3.5,PI_.translation.z), (PI_.translation.x,5.6,PI_.translation.z), .2, 'acier_poli')
tuyau('Bras_doigt', [(PI_.translation.x,5.4,PI_.translation.z), (10,6,128.5), (7,5.5,128)], .7, 'fer_noir', n=8)
tour('Moyeu_ech', arrondir([(0,0), (2.4,0), (2.4,.9), (1.2,1.5), (0,1.6)], .2), repere(RE+V3((0,-.3,0)), -UY), 'laiton', 16); couronne_vis(repere(RE+V3((0,-1.55,0)), -UY), 1.6, 5, .24)
tour('Anneau_mois', [(9.0,0), (8.9,.18), (8.3,.18), (8.2,0)], repere(RE+V3((0,-.18,0)), -UY), 'email_blanc', 56)
for k in range(12):
    a = rad(30*k); barre('Mois', RE+V3((8.2*math.cos(a), -.36, 8.2*math.sin(a))), RE+V3((9.0*math.cos(a), -.36, 9.0*math.sin(a))), .1, 'encre', n=4)
rg = np.random.default_rng(417)
for k in range(30):
    a = rad(k*360/30+rg.uniform(-2,2)); r = 9.4 if k % 3 else 7.9; p = RE+V3((r*math.cos(a), -.2, r*math.sin(a)))
    barre('Goupille', p, p+V3((0,-1.5-rg.uniform(0,.5),0)), .18, 'acier', n=4); perle(p+V3((0,-1.6,0)), .42, 'email_blanc' if k % 7 else 'encre_rouge')
pg = RE+V3((0,-.6,9.4)); plaque_id(RE+V3((0,-.22,-6.6)), -UY, [('0417', 1.5)], 5.4, 2.3, 'fer_blanc')
tuyau('Bras_roue', [RE+V3((0,1.2,0)), (15,6,136), (7,6.5,134)], .9, 'laiton_mat', n=6)
# marteau et timbre
mart = pivot('marteau', (31,3,148.5), None, None)
with pris(mart):
    tuyau('Manche_marteau', [(31,3,148.5), (28,2.2,152.5), (25.4,1.6,152.2)], .34, 'acier', n=6)
    tour('Tete_marteau', arrondir([(0,-1.1), (.85,-1.1), (.85,1.1), (0,1.1)], .2), repere((25,1.6,151.8), (.3,0,1)), 'laiton', 10)
    boite('Came_marteau', (30.7,3,147.4), (1.2,.8,2.6), 'acier', .2)
barre('Axe_marteau', (31,1.8,148.5), (31,5.4,148.5), .45, 'acier_poli'); tuyau('Potence', [(31,5.2,148.5), (28,7,143), (22.5,4.7,138.5)], .6, 'laiton_mat', n=7)
T = V3((22.6,3,157.6))
tour('Timbre', arrondir([(4.6,0), (4.4,.9), (3.5,2.6), (2.2,3.6), (.7,4.0), (0,4.0)], .15), Matrix.Translation(T+V3((0,0,-2.2))), 'laiton', 24); tour('Timbre_int', [(4.55,0), (3.2,2.3), (0,3.4)][::-1], Matrix.Translation(T+V3((0,0,-2.2))), 'laiton_mat', 24)
tuyau('Tige_timbre', [(22.6,6,139.5), (23.5,7.6,150), (22.6,5,164), (22.6,3,162.6), (22.6,3,159)], .46, 'acier_poli', n=7); perle((22.6,3,163.4), .9, 'laiton')
# tube pneumatique : de la roue vers le dos puis le col
conduite([(24,6,130), (21,10,122), (12,10,119), (5,10.4,117.5)], 1.05, 'cuivre'); collier((24,6,130), (-.3,.4,-.8), 1.05)
tour('Boite_tube', arrondir([(0,0), (2.0,0), (2.0,3.6), (1.2,4.4), (0,4.4)], .25), repere((24.8,5.2,128.4), (-.2,.2,1)), 'laiton_mat', 14)

# ====================== 7. buste de porcelaine (glisse de 8 cm sur ses guides) ======================
buste = pivot('buste', (0,0,146), None, None)
def coque(nom, prof, a0, a1, mat, ep=.7, n=30, plis=0, amp=0.):
    P = np.array(prof, float); A = np.linspace(rad(a0), rad(a1), n+1); V = []; k = len(P)
    for couche in (0, 1):
        for r, z in P:
            rr = r-couche*ep+(amp*np.abs(np.sin((A-rad(-90))*plis/2)) if plis else 0*A)
            for i, a in enumerate(A): V.append((rr[i]*math.cos(a), rr[i]*.8*math.sin(a), z))
    w = n+1; F = []
    for c in (0,1):
        for j in range(k-1):
            for i in range(n):
                q = [c*k*w+j*w+i, c*k*w+j*w+i+1, c*k*w+(j+1)*w+i+1, c*k*w+(j+1)*w+i]; F.append(q if c == 0 else q[::-1])
    for i in range(n):
        for j, rv in ((0, True), (k-1, False)):
            q = [j*w+i, j*w+i+1, k*w+j*w+i+1, k*w+j*w+i]; F.append(q[::-1] if rv else q)
    for j in range(k-1):
        for i, rv in ((0, False), (n, True)):
            q = [j*w+i, (j+1)*w+i, k*w+(j+1)*w+i, k*w+j*w+i]; F.append(q[::-1] if rv else q)
    return maillage(nom, np.array(V), F, mat, lisse=45.)
def liser(prof, a, mat='laiton', r=.36, dr=.1): return tuyau('Lisere', [(( p+dr)*math.cos(rad(a)), (p+dr)*.8*math.sin(rad(a)), z) for p, z in prof], r, mat, n=4)
with pris(buste):
    # basques : petales de porcelaine qui couvrent le dos de la cage du mouvement
    BASQ = [(15.4,128.5), (13.0,133), (11.2,139), (10.8,147)]
    coque('Basque', BASQ, -18, 198, 'porcelaine', plis=14, amp=.55, n=42)
    for a in (-18, 198): liser(BASQ, a, r=.45)
    tuyau('Ourlet_basque', [(15.5*math.cos(rad(a)), 15.5*.8*math.sin(rad(a)), 128.5) for a in np.linspace(-18,198,24)], .42, 'laiton', lisse=False, n=6)
    for a in range(-6, 200, 24): perle((15.6*math.cos(rad(a)), 15.6*.8*math.sin(rad(a)), 127.6), .75, 'porcelaine' if a != 90 else 'laiton')
    # corsage : ouvert en amande sur le devant
    CORS = [(10.8,146.6), (10.0,149), (10.4,153), (11.8,157.5), (12.6,161.5), (11.6,164.5), (8,167), (3.6,168.6)]
    coque('Corsage', CORS, -62, 242, 'porcelaine', n=29, plis=20, amp=.22)
    for a in (-62, 242): liser(CORS, a, r=.42)
    plaque('Plastron', [[(-4.2,0), (0,-3.4), (4.2,0), (5.6,11), (3,18.4), (0,19.6), (-3,18.4), (-5.6,11)], cercle(0,9.5,3.7)], .5, base3((0,-8.3,147), UX, -UY), 'porcelaine', .2)
    tuyau('Filet_plastron', [(x,-8.65,147+z) for x, z in ((0,-3.4), (4.2,0), (5.6,11), (3,18.4), (0,19.6), (-3,18.4), (-5.6,11), (-4.2,0), (0,-3.4))], .3, 'laiton', lisse=False, n=5)
    for r in (3.75,): tuyau('Lunette_plastron', [(r*math.cos(t), -8.75, 156.5+r*math.sin(t)) for t in np.linspace(0, 2*np.pi, 25)], .45, 'laiton', lisse=False, n=6, bouts=False)
    tour('Email_bleu', [(3.85,0), (0,.15)], repere((0,-8.0,156.5), -UY), 'email_bleu', 24)
    roue('Balancier_coeur', .1, 56, .3, XZ(0,-8.35,156.5), 'laiton', .12, trou=.4, bras=5)
    Pc, pc = engrener(XZ(0,-8.35,156.5), .1, 56, 14, rad(-90)); roue('Pignon_coeur', .1, 14, .4, Pc@Matrix.Rotation(pc, 4, 'Z'), 'acier', -.48)
    for p in ((0,156.5), (0,153.0)): barre('Arbre_coeur', (p[0],-7.9,p[1]), (p[0],-8.8,p[1]), .3, 'acier_poli')
    for s in (-1,1):
        for z in (149.5, 163): vis((s*3.6,-8.6,z), -UY, .3, 'laiton', 'fendue', rondelle=False)
    boite('Traverse_buste', (0,1,165.5), (27,4.6,2.4), 'laiton_mat', .8)
    for x in (-5.4,5.4):
        tour('Coulisseau', arrondir([(1.0,0), (1.8,0), (1.8,4), (1.0,4)], .2), Matrix.Translation((x,5.6,151)), 'bronze', 12); graisseur((x,7.0,153), UY, .45)
    # volet de cle dans le dos, a 1,4 m
    tour('Rosace_cle', arrondir([(0,0), (3.4,0), (3.4,.7), (2.6,1.1), (0,1.1)], .2), repere((0,8.5,141), UY), 'laiton_mat', 20)
    plaque('Platine_remontoir', [[(-4.6,-8.6), (0,-10.4), (4.6,-8.6), (4.4,1.2), (0,2.6), (-4.4,1.2)]], .6, base3((0,9.7,141), UX, -UY), 'fer_noir', .12)
    R0 = XZ(0,10.55,136.8); roue('Roue_remontoir', .1, 72, .5, R0, 'laiton', trou=.5, bras=5)
    PK, pk = engrener(R0, .1, 72, 12, rad(90)); roue('Pignon_cle', .1, 12, .9, PK@Matrix.Rotation(pk, 4, 'Z'), 'acier')
    for z in (136.8, 141): barre('Axe_remontoir', (0,9.4,z), (0,11.2,z), .34, 'acier_poli')
    boite('Carre_cle', (0,11.7,141), (.9,1.2,.9), 'acier', .12)
    for x, z in ((-3.8,134), (3.8,134), (-3.6,141.4), (3.6,141.4)): vis((x,10.0,z), UY, .36, 'laiton', 'fendue', rondelle=False)
    plaque('Volet_cle', [cercle(0,0,3.5), cercle(0,-.5,.5)], .4, base3((0,11.6,146.6), UX, (0,1,-.55)), 'laiton', .1); barre('Charniere', (-2,9.6,144.2), (2,9.6,144.2), .4, 'laiton')
    plaque_id((-8.0,8.3,136), (-.45,.9,0), [('FONDERIE', .8), ('DP 031', .8)], 6.4, 2.6)
    anneau('Gorge', 2.2, 4.4, 167.6, 169.2, 'laiton', 24)
    # cou : colonne et annelures
    barre('Cou', (0,1,168), (0,2,181), 1.5, 'porcelaine', n=16)
    for z in (171, 173.2, 175.4): tour('Anneau_cou', [(1.5,0), (2.2,.3), (2.2,.8), (1.5,1.1)], Matrix.Translation((0,1+(z-168)/13,z)), 'laiton', 18)
    for x in (-2.4,2.4): barre('Tringle_cou', (x,2.4,167), (x*.8,3.4,181), .28, 'acier_poli', n=6)
    # fraise en eventail : lames de laiton a perles de porcelaine
    for k, a in enumerate(range(-6, 190, 16)):
        c, s = math.cos(rad(a)), math.sin(rad(a)); L = 14.5+9.5*max(0, math.sin(rad(a)))**1.5
        if k == 10: L *= .62
        p0 = V3((c*3.4, 4.6, 168.4+s*1.2)); d = V3((c, .16, s*.95+.1)).normalized(); side = d.cross(UY).normalized()
        plaque('Lame_fraise', [[(0,-.55), (L*.72,-1.35), (L*.94,-.8), (L,0), (L*.94,.8), (L*.72,1.35), (0,.55)], cercle(L*.72,0,.65,8), [(L*.2,-.28), (L*.55,-.62), (L*.55,.62), (L*.2,.28)]], .28, base3(p0, d, side.cross(d)), 'laiton' if k != 3 else 'cuivre', .08)
        if k != 10: perle(p0+d*(L+.4), .85)
        vis(p0+d*2+V3((0,-.08,0)), -UY, .25, 'acier', 'fendue', rondelle=False)
    tuyau('Arc_fraise', [(9*math.cos(rad(a)), 5.4, 168.5+9*math.sin(rad(a))) for a in np.linspace(-6,186,17)], .34, 'laiton_mat', n=4)

# ====================== 8. tete-cadran ======================
tete = pivot('tete', (0,2,181), buste, None)
TC = V3((0,0,186))
def FT(y, dz=0, dx=0): return base3((TC.x+dx, y, TC.z+dz), UX, -UY)
with pris(tete):
    tour('Boite_cadran', arrondir([(0,-4.4), (5.4,-3.9), (8.8,-2.4), (10.0,0), (10.0,1.6), (0,1.6)], .25), FT(0), 'porcelaine', 40)
    tour('Lunette', arrondir([(10.3,.9), (11.0,1.4), (11.0,2.7), (10.2,3.3), (9.4,2.8), (9.3,1.6)], .12), FT(0), 'laiton', 48)
    tour('Email', [(9.4,2.0), (0,2.0)], FT(0), 'email_blanc', 48)
    tour('Tour_heures', [(9.4,2.03), (7.1,2.03)], FT(0), 'peinture_noire', 48)
    for k in range(12):
        a = rad(30*k); c_, s_ = math.cos(a), math.sin(a); L_ = 1.9 if k % 3 == 0 else 1.4
        pave('Index', (L_, .75 if k % 3 == 0 else .42, .16), 'laiton', FT(-2.1, 8.25*s_, 8.25*c_)@Matrix.Rotation(a, 4, 'Z'))
    for k, t_ in ((3,'3'), (6,'6'), (9,'9'), (12,'12')):
        a = rad(90-30*k); texte(t_, FT(-2.03, 5.3*math.sin(a), 5.3*math.cos(a)), 2.7, ep=.05)
    def aig(nom, L, w, y, ang):
        o = plaque(nom, [[(-w*.6,-2.2), (w*.6,-2.2), (w*.35,0), (w*.5,L*.6), (w*1.5,L*.72), (0,L), (-w*1.5,L*.72), (-w*.5,L*.6), (-w*.35,0)], cercle(0,L*.73,w*.55)], .16, FT(y)@Matrix.Rotation(rad(ang), 4, 'Z'), 'email_bleu', .03); return o
    rotor(aig('Aiguille_heures', 5.0, .8, -2.55, 58), -1/43200); rotor(aig('Aiguille_minutes', 7.8, .6, -2.95, -55), -1/3600)
    tour('Canon', arrondir([(0,0), (.95,0), (.95,1.0), (.45,1.5), (0,1.55)], .1), FT(-1.8), 'laiton', 10)
    for a, r in ((200,1.6), (255,2.4), (305,1.9), (20,2.0), (130,1.4)):
        tuyau('Craquelure', [(x*math.cos(rad(a+d))*1, -2.0, TC.z+x*math.sin(rad(a+d))) for x, d in ((1.0,0), (1.0+r*.6,9), (1.0+r*1.1,4), (1.0+r*1.7,13))], .05, 'toile', lisse=False, n=3)
    couronne_vis(FT(-2.5), 10.45, 8, .26, .7, 'acier', 'fendue', rad(22))
    # couronne : epi a perles, trois aiguillons inegaux
    for x, h, inc in ((0,3.8,0), (-4.6,3.2,-.35), (4.4,2.4,.4)):
        base_ = V3((x, .2, TC.z+9.7-abs(x)*.2)); bout = base_+V3((inc*h, 0, h))
        barre('Aiguillon', base_, bout, .32, 'laiton', n=7); perle(bout+V3((0,0,.6)), .95 if x == 0 else .7, 'porcelaine' if x >= 0 else 'verre_ambre')
        tour('Bague_aig', [(.7,0), (.7,.8), (0,.8)], repere(base_, bout-base_), 'laiton_mat', 10)
    for s in (-1,1):
        barre('Moyeu_visiere', (s*10.4,.1,TC.z), (s*12.6,.1,TC.z), 1.25, 'laiton', n=14); vis((s*12.6,.1,TC.z), UX*s, .55, 'acier', 'fendue')
    boite('Moteur_visiere', (0,3.6,TC.z-6.5), (5,3,3.6), 'fer_noir', .7); barre('Rotor_visiere', (-3.4,3.6,TC.z-6.5), (3.4,3.6,TC.z-6.5), 1.0, 'cuivre', n=12)
    for s in (-1,1): tuyau('Fil_visiere', [(s*3.2,3.6,TC.z-6.5), (s*8,4.5,TC.z-4), (s*11.4,.8,TC.z-.6)], .18, 'acier', n=4)
    tuyau('Gaine_visiere', [(0,4.4,TC.z-7.6), (2.6,5.6,178), (2.2,4.6,171), (3,6,166)], .36, 'toile', n=6)
vis_p = pivot('visiere', (0,.1,TC.z), tete, None)
with pris(vis_p):
    def bord(u): return 7.6-1.1*math.sin(math.pi*u)**8+.55*abs(math.sin(5*math.pi*u))   # z du bord, feston
    U = np.linspace(0, 1, 31); X = -10.2+20.4*U; V = []; m = 5
    for u, x in zip(U, X):
        zb = min(bord(u), 9.0); zh = math.sqrt(max(11.5**2-x*x, zb*zb+.3))
        for j in range(m):
            f = j/(m-1); z = zb+(zh-zb)*f; y = -4.3-.9*math.sin(math.pi*min(1, f*.8+.2))*(1-(x/10.6)**2)+3.6*max(0, f-.6)/.4+2.6*(x/10.4)**4
            V.append((x, y, TC.z+z))
    n = len(U); V += [(x, y+.3, z) for x, y, z in V]; F = []
    for c, o_ in ((0,0), (1,n*m)):
        for i in range(n-1):
            for j in range(m-1): q = [o_+i*m+j, o_+(i+1)*m+j, o_+(i+1)*m+j+1, o_+i*m+j+1]; F.append(q if c == 0 else q[::-1])
    for i in range(n-1):
        for j in (0, m-1): q = [i*m+j, n*m+i*m+j, n*m+(i+1)*m+j, (i+1)*m+j]; F.append(q if j == 0 else q[::-1])
    maillage('Visiere', V, F, 'laiton', lisse=50.)
    tuyau('Bord_visiere', [V[i*m] for i in range(n)], .36, 'laiton_mat', lisse=False, n=5)
    for i in (3, 9, 15, 21, 27): p = V3(V[i*m]); perle(p+V3((0,-.1,-.6)), .5)
    for s_ in (-1,1):
        k = 0 if s_ < 0 else n-1
        tuyau('Branche_visiere', [(s_*11.5,.1,TC.z), (s_*11.2,-1.2,TC.z+3), V[k*m+1]], .5, 'laiton', n=6)

# ====================== 9. bras de porcelaine a armature de laiton ======================
def segment(p, q, r0, r1, bague=True):
    p, q = V3(p), V3(q); d = q-p; L = d.length; F = repere(p, d)
    tour('Porcelaine_bras', arrondir([(0,L*.14), (r0*.75,L*.14), (r0,L*.24), (r0*.95,L*.4), (r1,L*.74), (r1*1.05,L*.83), (r1*.7,L*.87), (0,L*.87)], .2), F, 'porcelaine', 10)
    for z, r in ((.14, r0*.85), (.855, r1*.9)): tour('Virole', [(r*.6,L*z-.55), (r*1.08,L*z-.45), (r*1.08,L*z+.45), (r*.6,L*z+.55)], F, 'laiton', 10)
    n = d.orthogonal().normalized()
    barre('Armature', p, q, min(r0,r1)*.34, 'acier', n=6)
    tuyau('Cable_bras', [p+n*(r0*1.0), p+d*.14+n*(r0*1.15), p+d*.5+n*(r0*1.2), p+d*.87+n*(r1*1.15), q+n*r1*.8], .17, 'acier_poli', n=4)
def rotule(p, ax, r):
    tour('Rotule', [(0,-r*1.15), (r*.7,-r*1.15), (r,-r*.8), (r*.82,-r*.6), (r*.82,r*.6), (r,r*.8), (r*.7,r*1.15), (0,r*1.15)], repere(p, ax), 'laiton', 12); vis(V3(p)-V3(ax).normalized()*r*1.2, -V3(ax).normalized(), r*.25, 'acier', 'fendue')
TIPS = []
def main_(W, av, haut, pouce, plis):
    """main de porcelaine : paume, trois doigts a trois phalanges et un pouce"""
    W = V3(W); av = V3(av).normalized(); haut = V3(haut); haut = (haut-av*haut.dot(av)).normalized(); lat = av.cross(haut).normalized()
    plaque('Paume', [[(0,-1.0), (2.6,-1.9), (3.9,-1.7), (3.9,1.7), (2.6,1.9), (0,1.0)]], 1.1, base3(W, av, haut), 'porcelaine', .35)
    barre('Dos_main', W+haut*.6, W+av*3.4+haut*.7, .3, 'laiton', n=6); vis(W+av*1.8+haut*.75, haut, .34, 'laiton', 'fendue')
    for i, off in enumerate((-1.2, 0, 1.2)):
        p = W+av*3.9+lat*off; d = av.copy()
        for j, (L, r) in enumerate(((2.3,.5), (1.9,.43), (1.6,.36))):
            ang = plis[i]*(j+1); d = (av*math.cos(rad(ang))-haut*math.sin(rad(ang))).normalized(); q = p+d*L
            barre('Phalange', p+d*.12, q-d*.12, r, 'porcelaine', n=6); perle(p, r*.95, 'laiton'); p = q
        perle(p-d*.1, .3, 'laiton')
        if i == 1: TIPS.append(p.copy())
    p = W+av*1.4+lat*1.7*pouce; q = p+(av*.8+lat*.55*pouce-haut*.3).normalized()*2.3; s = q+(av*.95-haut*.4).normalized()*1.9
    perle(p, .62, 'laiton'); barre('Pouce', p, q, .55, 'porcelaine', n=8); perle(q, .5, 'laiton'); barre('Pouce', q, s, .44, 'porcelaine', n=8)
    tour('Poignet', [(1.2,-.9), (1.45,-.5), (1.45,.3), (1.1,.6)], repere(W, av), 'laiton', 14)
def bras(cote, S, E, W):
    s = pivot('epaule_'+cote, S, buste, None); c = pivot('coude_'+cote, E, s, None); p = pivot('poignet_'+cote, W, c, None); S, E, W = V3(S), V3(E), V3(W)
    with pris(s): rotule(S, UX, 2.3); segment(S, E, 2.25, 1.7)
    with pris(c): rotule(E, UX, 1.75); segment(E, W, 1.75, 1.15)
    return s, c, p
# epaulieres : petits domes
with pris(buste):
    for s in (-1,1):
        barre('Arbre_epaule', (s*9,1,162), (s*14.6,1,162), 1.0, 'acier')
        boite('Palier_epaule', (s*11.6,1,163), (3,4,4.4), 'laiton_mat', 1.0)
SD, ED, WD = (-15.4,1,161.5), (-20,-3.5,139.5), (-13.5,-23,143)
SG, EG, WG = (15.4,1,161.5), (25,-1.5,145), (21.5,-12,157)
bd = bras('d', SD, ED, WD); bg = bras('g', SG, EG, WG)
av_d = V3((.34,-.94,.05)).normalized()
with pris(bd[2]):
    main_(WD, av_d, (-.6,0,.8), 1, (24, 30, 38))
    # la traite : plaque de fer-blanc emboutie, tenue du bout des doigts
    F = base3((0,0,0), (.94,.34,0), (0,-.55,.83)); TR = TIPS[0]-F.to_3x3()@V3((-1.2,3.7,0)); F = Matrix.Translation(TR)@F
    plaque('Traite', [rectangle(12.5,9,.8), cercle(-4.9,3.1,.45)], .22, F, 'fer_blanc', .05)
    plaque('Cadre_traite', [rectangle(11.6,8.1,.6), rectangle(10.8,7.3,.4)], .18, F@Matrix.Translation((0,0,.16)), 'laiton_mat', .04)
    for i, (t, h) in enumerate((('TRAITE 0417', 1.5), ('ÉCHUE', 1.2), ('PAYEZ OU REVENEZ', .95))):
        texte(t, F@Matrix.Translation((0, 2.2-i*2.1, .11)), h, 'encre_rouge' if i == 2 else 'encre')
    tour('Sceau', arrondir([(0,0), (1.0,0), (.9,.35), (0,.45)], .1), F@Matrix.Translation((4.1,-2.9,.12)), 'cuivre', 12)
with pris(bg[2]):
    main_(WG, (.02,.1,-1), (.1,-1,0), -1, (8, 20, 26)) if False else main_(WG, (.18,.55,-.8), (.1,-.8,-.55), -1, (6, 16, 28))

# ====================== 10. souffle d'amortissement, prises, ancres ======================
for i in range(5): tour('Pli_souffle', [(0,0), (2.6,0), (3.2,.5), (2.6,1.0), (0,1.0)], Matrix.Translation((-13,6,121.4+i*1.05)), 'toile', 16)
tour('Fond_souffle', arrondir([(0,0), (3.3,0), (3.3,1.2), (0,1.2)], .2), Matrix.Translation((-13,6,120.3)), 'laiton', 16)
tour('Chapeau_souffle', arrondir([(0,0), (3.3,0), (3.3,1.0), (1.2,1.8), (.5,3.2), (0,3.2)], .2), Matrix.Translation((-13,6,126.6)), 'laiton', 16)
barre('Console_souffle', (-13,6,120.8), (-6,6,120), .9, 'fer_noir'); tuyau('Biel_souffle', [(-13,6,129.6), (-11,3,132), (-7.5,1,132)], .3, 'acier', n=5)
vapeur((-13,6,129.8), (0,0,1), debit=.08, taille=.03, vitesse=.25, rythme=.5)
ancre('regard', (0,-3.4,TC.z), (0,-1,0), parent=tete)
ancre('main', V3(WD)+av_d*4, (0,-1,0), parent=bd[2], cote='droite')
ancre('main', (22.2,-9.5,153), (0,-1,0), parent=bg[2], cote='gauche')
ancre('prise_courant', (20.5,-7,19), (0,-1,0))
ancre('interaction', (0,13,141), (0,1,0), parent=buste, action='remonter')
ancre('interaction', (0,-36,60), (0,-1,0), action='parler')

# ====================== 11. cycles ======================
def bras_pose(b, se=(0,0,0), co=(0,0,0), po=(0,0,0)):
    for p, r in zip(b, (se, co, po)): tourner(p, *r)
lis = lambda t, a, b: float(lisse01(a, b, t))
env = lambda t, a, b, c, d: lis(t, a, b)-lis(t, c, d)
def repos(t):
    placer(buste, dz=-.5*(.5-.5*math.cos(2*math.pi*t)))
    tourner(tete, z=7*env(t,.18,.3,.55,.68), x=-2*env(t,.18,.3,.55,.68))
    tourner(vis_p, x=24*env(t,.72,.76,.78,.84))
    bras_pose(bd, se=(1.2*onde(t),0,0), co=(1.5*onde(t,1,.2),0,0))
    bras_pose(bg, co=(2*onde(t,1,.45),0,0), po=(9*env(t,.34,.38,.4,.44)+9*env(t,.46,.5,.52,.56),0,0))
    tourner(mart)
    for g in galets+renvoi: tourner(g)
def marche(t):
    placer(buste)
    for g in galets: tourner(g, x=720*t)
    for i, g in enumerate(renvoi): tourner(g, y=(720 if i % 2 == 0 else -720)*t)
    tourner(tete, x=4); tourner(vis_p, x=20); tourner(mart)
    bras_pose(bd, co=(-24,0,22)); bras_pose(bg, co=(10,0,-16))
def parle(t):
    sal = env(t,.04,.2,.3,.46); dire = env(t,.34,.46,.9,.98)
    placer(buste, dz=-8*sal-.6*dire*abs(onde(t,8)))
    tourner(vis_p, x=-12*dire+22*env(t,.14,.2,.24,.3)+5*dire*abs(onde(t,6)))
    tourner(tete, z=9*dire*onde(t,2,.1), x=5*sal-3*dire)
    bras_pose(bd, se=(-14*dire,0,0), co=(-12*dire+3*dire*onde(t,4),0,0), po=(14*dire,0,0))
    bras_pose(bg, se=(0,-8*sal,0), co=(-8*dire*abs(onde(t,3)),0,0), po=(14*dire*onde(t,4),0,0))
    tourner(mart, y=-20*(env(t,.66,.71,.715,.73)+env(t,.76,.81,.815,.83)))
    for g in galets+renvoi: tourner(g)
def peur(t):
    k = .9+.1*onde(t,6)
    placer(buste, dz=-4*k)
    tourner(vis_p, x=30*k); tourner(tete, z=1.5*onde(t,9), x=6)
    bras_pose(bd, se=(10*k,-4,0), co=(-55*k,0,8), po=(-10,0,0))
    bras_pose(bg, se=(6*k,6,0), co=(14*k+1.5*onde(t,11),0,-12), po=(20,0,0))
    tourner(mart)
    for g in galets+renvoi: tourner(g)
cycle('repos', 6, repos); cycle('marche', 2.5, marche, avance=2*2*math.pi*.04); cycle('parle', 8, parle); cycle('peur', 4, peur)
for o_ in bpy.data.objects:
    if o_.type == 'FONT': o_.data.resolution_u = 1
exporter(dict(titre='Dame-pendule', resume="Dame-pendule de la Verrière : elle tient l'échéancier et sonne les dates.", fiche='docs/bestiaire/noblesse-de-la-verriere/dames-pendules.md', metier='tenir les échéances'), taille=(0, 0, 198), tolerer=('Ampoule', 'Filament'))
