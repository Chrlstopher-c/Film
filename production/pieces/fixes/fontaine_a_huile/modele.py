# La Jarre : fontaine-buvette vivante d'une place (BES-FIX-FONT), FONT-VII-0650. L'avant regarde -Y.
# Silhouette : un ventre de cuivre sur un fut cannele, coiffe d'une tete renfrognee a cheminette, trois cols recourbes, deployes en eventail a trois hauteurs.
# Masses : margelle large au sol, fut mince, ventre rond, tete lourde ; la charge monte puis redescend par gravite.
# Asymetrie : doseur et manivelle a droite, godet et cle de remontage a gauche, tonneau scelle derriere, cheminette deportee.
# Energie : Capillaire par l'arriere -> serpentin sous le ventre -> condensats ; bras du buveur -> manivelle, barillet, piston.
# Geste : six tours de manivelle, le piston monte la dose au godet, le bec s'ouvre, le doigt avance le compteur.
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
demarrer('fontaine_a_huile', 'creature', tol=.23)
import meca
_vis = meca.vis
def vis(p, n, r=.3, mat='acier', tete='carree', rondelle=False): _vis(p, n, r, mat, tete, rondelle)
meca.vis = vis
_arr, _plq = meca.arrondir, meca.plaque
def arrondir(pts, b=.05, s=None, ferme=False): return pts if b < .3 else _arr(pts, b, s, ferme)     # budget : pas de chanfrein sous 3 mm
def _plaque(nom, c, ep, Mx, mat, biseau=.05): return _plq(nom, c, ep, Mx, mat, 0. if nom.startswith(('Roue', 'Pignon', 'Barillet')) else biseau)
meca.arrondir = arrondir; meca.plaque = _plaque
V = lambda *a: V3(a)

def rond(z, r, n=40):
    return [V(r*math.cos(a), r*math.sin(a), z) for a in np.linspace(0, 2*math.pi, n+1)]
def anneau(nom, z, r0, r1, h, mat, n=40, c=(0, 0)):
    tour(nom, arrondir([(r0, 0), (r1, 0), (r1, h), (r0, h), (r0, 0)], min(.4, h*.3)), Matrix.Translation((c[0], c[1], z)), mat, n)
def chaines(a, b, ep, mat, n):
    for i in range(n):
        p = V3(a).lerp(V3(b), (i+.5)/n); d = (V3(b)-V3(a)).normalized(); s = d.orthogonal().normalized()
        if i % 2: s = d.cross(s)
        tuyau('Maillon', [p+d*ep*1.5*math.cos(t)+s*ep*.8*math.sin(t) for t in np.linspace(0, 2*math.pi, 7)], ep*.26, mat, lisse=False, n=4, bouts=False)

# =============== margelle grillagee (les buveurs s'y tiennent, les gouttes y tombent)
tour('Margelle', arrondir([(52, 0), (62, 0), (62, 4), (60, 6), (60, 11), (62, 12), (62, 14), (55, 14), (54, 12), (52, 12), (52, 0)], .25), Matrix(), 'fonte', 40)
anneau('Cuvette_fond', 0, 24, 53, 2.2, 'bitume', 48)
for i in range(30):
    a = 2*math.pi*(i+.5)/30; d = V(math.cos(a), math.sin(a), 0)
    barre('Barreau_margelle', d*25+V(0, 0, 11), d*53.5+V(0, 0, 11), .75 if i % 4 else 1.15, 'fer_noir', n=4)
anneau('Cercle_grille', 10, 38, 40, 2, 'fer_noir', 44)
for i in range(10):
    a = 2*math.pi*(i+.3)/10; vis((58.3*math.cos(a), 58.3*math.sin(a), 13.9), UZ, .9, 'bronze' if i % 5 == 2 else 'acier')
for i in range(6):
    a = 2*math.pi*i/6+.5; d = V(math.cos(a), math.sin(a), 0)
    barre('Montant_grille', d*40+V(0, 0, 1), d*40+V(0, 0, 11.4), 1.2, 'fonte', n=6)

# =============== fut cannele
tour('Socle_fut', arrondir([(0, 1), (25, 1), (25, 5), (22, 7), (22, 10), (19.5, 12), (19.5, 15), (17.6, 17)], .5), Matrix(), 'fonte', 36)
tour('Fut', [(17.6, 16), (16.6, 20), (15.8, 28), (15, 50), (14.6, 70), (15.6, 80), (17, 84)], Matrix(), 'peinture_verte', 80, mod=lambda a, k: -1.0*(np.abs(np.sin(a*10))**.6)*((k > 0) & (k < 6)))
for z, r in ((19, 17.6), (78, 16.6)):
    anneau('Bague_fut', z, r-1, r+1.2, 2.4, 'laiton_mat', 36)
    for i in range(8):
        a = 2*math.pi*i/8+.2; vis(((r+1.1)*math.cos(a), (r+1.1)*math.sin(a), z+1.2), (math.cos(a), math.sin(a), 0), .55)
tour('Chapiteau', arrondir([(15, 82), (19, 84), (26, 86), (26, 88.5), (14, 89), (0, 89)], .5), Matrix(), 'bronze', 36)

# =============== cage du serpentin : le ventre repose sur quatre consoles, le serpentin est a l'air
tour('Noyau_chaud', [(0, 88), (12, 88), (13.5, 94), (12, 101), (0, 101)], Matrix(), 'cuivre', 24)
for i in range(4):
    a = math.pi/4+i*math.pi/2; d = V(math.cos(a), math.sin(a), 0)
    tuyau('Console_ventre', [d*24+V(0, 0, 87.5), d*26.5+V(0, 0, 93), d*24.5+V(0, 0, 100), d*22+V(0, 0, 103)], 1.7, 'fer_noir', n=6)
    vis(d*24+V(0, 0, 88.6), UZ, .9)
H = [V((19.5+.7*math.sin(3*t))*math.cos(t), (19.5+.7*math.sin(3*t))*math.sin(t), 90.3+t*1.55/(math.pi/2)*.5) for t in np.linspace(-math.pi*.3, math.pi*2*4.2, 96)]
tuyau('Serpentin', H, .85, 'cuivre', lisse=False, n=4)
for i in range(4):
    a = i*math.pi/2; d = V(math.cos(a), math.sin(a), 0)
    barre('Peigne_serpentin', d*19.8+V(0, 0, 88), d*19.8+V(0, 0, 103), .55, 'laiton', n=5)

# =============== le ventre : cuivre martele, 200 L
def bosse(a, k):
    return .28*np.sin(a*11+k*2.1)*np.sin(a*7-k*1.3)
prof = [(0, 100), (19, 100), (22.5, 101.5), (27, 104), (30.6, 110), (32, 117), (32.4, 126), (32, 138), (30, 148), (26.5, 156), (22, 162), (17.5, 166.5), (15, 169)]
tour('Ventre', prof, Matrix(), 'cuivre', 56, mod=bosse)
anneau('Collerette_basse', 99.2, 18, 23.6, 2.6, 'bronze', 36)
for i in range(12):
    a = 2*math.pi*i/8; vis((22*math.cos(a), 22*math.sin(a), 99.3), -UZ, .75)
