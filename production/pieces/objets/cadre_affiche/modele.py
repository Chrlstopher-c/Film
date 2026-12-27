# Cadre d'affiche émaillée (VIL-ARCHI-SIGN-05), fonte à gorge, feuille glissée par le haut, réglette 110 V.
# Organes : U de fonte à gorge (la feuille descend entre les lèvres), chapeau fendu où dépassent les anciennes couches,
# verrou à carré de 9 (pignon de 12, roue de 24, maneton et pêne), crochet de changement pendu à son piton,
# réglette sur deux cols de cygne : câble, coupe-circuit de porcelaine, tube à filament, capot ouïé.
# Usure : lèvre gauche tordue par le crochet, coulures sous le chapeau et les scellements, fonte agrafée en bas.
# Repère : dos en y = 0 ; z = 0 au bas des consoles. L'affiche est dessinée par le jeu (panneau rec_melasse).
import sys, os, math; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
demarrer('cadre_affiche', 'objet')

def suie(o, s, h=0.0):
    o['suie'] = s; o['huile'] = h; return o
def P(x, z, y): return V3((x, y, z))
def face(nom, pts, y, mat, s=.3, mord=0.0):             # feuille vue de la rue ; pts (x, z) en sens direct ; mord : le premier point plonge dans le support
    return suie(maillage(nom, [P(x, z, y+(mord if i == 0 else 0)) for i, (x, z) in enumerate(pts)], [tuple(range(len(pts)))], mat, lisse=20), s)
def ruban(nom, axe, larg, y, mat, s=.3, mord=0.0):      # traînée : axe [(x, z)] du haut vers le bas, largeurs
    n = len(axe); V = [P(x-w/2, z, y+(mord if i == 0 else 0)) for i, ((x, z), w) in enumerate(zip(axe, larg))]+[P(x+w/2, z, y+(mord if i == 0 else 0)) for i, ((x, z), w) in enumerate(zip(axe, larg))]
    return suie(maillage(nom, V, [(i, i+1, n+i+1, n+i) for i in range(n-1)], mat, lisse=20), s)
def profile_x(nom, x0, x1, sec, mat, s=.3, bouts=True):  # profil (y, z) fermé, extrudé le long de X
    n = len(sec); V = [V3((x, y, z)) for x in (x0, x1) for y, z in sec]
    F = [(i, (i+1) % n, n+(i+1) % n, n+i) for i in range(n)]
    a = sum(sec[i][0]*sec[(i+1) % n][1]-sec[(i+1) % n][0]*sec[i][1] for i in range(n))
    if a < 0: F = [f[::-1] for f in F]
    if bouts:
        c = tuple(range(n)); d = tuple(range(n, 2*n))
        F += [c[::-1], d] if a > 0 else [c, d[::-1]]
    return suie(maillage(nom, V, F, mat, lisse=30), s)
def front(x, z, y): return base3(P(x, z, y), UX, -UY)    # repère d'une tôle vue de face : X droite, Y haut, Z vers la rue

# ====================== 1. FOND de fonte, visible seulement si la feuille manque
boite('Fond', (0, -.45, 86), (104, .9, 140), 'fonte', .2, sans='+y')

# ====================== 2. U DE FONTE à gorge : un montant, la traverse d'appui, l'autre montant
# profil (u de la rive 0 à la lèvre 1, y) : la feuille passe entre y = -1 et -3,2
prof = [(0, 0), (0, -4.4), (.13, -6.0), (.30, -4.9), (.62, -4.9), (.74, -7.0), (.90, -6.7), (1, -4.9), (1, -3.2), (.66, -3.2), (.66, -.8), (1, -.8)]
def station(x, z, ix, iz, leve=0.0, rentre=0.0):
    return [V3((x+ix*(u+(rentre if u >= .74 else 0)), y-(leve if u >= .74 else 0), z+iz*u)) for u, y in prof]
G, D, BAS, HAUT = -57.0, 57.0, 9.0, 149.0
st = [station(G, HAUT, 9, 0), station(G, 93, 9, 0), station(G, 84, 9, 0, 1.3, -.07), station(G, 75, 9, 0, 3.4, -.22),   # lèvre tordue
      station(G, 69, 9, 0, .4, .02), station(G, BAS, 9, 16), station(D, BAS, -9, 16), station(D, HAUT, -9, 0)]
