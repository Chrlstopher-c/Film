"""Caisse de fer empilable : cornières rivées, quatre pieds coniques qui entrent dans quatre godets évasés (jeu de 2 mm, pas de 52 cm).
90 x 60 x 55 cm, environ 58 kg à vide : deux poignées, deux porteurs. Couvercle à charnières, deux moraillons, plomb d'envoi.
Gerbage : pas de 52 cm, quatre au plus. Ouvrir rompt le plomb.
Contenu : quatre paliers de bronze calés dans la laine de laitier."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
demarrer('caisse_fer', 'objet')

X, Y = 42.6, 28.6          # face extérieure des ferrures
XP, YP = X-.8, Y-.8        # face extérieure des panneaux
PX, PY = 39.6, 25.6        # axes des pieds et des godets (empilage)
PAS = 52.                  # décalage vertical entre deux caisses gerbées
rg = np.random.default_rng(417)

# repères des faces : u vers la droite, v vers le haut (cote z), w vers le dehors
AV = base3((0,-YP,0), UX, -UY); AR = base3((0,YP,0), -UX, UY); DR = base3((XP,0,0), UY, UX); GA = base3((-XP,0,0), -UY, -UX)

# ---------------- outils locaux
def plat(nom, pts, w0, w1, F, mat, c=0.):
    """ferrure découpée, posée sur une face : dessus et chants seuls (le dos ne se voit pas), chanfrein c pour les rectangles"""
    P = [np.array(p, float) for p in pts]; n = len(P)
    if sum(P[i-1][0]*P[i][1]-P[i][0]*P[i-1][1] for i in range(n)) < 0: P = P[::-1]
    m = sum(P)/n; anneaux = [(P, w0), (P, w1-c)]+([([p-np.sign(p-m)*c for p in P], w1)] if c else [])
    V = [tuple(F@V3((p[0], p[1], w))) for Q, w in anneaux for p in Q]; T = [[k*n+i, k*n+(i+1) % n, (k+1)*n+(i+1) % n, (k+1)*n+i] for k in range(len(anneaux)-1) for i in range(n)]
    T.append([(len(anneaux)-1)*n+i for i in range(n)]); return maillage(nom, V, T, mat, lisse=30.)
def vissette(nom, p, F, r, mat, a=0.):
    """petite tête fendue, F = repère de la face, p = (u, v, w)"""
    u, v, w = p; t = np.linspace(0, 2*np.pi, 7, endpoint=False)+a
    V = [tuple(F@V3((u+r*q*math.cos(x), v+r*q*math.sin(x), w+h))) for q, h in ((1., -.05), (.82, r*.6)) for x in t]
    maillage(nom, V, [[i, (i+1) % 7, 7+(i+1) % 7, 7+i] for i in range(7)]+[list(range(7, 14))], mat, lisse=30.)
    c, s_ = math.cos(a)*r*.8, math.sin(a)*r*.8
    maillage('Fente_v', [tuple(F@V3((u+x*c-y*dx, v+x*s_-y*dy, w+h*r))) for x, h in ((-1, .45), (-.82, .64), (.82, .64), (1, .45)) for y, dx, dy in ((-1, -math.sin(a)*r*.13, math.cos(a)*r*.13), (1, -math.sin(a)*r*.13, math.cos(a)*r*.13))], [[0, 2, 3, 1], [2, 4, 5, 3], [4, 6, 7, 5]], 'trou')
def cyl(nom, a, b, r, mat, n=6):
    a, b = V3(a), V3(b); L = (b-a).length; return tour(nom, [(0,0), (r,0), (r,L), (0,L)], repere(a, b-a), mat, n)
def tetes(liste, F, r=.95, mat='fer_noir', nom='Rivets'):
    """rivets Ø 20 (K-M06) : dôme à cinq pans, liste de (u, v, w)"""
    V = []; T = []; a = np.linspace(0, 2*np.pi, 6, endpoint=False)
    for u, v, w in liste:
        n = len(V); j = float(rg.uniform(0, 1))
        V += [F@V3((u+r*math.cos(t+j), v+r*math.sin(t+j), w-r*.08)) for t in a]+[F@V3((u, v, w+r*.5))]
        for i in range(6): T.append([n+i, n+(i+1) % 6, n+6])
    return maillage(nom, [tuple(p) for p in V], T, mat, lisse=75.)

# ---------------- peinture au pochoir : traits plats, ponts laissés par le gabarit
def _arc(g=True):
    return [(1.75,6),(1,6),(0,5),(0,1),(1,0),(1.75,0)] if g else [(2.25,6),(3,6),(4,5),(4,1),(3,0),(2.25,0)]
G = {
 'A': [[(0,0),(1.7,6)], [(2.3,6),(4,0)], [(1,2),(3,2)]],
 'B': [[(0,0),(0,6)], [(.5,6),(3,6),(4,5),(4,4),(3,3.1),(.5,3.1)], [(3,2.9),(4,2),(4,1),(3,0),(.5,0)]],
 'C': [[(4,5),(3,6),(1,6),(0,5),(0,3.3)], [(0,2.7),(0,1),(1,0),(3,0),(4,1)]],
 'D': [[(0,0),(0,6)], [(.5,6),(2.5,6),(4,4.5),(4,1.5),(2.5,0),(.5,0)]],
 'E': [[(0,0),(0,6)], [(.5,6),(4,6)], [(.5,3),(3,3)], [(.5,0),(4,0)]],
 'F': [[(0,0),(0,6)], [(.5,6),(4,6)], [(.5,3),(3,3)]],
 'G': [[(4,5),(3,6),(1,6),(0,5),(0,1),(1,0),(3,0),(4,1),(4,2.8),(2.2,2.8)]],
 'H': [[(0,0),(0,6)], [(4,0),(4,6)], [(.5,3),(3.5,3)]],
 'I': [[(2,0),(2,6)]],
 'J': [[(4,6),(4,1),(3,0),(1,0),(0,1)]],
 'K': [[(0,0),(0,6)], [(4,6),(.6,2.8)], [(1.8,3.6),(4,0)]],
 'L': [[(0,6),(0,0)], [(.5,0),(4,0)]],
 'M': [[(0,0),(0,6)], [(.35,5.6),(2,3),(3.65,5.6)], [(4,6),(4,0)]],
 'N': [[(0,0),(0,6)], [(.4,5.6),(3.6,.4)], [(4,0),(4,6)]],
 'O': [_arc(), _arc(False)],
 'P': [[(0,0),(0,6)], [(.5,6),(3,6),(4,5),(4,3.8),(3,2.8),(.5,2.8)]],
 'R': [[(0,0),(0,6)], [(.5,6),(3,6),(4,5),(4,3.8),(3,2.8),(.5,2.8)], [(2,2.6),(4,0)]],
 'S': [[(4,5),(3,6),(1,6),(0,5),(0,4),(1,3.1),(1.7,3)], [(2.3,3),(3,2.9),(4,2),(4,1),(3,0),(1,0),(0,1)]],
 'T': [[(0,6),(4,6)], [(2,0),(2,5.5)]],
 'U': [[(0,6),(0,1),(1,0),(1.7,0)], [(2.3,0),(3,0),(4,1),(4,6)]],
 'V': [[(0,6),(1.75,0)], [(2.25,0),(4,6)]],
 'X': [[(0,0),(4,6)], [(0,6),(1.7,3.45)], [(2.3,2.55),(4,0)]],
 'Z': [[(0,6),(4,6),(0,0),(4,0)]],
 '0': [_arc(), _arc(False)],
 '1': [[(.8,4.6),(2.2,6),(2.2,0)]],
 '2': [[(0,5),(1,6),(3,6),(4,5),(4,4),(0,0),(4,0)]],
 '3': [[(0,6),(3,6),(4,5),(4,4),(3,3.1),(1.4,3.1)], [(3,2.9),(4,2),(4,1),(3,0),(0,0)]],
 '4': [[(3,0),(3,6),(0,1.8),(4,1.8)]],
 '5': [[(4,6),(0,6),(0,3.4),(3,3.4),(4,2.4),(4,1),(3,0),(0,0)]],
 '6': [[(3.6,6),(1,5),(0,3),(0,1),(1,0),(3,0),(4,1),(4,2.4),(3,3.4),(.6,3.4)]],
 '7': [[(0,6),(4,6),(1.4,0)]],
 '8': [[(1.75,6),(1,6),(0,5),(0,4),(1,3),(0,2),(0,1),(1,0),(1.75,0)], [(2.25,6),(3,6),(4,5),(4,4),(3,3),(4,2),(4,1),(3,0),(2.25,0)], [(.9,3),(3.1,3)]],
 '9': [[(.4,0),(3,1),(4,3),(4,5),(3,6),(1,6),(0,5),(0,3.6),(1,2.6),(3.4,2.6)]],
 '-': [[(.6,3),(3.4,3)]],
 "'": [[(2,6.2),(1.6,4.6)]],
 '.': [[(1.6,.35),(2.4,.35)]],
}
G['É'] = G['E']+[[(1.4,6.9),(2.8,7.8)]]; G['À'] = G['A']+[[(2.8,6.7),(1.4,7.6)]]
ETROIT = {'I': .35, '.': .35, "'": .35, ' ': .55, '1': .75, '-': .8}

def _ruban(pts, e):
    """bande de largeur e le long d'une ligne brisée, onglets aux coudes"""
    P = [np.array(p, float) for p in pts]; A = []; B = []
    for i, p in enumerate(P):
        d0 = p-P[i-1] if i else P[1]-p; d1 = P[i+1]-p if i < len(P)-1 else d0; d0 = d0/np.linalg.norm(d0); d1 = d1/np.linalg.norm(d1); n0 = np.array([-d0[1], d0[0]]); n1 = np.array([-d1[1], d1[0]]); m = n0+n1; m = m/np.linalg.norm(m); k = e/2/max(.45, m@n1)
        A.append(p-m*k); B.append(p+m*k)
    return [(A[i], A[i+1], B[i+1], B[i]) for i in range(len(P)-1)]
