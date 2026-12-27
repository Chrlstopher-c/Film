"""Réparateur de fuites, « le collier » (BES-RAMP-FUIT). Deux colliers enfilés sur une veine, une colonne en V renversé dont les deux
jambes engrènent au sommet, une vis coulissante qui les écarte, et sur le collier arrière un long cou de porcelaine portant une tête
à couronne de bilames. Le tronçon de veine sur ses berceaux fait partie de la pièce (il défile sous lui pendant la marche).
Individu : Ursule, tampon rapiécé d'une bâche de fête rouge fané."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
demarrer('reparateur', 'creature')
rad = math.radians; ZC = 22.; RT = 7.            # axe et rayon de la veine (Ø 140)
YF, YR, YL = -10.5, 13., 9.5                     # collier de marche, collier d'obturation, chape arrière de la colonne
ZL = ZC+10.5; LJ = 16.; EA = 1.6; D0 = YL-YF; S = 12.

# ================= petites formes
def nappe(nom, G, mat, ferme=False, lisse=40.):
    G = np.array([[tuple(p) for p in l] for l in G]); a, b = G.shape[:2]
    F = [[i*b+j, i*b+(j+1) % b, (i+1)*b+(j+1) % b, (i+1)*b+j] for i in range(a-1) for j in range(b if ferme else b-1)]
    return maillage(nom, G.reshape(-1, 3), np.array(F), mat, lisse=lisse)
def cyl(r, a, y): return V3((r*math.cos(rad(a)), y, ZC+r*math.sin(rad(a))))    # a : 0 = +X, 90 = dessus
def rad_n(a): return V3((math.cos(rad(a)), 0, math.sin(rad(a))))
def coque(nom, y0, y1, r0, r1, a0, a1, mat, n=18):
    """coquille épaisse autour de l'axe de la veine"""
    A = np.linspace(a0, a1, n); V = [tuple(cyl(r, a, y)) for a in A for r, y in ((r1,y0), (r1,y1), (r0,y1), (r0,y0))]
    F = [[i*4+j, i*4+(j+1) % 4, (i+1)*4+(j+1) % 4, (i+1)*4+j] for i in range(n-1) for j in range(4)] + [[3,2,1,0], [4*n-4, 4*n-3, 4*n-2, 4*n-1]]
    maillage(nom, V, F, mat, lisse=35.)
def arc_riv(y, r, angles, t=.28, mat='bronze'): rivets([cyl(r, a, y) for a in angles], [rad_n(a) for a in angles], t, mat)
def helice(a, b, ra, r, tours, mat='acier', k=8, n=4):
    a, b = V3(a), V3(b); F = repere(a, b-a); L = (b-a).length
    return tuyau('Spire', [F@V3((ra*math.cos(t), ra*math.sin(t), L*t/(2*math.pi*tours))) for t in np.linspace(0, 2*math.pi*tours, int(tours*k)+1)], r, mat, False, None, n, False)
def fil(pts, r, mat='acier', n=5, lisse=False): return tuyau('Fil', pts, r, mat, lisse, None, n, False)
def disque(nom, p, d, r, ep, mat, n=20, b=.15): return tour(nom, [(0,0), (r-b,0), (r,b), (r,ep-b), (r-b,ep), (0,ep)], repere(p, d), mat, n)
def tube(nom, a, b, r, mat, n=10): a, b = V3(a), V3(b); return barre(nom, a, b, r, mat, .08, n)

import meca
_vis0 = meca.vis
def vis(p, n, r=.3, mat='acier', tete='carree', rondelle=False): _vis0(p, n, r, mat, tete, rondelle or r >= .55)
meca.vis = vis
def roue(nom, m, z, ep, Mx, mat, tours=0., trou=0., bras=0, moyeu=0., jante=0.):
    """roue allégée à quatre points par dent, ajourée à bras, inscrite au registre des engrenages"""
    rp = m*z/2; p_ = 2*math.pi/z; rr = rp-1.16*m; ri = trou or rp*.2; n = 4*z; rj = (jante or rr-2.*m) if bras else ri
    V = [(q*math.cos(a), q*math.sin(a), h) for h in (ep/2, -ep/2) for i in range(z) for q, a in zip((rr, rp+m, rp+m, rr), p_*(i+np.array((-.3,-.13,.13,.3))))]; G = []
    for i in range(z): b = 4*i; G += [(b, b+1, b+2, b+3)]+[(b+k, n+b+k, n+b+(k+1) % 4, b+(k+1) % 4) for k in range(3)]+[(b+3, n+b+3, n+(b+4) % n, (b+4) % n)]
    K = 18 if z > 20 else 12
    for side, h in enumerate((ep/2, -ep/2)):
        c = len(V); V += [(q*math.cos(2*math.pi*j/K), q*math.sin(2*math.pi*j/K), h) for q in (rr+.004, rj) for j in range(K)]
        for j in range(K): f = (c+j, c+K+j, c+K+(j+1) % K, c+(j+1) % K); G.append(f[::-1] if not side else f)
    c = len(V); V += [(rj*math.cos(2*math.pi*j/K), rj*math.sin(2*math.pi*j/K), h) for h in (ep/2, -ep/2) for j in range(K)]; G += [(c+j, c+K+j, c+K+(j+1) % K, c+(j+1) % K) for j in range(K)]
    for j in range(bras):
        a = 2*math.pi*j/bras; u = V3((math.cos(a), math.sin(a), 0)); w = V3((-u.y, u.x, 0)); c = len(V)
        V += [tuple(u*q+w*e*s_+UZ*h) for h in (ep*.45, -ep*.45) for q, e in ((ri*.9, rp*.08), (rj*1.04, rp*.06)) for s_ in (1,-1)]; G += [(c, c+1, c+3, c+2), (c+4, c+6, c+7, c+5), (c, c+2, c+6, c+4), (c+1, c+5, c+7, c+3)]
    o = maillage(nom, V, G, mat, lisse=35.); o.matrix_world = Mx; ENGRENAGES.append(dict(o=o, m=m, z=z, ep=ep, tours=tours, M=Mx.copy()))
    if bras: tour('Moyeu_roue', [(0,-ep*.75), (moyeu or rp*.22,-ep*.65), (moyeu or rp*.22,ep*.75), (0,ep*.85)], Mx, 'bronze', 10)
    return rotor(o, tours) if tours else o

# ================= la veine et ses berceaux
veine = pivot('veine', (0,0,ZC))     # seules les frettes défilent : elles sortent d'un manchon et entrent sous l'autre
tour('Veine', [(RT-.6,0), (RT,0), (RT,68), (RT-.6,68), (RT-.6,0)], repere((0,-31,ZC), UY), 'fonte', 36)
disque('Ame', (0,-30.5,ZC), UY, RT-.4, 67, 'trou', 24)
for y0_, y1_ in ((-31, -23), (23, 37)):                           # manchons boulonnés, brides aux deux bouts
    tour('Manchon', [(RT-.2,0), (RT+.45,0), (RT+.45,y1_-y0_), (RT-.2,y1_-y0_)], repere((0,y0_,ZC), UY), 'tole', 28)
    for y in (y0_, y1_-1.3):
        tour('Levre', [(RT-.2,0), (RT+1.,0), (RT+1.,1.3), (RT-.2,1.3)], repere((0,y,ZC), UY), 'fonte', 28)
        for a in range(20, 360, 60): vis(cyl(RT+1., a, y+.65), rad_n(a), .38, 'acier')