n = len(prof)
V = [v for s_ in st for v in s_]
F = [(k*n+j, (k+1)*n+j, (k+1)*n+j+1, k*n+j+1) for k in range(len(st)-1) for j in range(n-1)]
suie(maillage('Cadre', V, F, 'fonte', lisse=28), .5)

# ====================== 3. LA FEUILLE émaillée du jour et les anciennes, glissées derrière
def feuille(nom, x0, x1, z0, z1, y, mat, s, oeil=None, angle=0.0):
    c, sn = math.cos(angle), math.sin(angle); mx, mz = (x0+x1)/2, (z0+z1)/2
    pts = [(x0-mx, z0-mz), (x1-mx, z0-mz), (x1-mx, z1-mz), (x0-mx, z1-mz)]
    trous = [[(oeil-mx+1.1*math.cos(-t), z1-mz-2.0+1.1*math.sin(-t)) for t in np.arange(7)*2*math.pi/7]] if oeil is not None else []
    return suie(plaque(nom, [pts]+trous, .35, front(mx, mz, y)@Matrix.Rotation(angle, 4, 'Z'), mat, .08), s)
YF = -4.35                                               # nu de la feuille du jour
boite('Feuille', (0, -3.45, 87.75), (104, 1.8, 137.5), 'email_blanc', .35, sans='+y')['suie'] = .22
# languette de tirage, l'œil où passe la goupille du verrou
suie(plaque('Languette', [[(-5, 0), (5, 0), (3.6, 9.5), (-3.6, 9.5)], [(1.3*math.cos(-t), 5.8+1.3*math.sin(-t)) for t in np.arange(7)*2*math.pi/7]], .5, front(5, 155.5, -2.8), 'email_blanc', .08), .35)
# trois fournées d'avant, jamais retirées
feuille('Ancienne_rouge', -47, -9, 96, 167.2, -2.45, 'peinture_rouge', .55, -28, -.012)
feuille('Ancienne_bleue', -22, -1, 110, 164.0, -2.12, 'peinture_bleue', .6, None, .017)
feuille('Ancienne_rouille', -50, -12, 40, 162.8, -1.79, 'tole_rouillee', .5, -44)
# la lèvre tordue a laissé ressortir un coin de la rouge par-dessus l'affiche du jour
coin = [V3((-48.4, -4.7, 64)), V3((-45.6, -4.85, 70)), V3((-41.2, -6.6, 75.5)), V3((-43.4, -5.3, 79.5)), V3((-43.0, -5.0, 85)), V3((-48.4, -4.85, 91))]
suie(maillage('Coin_rouge', coin, [(0, 1, 3), (1, 2, 3), (0, 3, 5), (3, 4, 5)], 'peinture_rouge', lisse=20), .45)
# reste d'un mot embouti sur l'ancienne : deux jambages clairs, coupés par le pli
pl = np.linalg.solve([[1, coin[i].x, coin[i].z] for i in (0, 3, 5)], [coin[i].y for i in (0, 3, 5)])
for z, l in ((74.0, 3.4), (81.6, 2.8)):                 # collés à la facette (0, 3, 5)
    pts = [(-48.1, z-.9), (-48.1+l, z-.4), (-48.1+l, z+1.2), (-48.1, z+.7)]
    suie(maillage('Reste_lettre', [V3((x, pl[0]+pl[1]*x+pl[2]*zz-(-.25 if i == 0 else .04), zz)) for i, (x, zz) in enumerate(pts)], [(0, 1, 2, 3)], 'peinture_creme', lisse=20), .5)
suie(tuyau('Coin_chant', coin[:5], .3, 'tole_rouillee', lisse=False, n=3, bouts=False), .5)