def peinture(nom, F, quads, mat, w=.2, mords=True):
    """quadrilatères plats (u, v) posés à w au-dessus d'une face ; une coulure traverse la tôle (la peinture tient à elle)"""
    V = []; T = []
    for q in quads:
        n = len(V); V += [F@V3((p[0], p[1], w)) for p in q]; T.append([n, n+1, n+2, n+3])
    if mords:
        u, v = quads[0][0][0], quads[0][0][1]; n = len(V); V += [F@V3((u, v, w)), F@V3((u+.25, v, w)), F@V3((u+.12, v-.5, -.12))]; T.append([n, n+2, n+1])
    return maillage(nom, [tuple(p) for p in V], T, mat)
def pochoir(txt, F, u, v, h, mat='peinture_creme', w=.2, gras=.15, mords=True, ecaille=0):
    """texte centré en (u, v), hauteur de lettre h"""
    k = h/6.; av = [ETROIT.get(c, 1.) for c in txt]; larg = [(4*a if c not in ETROIT else 4*a)*k for c, a in zip(txt, av)]; esp = 1.5*k; total = sum(larg)+esp*(len(txt)-1); x = u-total/2; Q = []
    for c, a, l in zip(txt, av, larg):
        for ligne in G.get(c, []):
            pts = [(x+l/2+(p[0]-2)*k*(1 if c in ETROIT and c != '1' and c != '-' else a), v+(p[1]-3)*k) for p in ligne]; Q += _ruban(pts, h*gras)
        x += l+esp
    if ecaille: ecailles(F, Q, ecaille, h, w+.09)
    return peinture('Pochoir', F, Q, mat, w, mords) if Q else None