with pris(veine):
    for y in (-25, -13, -1, 11, 23):                             # frettes au pas de la marche (12 cm)
        tour('Frette', [(RT-.1,0), (RT+.28,.2), (RT+.28,1.3), (RT-.1,1.5)], repere((0,y,ZC), UY), 'tole', 24)
        arc_riv(y+.75, RT+.27, (20, 75, 130, 200, 255, 320), .22, 'bronze')
# la fuite : lèvre de rouille et coulure de calcaire sous le collier
for a0, y0_, n_ in ((28, 20.3, 9), (-52, 19.6, 6), (108, -19., 5)):     # coulures déchiquetées
    for i in range(n_):
        l = 1.1+1.6*abs(math.sin(i*2.7+a0)); a = a0+i*2.3
        coque('Coulure', y0_+.3*math.sin(i*5.1), y0_+l, RT-.1, RT+.04+.004*i, a, a+2.6, 'tole_rouillee' if i % 3 else 'cendre', 3)
for y in (-27.5, 30):                                            # berceaux : collier de supportage, un pied, deux jambes de force
    coque('Selle', y-1.4, y+1.4, RT-.05, RT+.95, 180, 360, 'fer_noir', 16)
    coque('Sangle', y-1, y+1, RT-.05, RT+.95, -3, 183, 'fer_noir', 16)
    for a in (0, 180):
        boite('Oreille_sangle', (0,0,0), (1.6,2.8,1.3), 'fer_noir', .2, Matrix.Translation(cyl(RT+1.2, a, y)))
        vis(cyl(RT+1.2, a, y)+UZ*.65, UZ, .45, 'bronze')
    tube('Pied_berceau', (0,y,.8), (0,y,ZC-RT-.5), 1.15, 'fonte', 12); disque('Bague_pied', (0,y,6.), UZ, 1.6, 1.2, 'bronze', 8)
    for x in (-1, 1):
        tube('Jambe_force', (x*5.6,y,.8), (x*5.4,y,ZC-5.3), .55, 'fonte', 8); vis((x*5.6,y,1.), UZ, .55, 'acier')
    boite('Semelle', (0,y,.5), (14,4.2,1.), 'fer_noir', .25)

# ================= le corps
corps = pivot('corps', (0,0,ZC))
avant = pivot('collier_marche', (0,YF,ZC), corps); arriere = pivot('collier_arriere', (0,YR,ZC), corps)

# ---- collier d'obturation (arrière) : deux demi-coques d'acier, charnière à gauche, deux vis à droite
machoire = pivot('machoire', (-9.6,YR,ZC), arriere)
def demi(a0, a1, haut):
    coque('Coque', YR-6, YR+6, 8.55, 9.15, a0, a1, 'acier' if haut else 'tole', 20)
    for y in (YR-6, YR+4.9): coque('Nervure', y, y+1.1, 9.0, 9.85, a0, a1, 'fer_noir', 20)
    coque('Bande', YR-1.1, YR+1.1, 9.1, 9.45, a0, a1, 'laiton' if haut else 'laiton_mat', 18)
    A = np.linspace(a0+9, a1-9, 8)
    for y in (YR-5.45, YR+5.45): arc_riv(y, 9.84, A, .34)
    arc_riv(YR, 9.44, A[1::2], .26, 'fer_noir')
    coque('Tampon', YR-5, YR+5, 6.98, 8.6, a0+3, a1-3, 'toile', 16)   # amiante graphitée, 100 x 120 x 12
with pris(arriere):
    demi(3, 177, True)
    coque('Tampon_fete', YR-7.6, YR-5.7, 7.0, 9.7, 38, 118, 'peinture_rouge', 14)
    coque('Tampon_pan', YR-7.6, YR-5.9, 7.0, 8.9, 118, 139, 'peinture_rouge', 5)   # la bâche d'Ursule, cousue
    for a in range(43, 116, 8): fil([cyl(9.6, a, YR-7.65), cyl(8.0, a+4, YR-7.65)], .13, 'laiton', 3)
    boite('Piece', (0,0,0), (4.6,4.2,.35), 'tole_rouillee', .08, Matrix.Translation(cyl(9.2, 126, YR+2.6))@Matrix.Rotation(rad(-36), 4, 'Y')@Matrix.Rotation(rad(9), 4, 'Z'))
    for dx, dy in ((-1.7,-1.5), (1.7,-1.5), (-1.7,1.6), (1.7,1.4)): M = Matrix.Translation(cyl(9.2, 126, YR+2.6))@Matrix.Rotation(rad(-36), 4, 'Y'); vis(M@V3((dx,dy,.2)), M.to_3x3()@UZ, .28, 'bronze')
with pris(machoire):
    demi(183, 357, False)
    for x in (-4.5,):
        texte('FUIT-0417-C', base3((0,YR+2.2,ZC-6.95), UX, UZ), .9, 'laiton')   # matricule dans la mâchoire
# charnière rivetée
for y, dy, p in ((YR-4.6, 2.6, arriere), (YR-1.3, 2.6, machoire), (YR+2., 2.6, arriere)):
    with pris(p): tube('Noeud', (-9.7,y,ZC), (-9.7,y+dy,ZC), 1.05, 'fer_noir', 12)
    with pris(p):
        s = 1 if p is arriere else -1; boite('Patte_charniere', (-9.3,y+dy/2,ZC+s*1.5), (.8,dy,2.6), 'fer_noir', .12)
        for h in (.9, 2.1): rivets([V3((-9.72,y+dy/2,ZC+s*h))], [-UX], .32, 'bronze')
with pris(arriere):
    tube('Broche', (-9.7,YR-5.4,ZC), (-9.7,YR+5.4,ZC), .42, 'acier_poli', 8); graisseur((-9.7,YR+5.4,ZC), UY, .45)
# oreilles de serrage
for y in (YR-3.6, YR+3.6):
    with pris(arriere): boite('Oreille_haute', (10.4,y,ZC+1.35), (3.6,3.2,2.1), 'fer_noir', .35)
    with pris(machoire): boite('Oreille_basse', (10.4,y,ZC-1.35), (3.6,3.2,2.1), 'fer_noir', .35); tour('Ecrou', [(0,0), (1.15,0), (1.15,.9), (0,.9)], repere((10.5,y,ZC-2.35), -UZ), 'bronze', 6)
VIS = []
for y in (YR-3.6, YR+3.6):
    v = pivot('vis_serrage', (10.5,y,ZC), arriere); VIS.append(v)
    with pris(v):
        tube('Vis', (10.5,y,ZC-4.2), (10.5,y,ZC+5.6), .6, 'acier_poli', 10); helice((10.5,y,ZC-4.2), (10.5,y,ZC-2.4), .62, .12, 6, 'acier', 6, 3)
        boite('Carre', (10.5,y,ZC+6.), (1.15,1.15,1.3), 'acier', .14)                                   # carré de manoeuvre
        M = base3((10.5,y,ZC+4.), UX, UZ)
        pts = []
        for i in range(30): a = 2*math.pi*i/30; pts += [(r*math.cos(a+d), r*math.sin(a+d)) for r, d in ((2.78,-.07), (3.14,-.03), (3.14,.03), (2.78,.07))]
        plaque('Roue_z30', [pts] + [cercle(1.6*math.cos(k*1.571+.78), 1.6*math.sin(k*1.571+.78), .65, 8) for k in range(4)], 1.1, M, 'bronze', 0)
        disque('Moyeu_z30', (10.5,y,ZC+4.4), UZ, 1.1, .6, 'laiton', 10)