# ====================== 4. CHAPEAU : joue avant moulurée, fente, deux sommiers d'angle
sec = [(-3.4, 148.0), (-6.4, 148.0), (-7.4, 149.6), (-5.8, 151.2), (-5.8, 157.0), (-7.2, 158.4), (-6.6, 160.4), (-3.4, 160.4)]
profile_x('Chapeau', -44, 44, sec, 'fonte', .6, bouts=False)
profile_x('Dosseret', -46, 46, [(0, 148), (-.75, 148), (-.75, 159.2), (0, 159.2)], 'fonte', .6, bouts=False)
for sg in (-1, 1):
    bloc = [(sg*44, 147.4), (sg*57, 147.4), (sg*57.8, 149), (sg*57.8, 159.6), (sg*55, 162.2), (sg*46, 162.2), (sg*44, 160.6)]
    if sg < 0: bloc = bloc[::-1]
    suie(plaque('Sommier', [bloc], 7.2, front(0, 0, -3.6), 'fonte', .5), .5)
# laiton poli aux deux lèvres de la fente, là où les feuilles frottent en descendant
barre('Levre_fente', (-43, -3.55, 160.3), (43, -3.55, 160.3), .45, 'laiton', .06, n=5)

# ====================== 5. VERROU à carré de 9 : pignon de 12, roue de 24, maneton, pêne
M = .4
C1 = (52.6, 152.6)                                       # pignon, sur le carré
C2 = (C1[0]-7.2*math.cos(math.radians(38)), C1[1]+7.2*math.sin(math.radians(38)))
a12 = math.atan2(C2[1]-C1[1], C2[0]-C1[0])
A1 = front(C1[0], C1[1], -8.0); ph1 = a12
roue('Pignon_verrou', M, 12, 1.1, A1@Matrix.Rotation(ph1, 4, 'Z'), 'acier', trou=.55, k=2)
B, ph2 = engrener(A1, M, 12, 24, a12, ph1)
roue('Roue_verrou', M, 24, .9, B@Matrix.Rotation(ph2, 4, 'Z'), 'laiton', trou=1.3, k=2)
for (cx, cz) in (C1, C2):
    barre('Arbre', (cx, -6.8, cz), (cx, -9.9, cz), .62, 'acier_poli', 0, n=6)
# pont qui tient les deux arbres
u = V3((C2[0]-C1[0], C2[1]-C1[1], 0)).normalized(); L = 7.2
cap = [(L+1.0*math.cos(t), 1.0*math.sin(t)) for t in np.linspace(-1.57, 1.57, 5)]+[(1.6*math.cos(t), 1.6*math.sin(t)) for t in np.linspace(1.57, 4.71, 6)]
suie(plaque('Pont_verrou', [cap], .5, front(C1[0], C1[1], -9.5)@Matrix.Rotation(a12, 4, 'Z'), 'fer_noir', .1), .3)
tour('Carre_9', [(1.0, 0), (.95, 1.2), (.7, 1.5), (0, 1.5)], front(C1[0], C1[1], -9.7)@Matrix.Rotation(.6, 4, 'Z'), 'acier_poli', 4)
# maneton sur la roue : il tire la goupille qui traverse l'œil de la languette
man = (C2[0]-3.0, C2[1]+.9)
barre('Maneton', (man[0], -8.2, man[1]), (man[0], -10.0, man[1]), .55, 'acier', 0, n=5)
suie(tuyau('Goupille', [P(1.0, 161.3, -2.8), P(36.0, 161.3, -2.8), P(39.0, 161.3, -5.5), P(39.6, 160.6, -9.2), P(man[0], man[1], -9.4)], .55, 'acier', lisse=False, n=5), .15)
for x in (14.0, 31.0):
    boite('Cavalier', (x, -3.5, 160.9), (2.2, 2.8, 2.6), 'fer_noir', .25)
texte('9', front(54.9, 156.9, -7.21), 3.0, 'laiton')