def ecailles(F, quads, n, h, w, mat='tole_rouillee'):
    """éclats : la peinture du pochoir est partie au bord de quelques traits, la rouille est dessous"""
    V = []; T = []
    for i in rg.choice(len(quads), min(n, len(quads)), replace=False):
        a, b, c, d = quads[int(i)]; t = float(rg.uniform(.2, .8)); bord = float(rg.integers(2)); m = (a+(b-a)*t)*(1-bord)+(d+(c-d)*t)*bord; axe = (b-a)/np.linalg.norm(b-a); tr = np.array([-axe[1], axe[0]]); R_ = min(.62, h*float(rg.uniform(.045, .075)))
        for dec, cote, q in ((0., 0., 1.), (1.5, .5, .55), (-1.3, -.35, .4)):
            k = len(V); o = m+axe*R_*dec+tr*R_*cote
            for x, e in zip(np.linspace(0, 2*np.pi, 4, endpoint=False)+float(rg.uniform(0, 1.5)), rg.uniform(.4, 1.4, 4)): p = o+axe*(R_*q*e*1.3*math.cos(x))+tr*(R_*q*e*.85*math.sin(x)); V.append(F@V3((p[0], p[1], w)))
            T.append([k, k+1, k+2, k+3])
    V += [F@V3((m[0], m[1], w)), F@V3((m[0]+.15, m[1], w)), F@V3((m[0]+.07, m[1], -.12))]; T.append([len(V)-3, len(V)-1, len(V)-2])
    maillage('Ecaille', [tuple(p) for p in V], T, mat)

# ---------------- ossature : quatre cornières, ceintures haute et basse, fond
for sx in (1,-1):
    for sy in (1,-1):
        L = [(sx*X, sy*Y), (sx*(X-4.5), sy*Y), (sx*(X-4.5), sy*(Y-.8)), (sx*(X-.8), sy*(Y-.8)), (sx*(X-.8), sy*(Y-4.5)), (sx*X, sy*(Y-4.5))]
        if sx*sy < 0: L = L[::-1]
        plaque('Corniere', [L], 45., Matrix.Translation((0,0,27.5)), 'fer_noir', .18)
