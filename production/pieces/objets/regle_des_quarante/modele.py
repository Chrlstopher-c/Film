# Règle des quarante (SOC-FACT-INSO-01) : le registre des insolvables, sans un mot ni un chiffre.
# Énergie : la main d'un insolvable. Transformation : la goupille soulevée, avancée d'un trou, lâchée ; elle tombe par
# son poids jusqu'au fond du profilé. Mouvement : translation le long de X (le jeu déplace les pivots goupille_00 à 29).
# Chaleur perdue : aucune. Entretien : goupilles et clou tranché de rechange dans la gouttière, vis rapportées.
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
demarrer('regle_des_quarante', 'objet')
rng = np.random.default_rng(40)
co, si, pi = math.cos, math.sin, math.pi

def av(x, z, y): return base3((x, y, z), UX, -UY)          # repère de face : x = X, y = Z, z = vers l'avant
def pastille(nom, pts, mat, ep=.012):
    """tache plate sans épaisseur visible (rouille, frottement, trou) : pts en monde, dans le sens direct vu de dehors"""
    V_ = [V3(q) for q in pts]; n = (V_[1]-V_[0]).cross(V_[2]-V_[0])
    for k in range(3, len(V_)): n += (V_[k-1]-V_[0]).cross(V_[k]-V_[0])
    n.normalize(); a, b = V_[0], V_[0].lerp(V_[1], .15); m = len(V_)          # languette : la tache mord dans le support
    return maillage(nom, V_+[a-n*.06, b-n*.06], [list(range(m)), [0, 1, m+1, m]], mat)
def tache(x, z, y, rx, rz, mat, n=9, dents=.35):
    a = [2*pi*k/n for k in range(n)]; r = [1+rng.uniform(-dents, dents) for _ in a]
    return pastille('Tache', [(x+rx*q*co(t), y, z+rz*q*si(t)) for t, q in zip(a, r)], mat)
def rivet(p, n, r=.28, mat='fer_noir'):
    tour('Rivet', [(r, -.05), (r*.7, r*.55), (0, r*.7)], repere(p, n), mat, 5)

# ================================================ la niche de tôle, dos au mur (y = 0)
boite('Fond', (0, -.15, 11), (63.6, .3, 21.6), 'fer_noir', .05, sans='+y')
for s in (-1, 1):
    boite('Joue', (s*31.7, -2.65, 11), (.6, 5.3, 22), 'tole', .1)
boite('Ciel', (0, -2.65, 21.75), (63, 5.3, .5), 'tole', .1)
boite('Sole', (0, -2.65, .3), (63, 5.3, .6), 'tole', .1)
# cadre de façade riveté
for z, h in ((21.3, 1.4), (.7, 1.4)):
    boite('Cadre_h', (0, -5.15, z), (63.8, .3, h), 'fer_noir', .08)
for s in (-1, 1):
    boite('Cadre_v', (s*31.25, -5.13, 11), (1.5, .28, 19.4), 'fer_noir', .08)
    for z in (3.5, 11, 18.5): rivet((s*31.25, -5.27, z), -UY, .34) if z != 11 else None
# fond : une pièce rapportée, de travers, et la suie frottée là où la main s'appuie
plaque('Rapiece', [[(-5.4, -2.2), (5.0, -2.5), (5.3, 2.0), (-5.1, 2.4)]], .16, av(-17.5, 17.0, -.36), 'tole', .03)
for dx, dz in ((-4.6, -1.7), (4.4, -1.9), (4.6, 1.4), (-4.4, 1.8)): rivet((-17.5+dx, -.44, 17+dz), -UY, .3, 'acier')

# ================================================ la règle : profilé en C, âme inclinée de 28° vers l'œil
T = math.radians(28)
N = V3((0, -si(T), co(T))); W = V3((0, co(T), si(T)))     # normale de l'âme, largeur (vers l'arrière)
C = V3((0, -2.85, 9.6)); EP = .2
def pr(x, v=0.0, n=0.0): return C+UX*x+W*v+N*n
def MR(x, v, n): return base3(pr(x, v, n), UX, N)
def pave(nom, x, v, n, dims, mat, b=.05): return boite(nom, (0, 0, 0), dims, mat, b, Mx=MR(x, v, n))
pave('Ame', 0, 0, -EP/2, (60, 4.0, EP), 'tole', .06)
pave('Pli_dos', 0, 1.9, -.75, (60, .2, 1.35), 'tole', .05)
pave('Fond_regle', 0, .35, -1.45, (60, 3.1, .2), 'tole', .05)
# trois équerres sous le profilé, vissées au fond
for x, m in ((-23.0, 'fer_noir'), (.7, 'fer_noir'), (23.0, 'tole_rouillee')):
    a = pr(x, -1.0, -1.5); b = pr(x, 1.8, -1.5)
    plaque('Equerre', [[(-.3, 3.6), (-.3, b.z+.1), (b.y, b.z+.1), (a.y, a.z+.1), (-1.0, 3.9)]], .5,
           base3((x, 0, 0), UY, UX), m, .05)
    vis((x+.0, -.75, 4.6), -UY, .3, 'acier' if x < 10 else 'bronze', rondelle=False)