# ====================== 6. SCELLEMENTS : six oreilles, tire-fonds à tête carrée, coulures
rg = np.random.default_rng(5)
for sg in (-1, 1):
    for k, z in enumerate((27.0, 98.0, 137.0)):
        oreille = [(sg*55.5, z-4.2)]+[(sg*(57.0+3.0*math.cos(t)), z+3.2*math.sin(t)) for t in np.linspace(-1.2, 1.2, 3)]+[(sg*55.5, z+4.2)]
        if sg < 0: oreille = oreille[::-1]
        suie(plaque('Oreille', [oreille], 1.6, front(0, 0, -.8), 'fonte', .25), .5)
        mat = 'laiton' if (sg, k) == (-1, 1) else 'acier'                       # une vis remplacée
        vis((sg*57.3, -1.55, z), -UY, 1.15, mat, rondelle=(sg, k) == (-1, 1))
        if (sg, k) != (-1, 1):
            L_ = float(rg.uniform(6, 15))
            ruban('Coulure_oreille', [(sg*57.0, z-1.4), (sg*56.8, z-3.3)], [1.5, 1.2], -1.68, 'tole_rouillee', .3)
            ruban('Coulure_montant', [(sg*54.6, z-2), (sg*54.5, z-L_*.6), (sg*54.7, z-L_)], [1.3, .8, .15], -5.0, 'tole_rouillee', .25)
# vis fendues qui tiennent la lèvre rapportée : il en manque une, le trou reste
for sg in (-1, 1):
    for k, z in enumerate((36.0, 60.0, 105.0, 134.0)):
        x = sg*49.3
        if (sg, k) == (-1, 1): face('Trou_vis', [(x+.6*math.cos(t), z+.6*math.sin(t)) for t in np.arange(6)*math.pi/3], -6.93, 'trou')
        else: vis((x, -6.75, z), -UY, .75, 'acier', 'fendue', rondelle=False)

# ====================== 7. APPUI : larmier de zinc, deux consoles, trous d'égouttage, fonte agrafée
profile_x('Larmier', -53, 53, [(-4.0, 9.8), (-9.4, 7.2), (-9.4, 6.2), (-8.4, 6.6), (-4.0, 8.4)], 'zinc', .65)
for sg in (-1, 1):
    x = sg*41.0
    pts = [(0, 0), (-2.6, .2), (-3.6, 2.6), (-7.6, 6.2), (-7.6, 9.4), (0, 9.4)]        # (y, z)
    profile_x('Console', x-3, x+3, pts, 'fonte', .55)
    vis((x, -3.45, 2.9), V3((0, -.8, -.6)), .9, 'acier', rondelle=False)
for x in (-22.0, 25.0):
    boite('Egout', (x, -4.95, 15.2), (5.0, .3, 1.1), 'trou', .05, sans='+y')
    ruban('Calcaire', [(x, 14.8), (x+.3, 12.6), (x+.2, 10.6)], [2.6, 1.7, .5], -5.12, 'cendre', .15)
    ruban('Rouille_egout', [(x+1.3, 14.6), (x+1.5, 11.0)], [1.2, .2], -5.16, 'tole_rouillee', .2)
# la traverse a fendu au gel : trois agrafes chassées à chaud
fis = [(32.0, 19.6), (33.6, 17.6), (33.0, 15.6), (35.0, 13.6), (34.6, 11.8), (36.6, 9.6)]
ruban('Fissure', fis, [.2, .5, .6, .55, .45, .15], -5.05, 'trou', .3, .3)
for x, z, a in ((33.2, 18.0, .3), (33.6, 15.0, -.15), (34.9, 12.4, .25)):
    d = V3((math.cos(a), 0, math.sin(a)))*2.7; c = V3((x, -5.55, z))
    suie(tuyau('Agrafe', [c-d+V3((0, .9, 0)), c-d, c+d, c+d+V3((0, .9, 0))], .48, 'acier', lisse=False, n=4, bouts=False), .15)
# plaque de location
plaque_id((-6, -5.05, 16.0), -UY, [('0,1 TH PAR JOUR', 2.5)], 28, 4.8, 'laiton_mat')
for o in bpy.context.scene.objects:
    if o.type == 'FONT': o.data.resolution_u = 1

# ====================== 8. CROCHET de changement, pendu à son piton sur le montant droit
X, Y = 61.0, -6.0
suie(tuyau('Piton', [P(55.0, 118, -3.6), P(X+2.2, 118, -5.0), P(X+2.2, 118, -6.2), P(X-.4, 118, -6.0)], .65, 'acier', lisse=False, n=5), .2)
def maillon(c, a, b, ra, rb, r=.3):
    c = V3(c); a = V3(a); b = V3(b)
    return tuyau('Maillon', [c+a*ra*math.cos(t)+b*rb*math.sin(t) for t in np.linspace(0, 2*math.pi, 7)], r, 'acier', lisse=False, n=3, bouts=False)