for F, demi in ((AV, X-4.4), (AR, X-4.4), (DR, Y-4.4), (GA, Y-4.4)):
    for v in (7.3, 47.7): plat('Ceinture', rectangle(2*demi, 4.6, 0, 0, v), -.05, .8, F, 'fer_noir', .22)
boite('Fond', (0,0,5.6), (2*XP, 2*YP, .9), 'tole', .1)

# ---------------- panneaux peints ; le flanc gauche a pris un coup (caisse lâchée sur une borne)
def enfonce(u, v):
    a = (u-13)*.83+(v-15)*.56; b = -(u-13)*.56+(v-15)*.83; return float(-2.4*np.exp(-(abs(a)/9.)**2-(abs(b)/3.8)**1.3)+.45*np.exp(-((b-5.)/2.2)**2-(a/7.)**2))
for F, demi in ((AV, XP-.3), (AR, XP-.3), (DR, YP-.3)): boite('Panneau', (0, 27.5, -.25), (2*demi, 43.6, .5), 'peinture_verte', .08, Mx=F)
us = [-YP+.3, -13, -1, 5, 8, 10.5, 12.5, 14.5, 17, 20, 23.5, YP-.3]; vs = [5.7, 9, 11.5, 13.5, 15.3, 17, 19, 22, 30, 49.3]; nu, nv = len(us), len(vs); V = []; T = []
for j, v in enumerate(vs):
    for i, u in enumerate(us): V.append(tuple(GA@V3((u, v, enfonce(u, v)))))
for j, v in enumerate(vs):
    for i, u in enumerate(us): V.append(tuple(GA@V3((u, v, enfonce(u, v)-.45))))
N0 = nu*nv
for j in range(nv-1):
    for i in range(nu-1):
        a = j*nu+i; T.append([a, a+1, a+nu+1, a+nu]); 
T += [[N0+q for q in f[::-1]] for f in [[0, nu-1, N0-1, N0-nu]]]
maillage('Panneau_cabosse', V, T, 'peinture_verte', lisse=60.)

V = []; T = []
for u0, v0, u1, v1, e in ((8.4, 11.9, 17.4, 18.0, .42), (10.8, 11.6, 15.6, 14.6, .2), (14.0, 17.3, 18.6, 20.0, .16)):
    for i in range(5):
        n = len(V)
        for t, l in ((i/5, -1), ((i+1)/5, -1), ((i+1)/5, 1), (i/5, 1)):
            u = u0+(u1-u0)*t; v = v0+(v1-v0)*t+l*e*math.sin(math.pi*(.1+.8*t)); V.append(tuple(GA@V3((u, v, enfonce(u, v)+.1))))
        T.append([n, n+1, n+2, n+3])
maillage('Eraflure', V, T, 'acier')

# goussets aux quatre coins de chaque face, deux nervures sur les grandes
for F, demi in ((AV, X-4.5), (AR, X-4.5), (DR, Y-4.5), (GA, Y-4.5)):
    for su in (1,-1):
        for v0, sv in ((9.4, 1), (45.6, -1)):
            tri = [(su*(demi+.6), v0-sv*.6), (su*(demi-6.6), v0-sv*.6), (su*(demi-6.6), v0+sv*.7), (su*(demi-.7), v0+sv*6.6), (su*(demi+.6), v0+sv*6.6)]
            plat('Gousset', tri if su*sv < 0 else tri[::-1], -.05, .5, F, 'fer_noir')
            tetes([(su*(demi-2.1), v0+sv*2.1, .49)], F, .85)
for F in (AV, AR):
    for u in (-33.8, 33.8): balayage('Nervure', [F@V3((u,18.5,-.05)), F@V3((u,36.5,-.05))], [(-1.2,0), (1.2,0), (.45,.65), (-.45,.65)], 'peinture_verte', haut=F.to_3x3()@UZ)

# rivets des ceintures et des cornières. À l'avant, un rivet cassé a été remplacé par une vis de laiton
for F, demi, k in ((AV, 34.5, 8), (AR, 34.5, 8), (DR, 20.5, 4), (GA, 20.5, 4)):
    for v in (7.3, 47.7):
        L = [(float(u), v, .8) for u in np.linspace(-demi, demi, k)]
        if F is AV and v == 7.3: u, v_, w = L.pop(5); vis(F@V3((u, v_, .82)), -UY, .85, 'laiton', tete='fendue', rondelle=False)
        tetes(L, F)
