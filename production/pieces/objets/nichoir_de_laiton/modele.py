# Nichoir de laiton (BES-MEN-PHAL) : un locataire le visse au-dessus d'un tuyau tiède pour vendre le noir des phalènes de suie.
# Énergie : air tiède montant à 1 ou 2 m/s, pris par la hotte. Transformation : il traverse les deux grilles, les phalènes
# s'y remontent ; la suie brossée aux peignes tombe au tiroir. Mouvement : fléau, secteur denté 36/12, drapeau.
# Chaleur perdue : l'air sort sous le toit de cadrans. Entretien : le locataire vide à dix, visse, rapièce, enchaîne.
# Repère : dos en y = 0, hotte en z = 0 (au-dessus du tuyau), avant vers -Y.
import sys, os, math; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
demarrer('nichoir_de_laiton', 'objet')
import base as _base

def vis(p, n, r=.45, mat='acier', tete='carree'):
    F = repere(p, n, (p[0]*7+p[2]*13) % 3.1)
    V = [(a*r*s_, b*r*s_, z) for z, s_ in ((-r*.4, 1.0), (r*.9, .8)) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    maillage('Vis', V, [(4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], mat, lisse=20.).matrix_world = F
    if tete == 'fendue': maillage('Fente', [(-r, -r*.2, r*.91), (r, -r*.2, r*.91), (r, r*.2, r*.91), (-r, r*.2, r*.91), (0, 0, r*.5)], [(0, 1, 2, 3), (0, 1, 4)], 'trou').matrix_world = F
def barre(nom, a, b, r, mat, n=6): return tour(nom, [(0, 0), (r, 0), (r, (V3(b)-V3(a)).length), (0, (V3(b)-V3(a)).length)], repere(V3(a), V3(b)-V3(a)), mat, n)
def boite(nom, c, d, mat, b=0, Mx=None):
    if b >= .4: return _base.boite(nom, c, d, mat, b, Mx)
    h = [v/2 for v in d]; V = [(c[0]+i*h[0], c[1]+j*h[1], c[2]+k*h[2]) for i in (-1, 1) for j in (-1, 1) for k in (-1, 1)]
    o = maillage(nom, V, [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)], mat, lisse=20.)
    if Mx is not None: o.matrix_world = Mx
    return o
def roue_(nom, m, z, ep, Mx, mat, arc=None, phase=0.0):
    """roue ou secteur denté léger, inscrit au registre du contrôle (dents seulement sur l'arc utile)"""
    rp = m*z/2; ra = rp+m; rf = rp-1.2*m; P = []; pas = math.tau/z
    for i in range(z):
        t = phase+i*pas
        if arc and not (arc[0] <= (t % math.tau) <= arc[1]): P.append((rf*.82*math.cos(t), rf*.82*math.sin(t))); continue
        for u, rr in ((-.34, rf), (-.14, ra), (.14, ra), (.34, rf)): P.append((rr*math.cos(t+u*pas), rr*math.sin(t+u*pas)))
    V = [(x, y, e) for e in (-ep/2, ep/2) for x, y in P]+[(0, 0, -ep/2), (0, 0, ep/2)]; n = len(P); F = []
    for i in range(n):
        j = (i+1) % n; F += [(i, j, j+n, i+n), (2*n, j, i), (2*n+1, i+n, j+n)]
    o = maillage(nom, V, F, mat, lisse=25.); o.matrix_world = Mx
    ENGRENAGES.append(dict(o=o, m=m, z=z, ep=ep, tours=0.0, M=Mx.copy())); return o
from meca import ENGRENAGES
def face(x, y, z): return base3((x, y, z), UX, -UY)

# poinçons à traits droits (grille 4 x 6), frappés au burin
G = dict(A='00 04 26 44 40|02 42', D='00 06 26 44 42 20 00', E='46 06 00 40|03 33', I='10 30|20 26|16 36', N='00 06 40 46', O='01 05 16 36 45 41 30 10 01',
    R='00 06 36 45 44 33 03|23 40', S='45 36 16 05 04 13 33 42 41 30 10 01', V='06 20 46', X='00 46|06 40', H='00 06|40 46|03 43', t='16 11 20 30|04 34', h='00 06|03 23 32 30')
G.update({'0':'01 05 16 36 45 41 30 10 01', '1':'04 26 20|10 30', '2':'05 16 36 45 44 00 40', '3':'06 46 23 33 42 41 30 10 01', '4':'30 36 02 42',
    '5':'46 06 03 33 42 41 30 00', '6':'36 14 02 01 10 30 41 42 33 03', '7':'06 46 10', '8':'13 04 05 16 36 45 44 33 13 02 01 10 30 41 42 33', '9':'10 32 44 45 36 16 05 04 13 43', ',':'21 10', '=':'02 42|04 44'})
def poincon(txt, Mx, h, mat='encre', ep=.14):
    u = h/6; av = 5.6*u; x0 = -(len(txt)*av-1.6*u)/2; w = h*ep; V = []; Q = []
    for i, c in enumerate(txt):
        for trait in G.get(c, '').split('|'):
            P = [(x0+i*av+int(q[0])*u, (int(q[1])-3)*u) for q in trait.split()]
            for a, b in zip(P, P[1:]):
                dx, dy = b[0]-a[0], b[1]-a[1]; l = math.hypot(dx, dy) or 1; dx, dy = dx/l*w/2, dy/l*w/2; k = len(V)
                V += [(a[0]-dx+dy, a[1]-dy-dx, 0), (b[0]+dx+dy, b[1]+dy-dx, 0), (b[0]+dx-dy, b[1]+dy+dx, 0), (a[0]-dx-dy, a[1]-dy+dx, 0)]; Q.append((k, k+1, k+2, k+3))
    if V:                                                   # la pointe du burin, au fond, ancre la gravure
        k = len(V); x, y = V[0][:2]; V += [(x, y, 0), (x+w, y, 0), (x+w/2, y, -.25)]; Q.append((k, k+1, k+2))
        maillage('Poincon', V, Q, mat).matrix_world = Mx

def cadran_plat(Mx, rx, ry, nombres, a0=200, a1=-20, envers=True, fond='peinture_creme', jonc='laiton', dos=False, z0=0.0, n=12):
    """boîtier de manomètre aplati : jonc embouti, fond émaillé, graduations et chiffres restés à l'envers"""
    S = Mx @ Matrix.Translation((0, 0, z0)) @ Matrix.Diagonal((1.0, ry/rx, 1.0, 1.0))
    tour('Jonc', [(rx-1.5, .1), (rx-.6, 1.05), (rx, -.6)], S, jonc, n)
    tour('Fond_cadran', [(rx-1.15, .28), (0, .28)], S, fond, n)
    if dos: tour('Dos_cadran', [(0, -.6), (rx, -.6)], S, 'laiton_mat', n)
    V = []; Q = []
    for k in range(11):
        a = math.radians(a0+(a1-a0)*k/10); r0 = rx*(.66 if k % 5 == 0 else .74); r1 = rx*.84; w = .28 if k % 5 == 0 else .14
        c, s = math.cos(a), math.sin(a); i = len(V)
        V += [(r0*c+w*s, r0*s-w*c, .29), (r1*c+w*s, r1*s-w*c, .29), (r1*c-w*s, r1*s+w*c, .29), (r0*c-w*s, r0*s+w*c, .29)]; Q.append((i, i+1, i+2, i+3))
    i = len(V); x, y = V[0][:2]; V += [(x, y, .29), (x+.2, y, .29), (x+.1, y, .05)]; Q.append((i, i+1, i+2))
    maillage('Graduations', V, Q, 'encre').matrix_world = S
    for j, t in enumerate(nombres):
        a = math.radians(a0+(a1-a0)*j/max(1, len(nombres)-1)); c, s = math.cos(a), math.sin(a)
        M = Mx @ Matrix.Translation((rx*.48*c, ry*.48*s, z0+.3))
        if envers: M = M @ Matrix.Rotation(math.pi, 4, 'Z')
        poincon(t, M, min(rx, ry)*.17, 'encre', .2)

# ============================================================ hotte évasée (z 0..22)
def anneau(x0, x1, y0, y1, z): return [(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)]
BAS, COL, HAUT = (-30, 6, -38, -4), (-25, 2, -33, -9), (-25, 2, -33, -9)
def coque(nom, rings, mat, inverse=False):
    V = [p for r in rings for p in r]; F = []
    for i in range(len(rings)-1):
        for k in range(4):
            a = i*4+k; b = i*4+(k+1) % 4; q = (a, b, b+4, a+4); F.append(q[::-1] if inverse else q)
    return maillage(nom, V, F, mat, lisse=20.)
ext = [anneau(*BAS, 0), anneau(*COL, 16.5), anneau(*HAUT, 22.6)]
dedans = [anneau(BAS[0]+.7, BAS[1]-.7, BAS[2]+.7, BAS[3]-.7, 0), anneau(COL[0]+.7, COL[1]-.7, COL[2]+.7, COL[3]-.7, 16.5), anneau(COL[0]+.7, COL[1]-.7, COL[2]+.7, COL[3]-.7, 22.6)]
coque('Hotte', ext, 'cuivre'); coque('Hotte_suie', dedans, 'charbon', True)
# lèvre roulée et cornières d'arête rivetées
for a, b in zip(ext[0], ext[0][1:]+ext[0][:1]): barre('Levre', a, b, .75, 'laiton_mat', 4)
for k in range(4):
    barre('Cornier', ext[0][k], ext[1][k], .55, 'laiton', 4)
    for t in (.25, .75):
        p = V3(ext[0][k]).lerp(V3(ext[1][k]), t); vis(p+V3((0, -.2 if k < 2 else .2, 0)), (0, -1 if k < 2 else 1, .3), .42, 'bronze')
barre('Cerclage_col', (COL[0]-.2, COL[2]-.2, 16.8), (COL[1]+.2, COL[2]-.2, 16.8), .7, 'fer_noir')
# façade de la hotte : un cadran entier, penché avec la tôle
nh = V3((0, -16.5, 5.0)).normalized()
Mh = base3(V3((-12, (BAS[2]+COL[2])/2, 8.2))+nh*.1, UX, nh)
cadran_plat(Mh, 10.5, 7.6, ['8', '16'], 205, -25)
for x in (-8.5, 8.5): vis(Mh @ V3((x, -4.0 if x < 0 else 4.0, .5)), nh, .55, 'acier' if x < 0 else 'fer_noir', 'fendue')
# rapiéçage sur le flanc gauche, vis dépareillées
ng = V3((-16.5, 0, 5.0)).normalized()
Mg = base3(V3((-27.6, -20, 7.6))+ng*.25, UY, ng)
plaque('Rapiece', [[(-7, -4.4), (6, -5), (7, 4), (-6, 5)]], .45, Mg, 'tole_rouillee', .1)
for i, (x, y) in enumerate(((-5.6, -3.2), (4.8, -3.7), (5.6, 2.8), (-4.8, 3.6))):
    vis(Mg @ V3((x, y, .3)), ng, (.55, .4, .62, .45)[i], ('acier', 'bronze', 'fer_noir', 'cuivre')[i], 'fendue' if i % 2 else 'carree')

# ============================================================ caisson à air et deux gradins
Z1, Z2 = 31.0, 46.0                # dessus des grilles
# plancher du caisson, percé au-dessus de la hotte
plaque('Plancher_caisson', [[(-29.5, -40), (29.5, -40), (29.5, -1), (-29.5, -1)], [(-24, -10), (1.5, -10), (1.5, -32), (-24, -32)]], .6, Matrix.Translation((0, 0, 22.3)), 'laiton_mat', .1)
boite('Contremarche_bas', (0, -40.0, 25.8), (59, .6, 7.4), 'laiton_mat', .15)
for x in (-27.6, 15, 27.6): vis((x, -40.35, 28.4), -UY, .35, 'bronze' if x < 20 else 'acier')
# contremarche haute : dos d'un grand boîtier, graduations à l'envers
boite('Contremarche_haute', (0, -21.6, 37.3), (59, .6, 14.6), 'peinture_noire', .15)
cadran_plat(face(-9.6, -22.0, 37.2), 9.4, 6.4, ['10'], 165, 15, dos=False)
cadran_plat(face(10.4, -22.0, 36.8), 8.6, 6.0, ['20'], 150, 30, jonc='bronze')
for x, z in ((-25, 42), (25, 33.8), (.6, 42.6)): vis((x, -22.0, z), -UY, .55, 'fer_noir' if x > 0 else 'acier', 'fendue')

def grille(y0, y1, z, nom):
    for x in np.arange(-27.4, 27.5, 3.42): boite(nom, (x, (y0+y1)/2, z-.55), (.8, y1-y0-1.2, 1.0), 'fer_noir')
    for y in (y0+.7, y1-.7): boite(nom+'_rive', (0, y, z-.6), (58.6, 1.4, 1.2), 'laiton', .25)
    boite(nom+'_entretoise', (0, (y0+y1)/2, z-1.0), (58, .7, .7), 'fer_noir')
    for x in (-29.0, 29.0): boite(nom+'_joue', (x, (y0+y1)/2, z-.6), (1.4, y1-y0, 1.2), 'laiton', .25)
grille(-41.2, -21.6, Z1, 'Grille_bas'); grille(-21.8, -2.2, Z2, 'Grille_haut')

# bagues usées : trois places par gradin ; le métal nu où les griffes accrochent
PLACES = []
for z, yc in ((Z1, -31.4), (Z2, -12.0)):
    for i, x in enumerate((-18.6, 0, 18.6)):
        k = len(PLACES); PLACES.append((x, yc, z))
        F = repere((x, yc, z), UZ)
        tour('Bague', [(8.7, -.1), (8.1, .55), (7.45, -.1)], F, 'laiton_mat', 12)
        a0 = (k*1.7) % 6.28
        for s in range(2):
            a = a0+s*2.6; pts = [(x+8.15*math.cos(a+t), yc+8.15*math.sin(a+t), z+.62) for t in np.linspace(0, .6+.15*((k+s) % 3), 3)]
            tuyau('Griffure', pts, .3, 'acier_poli', lisse=False, n=4)

# volets de grille : lames sur axes, tirées par un ressort bilame (ils se ferment au froid)
VOLETS = []
for nom, y, z in (('volet_1', -36.4, 27.0), ('volet_2', -27.0, 27.0), ('volet_3', -17.0, 42.0), ('volet_4', -8.0, 42.0)):
    pv = pivot(nom, (0, y, z), None, None); VOLETS.append((pv, y, z))
    with pris(pv):
        barre('Axe_volet', (-30.6, y, z), (29.8, y, z), .45, 'acier_poli', 6)
        for x0 in (-27.6, -8.8, 10.0): boite('Lame', (x0+8.8, y, z), (17.4, 6.4, .35), 'tole' if x0 != 10.0 or y < -30 else 'fer_blanc')
        boite('Manivelle', (-30.4, y, z-1.9), (.6, 1.3, 4.6), 'fer_noir', .2)
        vis((-30.75, y, z-3.6), -UX, .42, 'bronze')
TRINGLES = []
for i, (a, b) in enumerate(((0, 1), (2, 3))):
    y_a, z_a = VOLETS[a][1], VOLETS[a][2]; y_b = VOLETS[b][1]
    tr = pivot('tringle_%d' % (i+1), (-31.0, y_a, z_a-3.6), None, None); TRINGLES.append(tr)
    with pris(tr): barre('Tringle', (-31.0, y_a-.8, z_a-3.6), (-31.0, y_b+.8, z_a-3.6), .35, 'acier', 5)
# le bilame : spirale laiton et acier calée sur l'axe de tête, sa queue vissée à la joue
y, z = VOLETS[0][1], VOLETS[0][2]
tuyau('Bilame', [(-30.9, y+(0.7+t*.42)*math.cos(t), z+(0.7+t*.42)*math.sin(t)) for t in np.linspace(0, 4.3*math.pi, 20)], .3, 'laiton', lisse=False, n=4, bouts=False)
barre('Queue_bilame', (-30.9, y-.2+6.4*math.cos(4.3*math.pi), z+6.4*math.sin(4.3*math.pi)), (-29.6, y+6.4, z), .35, 'laiton', 5)
vis((-30.1, y+6.4, z), -UX, .55, 'acier', 'fendue')

# râteliers de peignes : derrière chaque rang, la suie brossée tombe entre les barreaux
for z, y in ((Z1, -22.9), (Z2, -2.6)):
    boite('Porte_peigne', (0, y+.8 if z > 40 else y+.45, z+5.4), (57.6, 2.0 if z > 40 else 1.2, 1.3), 'bronze', .25)
    V = []; Q = []
    for i, x in enumerate(np.arange(-27.0, 27.1, 2.0)):
        if i == 20 and z < 40: continue                       # dent cassée
        k = len(V); V += [(x-.32, y+.1, z+5.0), (x+.32, y+.1, z+5.0), (x+.12, y-1.7, z+1.0), (x-.12, y-1.7, z+1.0), (x, y+.5, z+4.9)]
        Q += [(k, k+3, k+2, k+1), (k+1, k+2, k+4), (k+3, k, k+4), (k+2, k+3, k+4)]
    maillage('Peigne', V, Q, 'acier', lisse=20.)
    for x in (-28.2,): vis((x, y-.2, z+5.4), -UY, .6, 'fer_noir')

# ============================================================ joues (boîtiers aplatis), dos et toit
for s in (-1, 1):
    x = s*29.6
    plaque('Joue', [[(-1, 22.2), (-40.3, 22.2), (-40.3, 31.2), (-24, 33.5), (-22.5, 45), (-19, 60), (-1, 71)]], .7, base3((x, 0, 0), UY, UX), 'laiton_mat' if s < 0 else 'peinture_verte', .2)
    Ms = base3((x+s*.3, -11.5 if s < 0 else -11.0, 49.5 if s < 0 else 49.0), UY if s > 0 else -UY, UX*s)
    cadran_plat(Ms, 8.6, 9.6, ['5'] if s < 0 else ['40'], 210, -30, jonc='laiton' if s < 0 else 'bronze', fond='peinture_creme' if s < 0 else 'email_blanc')
    for y, z in ((-38, 24.2), (-3, 66.0)): vis((x+s*.4, y, z), UX*s, .55, 'fer_noir' if s < 0 else 'acier', 'fendue' if (y+z) > 40 else 'carree')
# joue gauche fendue au gel : une tôle rapportée, quatre rivets
plaque('Piece_joue', [[(-36, 23.6), (-25, 23.2), (-24.4, 31), (-35, 30)]], .35, base3((-30.0, 0, 0), UY, UX), 'zinc', .1)
for y, z in ((-34.6, 25), (-26, 24.6), (-26, 29.6), (-33.8, 28.8)): vis((-30.15, y, z), -UX, .45, 'bronze' if y < -30 else 'acier')
# dos : deux fonds de boîtiers rivetés, quatre pattes vissées au mur
plaque('Dos', [[(-29, 22.5), (29, 22.5), (29, 68), (17, 71), (-17, 71), (-29, 68)]], .7, face(0, -.75, 0), 'tole', .15)
for x, z, m, r, t in ((-29.8, 58, 'acier', 1.0, 'fendue'), (29.8, 58, 'fer_noir', .8, 'carree'), (-29.8, 27, 'bronze', .75, 'fendue'), (29.8, 27, 'acier', 1.05, 'carree')):
    boite('Patte', (x*.94, -.7, z), (3.2, 1.0, 4.2), 'fer_noir', .2); vis((x, -1.25, z), -UY, r, m, t)

# toit : deux cadrans penchés, celui de gauche recouvre l'autre ; l'eau de condensation file vers l'avant
for s, zc, col in ((-1, 64.8, 'laiton'), (1, 63.4, 'bronze')):
    n = V3((s*.07, -.56, .83)).normalized()
    M = base3((s*15.5, -15.0, zc), UX, n)
    cadran_plat(M, 15.0, 15.2, ['4', '8'] if s < 0 else ['100'], 215, -35, jonc=col, fond='peinture_creme' if s < 0 else 'email_blanc', dos=True, n=12)
    barre('Moyeu_toit', M @ V3((0, 0, 0)), M @ V3((0, 0, 1.5)), 1.5, 'laiton', 8)
    boite('Aiguille_morte', (s*3.2, 0, 1.2), (8.6 if s < 0 else 5.0, .7, .25), 'fer_noir', 0, M)
    vis(M @ V3((0, 0, 1.55)), n, .7, 'acier' if s < 0 else 'cuivre', 'fendue')
    boite('Console_toit', (s*28.6, -12, zc-2.0), (2.0, 9, 7.6), 'fer_noir', .3)
boite('Faitiere', (0, -3.4, 70.4), (7, 6, 2.0), 'laiton_mat', .4)
# crochet de pose, forgé, passé dans la faîtière
tuyau('Crochet', [(0, -2.6, 70), (0, -2.6, 74.6), (0, -4.2, 77.2), (0, -7.2, 77.0), (0, -8.2, 73.8)], .95, 'fer_noir', n=4)
tour('Collet', [(1.9, 0), (1.0, 1.6)], repere((0, -2.6, 71.2), UZ), 'laiton', 8)

# ============================================================ goulotte, tiroir, fléau, secteur 36/12, drapeau
XT, YT = 15.0, -28.0
tuyau('Goulotte', [(XT, YT, 22.4), (XT, YT, 19.4), (XT, YT-.4, 18.2)], 2.3, 'tole', lisse=False, n=8, bouts=False)
tour('Col_goulotte', [(3.0, -.5), (3.0, .5), (2.2, .7)], repere((XT, YT, 21.8), UZ), 'laiton', 10)
XP, ZP, YF = 25.0, 20.6, -40.6
fleau = pivot('fleau', (XP, YF, ZP), None, None)
# chape du couteau, pendue au plancher du caisson
for y in (YF+1.1,):
    boite('Chape', (XP, y, 21.6), (2.2, .7, 2.8), 'fer_noir', .2)
barre('Couteau', (XP, YF+2.2, ZP), (XP, YF-1.1, ZP), .55, 'acier_poli', 8)
with pris(fleau):
    boite('Fleau', ((XT+30.0)/2, YF, ZP), (30.0-XT+1.2, .8, 1.3), 'laiton', .2)
    barre('Bras_tiroir', (XT, YF, ZP), (XT, YT, ZP), .5, 'fer_noir', 6)
    tour('Contrepoids', [(0, -1.3), (1.9, 0), (0, 1.3)], repere((29.6, YF, ZP-2.6), UZ), 'fonte', 10)
    barre('Tige_poids', (29.6, YF, ZP), (29.6, YF, ZP-1.6), .3, 'acier', 5)
    M36 = face(XP, YF-.75, ZP)
    roue_('Secteur', .2, 36, .6, M36, 'laiton', arc=(math.radians(35), math.radians(150)))
    boite('Moyeu_secteur', (XP, YF-.75, ZP), (2.0, 1.0, 2.0), 'bronze', .3)
_, ph = engrener(face(XP, YF-.75, ZP), .2, 36, 12, math.pi/2)
M12 = face(XP, YF-.75, ZP+4.8)
drap = pivot('drapeau', (XP, YF-.75, ZP+4.8), None, None)
boite('Palier_drapeau', (XP, YF+.55, ZP+5.0), (2.0, 1.4, 2.4), 'bronze', .3)
barre('Arbre_drapeau', (XP, YF+.6, ZP+4.8), (XP, YF-2.3, ZP+4.8), .4, 'acier_poli', 8)
with pris(drap):
    roue_('Pignon_drapeau', .2, 12, .7, M12, 'acier', phase=ph)
    zf = ZP+4.8; yd = YF-1.8
    barre('Hampe', (XP+.6, yd, zf), (XP-12.6, yd, zf), .42, 'acier', 6)
    plaque('Drapeau', [[(-12.8, .2), (-5.0, .2), (-5.0, 5.2), (-12.2, 5.4), (-12.8, 4.4)]], .4, face(XP, yd, zf), 'email_blanc', .1)
    poincon('10', face(XP-8.8, yd-.23, zf+2.7), 2.8, 'encre', .2)
    boite('Eclat', (XP-12.0, yd-.22, zf+4.7), (1.2, .06, .8), 'fer_noir')
# tiroir : pendu à la traverse du fléau, il reste d'aplomb
tiroir = pivot('tiroir', (XT, YT, ZP), fleau, None)
with pris(tiroir):
    barre('Traverse', (XT-7.6, YT, ZP), (XT+7.6, YT, ZP), .5, 'acier', 6)
    for s in (-1, 1):
        boite('Etrier', (XT+s*7.4, YT, 16.9), (.5, 1.4, 7.4), 'acier')
        vis((XT+s*7.75, YT, 14.2), UX*s, .55, 'bronze')
        boite('Flanc', (XT+s*6.95, YT, 12.2), (.6, 16, 6.8), 'tole', .1)
    boite('Fond_tiroir', (XT, YT, 9.1), (14.2, 16, .6), 'tole', .1)
    boite('Arriere', (XT, YT+7.7, 12.2), (13.6, .6, 6.8), 'tole', .1)
    boite('Devant', (XT, YT-8.1, 12.2), (15.2, 1.0, 7.6), 'laiton', .35)
    # prise polie par les doigts
    for s in (-1, 1): barre('Pied_prise', (XT+s*3.2, YT-8.5, 13.0), (XT+s*3.2, YT-10.4, 13.0), .45, 'laiton_mat', 6)
    barre('Prise', (XT-4.0, YT-10.4, 13.0), (XT+4.0, YT-10.4, 13.0), .75, 'acier_poli', 8)
    boite('Plaque_tarif', (XT, YT-8.7, 10.3), (11.6, .2, 2.4), 'email_blanc', .05)
    poincon('10 = 0,2 th', face(XT, YT-8.83, 10.3), 1.2, 'encre', .15)
    # traînée de suie débordée par l'angle droit
    for dx, l, w in ((5.6, 6.4, .9), (6.5, 4.2, .6)):
        maillage('Coulure', [(XT+dx-w/2, YT-8.61, 15.9), (XT+dx+w/2, YT-8.61, 15.9), (XT+dx+.1, YT-8.55, 15.9-l)], [(0, 2, 1)], 'charbon')
    rng = np.random.default_rng(10)
    for i in range(10):                                    # dix boulettes : le compte y est
        x = XT-4.6+(i % 4)*3.05+rng.uniform(-.4, .4); y = YT-5.4+(i//4)*4.6+rng.uniform(-.5, .5); r = 1.35+rng.uniform(-.2, .2)
        z = 9.3
        tour('Boulette', [(0, 0), (r, r*.6), (r*.8, r*1.5), (0, r*1.9)], repere((x, y, z), (rng.uniform(-.3, .3), rng.uniform(-.3, .3), 1)), 'charbon', 4)
# tôle de garde derrière le tiroir : la traînée noire y reste
plaque('Garde', [[(6.5, 2.5), (22, 3.5), (23, 22.5), (6, 22.5)]], .6, face(0, -1.0, 0), 'laiton_mat', .15)
for i, (dx, w, bas) in enumerate(((-3.4, 2.6, 3.6), (0.2, 4.4, 4.2), (3.6, 1.8, 7.5))):
    maillage('Trainee', [(XT+dx-w/2, -1.32, 17), (XT+dx+w/2, -1.32, 17), (XT+dx+w*.12, -1.32, bas), (XT+dx-w*.2, -1.32, bas+1.2), (XT+dx, -1.1, 16)], [(0, 3, 2, 1), (0, 1, 4)], 'charbon')
for x, z in ((8, 4.4), (21, 5.4), (21.4, 19)): vis((x, -1.4, z), -UY, .5, 'acier' if z < 10 else 'cuivre')

# plaque du locataire sur la contremarche basse, et comptes rayés au clou
boite('Plaque_loc', (-10, -40.38, 25.2), (21, .25, 4.0), 'laiton', .1)
poincon('VIDER A DIX', face(-10, -40.52, 25.2), 2.3, 'encre', .15)
for x in (-19.6,): vis((x, -40.45, 25.2), -UY, .4, 'acier', 'fendue')
for k, x in enumerate((3.4, 4.3, 5.2, 6.1)):
    boite('Trait', (x, -40.31, 25.0+.2*(k % 2)), (.22, .05, 3.0), 'acier_poli')
maillage('Barre_traits', [(2.6, -40.31, 24.0), (6.8, -40.31, 26.0), (6.8, -40.31, 26.35), (2.6, -40.31, 24.35)], [(0, 1, 2, 3)], 'acier_poli')

# chaîne contre le vol : de l'œil de la joue gauche à l'anneau scellé au mur
def anneau_(c, axe, R, r, mat): tuyau('Oeil', [V3(c)+repere((0, 0, 0), axe).to_3x3() @ V3((R*math.cos(a), R*math.sin(a), 0)) for a in np.linspace(0, math.tau, 7)], r, mat, lisse=False, n=5, bouts=False)
A, B = V3((-30.6, -12, 34.0)), V3((-30.6, -2.0, 10.0))
anneau_(A, UX, 1.6, .45, 'fer_noir')
boite('Scellement', (-30.0, -.7, 10.0), (4.0, 1.4, 4.4), 'fer_noir', .3); barre('Tige_scel', (-30.6, -1, 10.0), (-30.6, -2.2, 10.0), .7, 'fer_noir')
anneau_(B+V3((0, -.8, 0)), UX, 1.4, .45, 'fer_noir')
pts = lambda t: A.lerp(B+V3((0, -.8, 0)), t)+V3((-.6*math.sin(math.pi*t), -5.0*math.sin(math.pi*t), -9.0*math.sin(math.pi*t)))
S = [pts(i/100) for i in range(101)]; L = [0]
for a, b in zip(S, S[1:]): L.append(L[-1]+(b-a).length)
N = int(L[-1]/2.75)
for i in range(1, N):
    j = min(99, max(1, int(np.searchsorted(L, L[-1]*i/N)))); c = S[j]; t = (S[j+1]-S[j-1]).normalized(); e1 = t.orthogonal().normalized(); e2 = t.cross(e1); side = e1 if i % 2 else e2
    tuyau('Maillon', [c+t*(1.55*math.cos(a))+side*(.85*math.sin(a)) for a in np.linspace(0, math.tau, 5)], .34, 'acier' if i != 5 else 'cuivre', lisse=False, n=4, bouts=False)

# ============================================================ jeu
for i, (x, y, z) in enumerate(PLACES): ancre('accroche', (x, y, z+.6), (0, 0, 1), sorte='phalene')
ancre('interaction', (XT, -40, 13), (0, -1, 0), action='vider_tiroir')
vapeur((-12, -21, 3), genre='chaleur', debit=.25, taille=.2, vitesse=1.2)
vapeur((XT, YT, 18.0), (0, 0, -1), .05, .03, .3, 'suie', rythme=.4)
collision(boite_col((0, -21, 44), (62, 42, 44)), seul=True)

def volets(angles):
    for (pv, y, z), a in zip(VOLETS, angles): tourner(pv, x=a)
    for i, tr in enumerate(TRINGLES):
        a = math.radians(angles[2*i])
        placer(tr, 0, 3.6*math.sin(a), 3.6*(1-math.cos(a)))
def bascule(k):
    tourner(fleau, y=-28*k); tourner(tiroir, y=28*k); tourner(drap, y=84*k)
def repos(t):
    a = 58+14*onde(t, 3); b = 58+14*onde(t, 3, .3); volets((a, a, b, b)); bascule(0); tourner(tiroir, y=1.6*onde(t))
def travail(t):
    k = float(np.interp(t, [0, .12, .26, .34, .42, .72, .84, .9, 1.0], [0, 0, 1.12, .93, 1.0, 1.0, -.06, .02, 0]))
    volets((62, 62, 62, 62)); bascule(k)
def froid(t):
    a = 2.0*max(0, onde(t, 2))**4; volets((a, a, a, a)); bascule(0)
cycle('repos', 3.0, repos); cycle('travail', 4.0, travail); cycle('froid', 5.0, froid)

exporter(dict(titre='Nichoir de laiton', resume='Boîte à phalènes de suie en boîtiers de manomètre aplatis ; à dix boulettes le tiroir bascule et lève un drapeau blanc.',
              fiche='docs/bestiaire/menuaille/phalenes-de-suie.md'), au_sol=False, taille=(60, 42, 78))
