# Tablier de manomètre des insolvables (SOC-FACT-INSO-04) : toile d'amiante goudronnée 240 x 300, deux crochets aux vis
# du capot de poitrine. Deux emplois : porté (le jeu cache le pivot 'potence'), ou pendu au bout d'un fer rond de 60 cm
# sur la façade de la tour tiède : il reste une niche.
# Origine au milieu des crochets (axe des vis). Façade en pendu : y = +60. Trois bandes articulées, pas de tissu simulé.
# L'usure vient de gestes : trou brûlé au droit de la soupape, coin cassé net par le gel (K-V04), reprise au cuivre,
# prix de craie d'une vente passée, un crochet remplacé par une goupille de rechange.
import sys, os, math; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
demarrer('tablier_manometre', 'objet')

# ---------------- la forme : bombée sur le capot, froissée par le goudron figé
ZT, Z1, Z2, ZB = -3.0, -13.0, -23.0, -32.8
EP = .5
def demi(z): return 11.4+.6*(ZT-z)/(ZT-ZB)
def yf(x, z):
    """face avant de la toile : les bords filent vers l'arrière, deux plis durs, le bas rebique"""
    t = (ZT-z)/(ZT-ZB)
    return -.55+1.7*(x/12)**2+.2*math.sin(x*.4+z*.23)*t+.2*math.sin(x*.21-z*.45+1.3)-.7*max(0, t-.75)*4*max(0, -x/12)
def P(x, z, av=0., dy=0.): return V3((x, yf(x, z)-av+dy, z))

def peau(nom, G, mat='bitume', bords=True, dy=0.):
    """toile épaisse : G = colonnes de points (x, z), même nombre de rangs ; deux faces et la tranche"""
    nx, nz = len(G), len(G[0]); n = nx*nz
    V = [P(x, z, 0, dy) for c in G for x, z in c]+[P(x, z, -EP, dy) for c in G for x, z in c]
    F = []
    for i in range(nx-1):
        for j in range(nz-1):
            a, b, c, d = i*nz+j, i*nz+j+1, (i+1)*nz+j+1, (i+1)*nz+j
            F += [(a, b, c, d), (n+d, n+c, n+b, n+a)]
    if bords:
        tour_ = [i*nz for i in range(nx)][::-1]+[j for j in range(1, nz)]+[i*nz+nz-1 for i in range(1, nx)]+[(nx-1)*nz+j for j in range(nz-2, 0, -1)]
        for k in range(len(tour_)):
            a, b = tour_[k], tour_[(k+1) % len(tour_)]; F.append((a, b, n+b, n+a))
    return maillage(nom, V, F, mat, lisse=55.)

def cordon(nom, pts, r=.4, mat='bitume', av=.25, dy=0., n=4):
    """bord raidi au goudron, couché à cheval sur la tranche"""
    return tuyau(nom, [P(x, z, av-.25, dy) for x, z in pts], r, mat, lisse=False, n=n)

def colonnes(za, zb, xs, nz, bas=None):
    G = []
    for u in xs:
        c = []
        for j in range(nz):
            k = j/(nz-1); z = za+(zb-za)*k; x = u*demi(z)
            if bas: z = za+(bas(x)-za)*k; x = u*demi(z)
            c.append((x, z))
        G.append(c)
    return G
US = [-1, -.72, -.42, -.12, .18, .42, .72, 1]

# ---------------- les trois bandes et leurs charnières (les plis du goudron)
B1 = pivot('bande_1', (0, .1, ZT-.3), None, None)
B2 = pivot('bande_2', (0, .35, Z1), B1, None)
B3 = pivot('bande_3', (0, .35, Z2), B2, None)

with pris(B1):
    G = colonnes(ZT, Z1, US, 5); peau('Bande_haute', G)
    for i in (0, -1): cordon('Bord_1', G[i])
    cordon('Pli_1', [c[-1] for c in G], .22, 'toile', av=.14)
    # ourlet raidi : la toile repliée sur un jonc de fer, deux oeillets de laiton
    O = colonnes(ZT+.35, ZT-1.9, US, 3); peau('Ourlet', O, 'toile', dy=-.36)
    tuyau('Jonc', [P(u*11.55, ZT+.1, .25) for u in US], .5, 'bitume', lisse=False, n=5)
    for u in US[1:-1]:   # piqûre de l'ourlet, fil de fer
        x = u*11.2; tuyau('Piqure', [P(x-.55, ZT-1.55, .42), P(x+.45, ZT-1.4, .25)], .11, 'acier', lisse=False, n=3, bouts=False)
    for s in (-1, 1):
        x = 8.0*s; c = P(x, ZT-1.0, .36)
        tour('Oeillet', [(.55, -.1), (1.15, -.05), (1.05, .28), (.6, .3), (.55, -.1)], repere(c, -UY), 'laiton_mat', 6)
        tour('Jour', [(0, 0), (.58, 0)], repere(c-UY*.02, -UY), 'trou', 6)
    # matricule du premier porteur, poinçonné sur une languette de laiton cousue à l'ourlet
    c = P(-2.6, ZT-.95, .55)
    plaque('Languette', [rectangle(5.2, 1.7)], .22, base3(c, UX, -UY), 'laiton_mat', .04)
    texte('5208', base3(c-UY*.12, UX, -UY), 1.15, 'encre', ep=.025).data.resolution_u = 1
    for dx in (-2.2, 2.2): rivets([c+V3((dx, -.1, 0))], [-UY], .26, 'cuivre')