def rayon(z):
    return float(np.interp(z, [p[1] for p in prof[1:]], [p[0] for p in prof[1:]]))
for z in (107, 150):
    anneau('Frette', z-1.3, rayon(z)-.6, rayon(z)+.9, 2.6, 'laiton_mat', 48)
    P = []; N = []
    for i in range(18):
        a = 2*math.pi*(i+.4)/18; d = V(math.cos(a), math.sin(a), 0); P.append(d*(rayon(z)+.85)+V(0, 0, z)); N.append(d)
    rivets(P, N, .8, 'bronze', .7)
# sangle polie a hauteur de dos (on s'y appuie)
tour('Sangle_polie', arrondir([(32.2, 121.5), (33.4, 122.5), (33.4, 131.5), (32.2, 132.5)], .4), Matrix(), 'laiton', 56)
for i in range(4):
    a = .9+i*1.55; d = V(math.cos(a), math.sin(a), 0)
    boite('Agrafe', d*33.6+V(0, 0, 127), (3, 1.6, 6), 'bronze', .3, Matrix.Translation(d*33.6+V(0, 0, 127))@Matrix.Rotation(a+math.pi/2, 4, 'Z')@Matrix.Translation(-(d*33.6+V(0, 0, 127))))
    vis(d*34.3+V(0, 0, 129), d, .6); vis(d*34.3+V(0, 0, 125), d, .6, 'fer_noir')
# rustine boulonnee (greffe : un choc de tramway, tole reprise d'une autre cuve)
def rustine(a, z, w, h, mat, seed):
    d = V(math.cos(a), math.sin(a), 0); t = V(-math.sin(a), math.cos(a), 0); r = rayon(z)+.35
    F = base3(d*r+V(0, 0, z), t+V(0, 0, .12), d)
    pts = [(-w/2, -h/2), (w*.46, -h*.52), (w/2, h*.3), (w*.3, h/2), (-w*.52, h*.42)]
    plaque('Rustine', [pts], 1.0, F, mat, .15)
    for x, y in pts+[(0, -h*.5), (0, h*.47)]:
        vis(F@V(x*.82, y*.82, .5), d, .55, 'bronze' if seed % 2 else 'acier'); seed += 1
rustine(2.4, 140, 17, 15, 'tole_rouillee', 1)
rustine(-.55, 143, 9, 11, 'laiton_mat', 0)
for a, z in ((-2.1, 101.6), (.4, 101.6), (2.9, 101.6), (-1.1, 156.5)):     # coulures et perles figees
    d = V(math.cos(a), math.sin(a), 0); p = d*(rayon(z)+.2)+V(0, 0, z)
    tuyau('Coulure', [p, p+V(0, 0, -1.4)+d*.5, p+V(0, 0, -3.4)+d*.3], .28, 'bitume', rayons=[.4, .8, 1.4], n=5)

# niveau a verre sur le flanc avant gauche et thermometre
an_ = math.radians(-135); dn = V(math.cos(an_), math.sin(an_), 0)
def surf(z, e=0.): return dn*(rayon(z)+e)+V(0, 0, z)
tuyau('Niveau_verre', [surf(z, 2.9) for z in (113, 122, 132, 142, 148)], 1.5, 'verre', n=8)
tuyau('Huile_niveau', [surf(z, 2.6) for z in (113, 122, 132, 139)], 1.15, 'bitume', n=6)
tuyau('Fond_niveau', [surf(z, .9) for z in (113, 122, 132, 142, 148)], 1.7, 'laiton_mat', n=6)
for z in (113, 148):
    barre('Bride_niveau', surf(z, -.5), surf(z, 3.6), 1.9, 'laiton', n=10); vis(surf(z, 3.8), dn, .7)
for z in (122, 130, 138):
    barre('Repere_niveau', surf(z, -.3), surf(z, 3.0), .35, 'fer_noir', n=5)
cadran(repere(dn*(rayon(154)+1.2)+V(0, 0, 154), dn+V(0, 0, .35)), 4.6, 100, 70, 35, 20, animer=(.04, .7))
barre('Embout_thermo', surf(154, -.8), surf(154, 1.6), 2.2, 'bronze', n=8)

# =============== col, dome et tete renfrognee (la tete pivote sur une rotule : elle suit le buveur)
tour('Col', arrondir([(15, 167), (16.5, 169), (16.5, 172), (19.5, 173.5), (19.5, 176.5), (17, 177)], .4), Matrix(), 'bronze', 36)
for i in range(12):
    a = 2*math.pi*(i+.5)/12; vis((18.4*math.cos(a), 18.4*math.sin(a), 176.7), UZ, .85)
tour('Rotule_cou', [(16, 172), (17.6, 176), (16, 181), (12, 183), (0, 183)], Matrix(), 'fer_noir', 24)
tete = pivot('tete', (0, 0, 176), None)
# plaque sous le dome
plaque_id((0, -18.43, 170.6), -UY, [('FONT-VII-0650', 1.35), ('PROPRIETE DE LA FONDERIE', .82)], 17, 4.2)
boite('Cale_plaque', (0, -17.3, 170.6), (16, 2.2, 3.4), 'bronze', .2)