# ---- deux moteurs, vis sans fin et trains 12/48 x 12/48 module 1
TR = []
for k, (yg, s) in enumerate(((YR-6.6, -1), (YR+6.6, 1))):
    yv = YR+s*3.6
    with pris(arriere):
        aw = V3((14.15, yg, ZC+4.)); a1 = aw+V3((0,0,3.)); am = a1+V3((-2.12,0,2.12))
        M1 = base3(am, UX, -UY); M2, ph2 = engrener(M1, .1, 12, 48, -45.); M2.translation = a1
        M3 = base3(a1+V3((0,s*.8,0)), UX, -UY); M4, ph4 = engrener(M3, .1, 12, 48, -90.); M4.translation = aw+V3((0,s*.8,0))
    axes = []
    for nom_, p in (('arbre_moteur', am), ('arbre_renvoi', a1), ('arbre_vis', aw)): q = pivot(nom_, p, arriere); axes.append(q)
    TR.append(axes)
    with pris(axes[0]): roue('Pignon_moteur', .1, 12, .6, M1, 'acier', trou=.22, bras=0, moyeu=.34); tube('Axe_m', am-UY*s*.6, am+UY*s*.9, .22, 'acier_poli', 8)
    with pris(axes[1]):
        roue('Roue_renvoi', .1, 48, .5, M2, 'laiton', trou=.34, bras=5, moyeu=.7, jante=.45); roue('Pignon_renvoi', .1, 12, .6, M3, 'acier', trou=.22, moyeu=.34)
        tube('Axe_r', a1-UY*s*.8, a1+UY*s*1.6, .3, 'acier_poli', 8); disque('Ecrou_r', a1+UY*s*1.2, UY*s, .5, .4, 'bronze', 6, .08)
    with pris(axes[2]):
        roue('Roue_vis', .1, 48, .5, M4, 'laiton_mat', trou=.4, bras=4, moyeu=.8, jante=.45)
        y0, y1 = sorted((yg+s*1.1, yv-s*1.6)); tube('Arbre_sans_fin', (14.15,yv-s*1.7,ZC+4.), (14.15,yg+s*1.3,ZC+4.), .34, 'acier', 8)
        tube('Ame_vis', (14.15,yv-1.4,ZC+4.), (14.15,yv+1.4,ZC+4.), .72, 'acier', 10); helice((14.15,yv-1.35,ZC+4.), (14.15,yv+1.35,ZC+4.), .86, .2, 4.3, 'acier_poli', 7, 3)
    with pris(arriere):
        # moteur 24 V à ailettes : la chaleur perdue part par là
        m0, m1 = V3((am.x, yg+(-s)*.6, am.z)), V3((am.x, YR+s*.5, am.z)); tube('Moteur', m0, m1, 1.75, 'fonte', 14)
        for i in range(5): p = m0.lerp(m1, .18+i*.16); tour('Ailette', [(1.7,0), (2.15,.08), (2.15,.3), (1.7,.38)], repere(p, UY*s*-1), 'fer_noir', 14)
        disque('Capuchon', m1, -UY*s, 1.2, .5, 'laiton', 12); couronne_vis(repere(m1+V3((0,-s*.5,0)), -UY*s), .8, 4, .2)
        # platine ajourée qui porte le train
        plaque('Platine', [[(7.6,4.5), (15.6,2.6), (16.1,8.3), (13.0,11.3), (10.4,11.0), (7.0,7.8)], cercle(9.6,7.2,.9,10)], .4, base3((0,yg+(-s)*.75,ZC), UX, -UY), 'fer_noir', .08)
        for x, z in ((8.4,6.), (15.,4.), (15.2,8.), (10.6,10.3)): vis((x, yg+(-s)*.75+s*.2, ZC+z), UY*s, .32, 'bronze')
        boite('Palier_vis', (14.15,yv-s*1.95,ZC+4.), (1.6,.7,1.6), 'bronze', .2); boite('Bras_palier', (12.0,yv-s*1.95,ZC+6.), (5.6,.6,.8), 'fer_noir', .15)
        boite('Montant', (9.3,yv-s*1.95,ZC+4.6), (.9,.6,3.4), 'fer_noir', .15)
with pris(arriere):
    flexible([(8.6,YR-.4,ZC+9), (6,YR+.6,ZC+11.3), (-4,YR+2.4,ZC+11.6), (-9,YR+1.8,ZC+9.6), (-11.6,YR+1,ZC+7.6)], .42)
    flexible([(12,YR+.8,ZC+9.1), (9,YR+.2,ZC+10.2), (8.6,YR-.4,ZC+9)], .34)

# ---- bloc nickel-fer 24 V à gauche, sur sa pince
with pris(arriere):
    bx = -13.; bz = ZC+4.2
    boite('Bloc', (bx,YR,bz), (5.4,9.6,7.4), 'peinture_verte', .6)
    for dy in (-3.2, 0, 3.2): boite('Frette_bloc', (bx,YR+dy,bz), (5.75,.7,7.75), 'fer_noir', .18)
    boite('Couvercle', (bx,YR,bz+3.9), (5.6,9.2,.8), 'laiton_mat', .25)
    for dy in (-3.2,-1.6,0,1.6,3.2): disque('Bouchon', (bx+1,YR+dy,bz+4.2), UZ, .55, .7, 'porcelaine', 8)
    for dy, m in ((-3,'peinture_rouge'), (3,'fer_noir')): disque('Borne', (bx-1.3,YR+dy,bz+4.2), UZ, .6, 1., 'cuivre', 8); disque('Ecrou_borne', (bx-1.3,YR+dy,bz+5.1), UZ, .75, .4, m, 6, .08)
    fil([(bx-1.3,YR-3,bz+5.4), (bx-2.6,YR-1,bz+6.4), (bx-1.8,YR+1,bz+5), (-11.6,YR+1,ZC+7.6)], .3, 'cuivre', 6, True)
    for dy in (-3.6, 3.6):
        boite('Console', (-9.8,YR+dy,ZC+2.6), (1.6,1.,1.6), 'fer_noir', .2); boite('Lame_pince', (bx-2.95,YR+dy,bz), (.35,1.1,6.4), 'acier', .1)
        boite('Sous', (-11.4,YR+dy,bz-3.9), (4.6,1.1,.7), 'fer_noir', .15); boite('Jambe', (-9.5,YR+dy,ZC+1.7), (.8,1.1,2.6), 'fer_noir', .15); vis((bx-3.15,YR+dy,bz+1.5), -UX, .4, 'bronze')
    plaque_id((bx-2.72,YR+1.6,bz-1), -UX, [('24 V', .8), ('0,25 th', .7)], 4.6, 2.2)

# ---- manomètre de la veine, dans le dos
with pris(arriere):
    conduite([cyl(9.3, 58, YR+4), (6.4,YR+8.2,ZC+9.6), (6.4,YR+9.6,ZC+12.6)], .42, 'cuivre', coude=1.2)
    M = repere((6.4,YR+9.3,ZC+13.8), V3((.25,1,.12))); tour('Fond_mano', [(0,-.15), (2.9,-.15), (3.05,.1), (3.05,.35), (0,.35)], M, 'fer_noir', 20); cadran(M, 2.9, 16, 12, 9, 32, animer=(.05, 2.3)); tour('Lisere', [(0,1.17), (2.65,1.17), (2.65,1.25), (0,1.25)], M, 'email_blanc', 20)
    robinet((6.4,YR+8.6,ZC+9.9), UZ, UY, .42)
    boite('Equerre_mano', (6.2,YR+7.4,ZC+8.4), (1.4,3.4,.7), 'fer_noir', .12)