# ---- bande du milieu : percée au droit de la soupape
CX, CZ = -3.6, -17.6
def bord_trou(a): return 2.05*(1+.17*math.sin(3*a+.6)+.11*math.sin(7*a)+.07*math.sin(11*a+2))
with pris(B2):
    za, zb = Z1+.7, Z2
    peri = [(u*demi(za), za) for u in US]+[(demi(z), z) for z in (-15.0, -17.6, -20.4)]+[(u*demi(zb), zb) for u in US[::-1]]+[(-demi(z), z) for z in (-20.4, -17.6, -15.0)]
    n = len(peri); A = [math.atan2(z-CZ, x-CX) for x, z in peri]
    trou_ = [(CX+bord_trou(a)*math.cos(a), CZ+bord_trou(a)*math.sin(a)) for a in A]
    def entre(k): return [(x0+(x1-x0)*k, z0+(z1-z0)*k) for (x0, z0), (x1, z1) in zip(trou_, peri)]
    L = [trou_, entre(.4), peri]
    V = [P(x, z, 0, .25) for l in L for x, z in l]+[P(x, z, -EP, .25) for l in L for x, z in l]; m = len(L)*n; F = []
    for k in range(len(L)-1):
        for i in range(n):
            j = (i+1) % n; a, b, c, d = k*n+i, k*n+j, (k+1)*n+j, (k+1)*n+i
            F += [(a, d, c, b), (m+a, m+b, m+c, m+d)]
    for i in range(n):
        j = (i+1) % n; q = (len(L)-1)*n
        F += [(i, j, m+j, m+i), (q+j, q+i, m+q+i, m+q+j)]
    maillage('Bande_milieu', V, [f[::-1] for f in F],   # le pourtour tourne en sens horaire
              'bitume', lisse=55.)
    # la brûlure : goudron cuit en bourrelet, amiante grise à nu sur la lèvre, roussi en dessous
    K = 16
    def rond(r, av, da=0.): return [P(CX+bord_trou(a+da)*r(a)*math.cos(a+da), CZ+bord_trou(a+da)*r(a)*math.sin(a+da), av, .25) for a in np.linspace(0, 2*math.pi, K, endpoint=False)]
    def couronne(nom, r0, r1, a0, a1, mat):
        V = rond(r0, a0)+rond(r1, a1); maillage(nom, V, [(i, K+i, K+(i+1) % K, (i+1) % K) for i in range(K)], mat)
    couronne('Levre', lambda a: .92, lambda a: 1.14+.1*math.sin(9*a)+.09*max(0, math.sin(a+1.8)), .16, .08, 'cendre')
    couronne('Roussi', lambda a: 1.12+.1*math.sin(9*a)+.09*max(0, math.sin(a+1.8)), lambda a: 1.36+.22*math.sin(5*a+1)+.45*max(0, math.sin(a))**3, .07, .04, 'tole_rouillee')
    tuyau('Bourrelet', rond(lambda a: .95, .05)+rond(lambda a: .95, .05)[:1], .24, 'toile', lisse=False, n=3, bouts=False)
    for a in (.3, 2.2, 3.9, 5.1):   # fils d'amiante qui restent en travers
        r = bord_trou(a); p0 = P(CX+r*math.cos(a), CZ+r*math.sin(a), .1, .25); p1 = P(CX+r*.45*math.cos(a+.35), CZ+r*.45*math.sin(a+.35), .2, .25)
        tuyau('Fibre', [p0, p1], .09, 'laine_laitier', lisse=False, n=3, bouts=False)
    for s in (-1, 1): cordon('Bord_2', [(s*demi(z), z) for z in (za, -15.0, -17.6, -20.4, zb)], dy=.25)
    cordon('Pli_2', [(u*demi(Z2), Z2) for u in US], .22, 'toile', av=.14, dy=.25)

    # reprise au fil de cuivre : une déchirure en biais, sept points serrés, noeud tordu
    a_, b_ = V3((3.0, 0, -21.0)), V3((8.8, 0, -15.6)); u = (b_-a_).normalized(); v = V3((-u.z, 0, u.x))
    fente = [a_.lerp(b_, t)+v*(.35*math.sin(9*t)) for t in np.linspace(0, 1, 6)]
    tuyau('Fente', [P(q.x, q.z, .05, .25) for q in fente], .34, 'trou', lisse=False, n=4)
    for k, t in enumerate(np.linspace(.07, .93, 7)):
        q = a_.lerp(b_, t)+v*(.35*math.sin(9*t)); w = .95+.3*((k*5) % 3 == 0); q0 = q+v*w-u*.35; q1 = q-v*w+u*.35
        tuyau('Point', [P(q0.x, q0.z, -.05, .25), P(q.x, q.z, .3, .25), P(q1.x, q1.z, -.05, .25)], .17, 'cuivre', lisse=False, n=3)
    q = b_+u*.5
    tuyau('Noeud', [P(b_.x, b_.z, .2, .25), P(q.x, q.z, .4, .25), P(q.x+.5, q.z-.7, .5, .25), P(q.x+.2, q.z-1.7, .3, .25)], .14, 'cuivre', lisse=False, n=4)