with pris(tete):
    dome = [(20, 176), (23.2, 179), (23.6, 187), (22.6, 194), (19.5, 200), (13.5, 204.5), (7, 207), (0, 207.8)]
    tour('Tete', dome, Matrix(), 'peinture_verte', 44)
    anneau('Jonc_tete', 176, 22, 24.2, 2.2, 'laiton', 40)
    tour('Bandeau_front', arrondir([(23.3, 196), (23.8, 196.5), (21.8, 200.4), (21, 200)], .2), Matrix(), 'laiton_mat', 44)
    P = []; N = []
    for i in range(18):
        a = 2*math.pi*i/18; d = V(math.cos(a), math.sin(a), 0); P.append(d*23.9+V(0, 0, 177.1)); N.append(d)
    rivets(P, N, .55, 'bronze')
    P = []; N = []
    for k in range(4):
        for a in (.62, 2.52, -.66, 4.0):
            z = 180+k*5.4; r = float(np.interp(z, [p[1] for p in dome[:-1]], [p[0] for p in dome[:-1]])); d = V(math.cos(a), math.sin(a), 0); P.append(d*(r+.1)+V(0, 0, z)); N.append(d)
    rivets(P, N, .45, 'bronze')
    # masque de visage : plaque de fer qui avance en visiere
    boite('Masque', (0, -21.3, 189), (29, 4.6, 13.5), 'fer_noir', 1.4)
    tour('Visiere', arrondir([(23.4, 196), (27.2, 196.4), (26.4, 197.6), (23.2, 198.4)], .2), Matrix(), 'fonte', 44, mod=lambda a, k: np.where(np.cos(a+math.pi/2) > .2, 0, -3.3))
    for x in (-13.6, 13.6):
        for z in (184.3, 193.7):
            vis((x, -23.6, z), -UY, .6)
    yeux = []
    lids = []
    for s in (-1, 1):
        c = V(s*7.8, -23.8, 188.4)
        ro = 5.6 if s < 0 else 4.9
        F = repere(c, -UY)
        tour('Orbite', arrondir([(ro*.7, -1), (ro*1.18, -1), (ro*1.18, 1.4), (ro*.98, 2.2), (ro*.74, 2.2), (ro*.7, .5)], .2), F, 'laiton', 20)
        couronne_vis(F, ro*1.03, 6 if s < 0 else 5, .35, 1.9, 'bronze')
        e = pivot('oeil%+d' % s, c+V(0, .5, 0), tete, -UY); yeux.append(e)
        with pris(e):
            tour('Lentille', arrondir([(0, 1.3), (ro*.66, .8), (ro*.7, -.4), (0, -.6)], .15), F, 'verre_ambre', 18)
            tour('Iris', [(ro*.34, .8), (ro*.34, 1.45), (ro*.2, 1.6), (ro*.2, .9)], F, 'fer_noir', 14)
            tour('Pupille', [(0, 1.9), (ro*.3, 1.2)], F, 'lueur', 12)
        # paupiere : demi-coquille de tole, inclinee vers le centre (renfrognee)
        q = V(s*7.8, -24.6, 188.4+ro*.55)
        b = pivot('paupiere%+d' % s, q, tete, x=V(1, 0, -s*.30).normalized(), axe=UY)
        with pris(b):
            X = V(1, 0, -s*.30).normalized()
            top = V(-X.z, 0, X.x) if X.x > 0 else V(X.z, 0, -X.x)
            M_ = base3(q+V(0, -1.4, 0), X, -UY)
            pts = [(ro*1.3*math.cos(t), ro*1.0*math.sin(t)) for t in np.linspace(0, math.pi, 12)]
            pts += [(-ro*1.3, -.9), (ro*1.3, -.9)]
            plaque('Paupiere', [pts], 1.1, M_, 'peinture_verte', .2)
            tuyau('Jonc_paupiere', [M_@V(-ro*1.3, -.9, .6), M_@V(0, -1.2, .8), M_@V(ro*1.3, -.9, .6)], .42, 'laiton', n=6)
            barre('Axe_paupiere', q+V(-ro*1.3, -.6, 0), q+V(ro*1.3, -.6, 0), .45, 'acier', n=6)
        lids.append((b, s))
        for dx in (-1, 1):
            barre('Palier_paupiere', q+V(dx*ro*1.25, -.6, 0), q+V(dx*ro*1.25, 1.6, 0), .9, 'bronze', n=8)
        ancre('regard', c+V(0, -2, 0), -UY)
    # arete centrale : nez de laiton, petit manometre de fievre entre les yeux
    boite('Arete', (0, -23.9, 188.6), (3, 1.6, 11), 'laiton_mat', .5)
    cadran(repere((0, -24.6, 194.4), -UY), 2.2, 6, 4, 2.6, 24, animer=(.1, .8))
    # ouie a lames : la bouche tombante, par ou elle parle
    tour('Cadre_ouie', [(0, 0)], Matrix(), 'laiton') if False else None
    boite('Fond_ouie', (0, -22.6, 179.4), (17, 3.6, 7.6), 'trou', .3)
    lames = []
    for k in range(4):
        z = 177.2+k*1.75
        p_ = pivot('lame%d' % k, (0, -24.3, z), tete, UX)
        with pris(p_):
            tuyau('Lame', [V(-8.6, -24.3, z-1.0+.18*k), V(-4, -25, z+.4), V(0, -25.2, z+.75), V(4, -25, z+.4), V(8.6, -24.3, z-1.0+.18*k)], .5, 'laiton_mat', n=6)
        lames.append(p_)
    for x in (-9.3, 9.3):
        boite('Jambage_ouie', (x, -23.6, 179.4), (1.6, 2.4, 8.6), 'laiton', .4); vis((x, -24.9, 182.4), -UY, .4); vis((x, -24.9, 176.4), -UY, .4)

    # cheminette deportee, clapet et bride
    CH = V(7, 7, 200)
    tour('Embase_chem', arrondir([(8, 0), (8, 3), (5.4, 5.6), (4.6, 6)], .4), Matrix.Translation(CH), 'bronze', 20)
    tour('Cheminette', [(5.6, 4), (5.4, 18), (7.0, 20), (7.0, 21.6), (4.6, 21.6), (4.6, 15)], Matrix.Translation(CH), 'tole', 20)
    tour('Trou_chem', [(4.7, 18), (0, 18)], Matrix.Translation(CH), 'trou', 16)
    anneau('Collier_chem', 210, 5.3, 6.6, 1.8, 'laiton_mat', 20, (7, 7))
    couronne_vis(Matrix.Translation((7, 7, 203.8)), 6.9, 5, .55)
    clapet = pivot('clapet', CH+V(0, 5.8, 22.2), tete, UX)
    with pris(clapet):
        tour('Clapet', arrondir([(0, -.5), (7.2, -.5), (7.2, .3), (3.6, 1.2), (0, 1.5)], .2), Matrix.Translation(CH+V(0, 0, 22.4)), 'fer_noir', 20)
        barre('Biellette_clapet', CH+V(0, 5.8, 22.2), CH+V(0, 9.5, 20), .45, 'acier', n=6)
    barre('Axe_clapet', CH+V(-3, 5.8, 22.2), CH+V(3, 5.8, 22.2), .5, 'acier', n=6)
    for x in (-3.2, 3.2):
        barre('Chape_clapet', CH+V(x*.75, 4.4, 19.5), CH+V(x*.75, 5.9, 22.4), .5, 'bronze', n=6)
    tuyau('Tirette_clapet', [CH+V(0, 9.5, 20), CH+V(3, 13, 8), V(14, 18, 190), V(10, 19, 180)], .22, 'acier', n=4)

    # machoire : une levre de bronze articulee sous l'ouie ; elle tombe quand la Jarre parle
    machoire = pivot('machoire', (0, -13, 177.5), tete, UX)
    with pris(machoire):
        Mm = base3(V(0, -23.6, 176.2), UX, -UY)
        plaque('Menton', [[(-10.5, 0), (10.5, 0), (8.6, -3.2), (4, -5.2), (-4, -5.2), (-8.6, -3.2)]], 3.6, Mm, 'bronze', .4)
        tuyau('Levre_menton', [V(-10.5, -25.4, 176.2), V(-4, -26.2, 175.6), V(0, -26.4, 175.5), V(4, -26.2, 175.6), V(10.5, -25.4, 176.2)], .9, 'laiton', n=6)
        for x in (-8.8, 8.8):
            barre('Bras_menton', (x, -13, 177.5), (x, -23, 175.4), .8, 'fer_noir', n=5)
        vis((-6, -25.4, 173.4), -UY, .55); vis((6, -25.4, 173.4), -UY, .55)