# ---- le cou de porcelaine et la tête
ZN = ZC+9.1; HY = 16.4; DH = 4.; HZ = ZN+20.+DH
cou = pivot('cou', (0,HY-.6,ZN+1.), arriere)
with pris(arriere):
    boite('Embase', (0,HY-.4,ZN+.2), (9.6,7.4,1.3), 'fer_noir', .4)
    for x in (-4, 4):
        for y in (-3, 3): vis((x,HY-.4+y,ZN+.85), UZ, .38, 'bronze')
with pris(arriere): plaque_id((0,HY+3.33,ZN+.2), UY, [('URSULE', .7)], 4.2, 1.1)
with pris(cou):
    for i, (x, y) in enumerate(((-2.9,-1.7), (2.9,-1.7), (0,2.3))):
        a = V3((x, HY-.6+y, ZN+.7)); b = V3((x*.55, HY+y*.55, ZN+15.+DH))
        disque('Douille', a, b-a, 1.35, 1.5, 'laiton', 12)
        helice(a+V3((0,0,1.4)), a+(b-a)*.2, 1.12, .2, 4, 'acier', 6, 3)
        u = (b-a).normalized(); L = (b-a).length
        if i != 1:   # colonnette isolante à jupes
            pr = [(0,1.), (.8,1.)]
            for k in range(8): h = 2.8+k*1.85; pr += [(.8,h), (1.45,h+.35), (1.4,h+.65), (.8,h+1.2)]
            tour('Colonnette', pr+[(.8,L), (0,L)], repere(a, u), 'porcelaine', 14)
        else:        # la remplaçante : un tube rouillé, deux colliers
            tube('Tube_remplace', a+u, b, .62, 'tole_rouillee', 10)
            for h in (.35, .8): disque('Collier_tube', a.lerp(b, h), u, .95, .9, 'fer_noir', 10)
        disque('Chapeau', b-u*.3, u, 1.15, 1.1, 'laiton_mat', 10)
    for h, r in ((ZN+15.6+DH, 2.9),):
        tour('Platine_tete', [(0,0), (r,0), (r+.3,.4), (r,.9), (1.4,1.5), (1.2,2.4), (0,2.4)], repere((0,HY+.1,ZN+15.2+DH), UZ), 'laiton', 20)
        couronne_vis(repere((0,HY+.1,ZN+16.1+DH), UZ), 2.25, 6, .28)
    for x in (-5.2, 5.2):   # les deux câbles fins et leurs tambours
        disque('Tambour', (x*.92,HY+.5,ZN+.4), V3((x,0,0)), 1.1, .8, 'bronze', 12)
        fil([(x,HY+.5,ZN+.9), (x*.86,HY+2.6,ZN+11), (x*.56,HY+2.2,ZN+17.4+DH)], .14, 'acier_poli')
        fil([(x*.56,HY+2.2,ZN+17.4+DH), (x*.3,HY+1,ZN+18.4+DH)], .24, 'laiton')
tete = pivot('tete', (0,HY,ZN+17.2+DH), cou)
YH = HY; ZH = HZ+.6
with pris(tete):
    tube('Col_tete', (0,HY,ZN+15.6+DH), (0,HY,ZH-3.6), 1.25, 'acier', 12)
    R = 4.9
    pr = [(0,-R)] + [(R*math.cos(rad(a)), R*math.sin(rad(a))) for a in range(-75, 61, 15)] + [(R*.42,R*.93), (0,R*.95)]
    tour('Crane', pr, repere((0,YH,ZH), UZ), 'laiton', 28)
    tour('Ceinture', [(3.9,-.45), (4.6,-.3), (4.6,.3), (3.9,.45)], repere((0,YH,ZH+2.6), UZ), 'bronze', 28)
    # hublot : un seul oeil, lunette vissée, lueur, verre
    y0 = YH-R+1.1
    tour('Lunette', [(2.55,0), (3.35,0), (3.6,.5), (3.4,1.6), (2.9,2.1), (2.55,1.6), (2.55,0)], repere((0,y0,ZH-.2), -UY), 'laiton_mat', 28)
    couronne_vis(repere((0,y0-1.62,ZH-.2), -UY), 3.08, 8, .24, .05, 'acier')
    disque('Fond_oeil', (0,y0-.4,ZH-.2), -UY, 2.6, .5, 'trou', 24)
    tour('Reflecteur', [(2.55,.9), (1.6,.25), (.8,.1), (0,.1)], repere((0,y0-.5,ZH-.2), -UY), 'laiton', 20)
    o = tour('Pupille', [(0,0), (1.3,0), (1.05,.45), (0,.65)], repere((0,y0-.62,ZH-.2), -UY), 'lueur', 14); o['intensite'] = 1.4
    # évents d'arrière-crâne et graisseur
    for k in range(4): boite('Ouie', (0,YH+R-.25-abs(k-1.5)*.25,ZH-2.1+k*1.15), (3.8,.5,.55), 'trou', .1)
    graisseur((0,YH,ZH+R*.95), UZ, .55)
    for x in (-1,1):
        disque('Oreille', (x*(R-.35),YH,ZH), V3((x,0,0)), 1.5, 1., 'fer_noir', 14); couronne_vis(repere((x*(R+.65),YH,ZH), V3((x,0,0))), .9, 4, .2)
# iris : six lames qui se ferment
IRIS = []
for i in range(6):
    a = i*60+15; c = V3((2.45*math.cos(rad(a)), y0-1.0-i*.05, ZH-.2+2.45*math.sin(rad(a))))
    q = pivot(f'iris_{i}', c, tete); IRIS.append(q)
    with pris(q):
        t = a+180
        P = [(c.x+r*math.cos(rad(t+d)), c.z+r*math.sin(rad(t+d))) for r, d in ((0,0), (.65,-62), (1.05,-20), (.95,14), (.45,58))]
        plaque('Lame_iris', [[(x, z) for x, z in P]], .08, base3((0,c.y,0), UX, -UY), 'fer_noir', 0)
# paupière : volet de laiton qui coulisse devant le hublot sur deux tiges
ZE = ZH-.2; YP = y0-2.5
pau = pivot('paupiere', (0,YP,ZE), tete)
with pris(tete):
    for x in (-3.5, 3.5):
        tube('Tige_paupiere', (x,y0-2.2,ZE-2.0), (x,y0-2.2,ZE+2.0), .24, 'acier_poli', 7)
        for h in (-1.8, 1.8): boite('Patte_tige', (x*.88,y0-1.5,ZE+h), (1.3,1.9,.6), 'fer_noir', .1); disque('Butee', (x,y0-2.2,ZE+h-.2), UZ, .4, .4, 'bronze', 8, .06)
with pris(pau):
    haut = [(3.85*math.cos(rad(a)), 3.85*math.sin(rad(a))) for a in range(20, 161, 14)]
    bas = [(x, 2.05-.77*(x/3.6)**2) for x in np.linspace(-3.6, 3.6, 9)]
    plaque('Paupiere', [haut+bas], .4, base3((0,YP,ZE), UX, -UY), 'laiton', .08)
    fil([(x, YP-.22, ZE+z+.08) for x, z in bas], .2, 'cuivre', 6, True)
    for x, z in ((-2.3,2.55), (0,3.05), (2.3,2.55)): rivets([V3((x,YP-.2,ZE+z))], [-UY], .24, 'fer_noir')