# ---- bande basse : le coin a cassé net par le gel, en deux facettes
XC = .42*demi(ZB)
def bas(x): return ZB+.18*math.sin(x*1.3)*(x < XC-.1)+(0 if x <= XC else (x-XC)*.95+(.45 if x > demi(ZB)*.6 else 0)*min(1, (x-demi(ZB)*.6)/1.2))
with pris(B3):
    G = colonnes(Z2+.7, ZB, US, 5, bas); peau('Bande_basse', G, dy=.5)
    cordon('Bord_3g', G[0], dy=.5); cordon('Bord_3d', G[-1], dy=.5)
    cordon('Bord_bas', [c[-1] for c in G[:US.index(.42)+1]], .5, dy=.5)
    # la cassure : tranche pâle, l'amiante à nu sous le goudron, et une fêlure qui continue
    cas = [c[-1] for c in G[US.index(.42):]]
    for i in range(len(cas)-1):
        (x0, z0), (x1, z1) = cas[i], cas[i+1]
        V = [P(x0, z0, .03, .5), P(x1, z1, .03, .5), P(x1-.25, z1+.55+.2*(i % 2), .04, .5), P(x0-.25, z0+.4+.3*(i % 2 == 0), .04, .5), P(x0, z0, -EP, .5), P(x1, z1, -EP, .5)]
        maillage('Cassure', V, [(0, 1, 2, 3), (0, 4, 5, 1)], 'laine_laitier', lisse=20.)
    tuyau('Felure', [P(x, z, .03, .5) for x, z in ((8.0, -29.4), (6.6, -28.7), (6.0, -27.2), (4.4, -26.6))], .11, 'cendre', lisse=False, n=3)

# ---------------- la craie : un prix d'une vente passée, barré, à demi frotté
def craie(pts, r=.12):
    """trait de craie couché sur la toile, rééchantillonné pour en suivre les plis"""
    Q = []
    for (x0, z0), (x1, z1) in zip(pts, pts[1:]):
        k = max(1, int(math.hypot(x1-x0, z1-z0)/2.2)); Q += [(x0+(x1-x0)*i/k, z0+(z1-z0)*i/k) for i in range(k)]
    Q.append(pts[-1]); tuyau('Craie', [P(x, z, .07) for x, z in Q], r, 'laine_laitier', lisse=False, n=3, bouts=False)
with pris(B1):
    # « 2 » et le dessin d'un boulon : le prix d'une vente passée, barré d'un doigt
    craie([(-2.8, -7.1), (-1.9, -6.0), (-.5, -6.1), (.1, -7.2), (-.8, -8.5), (-2.9, -10.6), (.4, -10.5)], .14)
    hexa = [(4.3+2.1*math.cos(a), -8.3+2.1*math.sin(a)) for a in np.linspace(.2, .2+2*math.pi, 7)]
    craie(hexa, .13); craie([(4.3+.8*math.cos(a), -8.3+.8*math.sin(a)) for a in np.linspace(0, 2*math.pi, 7)], .1)
    craie([(-4.6, -9.6), (.8, -8.4), (7.6, -7.0)], .1)