# =============== godet doseur sous le dome (flanc gauche) et descentes par gravite
G = V(-27.5, -3, 195)
tour('Godet', [(0, -5), (3.4, -5), (4.6, -3), (5.4, 4.6), (5.9, 5), (5.9, 5.8), (4.8, 5.8), (4.1, -2), (0, -2.6)], Matrix.Translation(G), 'laiton', 20)
tour('Huile_godet', [(0, 2.4), (4.7, 2.6)], Matrix.Translation(G), 'bitume', 16)
couvre = pivot('couvercle_godet', G+V(-5.2, 0, 6), None, -UY)
with pris(couvre):
    tour('Couvercle', arrondir([(0, 0), (5.9, 0), (5.9, .8), (2.4, 1.6), (0, 1.8)], .2), Matrix.Translation(G+V(-.1, 0, 6.2)), 'bronze', 20)
    barre('Bouton_couvercle', G+V(0, 0, 7.6), G+V(0, 0, 9.6), .8, 'acier_poli', n=8)
barre('Charniere_godet', G+V(-5.2, -2, 6), G+V(-5.2, 2, 6), .55, 'acier', n=6)
boite('Barre_godet', (-24.5, -3, 193), (7, 2.4, 2), 'fer_noir', .3)
tuyau('Etrier_godet', [V(-22.5, -3, 184), V(-28, -3, 186), G+V(0, 0, -5.2)], 1.0, 'fer_noir', n=6)
anneau('Frette_godet', 196.5, 5.2, 6.1, 1.4, 'fer_noir', 16, (G.x, G.y))
# montee de la dose par le piston (derriere), redescente vers la culotte
tuyau('Montee', [(37, -6, 108), (39, 10, 130), (30, 22, 168), (16, 24, 194), (-8, 24, 204), (-24, 9, 205), (-27, -1, 201)], 1.15, 'cuivre', n=6)
tuyau('Descente', [(-23.5, 0, 193), (-12, 22, 172), (4, 33, 150), (24, 23, 122), (21, -8, 108), (18, -22, 102)], 1.15, 'cuivre', n=6)
for p_, d_ in (((30, 22, 168), (-.5, .2, 1)), ((4, 33, 150), (.6, -.3, -1)), ((16, 24, 194), (-1, 0, .4))):
    collier(p_, d_, 1.3, 'laiton')
barre('Patte_montee', (25, 20, 166), (30, 22, 168), .7, 'fer_noir', n=6)
barre('Patte_descente', (4, 33, 150), (2, 29.5, 147), .7, 'fer_noir', n=6)

# =============== doseur a manivelle : boitier a porte a hublot, piston, train et compteur
boite('Doseur', (31, -10, 90), (21, 24, 38), 'bronze', 1.2)
for z in (73, 108):
    boite('Bride_doseur', (31, -10, z), (23, 26, 2.2), 'laiton_mat', .5)
    for x in (21.5, 40.5):
        vis((x, -23, z), -UY, .65)
    for y in (-19, -1):
        vis((42.3, y, z), UX, .65, 'bronze')
boite('Bras_doseur', (19, -5, 80), (10, 6, 3.4), 'fer_noir', .5)
barre('Jambe_doseur', (15, -9, 44), (30, -9, 74), 1.4, 'fer_noir', n=8)
# hublot lateral : le piston a segments et la vis
F_h = repere((41.6, -10, 92), UX)
tour('Hublot', arrondir([(7.4, 0), (10, 0), (10, 1.6), (8.6, 2.4), (7.4, 2)], .3), F_h, 'laiton', 28)
couronne_vis(F_h, 8.9, 6, .6, 2.0)
tour('Fond_hublot', [(7.6, .3), (0, .3)], F_h, 'trou', 24)
tour('Verre_hublot', [(7.5, 1.7), (5, 2.5), (0, 2.9)], F_h, 'verre', 24)
pist = pivot('piston', (43, -10, 90), None, UZ)
with pris(pist):
    tour('Piston', arrondir([(0, -3), (3, -3), (3, -1.9), (2.6, -1.8), (2.6, -1.1), (3, -1), (3, .2), (2.6, .3), (2.6, 1), (3, 1.1), (3, 2.4), (0, 2.4)], .15), Matrix.Translation((42.6, -10, 89)), 'acier_poli', 14)
    barre('Tige_piston', (42.6, -10, 91), (42.6, -10, 98.5), .7, 'acier', n=6)
for z in (83, 102):
    boite('Traverse_piston', (42.2, -10, z), (2, 12, 1.4), 'fer_noir', .2)
# plaque de train sur la face avant
boite('Platine_train', (31, -22.4, 91.5), (20, 1.4, 34), 'fer_noir', .4)
A = V(34, -23.8, 103); B = A+V(12*math.cos(math.radians(-118)), 0, 12*math.sin(math.radians(-118))); C = B+V(14.4*math.cos(math.radians(-19)), -1.7, 14.4*math.sin(math.radians(-19)))
plaque('Joue_train', [capsule((C-B).length, 7.5, 6.5)], 1.2, base3(V(B.x, -22.2, B.z), V(C.x-B.x, 0, C.z-B.z).normalized(), -UY), 'fer_noir', .3)
for k_ in (-1.9, 0, 1.9):
    vis((C.x+6*math.cos(k_*.5), -22.8, C.z+6*math.sin(k_*.5)), -UY, .7, 'bronze')
B2 = B+V(0, -1.7, 0)
pa = pivot('arbre_manivelle', A, None, -UY); pb = pivot('arbre_barillet', B, None, -UY); pc = pivot('arbre_compte', C, None, -UY)
ph = engrener(repere(A, -UY), .8, 12, 18, math.radians(-118))[1]
with pris(pa):
    roue('Roue_A12', .8, 12, 1.6, repere(A, -UY), 'laiton', trou=1.05)
with pris(pb):
    # calage de la roue en prise
    roue('Roue_B18', .8, 18, 1.6, repere(B, -UY)@Matrix.Rotation(ph, 4, 'Z'), 'laiton', trou=1.15, bras=5)
    roue('Pignon_B12', .8, 12, 1.6, repere(B2, -UY)@Matrix.Rotation(ph, 4, 'Z'), 'acier', trou=1.15)
    barre('Arbre_B', B+V(0, 1.5, 0), B+V(0, -3.6, 0), 1.2, 'acier_poli', n=8)
dc = C-B2; a_c = math.atan2(dc.z, dc.x)
ph2 = engrener(repere(B2, -UY), .8, 12, 24, a_c, ph)[1]
with pris(pc):
    roue('Roue_C24', .8, 24, 1.6, repere(C, -UY)@Matrix.Rotation(ph2, 4, 'Z'), 'laiton', trou=1.25, bras=5)
    tour('Moyeu_C', [(3.0, -1.1), (3.0, 1.1), (1.8, 1.8), (0, 1.8)], repere(C, -UY), 'bronze', 12)
    barre('Came_doigt', C+V(0, -1, 0), C+V(4.4, -1, 0), .7, 'acier', n=6)
    barre('Arbre_C', C+V(0, 3.4, 0), C+V(0, -2.4, 0), 1.3, 'acier_poli', n=8)