# aiguille de serrage au front, cadran d'émail de 0 à 25 kN
DC = V3((0,-.62,.78)).normalized(); PC = V3((0,YH,ZH))+DC*(R+.5); MC = base3(PC, UX, DC)
with pris(tete):
    tour('Boitier', [(0,-1.6), (1.7,-1.4), (2.45,-.2), (2.45,.55), (2.15,.75), (2.1,.2), (0,.2)], MC, 'laiton', 24)
    disque('Email', PC+DC*.18, DC, 2.12, .15, 'email_blanc', 24, .03)
    for i in range(11):
        a = rad(225-i*27); L = .5 if i % 5 == 0 else .28
        boite('Trait', (0,0,0), (L,.12,.1), 'encre_rouge' if i >= 9 else 'encre', 0.001, MC@Matrix.Translation((math.cos(a)*(1.82-L/2), math.sin(a)*(1.82-L/2), .345))@Matrix.Rotation(a, 4, 'Z'))
    texte('kN', MC@Matrix.Translation((0,-.95,.32)), .6)
aig = pivot('aiguille', PC+DC*.42, tete, DC, UX)
with pris(aig):
    plaque('Aiguille', [[(-.5,-.14), (0,-.2), (1.75,0), (0,.2), (-.5,.14)]], .06, MC@Matrix.Translation((0,0,.45)), 'encre', 0)
    disque('Canon', PC+DC*.3, DC, .26, .32, 'laiton', 10, .04)
# couronne : douze bilames (acier devant, laiton derrière), deux neuves plus claires
LAMES = []
for i in range(12):
    a = i*30+0.; u = V3((math.cos(rad(a)), 0, math.sin(rad(a)))); b = V3((0,YH+.9,ZH))+u*(R-.2); t = V3((-u.z, 0, u.x))
    q = pivot(f'bilame_{i}', b, tete, t, u); LAMES.append((q, a))
    with pris(q):
        boite('Sabot', (0,0,0), (1.2,1.2,1.2), 'bronze', .2, base3(b+u*.3, u, -UY))
        L = 5.4 if 30 <= a <= 150 else (4.6 if a in (0, 180) else 3.7)
        pts = [b+u*(.6+L*s)+V3((0,-2.1*s*s+.4*s,0)) for s in np.linspace(0,1,6)]
        for dy, m, ep in ((-.07, 'laiton' if i in (2, 9) else 'cuivre', .13), (.07, 'acier_poli' if i in (2, 9) else 'acier', .13)):
            nappe('Lame', [[p+t*w+V3((0,dy,0)) for w in (-h, h)] for p, h in zip(pts, (.62,.88,1.04,1.02,.8,.36))], m)
            nappe('Lame_dos', [[p+t*w+V3((0,dy+(.02 if dy > 0 else -.02),0)) for w in (h, -h)] for p, h in zip(pts, (.62,.88,1.04,1.02,.8,.36))], m)
        fil([p+V3((0,-.14,0)) for p in pts[:5]], .14, 'fer_noir', 4)
        rivets([b+u*.8+V3((0,-.35,0))], [-UY], .24, 'laiton')

# ---- collier de marche : deux demi-anneaux de laiton, galets de bronze, ressort à spirale, came
portillon = pivot('portillon', (-9.5,YF,ZC), avant)
def marche_(a0, a1, galets):
    for y in (YF-3, YF+1.9): coque('Anneau', y, y+1.1, 8.3, 9.5, a0, a1, 'laiton', 18)
    coque('Voile', YF-2, YF+2, 8.45, 8.8, a0+2, a0+24, 'laiton_mat', 5); coque('Voile', YF-2, YF+2, 8.45, 8.8, a1-24, a1-2, 'laiton_mat', 5)
    for y in (YF-2.45, YF+2.45): arc_riv(y, 9.48, np.linspace(a0+10, a1-10, 7), .27, 'fer_noir')
    for a in galets:
        t = V3((-math.sin(rad(a)), 0, math.cos(rad(a)))); c = cyl(RT+1.05, a, YF)
        tour('Galet', [(0,-1.5), (.8,-1.5), (1.05,-1.2), (1.05,1.2), (.8,1.5), (0,1.5)], repere(c, t), 'bronze', 12)
        tube('Essieu', c-t*2., c+t*2., .34, 'acier_poli', 8)
        for s in (-1.75, 1.75):
            boite('Chape_galet', (0,0,0), (.45,2.,2.6), 'fer_noir', .12, base3(cyl(RT+1.55, a, YF)+t*s, t, rad_n(a)))
            boite('Traverse', (0,0,0), (.45,5.,.8), 'fer_noir', .12, base3(cyl(RT+2.2, a, YF)+t*s, t, rad_n(a)))
with pris(avant): marche_(4, 176, (38, 90, 142))
with pris(portillon): marche_(184, 356, (232, 308))
with pris(avant):
    tube('Broche_av', (-9.5,YF-3.4,ZC), (-9.5,YF+3.4,ZC), .4, 'acier_poli', 8)
    for y in (YF-2.6, YF+1.2): tube('Noeud_av', (-9.5,y,ZC), (-9.5,y+1.4,ZC), .9, 'fer_noir', 10); boite('Patte_av', (-9.1,y+.7,ZC+1.1), (.7,1.4,1.8), 'fer_noir', .1)
    boite('Chape_fixe', (9.5,YF,ZC+1.4), (1.8,2.4,1.6), 'fer_noir', .25)
    tube('Queue_broche', (-9.5,YF+3.3,ZC), (-9.5,YF+4.6,ZC), .42, 'acier_poli', 8); helice((-9.5,YF+3.1,ZC), (-9.5,YF+4.4,ZC), .52, .17, 4, 'acier', 7, 3)     # ressort de fermeture
with pris(portillon):
    tube('Noeud_bas', (-9.5,YF-1.2,ZC), (-9.5,YF+1.2,ZC), .88, 'fer_noir', 10); boite('Patte_bas', (-9.1,YF,ZC-1.1), (.7,2.4,1.8), 'fer_noir', .1)
    boite('Chape_mobile', (9.5,YF,ZC-1.4), (1.8,2.4,1.6), 'fer_noir', .25)
came = pivot('came', (11.2,YF,ZC+.6), avant)
with pris(came):
    plaque('Came', [[((1.0+.85*max(0,math.cos(a))**2)*math.cos(a-1.4), (1.0+.85*max(0,math.cos(a))**2)*math.sin(a-1.4)) for a in np.linspace(0, 6.283, 22)[:-1]]], .9, base3((11.2,YF,ZC+.6), UX, -UY), 'acier', .08)
    disque('Axe_came', (11.2,YF-.8,ZC+.6), UY, .42, 1.6, 'laiton', 10, .06)
with pris(avant): boite('Support_came', (10.6,YF+1,ZC+1.), (2.4,.6,1.4), 'fer_noir', .12)