maillon((X, Y, 116.4), UX, UZ, 1.4, 2.0, .38)
maillon((X, Y, 112.9), UY, UZ, 1.0, 1.9, .38)
maillon((X, Y, 109.5), UX, UZ, 1.0, 1.8, .38)
tour('Poignee', [(.5, 0), (1.25, .5), (1.05, 2), (1.05, 9), (1.35, 9.8), (.6, 10.6)], repere(P(X, 99.0, Y), UZ), 'laiton', 8)
barre('Tige', (X, Y, 99.4), (X, Y, 56), .6, 'acier', .1, n=6)
suie(tuyau('Bec', [P(X, 56.5, Y), P(X, 52.5, Y), P(X-1.4, 49.6, Y), P(X-4.0, 49.0, Y), P(X-5.8, 51.2, Y), P(X-5.4, 55.0, Y)], .75, 'acier_poli', lisse=False, n=5, rayons=[.7, .75, .75, .72, .6, .2]), .1)
boite('Pince_crochet', (58.6, -4.2, 66), (6.0, 4.6, 1.6), 'fer_noir', .25)
# la tige bat depuis des années : la fonte est polie en arc là où la main la rattrape
ruban('Polissage', [(54.4+19*math.sin(a)*.25, 66-19*math.cos(a)+19) for a in np.linspace(-.75, .75, 6)][::-1], [.3, .9, 1.2, 1.1, .7, .2], -5.0, 'acier_poli', .1)

# ====================== 9. RÉGLETTE : cols de cygne, capot ouïé, tube, coupe-circuit, câble
CY, CZ, R = -24.0, 172.6, 7.0                              # axe du capot
XL = 41.0
dl = V3((0, .60, -.80)).normalized()                       # vers l'affiche
a0 = math.atan2(-dl.z, -dl.y)                               # angle (y, z) du dos du capot
angs = [a0+math.radians(t) for t in (-108, -80, -48, -16, 16, 48, 80, 108)]
def coque(nom, r, x0, x1, mat, s, dedans=False):
    n = len(angs); V = [V3((x, CY+r*math.cos(a), CZ+r*math.sin(a))) for x in (x0, x1) for a in angs]
    F = [(i, i+1, n+i+1, n+i) for i in range(n-1)]
    F = [f[::-1] for f in F] if not dedans else F
    return suie(maillage(nom, V, F, mat, lisse=50), s)
# sens des faces : dehors pour la tôle peinte, dedans pour l'émail
def oriente(o, dehors):
    me = o.data
    p = me.polygons[len(me.polygons)//2]; c = o.matrix_world@p.center; nn = o.matrix_world.to_3x3()@p.normal
    if (nn.dot(V3((0, c.y-CY, c.z-CZ))) > 0) != dehors: me.flip_normals()
    return o
oriente(coque('Capot', R, -XL, XL, 'peinture_verte', .55), True)
oriente(coque('Reflecteur', R-.45, -XL, XL, 'email_blanc', .2, True), False)
for x in (-XL, XL):
    sec = [(CY+(R+.5)*math.cos(a), CZ+(R+.5)*math.sin(a)) for a in angs]
    profile_x('Joue_capot', x-.8, x+.8, sec, 'fer_noir', .45)
# rives roulées
for a in (angs[0], angs[-1]):
    barre('Rive', (-XL, CY+(R-.2)*math.cos(a), CZ+(R-.2)*math.sin(a)), (XL, CY+(R-.2)*math.cos(a), CZ+(R-.2)*math.sin(a)), .5, 'fer_noir', .06, n=5)
# ouïes : la chaleur sort par le haut, la suie s'y dépose
for x in (-27, -21, -15, 15, 21, 27):
    a = math.radians(80); rr = R+.06
    V = [V3((x+dx, CY+rr*math.cos(t), CZ+rr*math.sin(t))) for dx, t in ((-.8, a-.34), (.8, a-.34), (.8, a+.34), (-.8, a+.34))]
    oriente(maillage('Ouie', V, [(0, 1, 2, 3)], 'trou', lisse=20), True)
# virole rapportée : une brûlure a percé le capot, pièce de tôle et quatre rivets
a_p = [a0+math.radians(t) for t in (-70, -52, -34, -16)]
rp_ = [R-.12, R+.28, R+.28, R-.12]
V = [V3((x, CY+r*math.cos(a), CZ+r*math.sin(a))) for x in (-9, 4) for a, r in zip(a_p, rp_)]
o = suie(maillage('Piece', V, [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6)], 'tole', lisse=30), .35); oriente(o, True)
rivets([V3((x, CY+(R+.2)*math.cos(a), CZ+(R+.2)*math.sin(a))) for x in (-7.8, 2.8) for a in (a_p[1], a_p[2])],
       [V3((0, math.cos(a), math.sin(a))) for x in (-7.8, 2.8) for a in (a_p[1], a_p[2])], .7, 'cuivre')