for F, demi in ((AV, X-2.2), (AR, X-2.2), (DR, Y-2.2), (GA, Y-2.2)):
    tetes([(su*demi, v, .8) for su in (1,-1) for v in (7.3, 27.5, 47.7)], F)

# ---------------- empilage : pieds coniques dessous, godets évasés dessus (bord poli par les pieds de la caisse du dessus)
for sx in (1,-1):
    for sy in (1,-1):
        T0 = Matrix.Translation((sx*PX, sy*PY, 0))
        tour('Pied', [(0,0), (2.3,0), (2.8,.6), (2.8,3.), (4.2,3.9), (4.2,5.4)], T0, 'fonte', 8)
        tour('Godet', [(3.4,48.4), (4.35,50.2), (4.35,54.6), (4.,55.), (3.,52.3), (0,52.)], T0, 'fonte', 10)
        tour('Levre_godet', [(4.36,54.55), (4.02,55.03), (3.6,54.3)], T0, 'acier', 10)

# ---------------- poignées pendantes sur les petits côtés, prise polie par les mains
for F in (DR, GA):
    for su in (1,-1):
        plat('Platine_poignee', rectangle(4.6, 6.4, 0, su*10, 40.4), -.05, .45, F, 'fer_noir')
        cyl('Oeil', F@V3((su*11.6, 40.6, 1.25)), F@V3((su*8.4, 40.6, 1.25)), 1.35, 'fer_noir')
    pts = [F@V3(p) for p in ((-10, 40.6, 1.3), (-10, 33.6, 2.35), (10, 33.6, 2.35), (10, 40.6, 1.3))]
    tuyau('Anse', [pts[0], pts[0].lerp(pts[1], .7), pts[1].lerp(pts[2], .12), pts[2].lerp(pts[1], .12), pts[3].lerp(pts[2], .7), pts[3]], .85, 'fer_noir', lisse=False, n=6)
    cyl('Prise', F@V3((-6.2, 33.6, 2.35)), F@V3((6.2, 33.6, 2.35)), 1.15, 'acier_poli', 8)
    # deux traces polies : l'anse cogne toujours au même endroit quand on repose la caisse
    peinture('Frottis', F, [[(su*6.4, 33.0), (su*9.6, 33.4), (su*9.5, 33.9), (su*6.6, 33.7)][::su] for su in (1,-1)], 'acier', .15)

# ---------------- couvercle : charnières derrière, moraillons devant
couv = pivot('couvercle', (0, 29.0, 50.7), None, x=UX, axe=UZ)
with pris(couv):
    nx, ny = X-7.6, Y-8.7
    c = [(nx, Y), (-nx, Y), (-nx, ny), (-X, ny), (-X, -ny), (-nx, -ny), (-nx, -Y), (nx, -Y), (nx, -ny), (X, -ny), (X, ny), (nx, ny)]
    plaque('Couvercle', [c], 1.1, Matrix.Translation((0,0,50.55)), 'peinture_verte', .25)
    HA = base3((0,0,51.1), UX, UZ)
    for y in (-24.2, 24.2): plat('Raidisseur', rectangle(2*nx-.6, 3.6, 0, 0, y), -.05, .5, HA, 'fer_noir'); tetes([(float(u), y, .5) for u in np.linspace(-31, 31, 4)], HA, .85)
    for x in (-37.5, 37.5): plat('Raidisseur_bout', rectangle(3.4, 2*ny-.4, 0, x, 0), -.05, .5, HA, 'fer_noir'); tetes([(x, 0, .5)], HA, .85)
    pochoir('PESER AVANT', HA, 0, 6.5, 6.4, ecaille=9)
    pochoir("D'OUVRIR", HA, 0, -6.5, 6.4)
    # prise des mains : au milieu du bord avant, la peinture est partie jusqu'au fer poli
    peinture('Poli_bord', HA, [[(-8.2,-28.45), (7.4,-28.45), (5.1,-27.1), (-6.0,-26.8)], [(-4.6,-26.85), (-1.2,-26.9), (-2.0,-25.3), (-3.6,-25.6)], [(1.0,-27.0), (3.8,-27.05), (2.9,-25.8), (1.7,-26.0)]], 'acier', .1)
    peinture('Poli_chant', base3((0,-Y,0), UX, -UY), [[(-6.6,50.2), (5.8,50.25), (7.6,50.95), (-8.0,50.95)]], 'acier_poli', .08)
    # dessous : renforts et inventaire
    BA = base3((0,0,50.0), UX, -UZ)
    for x in (-26, 26): plat('Renfort_dessous', rectangle(3.2, 44, 0, x, 0), -.05, .45, BA, 'fer_noir')
    pochoir('4 PALIERS', BA, 0, 0, 5.2, 'peinture_creme', .16)
    for x in (-21, 21):
        plat('Patte_charniere', rectangle(4.6, 7.6, 0, x, 25.2), 51.0, 51.6, Matrix.Identity(4), 'fer_noir')
        cyl('Noeud_mobile', (x-2.1, 29.0, 50.8), (x+2.1, 29.0, 50.8), .95, 'fer_noir')
        tetes([(x, 22.8, .45), (x, 26.2, .45)], base3((0,0,51.15), UX, UZ), .7)
        plat('Patte_moraillon', rectangle(5.0, 6.6, 0, x, -25.6), 51.0, 51.6, Matrix.Identity(4), 'fer_noir')
        tetes([(x, -23.8, .45)], base3((0,0,51.15), UX, UZ), .8)