# ---- logique horlogère du collier de marche : barillet 30 h, renvoi, balancier à spiral
with pris(avant):
    p0 = V3((8.4, YF-3.7, ZC+7.6)); A0 = base3(p0, UX, -UY); A1, ph = engrener(A0, .1, 36, 14, -28.)
    plaque('Platine_h', [[(5.2,5.), (9.,3.8), (14.6,3.9), (14.8,7.4), (11.4,10.4), (6.6,10.6), (4.8,8.)]], .4, base3((0,YF-3.05,ZC), UX, -UY), 'laiton_mat', .08)
    for x, z in ((5.8,5.6), (14,4.6), (11,9.8), (5.8,9.2)): vis((x,YF-3.25,ZC+z), -UY, .28, 'acier')
    roue('Barillet', .1, 36, .55, A0, 'laiton', tours=-.04, trou=.35, bras=4, moyeu=.75, jante=.4)
    roue('Pignon_ech', .1, 14, .55, A1, 'acier', tours=.04*36/14, trou=.2, moyeu=.4)
    disque('Tambour_ressort', p0+V3((0,.25,0)), UY, 1.25, 1.3, 'fer_noir', 16)
    helice(p0+V3((0,-.2,0)), p0+V3((0,-.42,0)), .95, .09, 2.2, 'acier_poli', 9, 3)
    bc = V3((12.6, YF-4.0, ZC+8.)); Mb = base3(bc, UX, -UY)
    o = plaque('Balancier', [cercle(0,0,1.55,18), *[[(r*math.cos(a), r*math.sin(a)) for r, a in ((.45,k*2.094+.3), (1.22,k*2.094+.2), (1.22,k*2.094+1.8), (.45,k*2.094+1.6))] for k in range(3)]], .3, Mb, 'laiton', 0)
    oscillant(o, 1.9, 2.5, 0, avant)
    tube('Axe_balancier', (12.6,YF-3.1,ZC+8.), (12.6,YF-4.6,ZC+8.), .24, 'acier_poli', 8); boite('Jambe_coq', (12.6,YF-3.2,ZC+9.4), (.8,.5,1.8), 'acier', .1); boite('Coq', (12.6,YF-4.45,ZC+9.1), (.9,.35,2.6), 'acier', .1); boite('Pied_coq', (12.6,YF-3.8,ZC+10.1), (.9,1.6,.6), 'acier', .1)
    disque('Rubis', bc+V3((0,-.6,0)), -UY, .34, .2, 'peinture_rouge', 8, .04)
    # prise de charge et plaque de la Fonderie
    plaque_id((0,YF-3.02,ZC+9.0), -UY, [('À LA FONDERIE', .7), ('FUIT 0417-C', .6)], 7.6, 1.7)

# ================= la colonne : deux jambes en V engrenées au sommet, vis coulissante entre les colliers
MID0 = (YF+YL)/2; H0 = math.sqrt(LJ**2-((D0-2*EA)/2)**2); ZA = ZL+H0
sommet = pivot('sommet', (0,MID0,ZA), corps)
jav = pivot('jambe_avant', (0,MID0-EA,ZA), sommet); jar = pivot('jambe_arriere', (0,MID0+EA,ZA), sommet)
for J, ya, yb, col in ((jav, MID0-EA, YF, 'laiton'), (jar, MID0+EA, YL, 'laiton_mat')):
    a = V3((0,ya,ZA)); b = V3((0,yb,ZL))
    with pris(J):
        for x in (-2.3, 2.3):
            longeron(a+V3((x,0,0)), b+V3((x,0,0)), UX, 1.5, 1.3, .55, 0, col, 2)
        tube('Entretoise', a.lerp(b,.34)-UX*2.3, a.lerp(b,.34)+UX*2.3, .42, 'acier', 8); tube('Entretoise', a.lerp(b,.7)-UX*2.3, a.lerp(b,.7)+UX*2.3, .42, 'acier', 8)
        tube('Axe_chape', b-UX*3.2, b+UX*3.2, .9, 'fer_noir', 10); [vis(b+UX*x, V3((x,0,0)), .5, 'bronze') for x in (-3.2, 3.2)]
        for x in (-2.65, 2.65): graisseur(b+V3((x,0,1.0)), UZ, .34)
M1 = base3((0,MID0-EA,ZA), UY, UX); M2, ph = engrener(M1, .2, 16, 16, 0.)
if (M2.translation-V3((0,MID0+EA,ZA))).length > .1: M2, ph = engrener(M1, .2, 16, 16, 180.)
with pris(jav): roue('Secteur_av', .2, 16, 1.3, M1, 'acier', trou=.45, moyeu=.8)
with pris(jar): roue('Secteur_ar', .2, 16, 1.3, M2, 'bronze', trou=.45, moyeu=.8)
with pris(sommet):
    for x in (-3.15, 3.15):
        plaque('Flasque', [capsule(2*EA, 1.35, 1.35), cercle(0,0,.5,8), cercle(2*EA,0,.5,8)], .5, base3((x,MID0-EA,ZA), UY, UZ if x > 0 else UZ), 'fer_noir', .1)
        for y in (-EA, EA): vis((x+(.26 if x > 0 else -.26),MID0+y,ZA), V3((1 if x > 0 else -1,0,0)), .5, 'bronze')
    for y in (-EA, EA): tube('Axe_sommet', (-3.6,MID0+y,ZA), (3.6,MID0+y,ZA), .46, 'acier_poli', 8)
    # la bobine d'étoupe, pendue entre les deux jambes
    ZB = ZA-5.4
    for x in (-3.2, 3.2): boite('Potence', (x,MID0,ZA-2.7), (.45,1.3,5.8), 'fer_noir', .12)
    tube('Arbre_bobine', (-3.7,MID0,ZB), (3.7,MID0,ZB), .4, 'acier', 8)
    for x in (-1.75, 1.75): disque('Joue_bobine', (x-.2,MID0,ZB), UX, 2.3, .4, 'laiton', 18, .1)
    disque('Fut', (-1.6,MID0,ZB), UX, 1.3, 3.2, 'fer_noir', 12)
    for i in range(5): tour('Tresse', [(1.2,0), (2.35+.3*(i % 2),.18), (2.4+.3*(i % 2),.42), (1.2,.64)], repere((-1.6+i*.64,MID0,ZB), UX), 'toile', 14)
    for x in (-1, 1): disque('Ecrou_bobine', (x*3.35,MID0,ZB), V3((x,0,0)), .6, .55, 'bronze', 6, .08)

# la vis d'arpentage : tube porté par l'arrière, tige filetée par l'avant
ZV = ZC+10.3
with pris(arriere):
    tube('Fourreau', (0,YL-14.5,ZV), (0,YL-.6,ZV), 1.15, 'acier', 14)
    for y in (YL-14.5, YL-13.2): tour('Ecrou_bronze', [(1.1,0), (1.55,.15), (1.55,.85), (1.1,1.)], repere((0,y,ZV), UY), 'bronze', 8)
    boite('Chape_ar', (0,YL+.3,ZC+10.), (4.6,2.4,2.2), 'fer_noir', .35); boite('Pied_ar', (0,YL+.6,ZC+8.8), (3.6,3.4,1.2), 'fer_noir', .25)
    for x in (-1.4, 1.4): vis((x,YL+1.6,ZC+9.4), UZ, .4, 'bronze')
with pris(avant):
    tube('Tige', (0,YF+.6,ZV), (0,YF+18.5,ZV), .6, 'acier_poli', 10); helice((0,YF+2.8,ZV), (0,YF+18.3,ZV), .62, .14, 18, 'acier', 5, 3)
    for i in range(5): tour('Soufflet', [(.6,0), (1.35+.1*(i % 2),.25), (.75,.55)], repere((0,YF+1.6+i*.55,ZV), UY), 'toile', 10)   # déchiré : le reste manque
    boite('Chape_av', (0,YF,ZC+10.), (4.6,2.6,2.2), 'fer_noir', .35); boite('Pied_av', (0,YF,ZC+8.9), (3.4,3.4,1.2), 'fer_noir', .25)

