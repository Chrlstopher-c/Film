"""Coffre à cendre de verglas VIL-ARCHI-MOB-06 : coffre de tôle, couvercle à contrepoids, pelle enchaînée.
Énergie : le bras du passant. Transformation : levier sur axe arrière, contrepoids de fonte. Mouvement : couvercle à 80°,
qui retombe doucement sur un tampon de plomb. Chaleur perdue : frottement de l'axe, claquement sourd. Entretien : la voirie
remplit à la pelle, graisse l'axe, rivette une rustine, numérote la pelle.
Repère : l'avant (-Y) est la rue, la pelle pend sur le flanc droit (+X)."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
demarrer('coffre_cendre', 'objet')
rg = np.random.default_rng(217)

XG, XD = -32.0, 24.0           # flancs
XC = (XG+XD)/2
YB = 14.0                      # dos
YF0, YF1 = -19.0, -22.0        # pied et haut de la face avant (elle évase comme une trémie)
Z0, ZF, ZB = 6.0, 44.0, 51.5   # fond, rebord avant, rebord arrière

def rivets(P, N, r, mat='acier', h=.3):
    V = []; F = []
    for p, n in zip(P, N):
        Mx = repere(V3(p), V3(n)); i = len(V); j = float(rg.uniform(0, 1))
        V += [Mx@V3((r*math.cos(j+k*1.2566), r*math.sin(j+k*1.2566), -.1)) for k in range(5)]+[Mx@V3((0, 0, r*h*1.4))]
        F += [(i+k, i+(k+1) % 5, i+5) for k in range(5)]
    maillage('Rivets', V, F, mat, lisse=70.)
def yav(z): return YF0+(YF1-YF0)*(z-Z0)/(ZF-Z0)
# repère de la face avant : X à droite, Y vers le haut de la pente, Z dehors
NAV = V3((0, -(ZF-Z0), YF1-YF0)).normalized()
def AV(u, v, w=0.):
    """point de la face avant : u en x, v = cote z, w = saillie"""
    return V3((u, yav(v), v))+NAV*w
def FAV(u, v, w=0.): return base3(AV(u, v, w), UX, NAV)

# ---------------- caisse de tôle
plaque('Face', [[(XG, 0), (XD, 0), (XD, (ZF-Z0)*1.0033), (XG, (ZF-Z0)*1.0033)]], .5, base3((0, YF0, Z0), UX, NAV), 'peinture_rouge')
boite('Dos', (XC, YB-.25, (Z0+ZB)/2), (XD-XG, .5, ZB-Z0), 'peinture_rouge', .05)
for x in (XG+.25, XD-.25):
    plaque('Flanc', [[(YF0, Z0), (YB, Z0), (YB, ZB), (YF1, ZF)]], .5, base3((x, 0, 0), UY, UX if x > 0 else UX), 'peinture_rouge')
boite('Fond', (XC, (YB+YF0)/2, Z0+.3), (XD-XG-.4, YB-YF0, .6), 'tole', .05)

# cornières d'angle rivées et rebords (fer noir)
for x in (XG, XD):
    barre('Corniere', (x, yav(Z0)-.1, Z0), (x, yav(ZF)-.1, ZF+.2), 1.1, 'fer_noir', n=5)
    barre('Corniere', (x, YB, Z0), (x, YB, ZB+.2), 1.1, 'fer_noir', n=5)
    barre('Rebord', (x, YF1, ZF), (x, YB, ZB), .95, 'fer_noir', n=5)
    barre('Ceinture', (x, YF0, Z0+.6), (x, YB, Z0+.6), 1.0, 'fer_noir', n=5)
barre('Rebord', (XG, YF1, ZF), (XD, YF1, ZF), .95, 'fer_noir', n=5)
barre('Rebord', (XG, YB, ZB), (XD, YB, ZB), .95, 'fer_noir', n=5)
barre('Ceinture', (XG, YF0-.1, Z0+.6), (XD, YF0-.1, Z0+.6), 1.0, 'fer_noir', n=5)
barre('Ceinture', (XG, YB, Z0+.6), (XD, YB, Z0+.6), 1.0, 'fer_noir', n=5)

# rivets Ø 6 à 10 le long des cornières (pas = 3 diamètres)
for z in np.arange(Z0+5, ZF-1, 8.5):
    for x in (XG+2.4, XD-2.4): rivets([AV(x, z, .25)], [NAV], .55, 'acier', .45)
for s, x in ((-1, XG), (1, XD)):
    for z in np.arange(Z0+5, ZF-2, 9.0):
        rivets([(x+s*.05, yav(z)+2.3, z), (x+s*.05, YB-2.3, z)], [(s, 0, 0)]*2, .55, 'acier', .45)

# ---------------- quatre pieds en cornière, semelles boulonnées au sol
for x in (XG+1.2, XD-1.2):
    for y, sy in ((YF0+1.2, -1), (YB-1.2, 1)):
        sx = -1 if x < XC else 1
        boite('Pied', (x, y, Z0/2+.3), (3.2, 3.2, Z0-.6), 'fer_noir', 0)
        boite('Semelle', (x+sx*1.6, y+sy*.6, .5), (8, 6, 1.0), 'fonte', 0)
        vis((x+sx*4.0, y+sy*.6, 1.0), UZ, .75, 'acier' if (x, sy) != (XD-1.2, -1) else 'laiton_mat', 'carree', rondelle=False)

# ---------------- couvercle : axe arrière, couvercle en dos d'âne, contrepoids
H = V3((XC, 15.8, 54.0))
couv = pivot('couvercle', H, None, (1, 0, 0), x=(0, 1, 0))
SL = (54.6-45.8)/(17.0-(-24.0))
def zc(y): return 45.8+(y+24.0)*SL
XL0, XL1 = XG-1.0, XD+1.0
SEC = [(XL0, -1.0), (XL0, .6), (XL0+9, 2.9), (XL1-9, 2.9), (XL1, .6), (XL1, -1.0)]    # section : dos d'âne
with pris(couv):
    Y = (-24.0, 15.6)
    V = [(x, y, zc(y)+dz) for y in Y for x, dz in SEC]; V += [(x, y, zc(y)+dz-.5) for y in Y for x, dz in SEC]
    n = len(SEC); F = []
    for i in range(n-1):
        F.append((i, i+1, n+i+1, n+i)); b = 2*n; F.append((b+n+i, b+n+i+1, b+i+1, b+i))
    F += [(0, n, 3*n, 2*n), (n-1, 3*n-1, 4*n-1, 2*n-1)]
    for i in range(n-1):
        F.append((i, 2*n+i, 2*n+i+1, i+1)); F.append((n+i, n+i+1, 3*n+i+1, 3*n+i))
    maillage('Couvercle', V, F, 'peinture_rouge', lisse=30.)
    # nervures et rive de fer
    for x in (XL0+9, XL1-9): barre('Nervure', (x, -23.6, zc(-23.6)+3.0), (x, 15.0, zc(15.0)+3.0), .75, 'fer_noir', n=5)
    tuyau('Rive_av', [(x, -24.1, zc(-24)+dz) for x, dz in SEC], .85, 'fer_noir', lisse=False, n=6)
    for x in (XL0, XL1): barre('Rive', (x, -24.0, zc(-24)-.4), (x, 15.6, zc(15.6)-.4), .9, 'fer_noir', n=5)
    # jupes rabattues : le couvercle coiffe la caisse, la pluie de cendre ne rentre pas
    yj = -23.5
    PJ = [(x, yj, zc(yj)+dz) for x, dz in SEC[1:5]]+[(XL1+.2, yj, zc(yj)-2.6), (XL0-.2, yj, zc(yj)-2.6)]
    maillage('Jupe_av', PJ+[(x, y+.5, z) for x, y, z in PJ], [(5, 4, 3, 2, 1, 0), (6, 7, 8, 9, 10, 11)]+[(i, (i+1) % 6, (i+1) % 6+6, i+6) for i in range(6)], 'peinture_rouge', lisse=20.)
    for x in (XL0, XL1):
        boite('Jupe_cote', (0, 0, 0), (.5, 37.6, 2.4), 'peinture_rouge', 0, Mx=base3((x, -4.6, zc(-4.6)-1.4), UX, V3((0, -SL, 1))))
    for x in (XL0+3, XC, XL1-3): rivets([(x, yj-.05, zc(yj)-1.2)], [(0, -1, 0)], .6, 'acier')
    # rivets du dos d'âne
    for x in (XL0+2.2, XL1-2.2):
        for y in np.arange(-19, 14, 10.0): rivets([(x, y, zc(y)+1.15)], [(0, 0, 1)], .6, 'acier', .5)
    # poignée de bronze polie par les moufles, sur deux pattes
    for x in (XC-9, XC+9):
        boite('Patte', (x, -24.9, zc(-24)+1.3), (2.2, 2.4, 3.6), 'fer_noir', .4)
        vis((x, -25.3, zc(-24)+1.3), (0, -1, 0), .55, 'acier', 'fendue', rondelle=False)
    barre('Poignee', (XC-10.6, -25.4, zc(-24)+1.8), (XC+10.6, -25.4, zc(-24)+1.8), 1.25, 'laiton', .4, 8)
    for x in (XC-9, XC+9): barre('Axe_poignee', (x, -24.5, zc(-24)+1.8), (x, -25.6, zc(-24)+1.8), .75, 'bronze', n=6)
    # peinture partie au bord : métal à nu, là où la main attrape et la pelle cogne
    def nu(x0, x1, y0, y1, mat, dz=.06):
        k = max(3, int((x1-x0)/3.5)); P = [(x0+(x1-x0)*i/k, y1+float(rg.uniform(-1.3, 1.3))) for i in range(k+1)]
        pts = [(x, y0) for x, _ in P]+[(x, y) for x, y in P][::-1]
        def top(x): return float(np.interp(x, [p[0] for p in SEC[1:5]], [p[1] for p in SEC[1:5]]))
        V = [(x, y, zc(y)+top(x)+dz) for x, y in pts]; m = k+1
        maillage('Usure', V, [(i, i+1, 2*m-2-i, 2*m-1-i) for i in range(k)], mat, lisse=20.)
    nu(XC-12, XC+11, -23.6, -20.4, 'acier'); nu(XL0+1, XC-14, -23.4, -21.8, 'tole_rouillee', .05); nu(XC+14, XL1-1, -23.4, -21.4, 'tole_rouillee', .05)
    # bras du contrepoids : deux fers plats rivés sous les nervures, prolongés derrière l'axe
    for x in (XC-14.0, XC+14.0):
        plaque('Bras', [[(3.0, zc(3)+1.9), (15.0, H.z-1.8), (H.y+7.2, H.z-1.4), (H.y+8.4, H.z+1.0), (H.y+6.8, H.z+3.0), (14.5, H.z+2.2), (3.0, zc(3)+4.2)]], 1.4, base3((x, 0, 0), UY, UX), 'fer_noir', .25)
        for y in (8.0,): vis((x+(.65 if x > XC else -.65), y, zc(y)+3.1), (1 if x > XC else -1, 0, 0), .7, 'acier', 'carree', rondelle=False)
    C = (XC, H.y+6.8, H.z+1.0)
    tour('Contrepoids', arrondir([(0, 0), (2.8, 0), (3.4, 1.0), (3.4, 33.0), (2.8, 34.0), (0, 34.0)], .5), repere((XC-17, C[1], C[2]), UX), 'fonte', 10)
    # greffe : une rondelle de lest ajoutée et liée au fil, le couvercle claquait
    tour('Lest_greffe', [(3.3, 0), (4.1, .3), (4.1, 3.2), (3.3, 3.5)], repere((XC+6, C[1], C[2]), UX), 'tole_rouillee', 10)
    for x in (XC+6.6, XC+8.6): tour('Fil_lest', [(4.05, 0), (4.35, .2), (4.05, .4)], repere((x, C[1], C[2]), UX), 'cuivre', 10)
    for x in (XC-16.9, XC+16.9): vis((x, C[1], C[2]), (1 if x > XC else -1, 0, 0), 1.1, 'acier', 'carree', rondelle=False)
    # œils d'axe soudés au couvercle
    for x in (XG+4.5, XC, XD-4.5): tour('Noeud', [(.9, -2.3), (2.0, -2.3), (2.0, 2.3), (.9, 2.3)], repere((x, H.y, H.z), UX), 'fer_noir', 8)

# axe fixe, paliers boulonnés au dos, graisseurs
barre('Axe', (XG-1.8, H.y, H.z), (XD+1.8, H.y, H.z), .95, 'acier', .2, 8)
for x in (XG+1.2, XC-9, XC+9, XD-1.2):
    plaque('Palier', [[(YB-.4, ZB-8), (YB+1.2, ZB-8), (H.y+1.8, H.z-.8), (H.y+1.4, H.z+1.7), (H.y-1.4, H.z+1.7), (YB-.4, ZB+.4)]], 1.6, base3((x, 0, 0), UY, UX), 'fonte', .25)
    vis((x, YB+1.3, ZB-5.5), (0, 1, 0), .65, 'acier', 'carree', rondelle=False)
for x in (XG+1.2, XD-1.2): barre('Graisseur', (x, H.y, H.z+.6), (x, H.y, H.z+2.8), .45, 'laiton', 0, 6)
# tampon de plomb : le contrepoids s'y pose couvercle ouvert
boite('Tampon', (XC-6, YB+.3, 46.0), (8, .9, 4.0), 'zinc', .6)
for x in (XC-9, XC-3): vis((x, YB+.75, 46.0), (0, 1, 0), .4, 'acier', 'fendue', rondelle=False)

# ---------------- la cendre : au fond du coffre et renversée devant
def tas(nom, cx, cy, z, rx, ry, h, k=12, m=4):
    V = [(cx, cy, z+h)]; F = []
    for i in range(1, m+1):
        t = i/m
        for j in range(k):
            a = 2*math.pi*j/k; q = t*(1+float(rg.uniform(-.14, .12))*(t > .3))
            V.append((cx+rx*q*math.cos(a), cy+ry*q*math.sin(a), z+h*max(0, 1-t**1.6)+float(rg.uniform(-.25, .35))*(i < m)))
    for j in range(k): F.append((0, 1+j, 1+(j+1) % k))
    for i in range(m-1):
        for j in range(k): a = 1+i*k; b = a+k; F.append((a+j, b+j, b+(j+1) % k, a+(j+1) % k))
    maillage(nom, V, F, 'cendre', lisse=25.)
# fond de cendre : surface bosselée d'un bord à l'autre
nx, ny = 8, 6
V = []
for j in range(ny+1):
    y = YF0+.6+(YB-YF0-1.2)*j/ny
    for i in range(nx+1):
        x = XG+.6+(XD-XG-1.2)*i/nx
        V.append((x, y, 30.0+5.0*math.exp(-((x-XG-18)/13)**2-((y-3)/11)**2)-3.0*math.exp(-((x-XD+12)/9)**2-((y+8)/9)**2)+float(rg.uniform(-.6, .6))))
maillage('Cendre_dedans', V, [(j*(nx+1)+i, j*(nx+1)+i+1, (j+1)*(nx+1)+i+1, (j+1)*(nx+1)+i) for j in range(ny) for i in range(nx)], 'cendre', lisse=25.)
tas('Cendre_sol', 15.0, -21.0, 0.0, 10.0, 4.5, 2.4)
tas('Cendre_sol2', 2.0, -20.5, 0.0, 4.5, 3.0, 1.0, 9, 3)
for a in (3.4, 4.4, 5.6):
    boite('Grain', (15+9.4*math.cos(a), -21+4.2*math.sin(a), .45), (1.8, 1.5, .9), 'cendre', 0)
# ---------------- marquage au pochoir et plaque de voirie
_O = [(1,0),(3,0),(4,1),(4,5),(3,6),(1,6),(0,5),(0,1),(1,0)]
G = {'A': [[(0,0),(2,6),(4,0)], [(.9,2),(3.1,2)]], 'C': [[(4,5),(3,6),(1,6),(0,5),(0,1),(1,0),(3,0),(4,1)]],
     'D': [[(0,0),(0,6),(2.5,6),(4,4.5),(4,1.5),(2.5,0),(0,0)]], 'E': [[(4,6),(0,6),(0,0),(4,0)], [(0,3),(3,3)]],
     'F': [[(4,6),(0,6),(0,0)], [(0,3),(3,3)]], 'G': [[(4,5),(3,6),(1,6),(0,5),(0,1),(1,0),(3,0),(4,1),(4,3),(2.2,3)]],
     'I': [[(2,0),(2,6)]], 'L': [[(0,6),(0,0),(4,0)]], 'N': [[(0,0),(0,6),(4,0),(4,6)]], 'O': [_O],
     'P': [[(0,0),(0,6),(3,6),(4,5),(4,3.8),(3,2.8),(0,2.8)]], 'R': [[(0,0),(0,6),(3,6),(4,5),(4,3.8),(3,2.8),(0,2.8)], [(2,2.8),(4,0)]],
     'S': [[(4,5),(3,6),(1,6),(0,5),(0,4),(1,3.1),(3,2.9),(4,2),(4,1),(3,0),(1,0),(0,1)]], 'T': [[(0,6),(4,6)], [(2,0),(2,6)]],
     '0': [_O], '1': [[(.8,4.6),(2.2,6),(2.2,0)]], '2': [[(0,5),(1,6),(3,6),(4,5),(4,4),(0,0),(4,0)]], '4': [[(3,0),(3,6),(0,1.8),(4,1.8)]],
     '7': [[(0,6),(4,6),(1.4,0)]], '-': [[(.6,3),(3.4,3)]], '°': [[(1,6),(2.6,6),(2.6,4.4),(1,4.4),(1,6)]], 'U': [[(0,6),(0,1),(1,0),(3,0),(4,1),(4,6)]], 'V': [[(0,6),(2,0),(4,6)]], 'É': [[(4,6),(0,6),(0,0),(4,0)], [(0,3),(3,3)], [(1.6,7),(3,8.2)]]}
def pochoir(mot, u, v, h, mat='email_blanc', w=.265, gras=.15, pont=True, A=None):
    """lettres au pochoir : traits plats, ponts du gabarit laissés aux jonctions"""
    A = A or AV
    k = h/6.0; e = h*gras; av = 5.6*k; larg = sum(av*(.55 if c == ' ' else 1) for c in mot)-1.6*k; x = u-larg/2
    V = []; F = []
    for c in mot:
        if c == ' ': x += av*.55; continue
        for trait in G[c]:
            for (a, b), (cc, d) in zip(trait, trait[1:]):
                p = np.array((x+a*k, v-h/2+b*k)); q = np.array((x+cc*k, v-h/2+d*k)); t = (q-p)/max(1e-6, np.linalg.norm(q-p)); nn = np.array((-t[1], t[0]))*e/2
                j = .30*e if pont else .5*e
                p2, q2 = p-t*j, q+t*j; dw = w+.004*(len(F) % 3)
                i = len(V); V += [A(*(p2-nn), dw), A(*(q2-nn), dw), A(*(q2+nn), dw), A(*(p2+nn), dw)]; F.append((i, i+1, i+2, i+3))
        x += av
    i = len(V); V += [V[0], A(u, v, w-.1), A(u+.1, v, w-.1)]
    V[i+1] = V[0]+(A(0, 0, -.12)-A(0, 0, 0)); V[i+2] = V[1]+(A(0, 0, -.12)-A(0, 0, 0)); V[i] = (V[0]+V[1])/2+(A(0, 0, .0)-A(0, 0, 0))
    F.append((i, i+1, i+2)); maillage('Pochoir', V, F, mat, lisse=10.)
pochoir('CENDRE', XC, 33.2, 8.6, gras=.17)
pochoir('VERGLAS', XC, 23.6, 5.6, gras=.16)
pochoir('PELLE VOLÉE FACTURÉE', XC+1.0, 16.6, 2.4, gras=.14, pont=False)
plaque('Plaque_voirie', [rectangle(14.5, 6.4, .6)], .3, FAV(XC-18, 10.8, .34), 'laiton_mat', .06)
pochoir('VOIRIE', XC-18, 12.3, 1.8, 'encre', .555, .19, False)
pochoir('N° 4-0217', XC-18, 9.3, 1.75, 'encre', .56, .19, False)
rivets([AV(XC-18+d, 10.8, .48) for d in (-6.4, 6.4)], [NAV]*2, .45, 'acier')
# ---------------- usures sur la face : rouille au pied, coups de botte, rustine
def tache(u, v, ru, rv, mat, w, k=11):
    V = [AV(u, v, w)]+[AV(u+ru*math.cos(a)*(q := float(rg.uniform(.6, 1.15))), v+rv*math.sin(a)*q, w) for a in np.linspace(0, 2*np.pi, k, endpoint=False)]
    n0 = len(V); V += [AV(u+.2, v, w-.1), AV(u, v+.2, w-.1)]
    maillage('Rouille', V, [(0, 1+i, 1+(i+1) % k) for i in range(k)]+[(0, n0, n0+1)], mat, lisse=15.)
tache(XG+10, Z0+3.4, 9, 2.6, 'tole_rouillee', .265)
tache(XD-7, Z0+2.8, 6, 2.0, 'tole_rouillee', .27)
tache(XG+4.5, 20.0, 1.6, 6.0, 'tole_rouillee', .26)
tache(XC+4, ZF-1.2, 16, 1.2, 'acier', .34)          # bord : la peinture est partie sous la pelle
for u0, v0, L_, a in ((XD-9, 13.5, 8, .25), (XD-12, 15.0, 5, .1)):    # coups de botte
    d = V3((math.cos(a), 0, math.sin(a)))
    V = [AV(u0, v0, .33), AV(u0+L_*math.cos(a)*.5, v0+L_*math.sin(a)*.5+.5, .33), AV(u0+L_*math.cos(a), v0+L_*math.sin(a), .33), AV(u0+L_*math.cos(a)*.5, v0+L_*math.sin(a)*.5, .33)]
    V += [AV(u0+.2, v0+.3, .2), AV(u0+.4, v0, .2)]
    maillage('Coup', V, [(0, 3, 2, 1), (0, 4, 5)], 'acier', lisse=10.)
# rustine de tôle rivetée sur l'angle bas droit, mangé par la cendre mouillée
RU = [(XD-14.5, Z0+1.6), (XD-1.8, Z0+2.3), (XD-2.2, Z0+9.0), (XD-13.6, Z0+8.4)]
Vr = [AV(u, v, .18) for u, v in RU]+[AV(u, v, .9) for u, v in RU]
maillage('Rustine', Vr, [(4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], 'tole', lisse=20.)
for u, v in RU: rivets([AV(u+(1.2 if u < XD-8 else -1.2), v+(1.2 if v < Z0+5 else -1.2), .9)], [NAV], .7, 'laiton_mat' if (u, v) == RU[2] else 'acier', .6)
for u, v in ((XD-8.2, Z0+3.0), (XD-8.0, Z0+7.4)): rivets([AV(u, v, .9)], [NAV], .7, 'acier', .6)

# ---------------- pelle sur le flanc droit, poignée en haut ; deux pitons la tiennent
XP = XD+3.0; YP = 2.0
# fer de pelle : auge mince à joues, pointe tordue
PF = [(-6.5, 38.0), (6.5, 38.0), (7.2, 33.0), (6.4, 29.4), (0.0, 26.6), (-6.2, 27.8), (-7.2, 33.0)]     # (dy, z)
def xfer(dy, z): return XP+1.0+(3.0 if (dy > 4 and z < 30) else 0.)+(.6 if (dy < -4 and z < 30) else 0.)
V = [(xfer(a, z), YP+a, z) for a, z in PF]+[(xfer(a, z)+.45, YP+a, z) for a, z in PF]
m = len(PF)
maillage('Fer_pelle', V, [tuple(range(m))[::-1], tuple(range(m, 2*m))]+[(i, (i+1) % m, (i+1) % m+m, i+m) for i in range(m)], 'tole', lisse=20.)
# joues relevées et dos
for a, b in ((0, 1), (1, 2), (2, 3), (6, 0), (5, 6)):
    p = V3((xfer(*PF[a])+.3, YP+PF[a][0], PF[a][1])); q = V3((xfer(*PF[b])+.3, YP+PF[b][0], PF[b][1]))
    barre('Joue', p+V3((.8, 0, 0)), q+V3((.8, 0, 0)), .6, 'tole', n=5)
for a, b in ((3, 4), (4, 5)):
    p = V3((xfer(*PF[a])+.2, YP+PF[a][0], PF[a][1])); q = V3((xfer(*PF[b])+.2, YP+PF[b][0], PF[b][1]))
    barre('Tranchant', p, q, .55, 'acier_poli', n=5)         # seul le tranchant brille
tour('Douille', [(1.7, 0), (1.55, 3.0), (.8, 6.0)], repere((XP+1.4, YP, 36.2), UZ), 'fer_noir', 10)
tuyau('Manche', [(XP+1.4, YP, 40.0), (XP+1.4, YP, 46.0), (XP+2.3, YP+.9, 50.0), (XP+2.2, YP+.9, 53.5)], .95, 'fer_noir', lisse=False, n=8)    # manche plié
for dz, mat in ((42.5, 'laiton'), (44.0, 'laiton_mat')): tour('Bague', [(.85, 0), (1.3, .15), (1.3, .9), (.85, 1.05)], repere((XP+1.4, YP, dz), UZ), mat, 10)
tuyau('Anse', [(XP+2.2, YP+.9, 53.0), (XP+2.2, YP-2.6, 55.0), (XP+2.2, YP-2.4, 59.0), (XP+2.2, YP+4.2, 59.0), (XP+2.2, YP+4.4, 55.0), (XP+2.2, YP+.9, 53.0)], .8, 'fer_noir', lisse=False, n=6)
barre('Grip', (XP+2.2, YP-2.2, 59.0), (XP+2.2, YP+4.0, 59.0), 1.15, 'laiton', .3, 8)
plaque('Plaque_pelle', [rectangle(9.0, 3.4, .4)], .3, base3((XP+1.55, YP, 33.4), UY, UX), 'laiton', .06)
pochoir('4-0217', YP, 33.4, 1.9, 'encre', .18, .17, False, A=lambda u, v, w=0.: V3((XP+1.55+w, u, v)))
for dy in (-7.6, 7.6):    # pitons sous les oreilles du fer
    tuyau('Piton', [(XD-.3, YP+dy*.8, 36.4), (XP+2.6, YP+dy*.8, 36.4), (XP+2.9, YP+dy*.8, 39.2)], .75, 'fer_noir', lisse=False, n=6)
    boite('Embase', (XD+.3, YP+dy*.8, 36.4), (.9, 3.4, 3.4), 'fer_noir', .2)
    vis((XD+.75, YP+dy*.8, 37.4), (1, 0, 0), .5, 'acier', 'carree', rondelle=False)

# arc rayé dans la peinture : la pelle pendue bat au vent
for k, r in enumerate((9.0, 10.6)):
    Pts = [(XD+.08, YP+r*math.sin(a), 38.0-r*math.cos(a)) for a in np.linspace(-.75, .45, 7)]
    tuyau('Rayure', Pts, .16, 'acier_poli', lisse=False, n=3, bouts=False)

# chaîne à maillons ovales, d'un piton rivé au flanc jusqu'à la poignée
A = V3((XD+1.3, -15.0, 32.0)); B = V3((XP+2.2, YP-2.6, 55.0))
boite('Attache', (XD+.35, -15.0, 32.0), (.9, 4.6, 4.6), 'fonte', .25)
for dy, dz in ((-1.3, -1.3), (1.3, 1.3)): rivets([(XD+.8, -15+dy, 32+dz)], [(1, 0, 0)], .6, 'acier', .5)
def pt(t): return A.lerp(B, t)+V3((2.0*math.sin(math.pi*t), -1.5*math.sin(math.pi*t), -17.0*4*t*(1-t)))
S = [pt(i/200) for i in range(201)]; d = [0]
for a, b in zip(S, S[1:]): d.append(d[-1]+(b-a).length)
pas = 3.08; N = int(d[-1]/pas)+1
def en(s): i = min(199, max(0, int(np.searchsorted(d, s))-1)); return S[i].lerp(S[i+1], (s-d[i])/max(1e-6, d[i+1]-d[i]))
for i in range(N+1):
    s = d[-1]*i/N; c = en(s); t = (en(min(d[-1], s+.6))-en(max(0, s-.6))).normalized()
    e1 = t.orthogonal().normalized(); e2 = t.cross(e1)
    side = e1 if i % 2 else e2
    pts = [c+t*(1.95*math.cos(a))+side*(1.05*math.sin(a)) for a in np.linspace(0, 2*math.pi, 6)]
    tuyau('Maillon', pts, .42, 'acier' if i != 6 else 'laiton_mat', lisse=False, n=4, bouts=False)

# ---------------- jeu
ancre('poignee', (XC, -25.4, zc(-24)+1.8), (0, -1, 0), parent=couv, cote='droite')
ancre('poignee', (XP+2.2, YP+1, 59.0), (1, 0, 0), cote='droite')
ancre('interaction', (XC, -25.4, 40.0), (0, -1, 0), action='prendre_cendre')
vapeur((XC, -4, 33), genre='suie', debit=.12, taille=.15, vitesse=.25)
collision(boite_col((XC, -3, 28), (58, 38, 56)), seul=True)

def pose(t):
    k = float(np.interp(t, [0, .12, .55, .68, .8, 1.0], [0, .02, 1.07, .97, 1.01, 1.0]))
    tourner(couv, z=-80*k)
cycle('ouvre', 1.8, pose, boucle=False)

exporter(dict(titre='Coffre à cendre de verglas', resume='Tôle peinte, couvercle à contrepoids, pelle numérotée et enchaînée : la cendre contre le verglas.', fiche='docs/ville/architecture/mobilier-urbain.md'), taille=(70, 50, 60))