for x in (-21, 21):
    for s in (-1,1): cyl('Noeud_fixe', (x+s*2.2, 29.0, 50.8), (x+s*5.0, 29.0, 50.8), .95, 'fer_noir')
    cyl('Broche', (x-5.5, 29.0, 50.8), (x+5.5, 29.0, 50.8), .45, 'acier', 5)
    for s in (-1,1): plat('Penture', rectangle(2.6, 5.8, 0, -x+s*3.6, 47.8), -.05, 1.25, AR, 'fer_noir')

# moraillons : la patte à fente coiffe un cavalier ; plomb d'envoi à gauche, clavette à droite
morail = []
for x, cote in ((-21, 'g'), (21, 'd')):
    p = pivot('moraillon_'+cote, (x, -29.0, 50.9), couv, x=UX, axe=UZ); morail.append(p)
    with pris(p):
        cyl('Noeud_moraillon', (x-2.6, -29.0, 50.9), (x+2.6, -29.0, 50.9), .7, 'fer_noir')
        F = base3((x, -29.35, 0), UX, -UY)
        plaque('Moraillon', [[(2.4,50.9), (-2.4,50.9), (-2.4,44.), (-1.4,42.6), (1.4,42.6), (2.4,44.)], rectangle(1.3, 3.4, 0, 0, 45.8)], .6, F, 'fer_noir', .001)
        peinture('Poli_pouce', F, [[(-1.3,42.9), (1.3,42.9), (1.8,43.7), (-1.8,43.7)]], 'acier_poli', .32, mords=True)
    tuyau('Cavalier', [(x, -28.4, 44.6), (x, -30.1, 44.6), (x, -30.6, 45.1), (x, -30.6, 46.5), (x, -30.1, 47.0), (x, -28.4, 47.0)], .42, 'acier', lisse=False, n=4)
goupille = pivot('clavette', (23.4, -30.2, 45.8))
with pris(goupille):
    tuyau('Clavette', [(18.6, -30.2, 45.8), (23.6, -30.2, 45.8)], .38, 'acier_poli', lisse=False, n=6)
    tuyau('Tete_clavette', [(23.4,-30.2,45.8), (24.3,-30.2,46.7), (25.2,-30.2,45.8), (24.3,-30.2,44.9), (23.4,-30.2,45.8)], .24, 'acier_poli', lisse=False, n=4)
# plomb d'envoi : boucle de fil recuit dans le cavalier, pastille écrasée Ø 16 x 6 (ici grossie à 24 pour la lire)
scelle = pivot('plomb', (-22.3, -29.75, 40.0))
with pris(scelle):
    tuyau('Fil_plomb', [(-21,-30.2,45.8), (-22.3,-30.5,45.4), (-22.9,-30.4,42.8), (-22.3,-30.1,40.6), (-21.6,-30.4,42.6), (-20.7,-30.2,45.6), (-21,-30.2,45.8)], .14, 'acier', lisse=False, n=3)
    PL = repere((-22.3, -29.4, 40.0), -UY)
    tour('Plomb', [(0,0), (1.25,0), (1.4,.3), (1.25,.62), (.5,.72), (0,.7)], PL, 'zinc', 8)
    tour('Sertissage', [(1.0,.55), (1.0,.82), (.82,.82)], PL, 'laiton_mat', 8)
    FP = base3((-22.3, -30.1, 40.0), UX, -UY)
    peinture('Marque_plomb', FP, [[(-.6,-.45), (-.08,-.45), (-.08,.5), (-.6,.3)], [(.08,-.45), (.6,-.45), (.6,.3), (.08,.5)]], 'encre', .1)