# tube à filament entre deux douilles de porcelaine
ty, tz = CY+dl.y*1.6, CZ+dl.z*1.6
barre('Tube', (-34, ty, tz), (34, ty, tz), 1.7, 'verre_ambre', 0, n=12)
tuyau('Filament', [P(x, tz+(.45 if i % 2 else -.45), ty) for i, x in enumerate(np.linspace(-34.4, 34.4, 17))], .22, 'lampe', lisse=False, n=3, bouts=False)
for sg in (-1, 1):
    barre('Douille', (sg*33.5, ty, tz), (sg*37.5, ty, tz), 2.5, 'porcelaine', .3, n=6)
    barre('Patte_douille', (sg*37, ty, tz), (sg*40.6, ty, tz), 1.1, 'laiton', 0, n=4)
lampe((0, ty+dl.y*2.5, tz+dl.z*2.5), 45, (1.0, .66, .3), 3.5, d=tuple(dl), angle=160)
# cols de cygne et leurs pieds boulonnés sur les sommiers
for sg in (-1, 1):
    x = sg*XL
    A = [(sg*50, -5.0, 160.5), (sg*49, -7.0, 169), (sg*46, -11.5, 176.5), (sg*42.5, -17.0, 177.8), (sg*41.5, CY+4.2, CZ+3.4)]
    suie(tuyau('Col_de_cygne', lissage([V3(p) for p in A], 8), 1.25, 'fer_noir', lisse=False, n=5), .5)
    tour('Pied_col', [(2.7, 0), (2.7, 1.2), (1.8, 2.0), (1.6, 3.0)], repere(P(sg*50, 161.8, -4.8), UZ), 'fonte', 8)
    barre('Axe_capot', (sg*40.6, CY+4.2, CZ+3.4), (sg*43.4, CY+4.2, CZ+3.4), 1.5, 'laiton', 0, n=6)
# papillon de serrage du capot, côté droit : on le desserre pour changer le tube
for k in (-1, 1):
    boite('Papillon', (43.65, CY+4.2+k*1.7, CZ+3.4), (.7, 2.6, 1.9), 'laiton', .2)
# entrée de courant : isolateur au mur, coupe-circuit sur le sommier gauche, gaine jusqu'au capot
tour('Isolateur', [(2.4, 0), (2.4, 1.0), (1.5, 1.6), (2.2, 2.4), (1.2, 3.6), (.7, 3.8)], repere(P(-59, 141, 0), -UY), 'porcelaine', 8)
boite('Coupe_circuit', (-50.6, -8.6, 153.6), (6.4, 3.0, 9.0), 'porcelaine', .7)
for z in (151.0, 156.2): vis((-50.6, -10.05, z), -UY, .65, 'laiton', 'fendue', rondelle=False)
boite('Barrette', (-50.6, -10.2, 153.6), (1.2, .4, 3.6), 'cuivre', .08)
def gaine(pts, n=8):
    return suie(tuyau('Gaine', lissage([V3(p) for p in pts], n), .7, 'bitume', lisse=False, n=4, bouts=False), .5)