# ---------------- les crochets : un forgé, et une goupille de rechange recourbée à la place du second
def crochet(x, r, mat, goupille=False):
    q = P(x, ZT-1.0, .36); R_ = 1.12
    arc = [V3((x, -R_*math.cos(a), R_*math.sin(a))) for a in np.linspace(0, math.pi, 5)]
    pts = [V3((x, q.y+.9, ZT-1.25)), V3((x, q.y-.15, ZT-1.35)), V3((x, q.y-.55, ZT-.6)), V3((x, -R_, -.9))]+arc+[V3((x, R_+.12, -1.0))]
    tuyau('Crochet', pts, r, mat, lisse=False, n=5)
    if goupille:   # la tête de la goupille et sa seconde branche, qu'on n'a pas coupée
        tuyau('Branche', [V3((x+.5, q.y-.35, ZT-1.7)), V3((x+.55, -R_-.05, -.9)), V3((x+.5, -R_-.05, .1)), V3((x+.02, -R_*.8, .75))], r*.85, mat, lisse=False, n=5)
crochet(-8.0, .36, 'acier')
crochet(8.0, .27, 'acier_poli', True)

# ---------------- la potence : fer rond de 60, traverse soudée, tirant, platine. Cachée quand le tablier est porté
POT = pivot('potence', (0, 0, 0), None, None)
with pris(POT):
    YM = 60.
    barre('Traverse', (-10.6, 0, 0), (10.6, 0, 0), .82, 'fer_noir', .12, 6)
    for s in (-1, 1): tour('Arret', [(0, -.2), (1.3, 0), (1.3, .7), (0, 1.1)], repere((s*10.4, 0, 0), (s, 0, 0)), 'fer_noir', 7)
    barre('Fer_rond', (0, .3, 0), (0, YM-.4, 0), .85, 'fer_noir', .1, 7)
    tour('Soudure', [(.8, -.2), (1.6, .3), (1.25, 1.2), (.8, 1.6)], repere((0, .3, 0), UY), 'fonte', 7)
    # le fer a cassé une fois : manchon fendu, deux boulons
    barre('Manchon', (0, 40, 0), (0, 47, 0), 1.3, 'tole_rouillee', .25, 7)
    for y in (41.6, 45.4): vis((0, y, 1.25), UZ, .65, 'acier', rondelle=False)
    plaque('Platine', [[(-4.5, -5), (4.5, -5), (4.5, 16), (2.2, 19), (-2.2, 19), (-4.5, 16)]], 1.0, base3((0, YM-.5, 0), UX, -UY), 'tole_rouillee', .2)
    for x, z, m in ((-2.8, -3.2, 'acier'), (2.8, -3.2, 'acier'), (0, 16, 'fonte')): vis((x, YM-1.0, z), -UY, .9, m, rondelle=False)
    tour('Collet', [(2.2, 0), (2.0, .7), (.9, 1.9)], repere((0, YM-1.0, 0), -UY), 'fonte', 7)
    # tirant : du haut de la platine à l'oeil serré sur le fer
    tuyau('Tirant', [V3((0, YM-1.0, 12.5)), V3((0, 24, 1.5))], .45, 'fer_noir', lisse=False, n=6)
    barre('Oeil', (0, 22.9, 0), (0, 25.1, 0), 1.35, 'fer_noir', .2, 7); boite('Chape', (0, 24, 1.4), (.9, 2.0, 1.4), 'fer_noir', .15)
    vis((.45, 24, 1.6), UX, .5, 'laiton', rondelle=False)
    tour('Ancrage', [(1.4, 0), (1.3, .5), (.5, 1.4)], repere((0, YM-1.0, 12.5), -UY), 'fonte', 6)

# ---------------- mouvement : négatif = le bas vient vers l'avant
def pendu(t):
    rafale = max(0, onde(t, 1, -.08))**6
    a = [3.5*onde(t, 1)+1.5*onde(t, 3, .2)-9*rafale, 5*onde(t, 1, -.11)+3*onde(t, 3, .03)-10*rafale, 6*onde(t, 2, -.2)+5*onde(t, 3, -.16)-12*max(0, onde(t, 1, -.17))**6]
    for p, v in zip((B1, B2, B3), a): tourner(p, x=v)
def porte(t):
    # deux pas par cycle : le choc soulève le bas, qui retombe à plat contre le capot (jamais au travers)
    def coup(ph): u = (2*t-ph) % 1; return math.sin(math.pi*min(1, u/.7))**2
    for p, amp, ph in ((B1, 7, 0), (B2, 8, .1), (B3, 12, .22)): tourner(p, x=-amp*coup(ph))
cycle('pendu', 4.0, pendu)
cycle('porte', 1.2, porte)

ancre('accroche', (0, 0, 0), (0, -1, 0), sorte='poitrine')
exporter(dict(titre='Tablier de manomètre', resume='Toile d\'amiante goudronnée qui cache une aiguille basse ; pendue à sa potence, elle dit qu\'il reste une niche.',
              fiche='docs/societe/factions/insolvables.md', porte="cacher le pivot 'potence'", facade_y_cm=60), au_sol=False)