for p_ in (A, B, C):
    tour('Palier', arrondir([(2.0, 0), (2.0, 1.4), (1.2, 1.8), (0, 1.8)], .2), repere(V(p_.x, -23.1, p_.z), -UY), 'bronze', 10)
# manivelle (poignee polie par les mains)
with pris(pa):
    barre('Arbre_A', A+V(0, 1.5, 0), A+V(0, -5.4, 0), 1.1, 'acier_poli', n=10)
    a0 = math.radians(52); h_ = A+V(17*math.cos(a0), -4.8, 17*math.sin(a0))
    plaque('Bras_manivelle', [capsule((h_-A).length, 3.4, 2.4)], 2.0, base3(A+V(0, -4.8, 0), V(math.cos(a0), 0, math.sin(a0)), -UY), 'peinture_rouge', .4)
    tour('Moyeu_man', arrondir([(0, 0), (2.6, 0), (2.6, 1.4), (1.4, 2.2), (0, 2.2)], .2), repere(A+V(0, -5, 0), -UY), 'laiton', 10)
    barre('Axe_poignee', h_, h_+V(0, -6, 0), .75, 'acier', n=8)
    tour('Poignee', arrondir([(0, 0), (2.3, .2), (1.7, 2.6), (2.1, 5.2), (1.6, 6.4), (0, 6.6)], .3), repere(h_+V(0, -1.4, 0), -UY), 'laiton', 12)
ancre('interaction', A+V(17*math.cos(math.radians(52)), -10, 17*math.sin(math.radians(52))), (0, 1, 0), action='servir')
# doigt de comptage et roue a rochet a dix crans (le compteur)
R0 = V(33, -23.8, 66)
boite('Compteur', (32, -20.6, 66), (17, 6, 12), 'laiton_mat', .8)
boite('Lien_compteur', (32, -20.6, 72.5), (8, 5, 5), 'fer_noir', .3)
boite('Fenetre_compteur', (30, -24, 66), (10, .8, 5), 'email_blanc', .2)
texte('00382', repere((30, -24.42, 66), -UY), 2.6, 'encre')
for x in (26.6, 28.2, 29.9, 31.6, 33.2):
    boite('Separateur', (x, -24.42, 66), (.18, .2, 4.8), 'fer_noir', 0)
roch = pivot('rochet', (37.5, -24.6, 66), None, -UY)
with pris(roch):
    pts = []
    for i in range(10):
        t = 2*math.pi*i/10; pts += [(3.6*math.cos(t), 3.6*math.sin(t)), (2.6*math.cos(t+.35), 2.6*math.sin(t+.35))]
    plaque('Rochet', [pts], .8, repere((37.5, -24.4, 66), -UY), 'laiton', .12)
    vis((37.5, -24.6, 66), -UY, .6)
doigt = pivot('doigt', (40.5, -24.6, 73), None, -UY)
with pris(doigt):
    tuyau('Doigt', [V(40.5, -24.7, 73), V(39.8, -24.7, 70.5), V(37.9, -24.6, 69.4)], .55, 'acier_poli', n=6)
    tour('Axe_doigt', [(1.1, 0), (1.1, .8), (0, .9)], repere((40.5, -24.6, 73), -UY), 'laiton', 8)
boite('Patte_doigt', (40.5, -22.6, 73), (2.2, 3.2, 2.2), 'fer_noir', .2)
tuyau('Levier_came', [C+V(3.6, -1, 0), V(40.5, -24.8, 73)], .3, 'acier', lisse=False, n=5)

# =============== culotte et trois becs, clapets a levier, tablettes a burette
tour('Culotte', arrondir([(0, 0), (2.8, 0), (3.6, 3), (3.0, 10), (3.6, 17), (3.0, 24), (0, 25)], .5), Matrix.Translation((17, -24, 80)), 'laiton', 16)
boite('Patte_culotte', (21, -20, 90), (6, 6, 2.5), 'fer_noir', .3)
for z in (83.5, 93, 102):
    anneau('Bride_culotte', z, 2.8, 4.4, 1.6, 'bronze', 12, (17, -24))
    for a in (-2.4, -1.2, 0): vis((17+3.8*math.cos(a), -24+3.8*math.sin(a), z+1.6), UZ, .4)
def bec(pts, sortie, mat='cuivre'):
    tuyau('Tube_bec', pts, 2.0, mat, n=8)
    for k in (1, len(pts)-2): collier(pts[k], V(*pts[k+1])-V(*pts[k-1]), 2.15, 'laiton')
    s = V(*sortie)
    tour('Corps_clapet', arrondir([(0, 0), (3.0, 0), (3.0, 2.6), (2.4, 3.2), (2.4, 4.8), (1.6, 5.6), (0, 5.6)], .35), repere(s+V(0, 0, 5.6), -UZ), 'bronze', 12)
    tour('Levre', [(1.2, -1.6), (1.9, -1.6), (2.4, -.6), (1.8, .8), (1.2, .8), (1.2, -1.6)], Matrix.Translation(s), 'laiton', 12)
    tour('Trou_bec', [(1.3, -1.0), (0, -1.0)], Matrix.Translation(s), 'trou', 10)
    lv = pivot('levier', s+V(2.2, 0, 3), None, UY)
    with pris(lv):
        tuyau('Levier_clapet', [s+V(2.2, 0, 3), s+V(6, -.4, 2), s+V(8.4, -.6, -1.2)], .45, 'acier', n=6)
        tour('Pomme', [(0, -1), (1.0, -.6), (1.0, .6), (0, 1)], Matrix.Translation(s+V(8.4, -.6, -1.4)), 'laiton', 10)
    tour('Ressort_bec', [(1.5, 0), (1.5, .5), (0, .6)], Matrix.Translation(s+V(0, 0, 5.4)), 'acier', 10)
    ressort(s+V(0, 0, 5.8), s+V(0, 0, 9), .9, .2, 3)
    barre('Axe_levier', s+V(3.0, -1.4, 3), s+V(3.0, 1.4, 3), .35, 'fer_noir', n=6)
    return lv
L_haut = bec([(-26, -5, 193), (-43, -14, 191), (-55, -24, 182), (-59, -31, 170), (-58, -34, 159)], (-58, -34, 153))
L_moy = bec([(17, -26, 96), (12, -27, 113), (-7, -39, 128), (-32, -46, 130), (-44, -46, 117)], (-44, -46, 111))
L_bas = bec([(17, -26, 83), (22, -40, 80), (33, -46, 79), (45, -41, 76)], (45, -41, 70))     # passe sous le train et la poignee
for p_, d_, za in (((-43, -14, 191), (-1, -.2, .2), 162), ((-32, -46, 130), (1, .1, .1), 146)):     # jambes de force cintrees jusqu'a la cuve
    collier(p_, d_, 2.3, 'laiton_mat')
    u_ = V(p_[0], p_[1], 0).normalized(); q_ = u_*(rayon(za)-.3)+V(0, 0, za)
    tuyau('Hauban_bec', [V(*p_), V(*p_).lerp(q_, .5)+V(0, 0, -5 if za < p_[2] else 5), q_], .9, 'fer_noir', n=6)
    vis(u_*(rayon(za)+.5)+V(0, 0, za), u_, .9, 'bronze')