# vis de la règle : quatre, dont une dépareillée
for x, v in ((-29.0, -1.0), (-29.0, 1.1), (29.0, 1.1), (29.0, -1.0)):
    if x > 0 and v < 0: vis(pr(x, v, .02), N, .5, 'laiton_mat', tete='fendue', rondelle=True)
    else: vis(pr(x, v, .02), N, .34, 'acier', rondelle=True)

X = lambda i: -27.3+1.4*i
def ellipse(x, v, a, b, n, k=6, dx=0.0, ph=0.0):
    return [pr(x+dx+a*co(2*pi*j/k+ph), v+b*si(2*pi*j/k+ph), n) for j in range(k)]
def couronne(nom, inner, outer, mat):
    k = len(inner); F = [(j, k+j, k+(j+1) % k, (j+1) % k) for j in range(k)]
    n = -N*.06; F.append((0, 1, 2*k+1, 2*k))
    maillage(nom, inner+outer+[inner[0]+n, inner[1]+n], F, mat)
for i in range(40):
    x = X(i)
    usure = max(0.0, 1-abs(i-17)/15.0)                       # le milieu a le plus servi
    a, b = .22+.2*usure, .22+.02*usure
    tr = ellipse(x, 0, a, b, .016)
    pastille('Trou', tr, 'trou')
    if i < 31 and usure > 0:                                               # collerette polie, élargie par le frottement
        ha = a+.08+.24*usure; hb = b+.07+.1*usure
        couronne('Poli', ellipse(x, 0, a, b, .012), ellipse(x, 0, ha, hb, .012, dx=rng.uniform(-.03, .1)*usure),
                 'acier_poli' if usure > .3 else 'acier')
# droite de la règle : la peinture noire d'origine, presque intacte ; bord gauche rongé par les doigts
bord = [(16.6, -1.85), (14.9, -1.2), (17.3, -.75), (15.8, .7), (18.0, 1.15), (16.2, 1.85)]
pts = [pr(29.8, -1.85, .006), pr(29.8, 1.85, .006)]+[pr(x, v, .006) for x, v in reversed(bord)]
pastille('Peinture', pts, 'peinture_noire')
# réparation : éclisse de cuivre rivetée sur une fêlure du pli et du nez
pave('Eclisse', -13.3, -1.98, -.3, (3.2, .14, .75), 'cuivre', .03)
for dx in (-1.2, 1.2): rivet(pr(-13.3+dx, -2.05, -.3), -W, .24, 'acier')

# ================================================ les goupilles
def fil(a, b, mat, r=.075): tuyau('Fil', [a, b], r, mat, lisse=False, n=4)
def tete(genre, p, d, mat, face):
    """tête en bout de goupille : p sommet du fil, d sa direction, face = lacet de la tête"""
    u = d.orthogonal().normalized() if abs(d.x) > .9 else (UX-d*d.x).normalized()
    w = d.cross(u).normalized(); u2 = u*co(face)+w*si(face); w2 = d.cross(u2)
    K = 1.28                                                  # têtes franches : on reconnaît la sienne au toucher
    if genre == 'boucle':
        R_ = .46*K; c = p+d*R_*.92
        tuyau('Boucle', [c-d*R_*co(t)+u2*R_*.85*si(t) for t in np.linspace(.0, 2*pi*.97, 8)], .085, mat, lisse=False, n=4, bouts=False)
    elif genre == 'bille':
        tour('Bille', [(0, -.1), (.39, .08), (.55, .49), (.39, .9), (0, 1.05)], repere(p, d), mat, 7)
    elif genre == 'ecrou':
        c = p+d*.46
        tour('Ecrou', [(.24, -.22), (.66, -.22), (.66, .22), (.24, .22), (.24, -.22)], base3(c, u2, w2), mat, 6)
    elif genre == 'tordue':
        q = [p, p+d*.4+u2*.5, p+d*.76-u2*.3, p+d*1.18+u2*.4, p+d*1.5+u2*.05]
        tuyau('Tordue', q, .085, mat, lisse=False, n=4)
    elif genre == 'bague':
        fil(p, p+d*.85, mat)
        tour('Bague', [(.07, .1), (.45, .1), (.45, .82), (.07, .82)], repere(p, d), 'cuivre', 7)