# ================= les deux petits bras du collier de marche : pince à étoupe à gauche, clé carrée à droite
BRAS = {}
for s in (-1, 1):
    E = V3((s*9.4, YF, ZC+4.6)); K = V3((s*14.8, YF+3.6, ZC+10.6)) if s < 0 else V3((15.6, YF+1.2, ZC+13.)); W = V3((s*11.4, YF+10.8, ZC+10.8)) if s < 0 else V3((12.4, YF+9.0, ZC+15.8))
    with pris(avant):
        boite('Platine_bras', (s*9.2,YF,ZC+4.4), (1.4,3.6,3.6), 'fer_noir', .3)
        for dy in (-1.1, 1.1): vis((s*9.9,YF+dy,ZC+3.3), V3((s,0,0)), .34, 'bronze')
    ep = pivot(f'epaule_{s}', E, avant); co = pivot(f'coude_{s}', K, ep); po = pivot(f'poignet_{s}', W, co)
    ax1 = (K-E).cross(UZ).normalized(); ax2 = (W-K).cross(UZ).normalized()
    with pris(ep):
        tube('Axe_epaule', E-ax1*1.35, E+ax1*1.35, 1.1, 'laiton_mat', 10); vis(E+ax1*1.35, ax1, .55, 'acier')
        for d in (-.95, .95): longeron(E, K, ax1, 1.05, .9, .4, d, 'laiton', 2)
        disque('Micromoteur', E.lerp(K,.18)+ax1*1.1, ax1, .95, 2., 'fonte', 10); fil([E.lerp(K,.18)+ax1*3., E.lerp(K,.55)+ax1*1.8+UZ*1.2, K+ax2*.8], .17, 'cuivre', 4, True)
    with pris(co):
        tube('Axe_coude', K-ax2*1.25, K+ax2*1.25, .9, 'fer_noir', 10); vis(K+ax2*1.25, ax2, .45, 'bronze'); graisseur(K+UZ*.95, UZ, .32)
        tube('Avant_bras', K, W, .6, 'acier', 10); disque('Bague', K.lerp(W,.55), W-K, .9, .7, 'laiton', 10)
        fil([K+ax2*.8, K.lerp(W,.4)+UZ*1.3, W+UZ*.45], .17, 'cuivre', 4, True)
    u = (V3((s*8.4, YF+15.5, ZC+7.6))-W).normalized() if s < 0 else (V3((10.5, YR-3.6, ZC+6.8))-W).normalized()
    with pris(po):
        tube('Axe_poignet', W-ax2*1., W+ax2*1., .7, 'laiton_mat', 10); vis(W+ax2*1., ax2, .34, 'acier')
        disque('Poignet_corps', W+u*.3, u, .95, 1.7, 'laiton', 12); couronne_vis(repere(W+u*2.0, u), .65, 4, .17)
    t = u.cross(UZ).normalized(); v = t.cross(u)
    if s < 0:     # pince : deux mors à pivot, la tresse entre les dents
        mors = []
        for c in (-1, 1):
            q = pivot(f'mors_{c}', W+u*2.2+t*c*.55, po); mors.append((q, c))
            with pris(q):
                pts = [W+u*1.6+t*c*.5, W+u*3.4+t*c*1.45, W+u*4.9+t*c*.8, W+u*5.4+t*c*.2]
                tuyau('Mors', pts, .34, 'acier', True, [.46,.4,.3,.18], 7)
                for i in range(2): fil([W+u*(4.3+i*.4)+t*c*(1.18-i*.22), W+u*(4.3+i*.4)+t*c*.1], .1, 'acier_poli', 3)
                disque('Rivet_mors', W+u*2.2+t*c*.55-v*.5, v, .3, 1., 'bronze', 8, .06)
        BRAS['mors'] = mors; main_g = W+u*4.6
        with pris(po): tuyau('Brin', [W+u*4.7, W+u*4.9-UZ*1.8, W+u*3.2-UZ*3.4+t*.6], .34, 'toile', True, None, 6)
    else:         # clé carrée coudée, pour serrer à la main quand le moteur grille
        with pris(po):
            tube('Tige_cle', W+u*1.8, W+u*5.6, .42, 'acier', 8); tube('Coude_cle', W+u*5.5, W+u*5.5-UZ*2.6, .42, 'acier', 8)
            tour('Douille_cle', [(.55,0), (1.,0), (1.,1.5), (.55,1.5)], repere(W+u*5.5-UZ*3.7, UZ), 'acier_poli', 4)
            disque('Toit', W+u*5.5-UZ*2.4, -UZ, .9, .35, 'acier_poli', 8, .06); tube('Poignee_cle', W+u*3-t*1.6, W+u*3+t*1.6, .3, 'fer_noir', 7)
        main_d = W+u*5.
    BRAS[s] = (ep, co, po)
# la tresse d'étoupe descend de la bobine
with pris(sommet): tuyau('Tresse_libre', [(-1.0,MID0-1.9,ZA-5.4), (-3.6,MID0-3.6,ZA-7.5), (-6,MID0-2,ZA-10.4), (-6.8,MID0+1,ZA-12.4)], .34, 'toile', True, None, 6)

# ================= lampes, vapeur, ancres
lampe((0,y0-2.2,ZH-.2), 7, (1.,.55,.2), 1.6, (0,-1,-.15), 110, tete, groupe='signal')
vapeur(tuple(cyl(8.7, 45, YR+6.2)), (.5,.6,.6), .25, .03, .5, 'vapeur', 0, arriere)     # filet au bord du tampon
vapeur(tuple(cyl(RT+.2, -90, 31)), (0,0,-1), .1, .02, .3, 'goutte', .4, veine)
vapeur((14.3,YR,ZC+11), (0,0,1), .15, .05, .2, 'chaleur', 0, arriere)
ancre('regard', (0,y0-1.7,ZH-.2), (0,-1,0), parent=tete)
ancre('main', main_g, (0,1,0), parent=BRAS[-1][2], cote='gauche'); ancre('main', main_d, (0,1,0), parent=BRAS[1][2], cote='droite')
ancre('prise_courant', (-14.3,YR+3,ZC+10.), UZ, parent=arriere)
ancre('interaction', (10.5,YR-3.6,ZC+7), UZ, parent=arriere, action='serrer la vis à la clé carrée')
ancre('accroche', (-6,MID0,ZA), UZ, parent=sommet, sorte='burette')

# ================= cycles
def pas(a, b, t): x = min(max((t-a)/(b-a), 0), 1); return x*x*(3-2*x)
def bosse(a, b, t): return math.sin(math.pi*min(max((t-a)/(b-a), 0), 1))
def colonne_(dF, dR):
    D = D0-dF+dR; d = (D-2*EA)/2; h = math.sqrt(max(LJ**2-d*d, 1)); th0 = math.asin((D0-2*EA)/2/LJ); th = math.asin(min(d/LJ, .99))
    placer(sommet, 0, (dF+dR)/2, h-H0); e = math.degrees(th-th0)
    tourner(jav, x=-e); tourner(jar, x=e)
def bras_(s, a=0., b=0., c=0.):
    ep, co, po = BRAS[s]; tourner(ep, x=a, z=c); tourner(co, x=b); tourner(po, x=-(a+b)*.5)