# vert-de-gris au coude : perles brunes sous les levres
for s_ in ((-58, -34, 151), (-44, -46, 109), (45, -41, 68)):
    tuyau('Perle', [V(s_[0]+1.5, s_[1], s_[2]+.8), V(s_[0]+1.5, s_[1], s_[2]-1.2)], .18, 'bitume', lisse=False, rayons=[.6, 2.4], n=6)
vapeur((45, -41, 66.4), (0, 0, -1), .2, .03, .4, genre='goutte', rythme=.5)
# une burette posee sur sa tablette sous le bec moyen
def burette(p, mat='verre_ambre', bouchon=True):
    p = V(*p)
    tour('Burette', arrondir([(0, 0), (3, 0), (3.2, .8), (3.2, 7.5), (1.4, 9.4), (1.0, 11.4), (1.35, 11.8), (1.35, 12.3)], .35), Matrix.Translation(p), mat, 10)
    tour('Huile_burette', [(0, 4.6), (3.15, 4.5), (3.15, .9), (0, .2)], Matrix.Translation(p), 'bitume', 12)
    for z in (1.0, 7.2):
        tour('Cercle_burette', [(3.1, z), (3.4, z+.1), (3.4, z+.8), (3.1, z+.9)], Matrix.Translation(p), 'laiton', 10)
    tuyau('Anse', [p+V(3.2, 0, 7), p+V(5.4, 0, 6), p+V(5.0, 0, 2.6), p+V(3.2, 0, 1.8)], .4, 'laiton_mat', n=4)
boite('Tablette', (-44, -46, 95.2), (13, 11, 1.2), 'fer_noir', .3)
for x in (-4.4, -1.5, 1.5, 4.4):
    boite('Latte_tablette', (x-44, -46, 96), (1.2, 10, .8), 'laiton_mat', .2)
tuyau('Console_tablette', [V(-42, -44, 94.8), V(-35, -36, 89), V(-25, -26, 88), V(-18, -18, 91)], .85, 'fer_noir', n=6)
burette((-44, -46, 96.2))
ancre('interaction', (-44, -64, 98), (0, 1, 0), action='boire')
# rateau a trois burettes attachees par chainettes (cote droit)
boite('Ratelier', (-30, -18, 89.5), (14, 6, 2), 'fonte', .4)
tuyau('Patte_ratelier', [V(-24, -16, 89.5), V(-17, -11, 87), V(-12, -8, 84)], 1.0, 'fer_noir', n=6)
for i, x in enumerate((-35.5, -30, -24.5)):
    burette((x, -18, 90.4), 'fer_blanc' if i == 1 else 'verre_ambre')
    chaines((x+.8, -18, 100), (x+1, -14.6, 103.3), .75, 'acier', 5)
tuyau('Tringle_chainettes', [V(-37, -14.5, 103.4), V(-23, -14.5, 103.4)], .5, 'laiton_mat', lisse=False, n=6)
for x in (-36.4, -23.6):
    barre('Montant_tringle', (x, -15.5, 90.5), (x, -14.5, 103.6), .5, 'fer_noir', n=6)

# =============== entonnoir aimante, tiroir de porcelaine, tonneau scelle, burette d'epreuve
E = V(0, -40, 44)
tour('Entonnoir', [(2.6, -6), (4, -4), (8, -1), (16.5, 7), (18.4, 8.2), (18.4, 10), (16.6, 10), (15, 8.6), (7, .8), (2.4, -2.5)], Matrix.Translation(E), 'email_blanc', 36)
anneau('Couronne_noire', 52.6, 16.2, 18.2, 1.6, 'bitume', 36, (0, -40))
for k, x in enumerate((-12, -7.2, -2.4, 2.4, 7.2, 12)):
    y = math.sqrt(16.8**2-x*x)
    barre('Aimant', (x, -40-y, 54), (x, -40+y, 54), .9, 'acier', n=8)
    for sy in (-1, 1):
        boite('Patin_aimant', (x, -40+sy*(y-.4), 53), (2.4, 2, 1.4), 'bronze', .3)
tuyau('Poignee_aimants', [V(-7.2, -56.5, 54), V(-3, -60.5, 55.8), V(3, -60.5, 55.8), V(7.2, -56.5, 54)], .6, 'laiton', n=6)
for y, z in ((-25, 50), (-21.6, 50)):
    boite('Bride_entonnoir', (0, y, z), (12, 4, 2.4), 'fonte', .4)
for x in (-7, 7):
    tuyau('Jambe_entonnoir', [V(x, -17, 30), V(x*1.2, -28, 40), V(x*1.25, -31, 47)], 1.1, 'fer_noir', n=6)
    vis((x, -18.4, 30), -UY, .7)
# tiroir de porcelaine, tire par un bouton
boite('Logement_tiroir', (0, -31, 28.5), (24, 26, 10), 'fer_noir', .8)
boite('Cloison_tiroir', (0, -18.5, 28.5), (8, 6, 8), 'fer_noir', .3)
tir = pivot('tiroir', (0, -44, 28.5), None)
with pris(tir):
    boite('Tiroir', (0, -45, 28.5), (20, 3, 8), 'porcelaine', .5)
    boite('Bac_tiroir', (0, -37, 27.3), (18, 14, 4.6), 'porcelaine', .5)
    barre('Bouton_tiroir', (0, -46, 28.5), (0, -49.5, 28.5), 1.3, 'laiton', n=10)
    for x in (-8, -3.5, 2, 6.5):     # paillettes de bronze sur le blanc
        for k in range(2):
            boite('Paillette', (x+1.3*k, -39+3*k+x*.2, 29.62), (.7, .5, .18), 'laiton', 0)
for x in (-12.4, 12.4):
    for z in (25, 32):
        vis((x*.87, -44, z), -UY, .55)
# descente de l'huile noire vers le tonneau scelle
conduite([(0, -40, 38.5), (0, -36, 36), (-12, -30, 36), (-25, -14, 36), (-33, 12, 40), (-35, 26, 46)], 1.7, 'fer_noir')
T = V(-35, 28, 12)
tour('Tonneau', arrondir([(0, 0), (11.5, 0), (13, 3), (13.6, 17), (13, 31), (11.5, 34), (0, 34)], .5), Matrix.Translation(T), 'tole_rouillee', 24)
for z in (5, 17, 29):
    anneau('Cercle_tonneau', 12+z, 12.6, 14.2, 2.2, 'fer_noir', 24, (T.x, T.y))