# ---------------- face avant : matricule, ancien matricule barré, rapiéçage, plaque poinçonnée
pochoir('7-4482', AV, 0, 29.8, 11., gras=.17, ecaille=13)
pochoir('3-0917', AV, 29.3, 37.6, 3.3, 'laine_laitier', .18, .17)
peinture('Barre_rouge', AV, _ruban([(21.2, 36.9), (37.4, 38.5)], .55), 'peinture_rouge', .3)
pochoir('CHARGE 150', AV, 0, 40., 4.2, gras=.17)
pochoir('TARE 58', AV, -4.3, 17.4, 3.9, gras=.19)
# rapiéçage : tôle rouillée boulonnée avec ce qu'on avait sous la main
plat('Piece_rapportee', rectangle(16.5, 10.8), -.05, .5, AV@Matrix.Translation((-24.5, 15.6, 0))@Matrix.Rotation(.06, 4, 'Z'), 'tole_rouillee', .3)
for i, (u, v) in enumerate(((-31.3, 19.9), (-24.4, 20.3), (-17.6, 20.7), (-31.6, 11.0), (-24.8, 11.3), (-17.3, 11.9))):
    vis(AV@V3((u, v, .5)), -UY, (.55, .72, .5)[i % 3], ('acier', 'fer_noir', 'laiton_mat')[(i*2) % 3], ('carree', 'fendue')[i % 2], rondelle=i == 4)
# fente dans la tôle, agrafée : trois barrettes d'acier en travers, chacune vissée des deux côtés
FIS = [(-16.6,20.3), (-15.0,21.4), (-14.3,22.8), (-12.7,22.9), (-11.7,24.2), (-10.0,24.9)]
peinture('Fente_tole', AV, _ruban(FIS, .42), 'trou', .14)
for k, (u, v) in enumerate(((-15.3,21.3), (-13.5,22.85), (-11.3,24.45))):
    ang = (2.2, 1.75, 2.15)[k]; M_ = AV@Matrix.Translation((u, v, 0))@Matrix.Rotation(ang, 4, 'Z')
    plat('Agrafe', rectangle(3.9, 1.25), -.05, .42, M_, 'acier', .16)
    tetes([(e*1.3, 0, .4) for e in (-1, 1)], M_, .5, 'fer_noir' if k != 1 else 'laiton_mat', 'Vis_agrafe')

# plaque de fabricant
PQ = AV@Matrix.Translation((21.6, 16.0, .22))
plaque('Plaque', [rectangle(22, 12.4, .6)], .5, PQ, 'laiton_mat', .12)
pochoir('FONDERIE', PQ, 2.3, 3.8, 2.2, 'encre', .42, .21)
pochoir('N 7-4482', PQ, 0, .1, 2.3, 'encre', .42, .21)
pochoir('JEU 2  PAS 52', PQ, 0, -3.8, 1.5, 'encre', .42, .16)
# poinçon de la maison : le Moule fermé (deux coquilles, quatre évents, point de braise)
Q = []
for s in (1,-1): Q += [[(-7.8+s*u, v) for u, v in q][::s] for q in ([(.12,2.7), (1.5,3.0), (1.5,4.4), (.12,4.7)],)]
for u in (-8.9, -8.3, -7.6, -7.0): Q.append([(u, 4.75), (u+.3, 4.75), (u+.3, 5.4), (u, 5.4)])
peinture('Poincon', PQ, Q, 'encre', .42)
peinture('Braise_poincon', PQ, [[(-8.1,1.85), (-7.5,1.85), (-7.5,2.4), (-8.1,2.4)]], 'peinture_rouge', .42)
for su in (1,-1):
    for sv in (1,-1): vissette('Vis_plaque', (su*10.1, sv*5.2, .24), PQ, .48, 'acier', float(rg.uniform(0, 3)))

# ---------------- autres faces
pochoir('RENDUE PLOMBÉE', AR, 0, 34.6, 5.6)
pochoir('OU 6 TH', AR, 0, 20.5, 9.5, gras=.17, ecaille=7)
pochoir('4 HAUT', DR, 0, 25.6, 6.8, ecaille=5)
pochoir('PAS 5', DR, 0, 15.0, 6.8)
pochoir('PORTEZ', GA, -.5, 26.6, 5.8, ecaille=5)
pochoir('À DEUX', GA, -7.5, 16.2, 5.8)
# comptage des voyages à la craie de métal (un trait par passage à la bascule)
Q = []
for g, (u0, v0) in enumerate(((4.5, 11.0), (10.5, 11.3), (16.0, 10.9))):
    for i in range(4 if g < 2 else 2): a = u0+i*1.05+float(rg.uniform(-.15,.15)); Q += _ruban([(a, v0+float(rg.uniform(-.2,.3))), (a+.45, v0+3.4)], .28)
    if g < 2: Q += _ruban([(u0-.8, v0+.7), (u0+4.2, v0+2.6)], .28)