def mors_(o):
    for q, c in BRAS['mors']: tourner(q, z=c*o)
def couronne_(ouv, t=0., vib=0.):
    for i, (q, a) in enumerate(LAMES): tourner(q, y=-(ouv(a) if callable(ouv) else ouv)-vib*math.sin(2*math.pi*(t*9+i*.29)))
def iris_(f):
    for q in IRIS: tourner(q, y=38*f)
def paup_(f, biais=0.): placer(pau, 0, 0, -2.3*f, 0, rad(biais), 0)
def aiguille_(kN): tourner(aig, z=225-270*kN/25.)
def commun(t, dF=0., dR=0., roll=0., dz=0., kN=21.6):
    tourner(corps, y=roll); placer(avant, 0, dF, 0); placer(arriere, 0, dR, 0); colonne_(dF, dR); aiguille_(kN)

def repos(t):
    commun(t, kN=21.6+.5*onde(t,1)-1.2*bosse(.6,.66,t))
    tourner(cou, x=2.5*onde(t,1), z=0, y=1.5*onde(t,2,.1)); tourner(tete, x=4*onde(t,1,-.2), z=18*(pas(.15,.3,t)-pas(.55,.7,t))-12*(pas(.7,.8,t)-pas(.9,1,t)))
    paup_(.12+.95*bosse(.38,.43,t)+.95*bosse(.9,.95,t)+.25*(pas(.55,.62,t)-pas(.7,.8,t))); couronne_(lambda a: 6*onde(t,1, a/360.), t, 1.); iris_(.25*bosse(.3,.36,t)+.25*bosse(.82,.88,t))
    bras_(-1, 4*onde(t,1,.3), 5*onde(t,2)); bras_(1, 3*onde(t,1,.7), 4*onde(t,1)); mors_(8*bosse(.4,.55,t))
def marche(t):
    wF = S*pas(.08,.46,t); wR = S*pas(.58,.96,t); dF = S*t-wF; dR = S*t-wR
    commun(t, dF, dR, kN=4*(1-pas(.0,.08,t))+4*pas(.96,1,t)+1)
    placer(veine, 0, S*(t % 1.), 0)
    of = bosse(.02,.54,t)**.35 if .02 < t < .54 else 0; orr = bosse(.52,1.,t)**.35 if .52 < t < 1 else 0
    tourner(portillon, y=20*of); tourner(came, y=150*of); tourner(machoire, y=11*orr)
    tourner(cou, x=6*onde(t,1,.2)+3*bosse(.58,.96,t)); tourner(tete, x=-5*onde(t,1,.1), z=7*onde(t,1))
    paup_(.3+.1*onde(t,2)); couronne_(lambda a: 5*onde(t,2,a/360.), t, 1.5); iris_(0)
    bras_(-1, -6+4*onde(t,2), 8*onde(t,1)); bras_(1, -5, 5*onde(t,2,.3)); mors_(0)
def travail(t):
    ouv = pas(.1,.22,t)-pas(.34,.4,t); roll = 24*(pas(.2,.32,t)-pas(.9,1,t)); v1 = pas(.44,.62,t); v2 = pas(.64,.82,t)
    kN = 21.6*(1-pas(.04,.14,t))+10.8*v1+10.8*v2
    commun(t, 0, 0, roll, kN=kN)
    tourner(machoire, y=55*ouv); tourner(portillon, y=0)
    for k, v in ((0, v1), (1, v2)):
        tourner(VIS[k], z=-720*v); tourner(TR[k][2], y=-360*4*v); tourner(TR[k][1], y=360*8*v); tourner(TR[k][0], y=-360*16*v)
    recul = bosse(.02,.34,t); penche = pas(.4,.5,t)-pas(.86,.94,t); joie = bosse(.86,.99,t)
    tourner(cou, x=-20*recul+14*penche, y=8*joie*onde(t,14)); tourner(tete, x=18*penche-8*recul, z=-22*penche, y=6*joie*onde(t,18))
    jet = (1-v2)*penche
    paup_(-.12*recul+.55*penche*(1-joie)+.85*joie, -9*joie)
    couronne_(lambda a: -48*recul+26*penche*(1 if a < 90 or a > 300 else .3)+14*joie, t, 3*recul+2*jet); iris_(.8*recul+.45*v1*penche*(1-joie))
    serre = bosse(.44,.84,t)
    bras_(1, 8*penche+4*serre*onde(t,12), 10*penche+5*serre*onde(t,12,.25), -10*penche)
    bras_(-1, 10*penche*(1+.3*onde(t,10)), 16*penche*max(0,onde(t,7)), 14*penche); mors_(14*bosse(.4,.5,t)-6*penche*max(0,onde(t,7)))
def peur(t):
    p = pas(0,.12,t)-pas(.8,1,t); commun(t, kN=21.6-4*p)
    tourner(cou, x=-27*p, y=2*p*onde(t,11)); tourner(tete, x=-10*p, z=14*p*onde(t,3)); couronne_(-62*p, t, 4*p); iris_(p); paup_(.15*(1-p)-.15*p)
    bras_(-1, -16*p, 26*p); bras_(1, -14*p, 22*p)
def froid(t):
    commun(t, -0., 0., kN=19+.2*onde(t))
    tourner(cou, x=15+1.5*onde(t), y=4); tourner(tete, x=4+1.5*onde(t,1,.2), z=-14); couronne_(-18+2*onde(t), t, .3); iris_(.55); paup_(.4+.05*onde(t), 9)
    bras_(-1, 14, 22); bras_(1, 16, 20)
def parle(t):
    commun(t, kN=21.6)
    b = lambda a_, b_: bosse(a_, b_, t)
    cl = b(.05,.13)+b(.2,.27)+b(.34,.47)+b(.62,.68)+b(.72,.79)
    tourner(cou, x=4*cl, y=3*onde(t,2)); tourner(tete, x=7*cl-3, y=9*onde(t,1), z=10*onde(t,1,.25)); couronne_(10*cl, t, .8); iris_(.3*cl); paup_(.3-.35*cl, -5*onde(t,1))
    mors_(20*cl); bras_(-1, 6*cl, 9*cl); bras_(1, 3*onde(t,3), 0)
cycle('repos', 5., repos); cycle('marche', 5., marche, avance=S*.01); cycle('travail', 9., travail)
cycle('peur', 3., peur); cycle('froid', 6., froid); cycle('parle', 3., parle)
aiguille_(21.6)
paup_(.12)
if os.environ.get('COMPTE'):
    dg = bpy.context.evaluated_depsgraph_get(); n = {}
    for o in bpy.context.scene.objects:
        if o.type in ('MESH','CURVE','FONT'):
            me = bpy.data.meshes.new_from_object(o.evaluated_get(dg), depsgraph=dg); k = o.name.split('.')[0]; c = n.get(k,[0,0]); n[k] = [c[0]+sum(len(p.vertices)-2 for p in me.polygons), c[1]+1]
    print('COMPTE', sorted(n.items(), key=lambda q: -q[1][0])[:30])
exporter(dict(titre='Réparateur de fuites', resume='Le collier : deux bagues sur une veine, une colonne en V, une tête de laiton tenue loin de la chaleur.',
              fiche='docs/bestiaire/rampants/reparateur-de-fuites.md', code='BES-RAMP-FUIT', individu='Ursule'), taille=(0, 0, 0), tolerer=('Graduation',))