tour('Bonde', arrondir([(0, 34), (4.4, 34), (4.4, 36), (2.4, 36.8), (0, 36.8)], .3), Matrix.Translation(T), 'bronze', 12)
couronne_vis(Matrix.Translation((T.x, T.y, 46)), 9, 6, .8)
tour('Sabot_tonneau', [(12.6, 0), (13.6, 2), (11, 3)], Matrix.Translation((T.x, T.y, 10)), 'fonte', 24)
for x in (-7, 7):
    boite('Pied_tonneau', (T.x+x, T.y, 7), (3, 17, 9), 'fonte', .5)
    boite('Semelle_tonneau', (T.x+x, T.y, 1.4), (5, 19, 3), 'fonte', .4)
# burette d'epreuve derriere son hublot, derivee du tube de retour
tuyau('Derivation_epreuve', [V(-12, -30, 36), V(-18, -26, 44), V(-21, -18, 55)], .8, 'cuivre', n=6)
boite('Caisson_epreuve', (-21, -13, 68), (10, 7, 26), 'fer_noir', .8)
boite('Lien_epreuve', (-13.5, -9.5, 68), (10, 5, 8), 'fer_noir', .3)
tour('Tube_epreuve', arrondir([(0, 57), (1.8, 57), (1.8, 77), (0, 78)], .5), Matrix.Translation((-21, -18.6, 0)), 'verre', 12)
tour('Huile_epreuve', [(0, 57), (1.75, 57), (1.75, 68), (0, 68)], Matrix.Translation((-21, -18.6, 0)), 'verre_ambre', 10)
for z in (57, 77):
    anneau('Monture_tube', z-1, 1.6, 2.8, 2.2, 'laiton', 12, (-21, -18.6))
for z in (60, 63, 66, 69, 72, 75):
    boite('Trait', (-18.4, -16.55, z), (1.8 if z != 69 else 3.2, .5, .35), 'laiton_mat', 0)
F_e = repere((-21, -16.8, 68), -UY)
for x in (-4.4, 4.4):
    for z in (57, 79):
        vis((-21+x, -16.6, z), -UY, .45)

# =============== la cle de remontage pendue, et le remontage par l'arriere : barillet et echappement
tuyau('Crochet_cle', [V(-12.5, 3, 76), V(-22, 4, 76), V(-23, 4, 73)], .6, 'fer_noir', n=6)
chaines((-23, 4, 74), (-23, 4, 57.5), 1.1, 'acier', 10)
tuyau('Anneau_cle', [V(-23+2.8*math.cos(t), 4, 55.6+2.8*math.sin(t)) for t in np.linspace(0, 2*math.pi, 14)], .55, 'laiton', lisse=False, n=6, bouts=False)
barre('Tige_cle', (-23, 4, 53), (-23, 4, 42), .9, 'laiton', n=8)
for z in (43, 46):
    boite('Panneton', (-21.4, 4, z), (2.4, 1, 1.6), 'laiton', .2)
# barillet
boite('Platine_barillet', (1, 15.8, 55), (30, 3.6, 40), 'fer_noir', .8)
for x in (-12.6, 14.6):
    for z in (37, 73):
        vis((x, 17.8, z), UY, .9)
Mx_b = repere((-4.8, 18.3, 62), UY)
train_axes = train('Barillet', Mx_b, [(.4, 36, 12, math.radians(-70)), (.4, 30, 12, math.radians(10))], .03, ep=1.0, pas_z=1.6)[0]
for a_ in train_axes:
    q_ = a_.translation; barre('Moyeu_barillet', (q_.x, 17, q_.z), (q_.x, 22, q_.z), 1.5, 'laiton', n=8)
tour('Barillet_tambour', arrondir([(0, 2.2), (4, 2.2), (4, 4.4), (3.4, 4.8), (0, 4.8)], .3), Mx_b, 'laiton', 18)
ressort((-4.8, 21.0, 62), (-4.8, 24, 62), 4.3, .3, 3, 'acier')
# balancier d'echappement
BAL = V(5, 23.4, 43)
o = tour('Balancier', [(5.4, -.5), (6.6, -.5), (6.6, .5), (5.4, .5), (5.4, -.5)], repere(BAL, UY), 'laiton', 22)
balp = oscillant(o, .9, 2.5)
with pris(balp):
    for i in range(3):
        a = i*math.pi/3; barre('Rayon_bal', BAL+V(5.6*math.cos(a), 0, 5.6*math.sin(a)), BAL-V(5.6*math.cos(a), 0, 5.6*math.sin(a)), .35, 'acier', n=5)
barre('Axe_bal', (5, 16.6, 43), (5, 24.6, 43), .65, 'acier_poli', n=8)
boite('Pont_bal', (5, 25, 43), (3, 1.2, 15), 'bronze', .3)
for z in (36.2, 49.8):
    barre('Pied_pont', (5, 16.6, z), (5, 25, z), .55, 'bronze', n=6)

# =============== Capillaire : arrivee de vapeur, vanne, manometre, soupape, serpentin, purge
conduite([(30, 34, 0), (30, 34, 58), (26, 28, 80), (20, 14, 90)], 2.3, 'fer_noir')
bride((30, 34, 3.4), UZ, 2.4, 'fonte', 6); bride((30, 34, 45), UZ, 2.4, 'fonte', 6)
for z in (14, 52):
    anneau('Calorifuge', z, 2.2, 3.4, 5, 'laine_laitier', 14, (30, 34))
    anneau('Collier_cal', z+2, 3.1, 3.7, 1.2, 'laiton_mat', 14, (30, 34))
boite('Semelle_capillaire', (30, 34, 1.6), (10, 10, 3.2), 'fonte', .6)
robinet((30, 34, 28), UZ, UY, 2.3)
cadran(repere((38, 36, 62), UY), 4.6, 6, 4.5, 4.0, 30, animer=(.05, 1.6))
tuyau('Prise_mano', [V(30, 34, 58), V(34, 36, 60), V(38, 36, 62)], .8, 'cuivre', n=6)
# soupape a levier et contrepoids
tour('Soupape', arrondir([(0, 0), (2.6, 0), (2.6, 3), (3.4, 4), (3.4, 6), (1.4, 7), (0, 7)], .3), Matrix.Translation((28, 31, 66)), 'laiton', 12)
barre('Levier_soupape', (28, 31, 73), (41, 31, 73.6), .55, 'acier', n=6)
tour('Poids_soupape', arrondir([(0, -2.4), (2.8, -2.4), (2.8, 2.4), (0, 2.4)], .5), Matrix.Translation((40, 31, 71.4)), 'fonte', 10)
barre('Axe_soupape', (28, 31, 71), (28, 31, 74), .7, 'acier', n=6)
vapeur((28, 31, 76), (0, .3, 1), .35, .08, 1.0, rythme=.15)
# sortie du serpentin vers le pot de purge
conduite([(-12, 15, 88), (-18, 21, 78), (-17, 27, 40), (-12, 30, 18), (-4, 32, 14)], 1.3, 'cuivre')
tour('Pot_purge', arrondir([(0, 0), (6, 0), (7, 2), (7, 13), (5, 15), (2, 15.6), (0, 15.6)], .5), Matrix.Translation((2, 33, 1)), 'fonte', 18)
anneau('Bride_pot', 9, 6.8, 8, 2, 'laiton_mat', 18, (2, 33))
couronne_vis(Matrix.Translation((2, 33, 11)), 7.2, 5, .55)
tuyau('Bec_purge', [V(2, 39, 8), V(2, 43, 7), V(2, 44, 4)], 1.2, 'laiton', n=8)
vapeur((2, 45, 3), (0, 1, -.2), .55, .09, .6, rythme=.3)
# conduite de vanne d'isolement reliee au noyau
tuyau('Raccord_noyau', [V(20, 14, 90), V(14, 9, 91), V(11, 5, 92)], 1.6, 'cuivre', n=8)