V = []; T = []
for q in Q:
    n = len(V); V += [tuple(AR@V3((p[0]+12., p[1]-.9, .18))) for p in q]; T.append([n, n+1, n+2, n+3])
V += [tuple(AR@V3((17, 11.5, .18))), tuple(AR@V3((17.3, 11.5, .18))), tuple(AR@V3((17.15, 10.9, -.12)))]; T.append([len(V)-3, len(V)-1, len(V)-2])
maillage('Craie', V, T, 'email_blanc')
# coulures de rouille sous les ceintures
for F, demi in ((AV, 33.), (AR, 33.), (DR, 19.), (GA, 19.)):
    Q = []
    for u in rg.uniform(-demi, demi, 5 if demi > 25 else 3):
        v0 = 45.45; l = float(rg.uniform(2.5, 9)); e = float(rg.uniform(.2, .55)); Q.append([(u-e/2, v0), (u-.06, v0-l), (u+.06, v0-l), (u+e/2, v0)])
    for u in rg.uniform(-demi, demi, 3): Q.append([(u-1.8, 9.5), (u+2.2, 9.5), (u+.9, 9.5+float(rg.uniform(.7,1.6))), (u-.7, 9.5+float(rg.uniform(.5,1.2)))])
    peinture('Rouille', F, Q, 'tole_rouillee', .12)

# ---------------- dedans : lit de laine de laitier et huit paliers de bronze
POSES = [(x+float(rg.uniform(-2,2)), y+float(rg.uniform(-1,1)), float(rg.uniform(-.12,.12))) for x in (-20, 18) for y in (-11.5, 11.5)]
V = []; T = []; nu, nv = 12, 8
for y in np.linspace(-YP+.4, YP-.4, nv):
    for x in np.linspace(-XP+.4, XP-.4, nu):
        z = 13.6+float(rg.uniform(-1.1, 1.3))
        for px, py, _ in POSES: z -= 1.6*math.exp(-((x-px)**2+(y-py)**2)/60.)
        V.append((float(x), float(y), z))
for j in range(nv-1):
    for i in range(nu-1): a = j*nu+i; T.append([a, a+1, a+nu+1, a+nu])
maillage('Laine', V, T, 'laine_laitier', lisse=45.)
for px, py, inc in POSES:
    Mx = Matrix.Translation((px, py, 12.6+float(rg.uniform(0,.7))))@Matrix.Rotation(inc, 4, 'X')
    # coussinet : bride, portée alésée, trou de graissage
    tour('Palier', [(7.4,0), (7.4,2.6), (6.2,3.0), (6.2,4.6), (4.8,4.6), (4.6,0)], Mx, 'bronze', 10)
    cyl('Trou_huile', Mx@V3((6.75,0,2.3)), Mx@V3((6.75,0,2.95)), .45, 'trou', 6)

# ---------------- jeu
def doux(a, b, t): q = max(0., min(1., (t-a)/(b-a))); return q*q*(3-2*q)
def ouvre(t):
    # le fil est rompu, la clavette tirée : les deux tombent au pied de la caisse ; puis les moraillons, puis le couvercle
    c = doux(0, .16, t); placer(scelle, dy=-5*c, dz=-39.6*c*c, rx=90*doux(.05, .16, t))
    g = doux(.04, .22, t); placer(goupille, dx=7*doux(0, .08, t), dy=-4*g, dz=-45.2*g*g, rx=90*doux(.12, .22, t))
    for p in morail: tourner(p, x=-105*doux(.16, .38, t))
    tourner(couv, x=-103*doux(.36, .92, t)-4*math.sin(math.pi*doux(.8, 1., t)))
cycle('ouvre', 2.2, ouvre, boucle=False)
ancre('interaction', (0, -31, 46), (0,-1,0), action='ouvrir')
ancre('poignee', DR@V3((0, 33.6, 2.4)), (1,0,0), cote='droite')
ancre('poignee', GA@V3((0, 33.6, 2.4)), (-1,0,0), cote='gauche')
ancre('accroche', (0, 0, PAS), (0,0,1), usage='empilage', pas=PAS, niveaux=4)
collision(boite_col((0,0,27.5), (90, 60, 55)), seul=True)
exporter(dict(titre='Caisse de fer', resume="Caisse de fer gerbable à quatre pieds et quatre godets, plombée, rendue ou facturée 6 th"), taille=(90, 60, 55))