gaine([(-59, -3.4, 141), (-59.2, -6.4, 144), (-55, -9.4, 146), (-50.8, -8.8, 149.4)], 6)
gaine([(-50.6, -8.8, 158), (-52.5, -8.4, 163), (-52, -8.8, 170), (-48, -13.5, 176), (-44, -20, 176.5), (-41.5, -22.5, 175.5)], 10)
for p, d in (((-48.2, -11.6, 175), (1, -1.2, .8)),):
    collier(V3(p), V3(d), 1.45, 'laiton')

# ====================== 10. TRACES : coulures sous le chapeau, griffures du crochet, mot gratté
Yg = -4.74                                                # à 2 mm devant la plaque émaillée du jeu
for x, L_, w in ((-33.0, 27.0, 2.3), (-30.2, 13.0, 1.2), (19.5, 41.0, 1.7), (39.0, 17.0, 2.6)):
    zs = [148.2, 148.2-L_*.35, 148.2-L_*.7, 148.2-L_]
    ruban('Coulure_feuille', [(x+dx, z) for dx, z in zip((0, .35, -.1, .25), zs)], [w, w*.55, w*.4, w*.12], Yg, 'tole_rouillee', .2, .45)
    ruban('Coulure_goutte', [(x+.25, zs[-1]+.3), (x+.3, zs[-1]-1.2)], [w*.35, w*.45], Yg-.01, 'tole_rouillee', .4, .45)
def griffe(pts, w, y=Yg, mat='fer_noir'):
    n = len(pts); ruban('Griffe', pts, [w*math.sin(math.pi*(i+.35)/(n-.3)) for i in range(n)], y, mat, .3, .45)
# le bec a dérapé sous l'œil de la languette, deux fois
griffe([(4.0, 147.5), (2.2, 143.5), (-.8, 140.6), (-4.6, 139.4)], .55)
griffe([(6.6, 147.2), (5.4, 144.0), (3.2, 141.6)], .4, Yg-.02)
# un mot gratté à la pointe dans la phrase du prix : l'émail est parti jusqu'au fer
for k, (ax, az, bx, bz, w) in enumerate(((4, 58.2, 17, 60.4, .7), (6, 61.6, 14, 55.8, .5), (10, 56.0, 27, 58.8, .9), (13, 61.0, 22, 55.2, .45),
                                         (15, 57.6, 30, 60.2, .55), (21, 61.4, 25.5, 56.4, .6), (3, 56.8, 9, 60.8, .4))):
    y = Yg-.008*k; d = V3((bx-ax, 0, bz-az)); e = V3((-d.z, 0, d.x)).normalized()*w/2
    a_, b_ = V3((ax, y+.45, az)), V3((bx, y, bz)); m_ = V3((ax+d.x*.45, y, az+d.z*.45+(.35 if k % 2 else -.3)))
    suie(maillage('Gratte', [a_, m_-e, b_, m_+e], [(0, 1, 2, 3)], 'fer_noir' if k % 3 else 'tole_rouillee', lisse=20), .45)
# éclats d'émail aux coins, là où la feuille cogne en tombant dans la gorge
def eclat(x, z, r, ph, mat='tole_rouillee', y=Yg-.05):
    face('Eclat', [(x+r*(1+.45*math.sin(ph+i*2.3))*math.cos(2*math.pi*i/7), z+r*(.8+.35*math.sin(ph+i*3.7))*math.sin(2*math.pi*i/7)) for i in range(7)], y, mat, .2, .45)
eclat(-45.4, 27.8, 2.2, .7); eclat(44.8, 143.6, 1.7, 2.9); eclat(46.0, 30.0, 1.2, 4.6); eclat(-45.2, 28.0, 1.2, .7, 'fonte', Yg-.08)

panneau('rec_melasse', (0, -2.4, 86.0), (0, -1, 0), 106.0)           # le jeu lui donne 2 cm d'épaisseur : nu à y = -4,5
ancre('interaction', (C1[0], -10.5, C1[1]), (0, -1, 0), action='changer_affiche')
ancre('interaction', (0, -6.0, 90.0), (0, -1, 0), action='lire')
exporter(dict(titre="Cadre d'affiche", resume="cadre de fonte à gorge, affiche émaillée glissée par le haut, verrou à carré, réglette à filament",
              fiche='docs/ville/architecture/signaletique-et-enseignes.md'), au_sol=False, taille=(120, 0, 180))