# =============== lampe de service, lueur de chauffe, panache
tuyau('Col_cygne', [V(14, 2, 172), V(22, 0, 174), V(36, -4, 186), V(48, -14, 184), V(52, -24, 172), V(52, -27, 164)], .9, 'fer_noir', n=8)
tour('Abat', [(.5, 7.8), (1.6, 7.5), (2.4, 6), (7.4, 0), (6.8, -.2), (2, 5), (1.0, 6)], Matrix.Translation((52, -27, 157)), 'email_bleu', 24)
tour('Cerclage_abat', [(6.9, -.3), (7.9, .1), (6.9, .6), (6.9, -.3)], Matrix.Translation((52, -27, 157)), 'laiton', 24)
barre('Douille', (52, -27, 160), (52, -27, 165), 1.3, 'laiton', n=8)
lampe_ampoule((52, -27, 162.8), (0, 0, -1), 1.6, cage=False, puissance=55, portee=5)
for p_ in ((-16, -20, 93), (13, 22, 93)):
    lampe(p_, 22, (1., .45, .15), 2.4)
vapeur(CH+V(0, 0, 24), (0, .1, 1), .9, .12, .7, rythme=.35, parent=tete)
vapeur((0, 0, 96), (0, 0, 1), .5, .35, .2, genre='chaleur')

# =============== la file, l'adossement, les prises
for i, (x, y) in enumerate(((0, -92), (12, -150), (-6, -208), (16, -264))):
    ancre('file', (x, y, 0), (0, 1, 0), rang=i)
ancre('assise', (0, 44, 100), (0, 1, 0))
ancre('assise', (-44, 8, 100), (-1, 0, 0))
ancre('prise_vapeur', (30, 34, 28), (0, 1, 0))
ancre('interaction', (0, -62, 30), (0, 1, 0), action='tiroir')

# =============== cycles
def yeux_(x=0., z=0.):
    for e in yeux: tourner(e, x=x, y=z)
def paupieres(k):
    for b, s in lids: placer(b, dz=-k)
def jeu_lames(k):
    for i, p_ in enumerate(lames): tourner(p_, x=k*(1+.25*i))
def bouche(k): tourner(machoire, x=k)
def repos(t):
    o = onde(t)
    # elle surveille sa file : un regard a gauche, un temps, un regard a droite
    g = lisse01(.08, .2, t)-lisse01(.34, .46, t); d = lisse01(.52, .64, t)-lisse01(.82, .94, t)
    tourner(tete, x=2.5*onde(t, 2, .1), z=-20*g+17*d)
    yeux_(2.5*onde(t, 1, .1), -14*g+14*d); paupieres(.4*max(0, onde(t, 2))**6+2.6*max(0, onde(t, 1, -.3))**40)
    tourner(clapet, x=-22-18*o); jeu_lames(5*onde(t, 1, .25)); bouche(3*max(0, onde(t, 2))); tourner(couvre, z=0)
    placer(tir); tourner(doigt); tourner(roch); placer(pist, dz=.5*o)
    tourner(pa); tourner(pb); tourner(pc)
    for lv in (L_haut, L_moy, L_bas): tourner(lv)
def travail(t):
    u = lisse01(0, 1, min(1, max(0, (t-.03)/.82)))     # six tours, depart lent, butee
    w = -6*360*u
    tourner(pa, z=w); tourner(pb, z=-w*12/18); tourner(pc, z=w*12/18*12/24)
    placer(pist, dz=-2.6+5.2*lisse01(0, 1, min(1, u*1.03))*(1-lisse01(.9, 1., t)))
    k = lisse01(.83, .87, t)-lisse01(.9, .98, t)
    tourner(doigt, z=24*k); tourner(roch, z=36*lisse01(.84, .9, t)*(t < .999))
    tourner(L_moy, y=30*(lisse01(.8, .86, t)-lisse01(.94, .99, t)))
    tourner(couvre, z=-70*(lisse01(.1, .2, t)-lisse01(.75, .85, t)))
    tourner(clapet, x=-25-35*max(0, onde(t, 6))*(1-lisse01(.82, .9, t)))
    v = lisse01(0, .14, t)-lisse01(.9, 1, t)       # elle se penche sur le bec du buveur, hoche a chaque tour
    tourner(tete, x=8*v+2.2*onde(t, 6)*v, z=-19*v)
    yeux_(14*v, -10*v); paupieres(1.6*(lisse01(.82, .86, t)-lisse01(.92, .98, t)))
    jeu_lames(3*onde(t, 6)); bouche(14*(lisse01(.84, .87, t)-lisse01(.9, .95, t)))     # le « toc »
def parle(t):
    s = abs(onde(t, 3))*abs(onde(t, 1.0, .1))+.25*abs(onde(t, 7))
    e = math.sin(math.pi*t)**.5
    jeu_lames(14*s*e); bouche(24*s*e); tourner(tete, x=-4*e+7*s*e, z=11*onde(t, 1)); yeux_(3*onde(t, 2), 12*onde(t, 1, .2)); paupieres(.9*max(0, onde(t, 2))+.6*s)
    tourner(clapet, x=-22-30*s*e); tourner(couvre, z=0); tourner(pa); tourner(pb); tourner(pc); tourner(doigt); tourner(roch); placer(pist); placer(tir)
    for lv in (L_haut, L_moy, L_bas): tourner(lv)
def peur(t):     # tout se ferme, la tete se renverse, le tiroir se verrouille, un souffle
    repos(0); k = lisse01(0, .15, t)-lisse01(.85, 1, t)
    paupieres(3.2*k); tourner(tete, x=-10*k+1.5*onde(t, 9)*k, z=4*onde(t, 5)*k); bouche(0); tourner(clapet, x=-22+22*k+5*onde(t, 8)*k); jeu_lames(-14*k); yeux_(0, 6*onde(t, 5)*k)
    for lv in (L_haut, L_moy, L_bas): tourner(lv, y=-12*k)
cycle('repos', 5.0, repos); cycle('travail', 6.0, travail); cycle('parle', 3.2, parle); cycle('peur', 2.4, peur)

exporter(dict(titre='Fontaine a huile', resume='La Jarre : buvette vivante qui verse une burette et reprend l\'huile noire', fiche='docs/bestiaire/fixes/fontaines-a-huile.md', matricule='FONT-VII-0650'), taille=(0, 0, 222), tolerer=('Graduation',))