GENRES = ('boucle', 'bille', 'ecrou', 'tordue', 'bague')
TROUS = {0: 2, 1: 1, 3: 1, 5: 2, 7: 1, 8: 1, 10: 1, 11: 2, 13: 1, 14: 1, 16: 3, 18: 1, 19: 2, 21: 1, 23: 2,
         25: 1, 28: 1, 30: 1, 33: 1, 35: 1, 36: 1, 38: 2}
liste = [(i, j, n) for i, n in sorted(TROUS.items()) for j in range(n)]
assert len(liste) == 30, len(liste)
for num, (i, j, n) in enumerate(liste):
    soudee = i == 38
    g = GENRES[(num*2+num//5) % 5]
    if soudee: g = ('boucle', 'ecrou')[j]
    ox = 0.0 if n == 1 else (j-(n-1)/2)*.2
    ov = 0.0 if n < 3 else (.14 if j == 1 else -.08)
    lx = (0 if n == 1 else (j-(n-1)/2)*(.42 if n == 2 else .36))+rng.uniform(-.07, .07)
    lv = rng.uniform(-.16, .1)+(.14 if j == 1 else 0)
    d = (N+UX*lx+W*lv).normalized()
    pied = pr(X(i)+ox, ov, -1.37)                            # repose au fond du profilé
    base = pr(X(i)+ox, ov, 0)
    haut = 3.1+rng.uniform(-.5, .9)+(.95 if j == 1 else 0)+(.5 if i % 2 else 0)
    if soudee: haut = 3.6+j*1.1; d = (N+UX*(-.3 if j == 0 else .22)).normalized()
    mat = 'tole_rouillee' if soudee else 'acier_poli'
    mtete = mat if soudee else dict(boucle='acier_poli', bille='acier_poli', ecrou='laiton', tordue='fer_blanc', bague='acier_poli')[g]
    P = pivot('goupille_%02d' % num, base)
    with pris(P):
        p = base+d*haut
        tuyau('Fil', [pied, base, p], .11 if soudee else .095, mat, lisse=False, n=4)
        tete(g, p, d, mtete, rng.uniform(-.45, .45))
# la soudure du trente-neuvième trou : un cordon boursouflé, rouille et coulure
tour('Soudure', [(.62, -.02), (.55, .16), (.3, .34), (0, .38)], MR(X(38), 0, 0), 'tole_rouillee', 9,
     mod=lambda a, k: .09*np.sin(3*a+k)*(k < 3))
pastille('Coulure', [pr(X(38)-.7, -.3, .02), pr(X(38)-.35, -1.3, .02), pr(X(38), -1.95, .02), pr(X(38)+.2, -1.2, .02), pr(X(38)+.75, -.25, .02)], 'tole_rouillee')

# ================================================ la gouttière de rechange
sec = [(-1.35, .45), (-1.15, .05), (-.6, -.25), (.6, -.25), (1.15, .05), (1.35, .45), (1.12, .45), (.95, .15), (.5, -.03), (-.5, -.03), (-.95, .15), (-1.12, .45)]
YG, ZG = -3.3, 3.0
balayage('Gouttiere', [(-24.5, YG, ZG), (24.5, YG, ZG)], sec, 'tole')
for s in (-1, 1):
    plaque('About', [[(-1.35, .45), (-1.15, .05), (-.6, -.25), (.6, -.25), (1.15, .05), (1.35, .45)]], .22, base3((s*24.55, YG, ZG), UY, UX), 'tole', .03)
for x in (-18.0, 18.5):                                     # deux pattes rivées au fond
    tuyau('Patte', [(x, -.25, ZG+1.8), (x, -1.2, ZG+1.4), (x, -1.8, ZG-.1), (x, YG, ZG-.45), (x, YG-1.3, ZG+.75)], .2, 'fer_noir', lisse=False, n=4)
    vis((x, -.3, ZG+1.8), -UY, .32, 'acier', rondelle=False)
# six goupilles de rechange, jetées là, têtes d'un côté ou de l'autre
for k, (x, g, s, ang) in enumerate(((-19.5, 'boucle', -1, .06), (-13.0, 'ecrou', 1, -.1), (-7.4, 'tordue', -1, .13),
                                    (-1.0, 'bille', 1, .05), (4.8, 'bague', -1, -.08), (10.2, 'boucle', 1, .12))):
    y = YG+(-.45, .35, -.1, .4, -.4, .15)[k]; z = ZG+.03
    d = V3((s*co(ang), si(ang)*.8, .04)).normalized()
    a = V3((x, y, z))-d*2.5; b = a+d*4.6
    fil(a, b, 'acier_poli' if k % 2 else 'acier'); tete(g, b, d, 'laiton' if g == 'ecrou' else 'acier_poli', pi/2+rng.uniform(-.2, .2))
# le clou tranché : la goupille de fortune, carré, cisaillé en biais, bavure
A_ = base3((15.6, YG-.15, ZG+.2), (1, .1, 0), UZ)
plaque('Clou', [[(-.2, -.19), (4.1, -.19), (4.75, .19), (-.2, .19)]], .34, A_, 'tole_rouillee', .04)
boite('Tete_clou', (-.35, 0, .04), (.3, .95, .75), 'tole_rouillee', .1, Mx=A_)
pastille('Cisaille', [A_@V3((4.08, -.2, .18)), A_@V3((4.78, .2, .18)), A_@V3((4.42, .2, .18))], 'acier_poli')

# ================================================ lampe de poche morte, couchée sur deux crochets
d = V3((-1, -.28, -.05)).normalized(); q = V3((23.4, -1.35, 17.6))       # q : culot ; la tête regarde à gauche
ML = repere(q, d)
tour('Corps_lampe', [(0, 0), (1.02, 0), (1.02, 6.2), (1.75, 7.4), (1.75, 8.7), (1.45, 8.7)], ML, 'fer_blanc', 8)
for z in (1.6, 2.5):                                    # prise moletée, noircie
    tour('Moletage', [(.98, z), (1.12, z+.1), (1.12, z+.3), (.98, z+.4)], ML, 'peinture_noire', 8)
tour('Lentille', [(1.55, 8.75), (.6, 8.95), (0, 9.0)], ML, 'vitre_sale', 8)
tour('Lunette', [(1.45, 8.55), (1.85, 8.6), (1.85, 9.0), (1.5, 9.0), (1.45, 8.55)], ML, 'laiton_mat', 8)
boite('Poussoir', (0, 0, 0), (1.2, .45, .35), 'laiton', .07, Mx=base3(q+d*4.6+V3((0, -.2, 1.05)), d, UZ))
pastille('Fond_vide', [q-d*.02+UZ*(.82*si(t))+d.cross(UZ).normalized()*(.82*co(t)) for t in np.linspace(0, 2*pi, 9)[:-1]], 'trou')
# bouchon dévissé, pendu à sa chaînette ; la pile est partie au mont
MB = repere((24.3, -2.0, 13.3), (.25, -.5, 1))
tuyau('Chainette', [q+V3((0, -.2, -.9)), q+V3((.9, -.5, -2.2)), MB@V3((.9, 0, .3))], .09, 'mailles', lisse=False, n=4)
tour('Bouchon', [(0, -.45), (1.08, -.45), (1.08, .35), (.7, .35), (.7, 0)], MB, 'fer_blanc', 8)
for x in (16.9, 21.8):                                       # deux crochets de fil, scellés au fond
    y = q.y+d.y*(q.x-x)/-d.x; z = q.z+d.z*(q.x-x)/-d.x
    tuyau('Crochet', [(x, -.2, z+.2), (x, y+.3, z-1.2), (x, y-.9, z-1.05), (x, y-1.25, z+.1)], .16, 'fer_noir', lisse=False, n=4)

# ================================================ le volet de fer, pendu à ses charnières
HY, HG = -5.5, 21.35
V = pivot('volet', (0, HY, HG), None, UZ)
for x in (-24, 0, 24):                                       # moitiés fixes, sur le cadre
    for s in (-1, 1):
        barre('Gond', (x+s*1.0, HY, HG), (x+s*2.3, HY, HG), .42, 'fer_noir', n=6)
        boite('Aile', (x+s*1.65, -5.35, HG+.15), (1.3, .4, .8), 'fer_noir', .06)
with pris(V):
    boite('Volet', (0, -5.48, 10.9), (62.4, .22, 20.2), 'tole', .07)
    for x in (-24, 0, 24):                                   # pentures
        barre('Noeud', (x-1.0, HY, HG), (x+1.0, HY, HG), .42, 'fer_noir', n=6)
        L = (17.6, 14.0, 17.6)[int(x/24)+1]
        plaque('Penture', [[(-.95, L/2), (-.7, -L/2+1.0), (0, -L/2), (.7, -L/2+1.0), (.95, L/2)]], .2, av(x, HG-.2-L/2, -5.67), 'fer_noir', .05)
        for z in (HG-1.6, HG-L+1.6): rivet((x, -5.77, z), -UY, .3, 'acier' if (x, z) != (24, HG-L+1.6) else 'cuivre')
    boite('Ourlet', (0, -5.66, 1.3), (62.4, .2, .85), 'fer_noir', .08)
    boite('Nervure', (-12, -5.64, 12.4), (21.4, .14, .5), 'tole', .06)
    boite('Nervure', (12, -5.64, 12.4), (21.4, .14, .5), 'tole', .06)
    # tôle rapportée : un coin percé par la rouille, refait en plus clair
    plaque('Emplatre', [[(-5.6, -3.1), (5.2, -3.4), (5.6, 3.0), (-5.0, 3.5)]], .12, av(-13.5, 6.4, -5.64), 'zinc', .03)
    for dx, dz in ((-4.8, -2.4), (0, -2.7), (4.5, -2.6), (4.8, 2.2), (-.2, 2.6), (-4.3, 2.7)):
        rivet((-13.5+dx, -5.7, 6.4+dz), -UY, .24, 'acier')
    # poignée de fil plié, et le métal blanchi par les doigts autour
    tache(10.5, 3.2, -5.602, 4.0, 1.5, 'acier', 12, .2); tache(11.3, 3.0, -5.605, 2.1, .9, 'acier_poli', 10, .2)
    tuyau('Poignee', [(8.9, -5.55, 3.4), (8.9, -5.9, 3.3), (9.3, -5.92, 2.75), (12.1, -5.92, 2.75), (12.5, -5.9, 3.3), (12.5, -5.55, 3.4)], .2, 'acier_poli', lisse=False, n=5)
    for x in (8.9, 12.5): rivet((x, -5.6, 3.4), -UY, .45, 'fer_noir')
    # fente du guet, couvercle pivotant resté entrouvert
    pastille('Fente', [(7.5, -5.6, 15.6), (16.5, -5.6, 15.6), (16.5, -5.6, 16.2), (7.5, -5.6, 16.2)], 'trou')
    plaque('Cache_fente', [[(-5.0, -.55), (4.9, -.55), (4.9, .55), (-5.0, .55)]], .14, av(12.5, 16.9, -5.65)@Matrix.Rotation(-.07, 4, 'Z'), 'fer_noir', .04)
    rivet((17.0, -5.76, 16.6), -UY, .34, 'acier')
    # trois coups de pointeau : la marque de la cache, rien à lire
    for x, z in ((27.3, 4.4), (28.1, 3.6), (28.9, 4.4)):
        tache(x, z, -5.603, .26, .26, 'trou', 7, .05)
    # rouille : bas du volet et coulures sous les gonds
    for x, z, rx, rz in ((-27.5, 3.0, 2.8, 1.3), (-2.5, 2.2, 3.4, .7), (20.0, 2.4, 3.0, .9), (29.0, 17.5, 1.2, 2.6)):
        tache(x, z, -5.596, rx, rz, 'tole_rouillee', 11, .4)
    for x in (-24.6, .7, 23.4):
        pastille('Coulure', [(x-.5, -5.595, 20.6), (x-.15, -5.595, 15.0+rng.uniform(-2, 2)), (x+.55, -5.595, 20.6)], 'tole_rouillee')
    pastille('Ombre_raidisseur', [(-30, -5.362, 12.0), (-30, -5.362, 12.8), (30, -5.362, 12.8), (30, -5.362, 12.0)], 'fer_noir')
    for x, z, rx, rz in ((-17.0, 3.0, 4.5, 1.2), (13.0, 19.0, 1.2, 1.8)):
        pastille('Rouille_revers', [(x-rx*co(t), -5.362, z+rz*si(t)*(1+.3*si(3*t))) for t in np.linspace(0, 2*pi, 10)[:-1]], 'tole_rouillee')
    ancre('main', (10.7, -5.95, 2.75), (0, -1, 0), parent=V, cote='droite')

ancre('interaction', (0, -6, 10), (0, -1, 0), action='regle')

def pose(t):
    u = float(lisse01(0, .86, t)); q = 192*u+5*math.sin(pi*max(0, (t-.8)/.2))*(1 if t < 1 else 0)
    tourner(V, x=-q)
cycle('ouvre', 1.3, pose, boucle=False)

exporter(dict(titre='Règle des quarante', resume='un rail à quarante trous et trente goupilles derrière un volet de fer : le registre des insolvables, sans un mot.',
              fiche='docs/societe/factions/insolvables.md'), au_sol=False, taille=(64, 6, 22))
