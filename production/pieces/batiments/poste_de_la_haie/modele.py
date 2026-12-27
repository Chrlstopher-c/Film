"""Poste de la Haie (VIL-INT-HAIE) : poste d'Ordre bâti en 92 contre la tour tiède, pour compter qui y entre.
Vapeur : Capillaire à 4 bar (pied de la tour) -> vanne, soupape, manomètre -> cylindre -> volant -> couple conique -> arbre mural de 24 mm.
Échappement : cylindre -> tuyau calorifugé au dos des six stalles (chauffe le fond) -> six tuyères du toit de galerie ; condensat au caniveau.
Effort : arbre -> une paire de roues par joue -> manchon d'accouplement de chaque membre ; arbre -> came -> tringles -> volet de la lanterne ;
arbre -> manivelle -> tringle -> marteau des mandats.
Charges : galerie -> six consoles -> joues -> sol ; lanterne -> treillis -> massifs ; halle, annexe et séchoir -> sol.
Repère : façade des stalles en y = 0, rue en -Y, +X vers la tour tiède (sud), tour-lanterne à x = -360."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from archi import *; from machines import *; from export import exporter
import machines
from archi import _ampoule
demarrer('poste_de_la_haie', 'batiment')
pi = math.pi
rng = np.random.default_rng(92)
N, F_, R_, T_ = 'peinture_noire', 'fer_noir', 'tole_rouillee', 'tole'
roue_d = machines._roue_dentee
C = [-178, -73, 32, 137, 242, 347]                     # axes des six stalles
J = [-230.5, -125.5, -20.5, 84.5, 189.5, 294.5, 399.5] # sept joues
AZ, AY, SY = 102., 107., 55.                           # arbre : hauteur, profondeur ; axe des manchons
I = Matrix()

def FA(x, y, z): return base3((x, y, z), UX, -UY)       # plan de façade : x = X, y = Z, z vers la rue
def FL(x, y=0., z=0.): return base3((x, y, z), UY, UX)  # plan de flanc : x = +Y, y = Z, z = +X
def plaque_texte(x, y, z, l, h, lignes, mat='email_blanc', enc='encre', vis_=True):
    L = Lot('Plaque'); L.boite(x-l/2, x+l/2, y-.8, y+.4, z-h/2, z+h/2, mat)
    if vis_: L.rivets([(x+u*(l/2-2.5), y-.9, z+w*(h/2-2.5)) for u in (-1, 1) for w in (-1, 1)], (0, -1, 0), 1.1, F_, True)
    L.fin(); n = len(lignes)
    for i, (t, s) in enumerate(lignes): texte(t, FA(x, y-.95, z+h*(.5-(i+.5)/n)*.86), s, enc, 0.)

def paroi(nom, Mx, x0, x1, z0, z1, graine=0, pas=92., riv=26., patch=4, mat=N, ep=8.):
    """paroi de tôle à lés verticaux recouvrants, coutures de rivets et pièces rapportées. Parement en y local 0"""
    r = np.random.default_rng(graine+7); L = Lot(nom, Mx); n = max(1, round((x1-x0)/pas)); w = (x1-x0)/n
    for i in range(n):
        a = x0+i*w; L.boite(a, a+w+.5, -(i % 2)*1.2, ep, z0, z1, mat)
        L.couture((a+4, -(i % 2)*1.2-.2, z0+12), (a+4, -(i % 2)*1.2-.2, z1-12), riv, 1.7, F_, fin=True)
        zc = z0+(z1-z0)*r.uniform(.3, .75); L.boite(a+1, a+w-1, -2.6, 0, zc, zc+5, F_)
    for k in range(patch):
        lw, hw = r.uniform(34, 70), r.uniform(30, 64); a = r.uniform(x0+4, max(x0+5, x1-lw-4)); b = r.uniform(z0+6, max(z0+7, z1-hw-6)); m = (R_, T_, R_, 'zinc')[k % 4]
        L.boite(a, a+lw, -3.6, -1, b, b+hw, m)
        L.rivets([(a+u, -3.8, b+v) for u in np.linspace(4, lw-4, 3) for v in (4, hw-4)], (0, -1, 0), 1.7, F_, True)
    return L.fin()

# ================================================================ sols
S = Lot('Trottoir'); S.boite(-450, 450, -104, 2, -12, .5, 'pave', '-z', col=True); S.fin()
S = Lot('Sol'); S.boite(-450, 450, 0, 1425, -14, -1.5, 'bitume', '-z', col=True); S.fin()

# ================================================================ 1. les six stalles
L = Lot('Planchers_stalles')
for i, c in enumerate(C):
    L.boite(c-48, c+48, 0, 97, -2, .5, 'plaque_sol')
    for u in range(-36, 40, 18):
        for v in range(12, 92, 16): L.barreau((c+u-4, v-3, .8), (c+u+4, v+3, .8), 1.6, .8, F_)
    # flaque d'huile au fond (la pompe suinte)
    r_ = rng.uniform(13, 22); cx = c+rng.uniform(-14, 14)
    L.prisme([(cx+r_*(1+.35*math.sin(3*a+i))*math.cos(a), 76+r_*.6*(1+.3*math.cos(2*a+i))*math.sin(a)) for a in np.linspace(0, 2*pi, 14, endpoint=False)], .35, 'encre', T=Matrix.Translation((0, 0, .7)))
L.fin()

for k, j in enumerate(J):
    L = Lot('Joue_%d' % k)
    # deux flasques de tôle à fenêtre grillée sur le train, entretoisées : la joue est un carter
    for s in (-1, 1):
        x = j+s*4.4
        fen = [(30, 72), (132, 72), (132, 133), (30, 133)]
        plaque('Flasque', [[(-3, 0), (138, 0), (138, 232), (-3, 232)], fen[::-1]], 1.2, FL(x), N, .2)
        for z in (86, 102, 118): L.barreau((j+s*5.2, 30, z), (j+s*5.2, 132, z), 2.2, 1.4, 'laiton_mat', UX)
        for y, z in [(34, 68), (80, 68), (128, 68), (34, 137), (80, 137), (128, 137)]: L.boulon((j+s*5, y, z), UX*s, 1.5, F_)
        L.couture((j+s*5.2, 8, 12), (j+s*5.2, 8, 222), 24, 1.6, F_, n=(s, 0, 0), fin=True)
        # les deux traces que le volet laisse sur les joues
        for z, lg in ((58, 40), (171, 33)):
            L.boite(j+s*5.05-.25, j+s*5.05+.25, -2, lg+rng.uniform(-8, 6), z, z+3.2, 'acier'); L.boite(j+s*5.05-.2, j+s*5.05+.2, 2, lg*.6, z+5, z+6.2, 'acier')
    for z0, z1 in ((0, 70), (135, 232)): L.boite(j-3.8, j+3.8, -2, 6, z0, z1, F_)
    L.boite(j-3.8, j+3.8, -2, 6, 70, 135, F_)
    L.boite(j-5.6, j+5.6, -9, -2, 0, 232, 'fonte')                     # nez de fonte
    L.boite(j-7.5, j+7.5, -12, 6, 0, 17, 'fonte'); L.boite(j-7, j+7, -11, 4, 17, 21, 'fonte')
    L.boite(j-6, j+6, -9.8, -2, 152, 186, 'peinture_rouge'); L.boite(j-6.2, j+6.2, -10.2, -2, 166, 172, 'email_blanc')   # bande de ronde, repeinte
    L.boite(j-6, j+6, -10, -8.4, 92, 126, 'acier_poli')                 # nez poli là où les corps se frottent
    for z in (30, 70, 140, 180, 220): L.boulon((j, -9, z), -UY, 1.9, 'acier')
    for y in (20, 70): L.boite(j-4, j+4, y, y+8, 0, 232, F_)
    L.col(j-5.5, j+5.5, -9, 138, 0, 232)
    L.fin()
    # manchon à crabots, ouvert des deux côtés ; l'arbre du membre y entre
    M_ = Lot('Manchon_%d' % k)
    for s in (-1, 1):
        M_.rev([(3.4, 4.6), (7.8, 4.6), (7.8, 7.4), (6.2, 8.2), (3.4, 8.2)], (j, SY, AZ), (s, 0, 0), 'bronze', 12, False)
        for a in range(4): t = a*pi/2+.3; q = V3((j+s*9, SY+5*math.cos(t), AZ+5*math.sin(t))); M_.boite(q.x-1.2, q.x+1.2, q.y-1.4, q.y+1.4, q.z-1.4, q.z+1.4, 'acier_poli')
        M_.rivets([(j+s*5.9, SY+9.5*math.cos(t), AZ+9.5*math.sin(t)) for t in np.arange(6)*pi/3], (s, 0, 0), 1.2, 'acier', True)
        M_.rev([(11, 4.9), (11, 5.9), (7.8, 5.9)], (j, SY, AZ), (s, 0, 0), F_, 14, False)
    M_.fin()

# train de chaque joue : roue de l'arbre -> roue du manchon (26 dents, module 2, entraxe 52)
g = pi/26
for k, j in enumerate(J[:6]):
    roue_d('Roue_arbre_%d' % k, I, (j, AY, AZ), (1, 0, 0), 2., 26, 3.0, 'laiton_mat', .75, 0., x=(0, -1, 0))
    roue_d('Roue_manchon_%d' % k, I, (j, SY, AZ), (1, 0, 0), 2., 26, 3.0, 'laiton', -.75, g, x=(0, -1, 0))
# l'arbre mural : acier 24, clavettes visibles, une goupille de rupture par travée
A = Lot('Arbre_mural'); A.cyl((-327, AY, AZ), (422, AY, AZ), 1.6, 'acier_poli', 8)
for c in C:
    for u in (-30, 26): A.rev([(2.8, -3), (2.8, 3)], (c+u, AY, AZ), UX, 'acier', 8); A.boite(c+u-2.5, c+u+2.5, AY-.7, AY+.7, AZ+2.4, AZ+4, 'acier')
    A.rev([(3.4, -5), (3.4, 5)], (c-8, AY, AZ), UX, 'fonte', 10); A.cyl((c-8, AY, AZ-4.6), (c-8, AY, AZ+4.6), .7, 'laiton', 5)
anime(A.fin(), I, (0, AY, AZ), (1, 0, 0), 'tourne', .75, nom='arbre_mural')
P = Lot('Paliers_arbre')
for c in C: machines._palier(P, (c+9, AY, AZ), UX, 3.2, 0, 'fonte'); P.boite(c+4, c+14, AY+3, 132, AZ-11, AZ-5, F_)
P.fin()

# dos des stalles : tôle percée d'une lumière sur l'arbre et d'une fente basse sur le tuyau chaud
for i, c in enumerate(C):
    contour_ = rectangle(95.5, 232, 0, c, 116)
    trou_a = rectangle(70, 46, 8, c, 103); trou_t = rectangle(78, 24, 6, c, 31)
    plaque('Dos_stalle', [contour_, trou_a[::-1], trou_t[::-1]], 2.4, FA(0, 98.5, 0), ('peinture_verte', N, T_, 'zinc', N, R_)[i], .3)
    L = Lot('Dos_%d' % i)
    L.boite(c-37, c+37, 96, 98, 79, 82, 'laiton_mat'); L.boite(c-37, c+37, 96, 98, 124, 127, 'laiton_mat')
    for u in (-24, -8, 8, 24): L.barreau((c+u, 96.5, 80), (c+u, 96.5, 126), 1.6, 1.4, F_, UY)
    for u in range(-35, 40, 10): L.barreau((c+u, 96.5, 19), (c+u, 96.5, 43), 2.4, 1.4, F_, UY)
    L.rivets([(c+u, 96.8, z) for u in (-43, 43) for z in range(12, 230, 24)], (0, -1, 0), 1.7, F_, True)
    L.rivets([(c+u, 96.8, z) for u in range(-30, 36, 15) for z in (68, 138, 222)], (0, -1, 0), 1.7, F_, True)
    # épaulière de fonte : deux butées où la cuve vient s'appuyer
    for u in (-22, 22): L.boite(c+u-6, c+u+6, 90, 98.5, 148, 164, 'fonte'); L.boite(c+u-4, c+u+4, 88, 90.5, 151, 161, 'acier')
    L.col(c-48, c+48, 97, 101, 0, 232)
    L.fin()
# graissage des six : rampe de cuivre, un godet et un bec par stalle ; chaque dos a ses réparations à lui
L = Lot('Rampe_huile'); L.tube([(-224, 93, 198), (392, 93, 198)], 1.8, 'cuivre', 7, bouts=True)
L.tube(coudes([(392, 93, 198), (392, 93, 226), (392, 99, 226)], 4), 1.6, 'cuivre', 6)
for i, c in enumerate(C):
    L.rev([(4.6, 0), (5.4, 2), (5.4, 11), (3, 14), (1.2, 16)], (c-28, 93, 199), UZ, 'laiton', 10); L.rev([(5.8, 4), (5.8, 8)], (c-28, 93, 199), UZ, 'verre_ambre', 10, False)
    L.tube([(c+12, 93, 197), (c+12, 86, 192), (c+12, 82, 180)], .9, 'laiton', 5); L.rev([(1.8, 0), (2.2, -5), (.6, -9)], (c+12, 82, 181), UZ, 'laiton', 8)
    for u in (-44, 44): L.boite(c+u-2, c+u+2, 91, 98, 195, 201, F_)
L.fin()
for i, (c, dx, z, l, h, m) in enumerate(((C[0], 8, 140, 38, 46, 'zinc'), (C[1], -20, 52, 44, 22, R_), (C[2], 14, 204, 50, 24, T_), (C[3], -16, 136, 34, 52, R_), (C[4], -26, 202, 30, 26, 'zinc'), (C[5], 6, 134, 56, 40, T_))):
    L = Lot('Rapiece_stalle'); L.boite(c+dx-l/2, c+dx+l/2, 95.6, 97.6, z, z+h, m); L.rivets([(c+dx+u*(l/2-3.5), 95.4, z+h/2+w*(h/2-3.5)) for u in (-1, 0, 1) for w in (-1, 1)], (0, -1, 0), 1.9, F_ if m != T_ else 'bronze', True); L.fin()
for i, c in enumerate(C):
    texte(str((2635, 2636, 2638, 2641, 2644, 2650)[i]), FA(c+(-6 if i % 2 else 4), 95.2, 172), 9 if i != 3 else 8, 'email_blanc', 0.)

# la cale de 20 mm de la cinquième stalle : un prédécesseur plus grand
L = Lot('Cale'); L.boite(C[4]+15.5, C[4]+28.5, 89, 97, 146, 148, 'laiton'); L.boite(C[4]+15.5, C[4]+28.5, 89, 97, 164, 166, 'laiton'); L.fin()
# fond du carter derrière l'arbre
L = Lot('Fond_carter'); L.boite(-236, 405, 136, 142, 0, 232, F_); L.col(-236, 405, 136, 142, 0, 232)
for c in C: L.boite(c-30, c+30, 134, 137, 74, 130, 'brique_vernissee')
L.fin()
for c in (C[0], C[2], C[4]):
    L = Lot('Veilleuse'); _ampoule(L, (c+22, 128, 124), -UZ, 3); L.cyl((c+22, 128, 124), (c+22, 135, 124), 1.2, F_, 5); L.fin(); lampe((c+18, 116, 112), 14, portee=2.6, groupe='secours')

# plafond des stalles, fente de gaffe (la gaffe dépasse de 40 cm)
def lintel(nom, x0, x1, fentes, y, mat):
    pts = [(x0, 232)]
    for f in fentes: pts += [(f-9, 232), (f-9, 280), (f-5, 287), (f+5, 287), (f+9, 280), (f+9, 232)]
    pts += [(x1, 232), (x1, 302), (x0, 302)]
    plaque(nom, [pts], 2.4, FA(0, y, 0), mat, .4)
fentes = [c-31 for c in C]
lintel('Linteau', -236, 405, fentes, -3, N)
L = Lot('Linteau_fer')
for i, c in enumerate(C):
    f = c-31
    for s in (-1, 1): L.boite(f+s*9-1.4, f+s*9+1.4, -7, -3, 232, 279, 'acier'); L.barreau((f+s*9, -6, 279), (f+s*5, -6, 287), 2.8, 3.4, 'acier', UY)
    L.boite(f-10, f+10, 0, 62, 289, 292, F_); [L.boite(f+s*11-1, f+s*11+1, -2, 62, 232, 290, F_) for s in (-1, 1)]
    L.boite(c-48, f-11, 0, 97, 232, 237, T_); L.boite(f+11, c+48, 0, 97, 232, 237, T_); L.boite(f-11, f+11, 62, 97, 232, 237, T_)
L.couture((-232, -4.4, 297), (401, -4.4, 297), 17, 1.8, F_); 
for i, c in enumerate(C):
    L.boite(c-44, c+44, -6, -3.6, 232, 236, F_)
    for u in (-40, 40): L.boulon((c+u, -4, 262), -UY, 2.1, 'acier')
L.fin()
for i, c in enumerate(C):
    plaque_texte(c+14, -4.4, 262, 30, 24, [(('I', 'II', 'III', 'IV', 'V', 'VI')[i], 14)], 'laiton_mat')
    plaque_texte(c+14, -4.4, 244, 44, 8, [(('2635', '2636', '2638', '2641', '2644', '2650')[i]+'  FONDERIE', 4.6)], 'fer_blanc')

# caniveau du condensat et seuil-bascule
L = Lot('Caniveau'); L.boite(-236, 418, -24, -12, -1, .6, 'encre')
for x in range(-232, 416, 9): L.boite(x, x+3.4, -25, -11, .4, 1.8, 'fonte')
L.boite(-238, 420, -27, -25, -1, 2.2, F_); L.boite(-238, 420, -11, -9, -1, 2.2, F_); L.fin()
L = Lot('Seuil_bascule')
for i, c in enumerate(C):
    L.boite(c-51, c+51, -88, -30, .2, 1.6 if i != 2 else 2.4, 'plaque_sol')
    for u in range(-40, 41, 20):
        for v in (-76, -58, -42): L.barreau((c+u-5, v-4, 1.7 if i != 2 else 2.5), (c+u+5, v+4, 1.7 if i != 2 else 2.5), 1.8, .8, F_)
    L.rivets([(c+u, v, 1.8) for u in (-47, 47) for v in (-84, -34)], (0, 0, 1), 1.8, 'acier', True)
L.cyl((-236, -59, .6), (400, -59, .6), 1.4, 'acier', 6)
L.boite(-236, 400, -92, -88, -1, 2.4, 'laiton_mat'); L.fin()
# renvoi du seuil vers la cloche : levier, tringle le long de la joue gauche, jusqu'au toit
L = Lot('Renvoi_seuil'); L.cyl((-236, -59, 3), (-248, -59, 3), 2, 'acier', 8); L.barreau((-245, -59, 3), (-245, -16, 14), 5, 2.4, 'laiton_mat', UX)
L.tube([(-245, -18, 13), (-245, -12, 300), (-207, -12, 330), (-207, -12, 588)], .9, 'acier', 5)
for z in (90, 180, 265): L.boite(-249, -236, -16, -8, z-2, z+2, F_)
L.fin()

# ================================================================ 2. la galerie blindée
GX0, GX1, GY = -200., 404., -108.
L = Lot('Galerie')
L.boite(GX0, GX1, GY, 140, 300, 309, F_); L.couture((GX0+8, GY-1, 304.5), (GX1-8, GY-1, 304.5), 15, 1.8, 'fonte')
L.boite(GX0-3, GX1+3, GY-4, GY+2, 309, 318, 'fonte')
for k in range(9): y = GY+14+k*13; L.boite(GX0+4, GX1-4, y, y+4, 297, 300, F_)
L.col(GX0, GX1, GY, 140, 300, 500)
L.fin()
for x in (-190, -125.5, -20.5, 84.5, 189.5, 294.5):  # six consoles de fonte ajourées, sur les joues
    y0, yb = -6, GY+4
    pts = [(y0, 196), (y0, 300), (yb, 300), (yb, 290), (-70, 281), (-40, 262), (-22, 234), (-15, 196)]
    trou = [(-16, 250), (-16, 290), (-60, 290), (-42, 280), (-27, 265)]
    plaque('Console', [pts, trou], 6, FL(x), 'fonte', .9)
    L = Lot('Console_fer'); L.boite(x-6, x+6, -8, -4, 192, 300, F_); [L.boulon((x, -8, z), -UY, 2.2, 'acier') for z in (202, 240, 290)]; L.boite(x-5, x+5, yb-2, -4, 295, 300, F_); L.fin()

# face : trois pans de blindage d'épaisseurs différentes, meurtrières 30 x 6
def blindage(x0, x1, y, z0, z1, trous, mat, nom='Blindage'):
    cont = [(x0, z0), (x1, z0), (x1, z1), (x0, z1)]
    plaque(nom, [cont]+[rectangle(l, h, 2.5, x, z)[::-1] for x, z, l, h in trous], 4, FA(0, y, 0), mat, .5)
M1 = [(-150, 434, 30, 6), (-92, 451, 30, 6), (-30, 434, 30, 6)]
M2 = [(30, 436, 30, 6), (196, 452, 30, 6)]
blindage(GX0, -2, GY+2, 318, 505, M1, N)
blindage(-2, 222, GY-3, 318, 492, M2, N)
blindage(222, 256, GY+2, 318, 505, [(239, 443, 6, 30)], T_)
blindage(256, GX1, GY+2, 318, 505, [], N)
L = Lot('Galerie_face')
for x in (GX0+3, -100, -2, 80, 222, 256, GX1-3):
    y = GY-6 if x in (-2, 80, 222) else GY-1
    L.boite(x-3.5, x+3.5, y-2, y+4, 318, 505, F_); L.couture((x, y-2.2, 326), (x, y-2.2, 498), 17, 1.8, 'fonte', fin=True)
for z in (326, 372, 484):
    L.couture((GX0+12, GY-.4, z), (-10, GY-.4, z), 15, 1.6, F_, fin=True); L.couture((6, GY-5.4, z), (214, GY-5.4, z), 15, 1.6, F_, fin=True)
for x, z, l, h in M1+M2:
    y = GY+2 if (x < -2 or x > 222) else GY-3
    L.boite(x-l/2-4, x+l/2+4, y-11, y-2, z+h/2+2, z+h/2+5.5, 'fonte')                # visière
    L.barreau((x-l/2-3, y-2, z+h/2+3), (x-l/2-3, y-10, z+h/2+3), 3, 3, 'fonte')
    L.boite(x-l/2-3, x+l/2+3, y-5, y-2, z-h/2-4, z-h/2-1, 'laiton_mat')
    L.boite(x-l/2-1, x+l/2+1, y+1, y+2, z-h/2-1, z+h/2+1, 'vitre_sale')
L.fin()
L = Lot('Galerie_lueurs')
for x, z, l, h, v in ((-92, 451, 30, 6, 1.6), (30, 436, 30, 6, .9), (196, 452, 30, 6, .5), (-150, 434, 30, 6, .35)):
    y = GY-4.6 if -2 <= x <= 222 else GY+3
    L.boite(x-l/2-2, x+l/2+2, y, y+1, z-h/2-2, z+h/2+2, ('lueur', v))
L.fin()
lampe((-92, GY-16, 448), 14, portee=3, d=(0, -1, -.4), angle=130, groupe='signal')
plaque_texte(-70, GY-.2, 397, 112, 34, [('ON VOUS COMPTE', 11), ('POSTE DE LA HAIE, AN 92', 6)], 'email_blanc', 'encre_rouge')

# joues latérales et toit incliné de la galerie
for x, s in ((GX0, -1), (GX1, 1)):
    plaque('Galerie_flanc', [[(GY, 309), (140, 309), (140, 540), (GY, 503)], rectangle(30, 6, 2, -50, 440)[::-1]], 4, FL(x), N, .5)
    L = Lot('Flanc_riv'); L.rivets([(x+s*2.3, y, z) for y in (GY+8, 0, 130) for z in range(320, 500, 17)], (s, 0, 0), 1.7, F_, True); L.boite(x+s*1, x+s*3, -68, -34, 444, 447, 'fonte'); L.fin()
L = Lot('Toit_galerie')
Tt = base3((0, GY-14, 503), UX, (0, -52, 252))
ln = math.hypot(252, 52)
for k in range(9):
    a = GX0-10+k*69.5; L.boite(a, a+70, 0, ln, (k % 2)*1., (k % 2)*1.+2.4, (N, T_, N, N, R_, N, T_, N, N)[k], T=Tt)
    L.boite(a-1.6, a+1.6, -1, ln, 2, 6, F_, T=Tt)
L.boite(GX0-12, GX1+16, -4, 3, -5, 3, F_, T=Tt)
L.fin()
# dessous et gouttière : l'eau de pluie descend à droite jusqu'au caniveau
L = Lot('Gouttiere'); L.cyl((GX0-12, GY-19, 498), (GX1+16, GY-19, 494), 5, 'zinc', 8)
L.tube(coudes([(GX1+12, GY-19, 492), (GX1+12, GY-19, 470), (GX1+16, -12, 440), (GX1+16, -12, 6), (GX1+4, -18, 3)], 8), 4, 'zinc', 7)
for z in (60, 190, 330): L.boite(GX1+10, GX1+22, -10, -2, z-2, z+2, F_)
L.fin(); vapeur((GX1+2, -19, 5), (0, 0, -1), .35, .02, .5, 'goutte', 1.2)

# six tuyères d'échappement, la quatrième refaite en cuivre
for i, c in enumerate(C):
    x = c+2 if i else -168; y = -46.; z0 = 505+(y-GY+14)*.206
    m = 'cuivre' if i == 3 else (R_ if i in (1, 4) else F_)
    L = Lot('Tuyere_%d' % i)
    L.rev([(20, -12), (20, 2), (13, 8), (11, 16), (11, 66), (13, 70), (11.4, 74), (11.4, 92), (19, 118), (21, 122), (18, 124)], (x, y, z0), UZ, m, 12, False)
    for z in (20, 62): L.rev([(10.4, z), (12.6, z), (12.6, z+5), (10.4, z+5)], (x, y, z0), UZ, 'laiton_mat' if i == 3 else F_, 12, False)
    L.rev([(17, 0), (17.6, 1)], (x, y, z0+112), UZ, 'encre', 12, True)
    if i == 3: L.rivets([(x+u, y-10.5, z0+z) for u in (-3, 3) for z in (30, 40, 50)], (0, -1, 0), 1.6, 'laiton', True)
    L.tube([(x+17, y, z0+4), (x+10, y, z0+66)], .9, 'acier', 4); L.tube([(x-17, y, z0+4), (x-10, y, z0+66)], .9, 'acier', 4)
    L.fin()
    if i in (1, 4): vapeur((x, y, z0+126), (0, 0, 1), .5, .14, .8, 'vapeur', .5 if i == 1 else .7)

# boîte du ruban : bobine de cuivre et marteau à came, derrière glace, en saillie à droite
BX = 320; BY = GY-22
L = Lot('Boite_ruban')
L.boite(256, 384, GY-24, GY, 320, 330, 'fonte'); L.boite(256, 384, GY-24, GY, 472, 480, 'fonte'); L.boite(252, 388, GY-28, GY, 480, 486, 'zinc')
for x in (256, 380): L.boite(x, x+4, GY-24, GY, 330, 472, F_)
L.boite(260, 380, GY-.5, GY+3, 330, 472, 'brique_vernissee')
L.boite(317, 323, GY-23, GY-20.5, 330, 472, 'laiton_mat'); L.boite(260, 380, GY-23, GY-20.5, 446, 450, 'laiton_mat')
L.boite(326, 372, GY-15, GY-3, 330, 352, 'fonte'); L.boite(332, 366, GY-18, GY-6, 352, 362, 'acier_poli')   # enclumette
L.boite(362, 374, GY-10, GY-2, 362, 416, F_)
L.rivets([(x, GY-24.4, z) for x in (262, 374) for z in (325, 476)], (0, -1, 0), 2.6, 'laiton', False)
L.tube([(294, GY-10, 424), (310, GY-12, 368), (340, GY-12, 364), (372, GY-12, 372)], 1.1, 'laiton', 5)  # le ruban perforé
L.fin()
L = Lot('Glace_ruban'); L.boite(260, 380, GY-21.5, GY-21, 330, 472, 'verre'); L.fin()
B = Lot('Bobine'); o = V3((293, GY-10, 414))
for s in (-6, 6): B.rev([(22, s-1), (22, s+1)], o, -UY, 'laiton', 18)
B.rev([(15, -5), (15, 5)], o, -UY, 'cuivre', 18); B.rev([(4, -10), (4, 10)], o, -UY, 'acier_poli', 8)
for a in range(4): t = a*pi/2; B.barreau(o+V3((0, -7.4, 0)), o+V3((21*math.cos(t), -7.4, 21*math.sin(t))), 2.6, 1, 'bronze', UY)
anime(B.fin(), I, o, (0, -1, 0), 'tourne', .12, nom='bobine')
H = Lot('Marteau'); H.barreau((368, GY-12, 414), (350, GY-12, 392), 4, 4, 'acier'); H.boite(342, 356, GY-17, GY-7, 372, 394, 'acier'); H.rev([(5, -7), (5, 7)], (368, GY-12, 414), UY, 'bronze', 10)
anime(H.fin(), I, (368, GY-12, 414), (0, 1, 0), 'bat', .9, .22, nom='marteau')
L = Lot('Lampe_ruban'); _ampoule(L, (352, GY-12, 466), -UZ, 4); L.cyl((352, GY-12, 465), (352, GY-12, 474), 1.5, F_, 5); L.fin(); lampe((340, GY-17, 452), 30, portee=2.5, groupe='atelier')
plaque_texte(320, GY-24, 314.5, 100, 13, [('MANDATS : 800 AU RUBAN', 7)], 'laiton_mat')
# manivelle d'arbre et tringle qui lève le marteau
L = Lot('Manivelle_marteau'); L.rev([(12, -3), (12, 3)], (424, AY, AZ), UX, 'laiton_mat', 14); L.cyl((424, AY, AZ+8), (435, AY, AZ+8), 1.6, 'acier', 6); L.boite(424, 430, AY-2, AY+2, AZ, AZ+10, 'acier_poli')
anime(L.fin(), I, (424, AY, AZ), (1, 0, 0), 'tourne', .75, nom='manivelle')
L = Lot('Tringle_marteau'); L.cyl((433, AY, AZ+8), (433, AY, 352), 1.3, 'acier_poli', 6); L.boite(430, 436, AY-3, AY+3, AZ+2, AZ+14, 'bronze')
anime(L.fin(), I, (433, AY, AZ), (0, 0, 1), 'glisse', .75, 8, nom='tringle_marteau')
L = Lot('Renvoi_marteau'); L.boite(410, 440, 116, 130, 0, 14, 'fonte'); L.boite(418, 424, 112, 122, 14, 106, 'fonte'); machines._palier(L, (415, AY, AZ), UX, 3.2, 0)
for z in (180, 270): L.boite(405, 437, AY-2, AY+2, z, z+3, F_)
L.boite(405, 437, AY-6, AY+6, 352, 362, F_); L.barreau((433, AY, 360), (384, GY+20, 420), 3, 3, 'acier'); L.fin()

# tube à bordereaux vers la tour tiède
L = Lot('Tube_bordereaux'); pts = coudes([(GX1, -40, 376), (428, -40, 376), (442, -40, 364), (442, -30, 240), (450, -10, 232)], 9)
L.tube(pts, 5, 'laiton_mat', 9); L.rev([(6.4, 0), (6.4, 40)], (442, -34, 282), (0, -.08, 1), 'verre', 10, False); L.rev([(3.6, 8), (3.6, 30)], (442, -34, 282), UZ, 'laiton', 8)
for z in (282, 322): L.rev([(7, -2), (7, 2)], (442, -34, z), UZ, F_, 10)
L.fin()


# ---------------- la bretèche : l'oeil du poste, en saillie sur la galerie, couronnée au-dessus de la gouttière
def extr(L, bas, haut, z0, z1, mat):
    n = len(bas); V = [(x, y, z0) for x, y in bas]+[(x, y, z1) for x, y in haut]
    L.add(mat, V, [(i, (i+1) % n, (i+1) % n+n, i+n) for i in range(n)]+[tuple(range(n))[::-1], tuple(range(n, 2*n))])
def octo(a, b, y1): return [(121-a, GY-1), (121-b, y1), (121+b, y1), (121+a, GY-1)]
BF = GY-44
L = Lot('Breteche')
extr(L, octo(30, 10, GY-8), octo(60, 34, BF), 334, 374, 'fonte')
extr(L, octo(58, 32, BF+2), octo(58, 32, BF+2), 374, 552, N)
for z in (372, 408, 530, 550): extr(L, octo(61, 35, BF-1), octo(61, 35, BF-1), z, z+7, 'fonte' if z != 408 else 'laiton_mat')
extr(L, octo(67, 40, BF-7), octo(14, 6, GY-10), 557, 622, 'zinc')
L.rev([(7, 0), (9, 10), (4, 16), (3, 34), (.5, 40)], (121, GY-14, 618), UZ, 'cuivre', 10)
for u in (-31, 31):
    L.barreau((121+u, BF+1, 380), (121+u, BF+1, 548), 5, 4, F_, UY); L.rivets([(121+u, BF-1.6, z) for z in range(388, 548, 20)], (0, -1, 0), 1.8, 'laiton', True)
o = V3((121, BF+3, 474))
L.rev([(30, -1), (30, 7), (25, 11), (22, 7)], o, -UY, 'laiton', 24, False); L.rev([(34, -1), (34, 3), (29, 3)], o, -UY, F_, 24, False)
for a in range(8): t = a*pi/4+.2; L.boulon(o+V3((27*math.cos(t), -11, 27*math.sin(t))), -UY, 2.2, 'acier')
L.rev([(23, 0), (21, 3), (12, 7), (0, 8)], o, -UY, ('lueur', 1.4), 24, False); L.rev([(9, 5.5), (8, 9.5), (0, 10)], o, -UY, 'encre', 14, False)
L.tube([(121+26*math.cos(t), BF-12, 474+26*math.sin(t)) for t in np.linspace(.15*pi, .85*pi, 9)], 3, F_, 6)   # paupière
L.boite(99, 143, BF-4, BF+3, 424, 432, 'fonte'); L.boite(102, 140, BF-.2, BF+3, 416, 424, ('lueur', 1.2)); L.boite(99, 143, BF-6, BF+3, 408, 417, 'fonte')
L.fin()
lampe((121, BF-22, 462), 40, portee=4, d=(0, -1, -.6), angle=130, groupe='signal')

# ---------------- périscope et projecteur : le toit regarde la rue et la tour tiède
L = Lot('Periscope'); px, py = -140, -92
L.rev([(13, -4), (14, 14), (9, 20), (8, 190), (10, 194)], (px, py, 500), UZ, 'laiton_mat', 12)
for z in (560, 640): L.rev([(8, -3), (11, -3), (11, 3), (8, 3)], (px, py, z), UZ, F_, 12, False)
L.boite(px-16, px+22, py-15, py+15, 692, 724, N); L.boite(px-19, px+32, py-18, py+18, 724, 730, 'zinc'); L.rev([(11, 0), (11, 7), (8, 7)], (px+21, py, 708), UX, 'laiton', 14, False); L.rev([(8.5, 1), (0, 4)], (px+21, py, 708), UX, ('lueur', 1.5), 14, False)
for dx in (-38, 40): L.tube([(px, py, 660), (px+dx, py+36, 530)], 1.2, 'acier', 4)
L.boite(px-42, px+44, py+28, py+40, 500, 533, F_); L.fin()
qx, qy = 400, -82
L = Lot('Projecteur_pied'); L.rev([(20, 0), (18, 8), (9, 14), (8, 84), (16, 90), (16, 96)], (qx, qy, 500), UZ, 'fonte', 14); L.fin()
L = Lot('Projecteur')
L.boite(qx-42, qx+42, qy-7, qy+7, 595, 605, F_)
for s in (-1, 1): L.boite(qx+s*40-3, qx+s*40+3, qy-6, qy+6, 600, 640, F_); L.rev([(8, -3), (8, 5)], (qx+s*40, qy, 636), UX*s, 'laiton', 10)
L.rev([(18, -30), (32, -20), (34, 26), (38, 28), (38, 34), (33, 34)], (qx, qy, 636), -UY, 'laiton_mat', 20)
for z in (-12, 10): L.rev([(34.6, z), (36.4, z), (36.4, z+5), (34.6, z+5)], (qx, qy, 636), -UY, F_, 20, False)
L.rev([(33, 30), (20, 33), (0, 35)], (qx, qy, 636), -UY, 'lampe', 20, False)
for u in (-13, 0, 13): L.barreau((qx+u, qy-37, 605), (qx+u, qy-37, 667), 2.4, 2, F_, UY)
L.rev([(8, -44), (10, -30)], (qx, qy, 636), -UY, F_, 8)
anime(L.fin(), I, (qx, qy, 600), (0, 0, 1), 'bat', .07, .42, nom='projecteur')
lampe((qx, qy-44, 636), 120, (1., .75, .4), 14, d=(0, -1, -.45), angle=50, groupe='signal')

# ---------------- la roue à picots : le programme de la lanterne, grande, au-dessus de la machine
RC = V3((-360, 4, 413.8)); PC = V3((-322, 4, 330.))
ang = math.atan2(PC.z-RC.z, PC.x-RC.x); ph = ang+pi+pi/16+ang*76/16
wr = roue_d('Roue_picots', I, RC, (0, -1, 0), 2., 76, 6., 'laiton_mat', -.75*16/76, 0., x=(1, 0, 0), bras=6)
roue_d('Pignon_picots', I, PC, (0, -1, 0), 2., 16, 7., 'acier_poli', .75, ph, x=(1, 0, 0))
L = Lot('Picots')
L.rev([(66, 2), (71, 2), (71, 5), (66, 5)], RC, -UY, 'peinture_rouge', 40, False)
for k, a in enumerate((0, .28, .56, 1.25, 1.9, 2.18, 2.46, 2.74, 3.6, 4.3, 4.58, 5.5)):
    q = RC+V3((60*math.cos(a), 0, 60*math.sin(a))); L.cyl(q+V3((0, -1, 0)), q+V3((0, -13 if k % 3 else -18, 0)), 3.2, 'acier_poli', 8); L.rev([(5, 2), (5, 5)], q, -UY, F_, 8)
for a in range(6): t = a*pi/3+.5; q = RC+V3((36*math.cos(t), 0, 36*math.sin(t))); L.barreau(RC, q, 6, 3, 'peinture_rouge', UY)
L.rev([(12, 3), (10, 9), (4, 11)], RC, -UY, 'laiton', 14)
L.fin(wr)
L = Lot('Chevalet_picots')
for c_, x0, x1 in ((RC, -434, -286), (PC, -436, -284)):
    L.boite(x0, x1, 11, 24, c_.z-7, c_.z+7, F_); L.rivets([(u, 10.6, c_.z) for u in (x0+4, x0+12, x1-12, x1-4)], (0, -1, 0), 2.6, 'fonte', True)
    L.cyl((c_.x, -1, c_.z), (c_.x, 14, c_.z), 2.4, 'acier', 8); L.boite(c_.x-8, c_.x+8, 8, 13, c_.z-9, c_.z+9, 'bronze')
L.cyl((PC.x, 10, PC.z), (PC.x, 86, PC.z), 2.2, 'acier_poli', 8)
# suiveur : un doigt posé sur les picots, tringlé à la came
L.barreau((-291, 11, 434), (-300, -6, 434), 5, 4, 'acier'); L.barreau((-300, -6, 434), (-306, -7, 422), 4, 4, 'laiton', UY); L.boite(-296, -286, 8, 20, 428, 440, 'bronze')
L.tube([(-291, 14, 434), (-312, 60, 520), (-340, AY, 560)], 1.3, 'acier', 5)
L.fin()
courroie(pan((-322, 0, 0), (1, 0, 0)), 80, (0, AZ), 13, (0, PC.z), 13, l=8)
L = Lot('Poulies_picots')
for z in (AZ, PC.z):
    q = V3((-322, 80, z)); L.rev([(12.4, -6), (12.4, 6)], q, -UY, 'fonte', 16); L.rev([(12, -6), (14, -6), (14, -4.6), (12, -4.6)], q, -UY, F_, 16, False); L.rev([(3.5, -8), (3.5, 8)], q, -UY, 'laiton', 8)
    anime(L.fin(), I, q, (0, -1, 0), 'tourne', .75, nom='poulie_%d' % z); L = Lot('Poulies_picots')

# ================================================================ 3. bout droit : fiche, compteur, lampe
L = Lot('Pilier_droit'); L.boite(405, 446, 0, 14, 0, 232, N); L.couture((410, -.5, 10), (410, -.5, 225), 22, 1.7, F_); L.couture((441, -.5, 10), (441, -.5, 225), 22, 1.7, F_); L.col(405, 446, 0, 14, 0, 232)
L.boite(409, 442, -6, 0, 104, 160, 'fonte'); L.boite(413, 438, -7.5, -6, 112, 150, 'laiton_mat'); L.boite(415, 436, -9, -7.5, 110, 114, 'laiton'); L.rev([(3, 0), (3, 3)], (425.5, -7.5, 156), -UY, 'laiton', 10)
L.fin()
for i, t in enumerate(('FICHE', 'DE RONDE')): texte(t, FA(425.5, -7.8, 142-i*7), 5.2, 'encre', 0.)
for z in (131, 126, 121): texte('III  2638  ..', FA(425.5, -7.8, z), 3, 'encre', 0.)
ancre('interaction', (425, -10, 130), (0, -1, 0), action='fiche')
affiche(pan((0, 0, 0)), 425, 176, 'aff_seuil', 34, graine=3)
applique(pan((0, 0, 0)), 425, 224, 'abat', puissance=36, portee=4, sail=20)
for c in C: ancre('poste', (c, SY, 0), (0, -1, 0), metier='haie')

# ================================================================ 4. la tour-lanterne
TX, TY = -360., 90.
def pied(z):
    """demi-largeurs de la tour à la cote z"""
    t = min(1., z/1700.); return 88-48*t**.8, 80-46*t**.8
L = Lot('Massifs')
for sx in (-1, 1):
    for sy in (-1, 1):
        x, y = TX+sx*86, TY+sy*78
        L.boite(x-13, x+13, y-13, y+13, -2, 22, 'pierre', '-z', col=True); L.boite(x-10, x+10, y-10, y+10, 22, 27, F_); [L.boulon((x+u, y+v, 27), UZ, 2.4, 'acier') for u in (-6.5, 6.5) for v in (-6.5, 6.5)]
L.fin()
ZS = [26, 250, 470, 690, 900, 1100, 1295, 1480, 1660]
L = Lot('Treillis')
def coin(sx, sy, z): a, b = pied(z); return V3((TX+sx*a, TY+sy*b, z))
for sx in (-1, 1):
    for sy in (-1, 1):
        for z0, z1 in zip(ZS, ZS[1:]):
            L.barreau(coin(sx, sy, z0), coin(sx, sy, z1), 8, 8, F_)
            L.boite(*( (coin(sx, sy, z1).x-6.5, coin(sx, sy, z1).x+6.5, coin(sx, sy, z1).y-6.5, coin(sx, sy, z1).y+6.5, z1-9, z1+9)), R_ if (z1 % 3 == 0) else F_)
faces_t = [((-1, -1), (1, -1), (0, -1, 0)), ((1, -1), (1, 1), (1, 0, 0)), ((1, 1), (-1, 1), (0, 1, 0)), ((-1, 1), (-1, -1), (-1, 0, 0))]
for k, (p, q, n) in enumerate(faces_t):
    for i, (z0, z1) in enumerate(zip(ZS, ZS[1:])):
        a0, b0, a1, b1 = coin(*p, z0), coin(*q, z0), coin(*p, z1), coin(*q, z1)
        L.barreau(a1, b1, 5.5, 4, F_)
        if i == 0 and k in (0, 3): continue                 # baies du pied : la machine reste à découvert
        L.barreau(a0, b1, 3.4, 2, F_, n); L.barreau(b0, a1, 3.4, 2, F_, n)
        m = (a0+b1+b0+a1)/4; L.boite(m.x-4, m.x+4, m.y-4, m.y+4, m.z-4, m.z+4, F_)
        L.rivets([a1.lerp(b1, t)+V3(n)*4.4 for t in (.08, .15, .85, .92)], n, 1.7, 'fonte', True)
L.col(TX-92, TX-80, TY-84, TY-72, 0, 250); L.col(TX+80, TX+92, TY-84, TY-72, 0, 250)
L.col(TX-92, TX+92, TY+68, TY+84, 0, 250)
L.fin()
# échelle de service, face gauche
L = Lot('Echelle')
for u in (-18, 18): L.tube([(TX-pied(z)[0]-13, TY+u, z) for z in (250, 690, 1100, 1480, 1700)], 2, F_, 5)
for z in range(262, 1690, 30): x = TX-pied(z)[0]-13; L.cyl((x, TY-18, z), (x, TY+18, z), 1.1, 'acier', 4, False)
for z in ZS[1:]: x = TX-pied(z)[0]; L.barreau((x, TY+18, z), (x-13, TY+18, z), 3, 3, F_)
L.fin()
# plate-forme de tête et lanterne
L = Lot('Plateforme'); L.boite(TX-74, TX+74, TY-70, TY+70, 1660, 1668, 'plaque_sol'); L.boite(TX-74, TX+74, TY-70, TY+70, 1652, 1660, F_, '+z')
for sx in (-1, 1):
    for sy in (-1, 1): L.barreau((TX+sx*44, TY+sy*38, 1560), (TX+sx*72, TY+sy*68, 1654), 5, 5, F_)
L.fin()
garde_corps([(TX-72, TY-68, 1668), (TX+72, TY-68, 1668), (TX+72, TY+68, 1668), (TX-72, TY+68, 1668), (TX-72, TY-68, 1668)], h=80, pas=72, col=False)
L = Lot('Lanterne')
L.boite(TX-46, TX+46, TY-42, TY+42, 1668, 1704, N); L.boite(TX-49, TX+49, TY-45, TY+45, 1704, 1712, 'laiton_mat')
for sx in (-1, 1):
    for sy in (-1, 1): L.boite(TX+sx*42-4, TX+sx*42+4, TY+sy*38-4, TY+sy*38+4, 1712, 1832, F_)
L.boite(TX-48, TX+48, TY-44, TY+44, 1832, 1842, 'laiton_mat')
L.rev([(72, 1842), (66, 1850), (30, 1888), (15, 1896), (15, 1916), (24, 1918), (22, 1924), (4, 1936), (2, 1948)], (TX, TY, 0), UZ, 'cuivre', 14)
for sx in (-1, 1): L.boite(TX+sx*40-1, TX+sx*40+1, TY-36, TY+36, 1712, 1832, 'verre_ambre')
L.boite(TX-38, TX+38, TY+37, TY+39, 1712, 1832, 'vitre_sale')
L.rivets([(TX+u, TY-42, z) for u in range(-40, 41, 16) for z in (1674, 1698)], (0, -1, 0), 2.2, 'laiton', True)
L.fin()
L = Lot('Lentille'); o = (TX, TY-36, 1772)
L.boite(TX-5, TX+5, TY-44, TY-36, 1704, 1746, 'laiton_mat')
L.rev([(30, -2), (30, 8), (24, 10), (22, 6)], o, -UY, 'laiton', 20, False)
L.rev([(22, 0), (20, 6), (13, 10), (0, 12)], o, -UY, 'lampe', 20, False)
for r_ in (16, 9): L.tube([(TX+r_*math.cos(t), TY-49+(16-r_)*-.2, 1772+r_*math.sin(t)) for t in np.arange(16)*pi/8], 1.2, 'verre_ambre', 4, True)
L.rev([(14, 0), (14, 1)], (TX, TY+37.5, 1772), -UY, ('lueur', 2.5), 12)
L.fin()
lampe((TX, TY-70, 1772), 700, (1., .7, .3), 60, d=(0, -1, -.25), angle=120, groupe='signal')
# volet battant 50 x 50 devant la lentille
V_ = Lot('Volet_battant'); V_.boite(TX-27, TX+27, TY-64, TY-61, 1752, 1804, N); V_.boite(TX-27, TX+27, TY-64.6, TY-63.4, 1752, 1758, 'laiton_mat'); V_.cyl((TX-32, TY-62, 1806), (TX+32, TY-62, 1806), 2.4, 'acier', 8)
V_.rivets([(TX+u, TY-64.4, z) for u in (-21, 0, 21) for z in (1765, 1796)], (0, -1, 0), 2, F_, True)
anime(V_.fin(), I, (TX, TY-62, 1806), (1, 0, 0), 'bat', .7, .55, nom='volet_lanterne')
L = Lot('Paliers_volet'); [L.boite(TX+s*31-3, TX+s*31+3, TY-66, TY-40, 1801, 1811, F_) for s in (-1, 1)]; L.fin()
# volet rouge des dix encoches, retenu par son loquet ; crémaillère d'encoches de laiton
L = Lot('Volet_rouge'); L.boite(TX-34, TX+34, TY-78, TY-75, 1578, 1644, 'peinture_rouge'); L.cyl((TX-40, TY-76, 1646), (TX+40, TY-76, 1646), 2.2, 'acier', 8)
for x in (TX-42, TX+42): L.boite(x-3, x+3, TY-80, TY-40, 1640, 1656, F_)
for k in range(10): L.boite(TX-31+k*6.6, TX-28+k*6.6, TY-80, TY-78, 1632, 1640, 'laiton')
L.boite(TX-3, TX+3, TY-82, TY-78, 1586, 1600, 'laiton'); L.fin()
lampe((TX, TY-86, 1610), 20, (1., .12, .05), 8, d=(0, -1, 0), angle=140, groupe='signal')

# tringles : came sur arbre secondaire (roues 26/26, entraxe 52) -> suiveur -> tringle -> volet
roue_d('Roue_arbre_came', I, (-266, AY, AZ), (1, 0, 0), 2., 26, 3.0, 'laiton_mat', .75, 0., x=(0, 0, 1))
roue_d('Roue_came', I, (-266, AY, AZ+52), (1, 0, 0), 2., 26, 3.0, 'laiton', -.75, g, x=(0, 0, 1))
L = Lot('Arbre_came'); L.cyl((-348, AY, AZ+52), (-258, AY, AZ+52), 2, 'acier_poli', 8)
for x, k in ((-340, 1.), (-322, -.7)):
    pts = [((9+7*max(0, math.cos(a-k))**3)*math.cos(a), (9+7*max(0, math.cos(a-k))**3)*math.sin(a)) for a in np.linspace(0, 2*pi, 18, endpoint=False)]
    L.prisme(pts, 5, 'fonte', T=base3((x-2.5, AY, AZ+52), UY, UX), dos=True)
anime(L.fin(), I, (-340, AY, AZ+52), (1, 0, 0), 'tourne', -.75, nom='came')
L = Lot('Tringles'); L.cyl((-340, AY, 176), (-340, AY, 1666), 1.6, 'acier', 5); L.rev([(5, 0), (5, 3)], (-340, AY, 168), UY, 'laiton', 10); L.boite(-343, -337, AY-2.5, AY+2.5, 170, 184, 'bronze')
L.cyl((-340, AY, 1666), (-354, TY-60, 1806), 1.4, 'acier', 5)
anime(L.fin(), I, (-340, AY, 176), (0, 0, 1), 'glisse', .75, 6, nom='tringle_lanterne')
L = Lot('Guides_tringle')
for z in ZS[1:-1]: y = TY+pied(z)[1]; L.boite(-343.5, -336.5, AY-3.5, AY+3.5, z+14, z+20, 'bronze'); L.barreau((-340, AY+3, z+17), (-340, y, z+2), 3, 3, F_)
machines._palier(L, (-280, AY, AZ+52), UX, 3, 0); L.boite(-288, -272, AY+3, AY+30, AZ+40, AZ+47, F_)
L.boite(-288, -272, AY+22, AY+30, 0, AZ+47, F_)
L.fin()

# ================================================================ 5. la machine au pied de la tour (Capillaire, 0,3 kW)
P0_ = pan((0, 0, 0))
mv = machine_a_volant(P0_, -322, 0, r=35, y=46, course=15, tours=.75, cote=-1, axe_z=AZ, detail=1)
# jante de laiton et rayons rouges rapportés : le volant se lit depuis le milieu de la rue
L = Lot('Volant_jante'); o_ = V3((-322, 46, AZ)); L.rev([(33, -2), (37.5, -2), (37.5, 3), (33, 3)], o_+V3((0, -12, 0)), -UY, 'laiton', 28, False)
for a in range(6): t = a*pi/3+.2; L.barreau(o_+V3((7*math.cos(t), -12, 7*math.sin(t))), o_+V3((34*math.cos(t), -12, 34*math.sin(t))), 4.6, 2.4, 'peinture_rouge', UY)
L.boite(-330, -314, 31, 35, AZ-32, AZ-23, 'acier'); L.fin(mv['pivot'])
# arbre moteur prolongé jusqu'au couple conique
L = Lot('Arbre_moteur'); L.cyl((-322, 76, AZ), (-322, 99, AZ), 3, 'acier_poli', 10); L.fin(mv['pivot'])
def conique(nom, sommet, axe, tours):
    """roue conique 14 dents : sommet du cône commun en sommet, le corps s'en écarte selon axe"""
    d = V3(axe); A = repere(V3(sommet)+d*11, -d); L = Lot(nom)
    L.rev([(11.5, -2), (11.5, 1), (7.5, 5), (3, 6)], V3(sommet)+d*12.5, -d, 'laiton_mat', 14)
    for i in range(14):
        t = 2*pi*i/14; u = A.to_3x3()@V3((math.cos(t), math.sin(t), 0))
        L.barreau(V3(sommet)+d*12+u*12.4, V3(sommet)+d*7+u*7.6, 2.6, 2.4, 'laiton', u)
    L.rev([(4, -5), (4, 3)], V3(sommet)+d*13, -d, F_, 10); L.cyl(V3(sommet)+d*6, V3(sommet)+d*19, 1.8, 'acier', 6)
    anime(L.fin(), I, sommet, axe, 'tourne', tours, nom=nom)
conique('Conique_moteur', (-322, AY+2, AZ), (0, -1, 0), .75)
conique('Conique_arbre', (-322, AY+2, AZ), (1, 0, 0), -.75)
L = Lot('Cage_conique'); machines._palier(L, (-322, 84, AZ), UY, 3.4, 0); L.boite(-332, -312, 74, 94, 0, 90, 'fonte'); L.boite(-346, -330, 100, 125, 0, 88, 'fonte'); machines._palier(L, (-298, AY, AZ), UX, 3, 0); L.boite(-306, -290, 100, 114, 0, 94, 'fonte'); L.fin()
# arrivée du Capillaire : du sol, vanne d'isolement, soupape, manomètre, purge, jusqu'au tiroir
ad = mv['admission']
L = Lot('Capillaire')
L.tube(coudes([(-443, -14, -4), (-443, -14, ad.z+34), (ad.x, -14, ad.z+34), (ad.x, ad.y, ad.z+34), (ad.x, ad.y, ad.z-4)], 9), 4.6, 'cuivre', 9, bouts=True)
for z in (14, 150): machines._bride(L, (-443, -14, z), UZ, 4.6)
machines._vanne(L, (-443, -14, 118), UZ, -UY, 4.6, 12)
machines._manometre(L, (-410, -22, ad.z+52), -UY, 9); L.cyl((-410, -16, ad.z+34), (-410, -16, ad.z+46), 1.4, 'cuivre', 6)
L.rev([(4, 0), (6, 6), (6, 16), (3, 20)], (-380, -14, ad.z+38), UZ, 'laiton', 10); L.barreau((-380, -14, ad.z+60), (-356, -14, ad.z+56), 2.4, 2.4, 'acier'); L.rev([(5.5, -5), (5.5, 5)], (-356, -14, ad.z+56), UX, F_, 8)
L.tube(coudes([(-443, -14, 40), (-432, -20, 30), (-432, -20, 6)], 5), 1.6, 'cuivre', 6); machines._volant(L, (-432, -22, 26), -UY, 5, 'laiton', 4)
for z in (60, 176): L.boite(-448, -438, -10, 14, z-2, z+2, F_)
L.boite(-448, -440, 8, 12, 0, 200, F_)
L.fin()
vapeur((-432, -20, 5), (0, -1, -.3), .35, .05, .6, 'vapeur', .8)
# échappement : du cylindre au fond des stalles (calorifugé), puis colonne vers les tuyères ; condensat au caniveau
ec = mv['echappement']
L = Lot('Echappement')
L.tube(coudes([(ec.x, ec.y, ec.z-4), (ec.x, ec.y, ec.z+18), (-378, 126, ec.z+18), (-378, 126, 31), (-270, 120, 31), (414, 120, 31)], 14), 7, 'laine_laitier', 9)
for x in list(range(-290, 410, 52)): L.rev([(6.6, -2.5), (7.8, -2.5), (7.8, 2.5), (6.6, 2.5)], (x, 120, 31), UX, 'laiton_mat' if x % 3 == 0 else F_, 9, False)
for z in (60, 100, 150): L.rev([(6.6, -2.5), (8, -2.5), (8, 2.5), (6.6, 2.5)], (-378, 126, z), UZ, F_, 9, False)
L.tube(coudes([(414, 120, 31), (414, 120, 296)], 8), 6, 'fer_noir', 8)          # montée vers le collecteur des tuyères
L.tube(coudes([(414, 120, 296), (414, 120, 340), (396, 40, 380), (396, -46, 500), (380, -46, 532)], 12), 7, 'laine_laitier', 8)
L.tube([(410, -46, 532), (-176, -46, 532)], 6.5, 'fer_noir', 8, bouts=True)
for c in C[1:]: machines._bride(L, (c+20, -46, 532), UX, 6.5)
L.tube(coudes([(414, 120, 50), (428, 90, 26), (428, -18, 20), (428, -18, 4)], 8), 2.4, 'cuivre', 6)
L.fin()
vapeur((428, -20, 3), (0, -.6, .5), .25, .06, .4, 'vapeur', .6)
# godet de suif et burette du graisseur, à portée
L = Lot('Burette'); L.boite(-290, -262, -22, -8, 0, 4, F_); L.rev([(8, 4), (9, 8), (9, 22), (6, 26), (2, 28)], (-276, -15, 0), UZ, 'laiton', 10); L.tube([(-276, -15, 26), (-276, -18, 36), (-266, -22, 40)], 1, 'laiton', 5); L.fin()
L = Lot('Lampe_pied'); L.cyl((-290, 16, 250), (-290, -20, 244), 1.8, F_, 6); L.rev([(4, 0), (18, -12), (18, -14), (3, -2)], (-290, -20, 244), UZ, 'peinture_verte', 12, False); _ampoule(L, (-290, -20, 241), -UZ, 4); L.fin()
lampe((-290, -30, 222), 90, portee=6, ombre=True, groupe='atelier')
plaque_texte(-360, 11.4, 266, 150, 38, [('LANTERNE ROUGE :', 12), ('RESTEZ OÙ VOUS ÊTES', 11)], 'email_blanc', 'encre_rouge')

# ================================================================ 6. derrière : loge du ruban, halle, annexe, séchoir
# loge du veilleur et du ruban, voûtée, au-dessus des stalles
P_ = pan((90, 142, 0))
paroi('Loge_av', P_, -210, 210, 500, 660, 3, patch=3)
for x, d in ((-120, -1), (300, 1)):
    paroi('Loge_flanc', pan((x, 286, 0), (d, 0, 0)), -144, 144, 309, 660, 4+d, patch=2)
L = Lot('Voute')
prof_ = [(-124+424*t, 660+92*math.sin(pi*t)) for t in np.linspace(0, 1, 11)]
prof_ = [(-124, 660)]+[(90-214*math.cos(a), 660+96*math.sin(a)) for a in np.linspace(0, pi, 12)][1:-1]+[(304, 660)]
L.prisme([(x, z) for x, z in prof_][::1], 6, N, T=base3((0, 142, 0), UX, -UY), dos=True)
for i, ((xa, za), (xb, zb)) in enumerate(zip(prof_, prof_[1:])):
    L.add((N, 'zinc', N, T_)[i % 4], [(xa, 134, za), (xb, 134, zb), (xb, 430, zb), (xa, 430, za)], [(0, 1, 2, 3)])
for y in (136, 210, 284, 358, 426): L.tube([(x, y, z+2) for x, z in prof_], 2.6, F_, 4)
L.couture((-112, 134.5, 668), (292, 134.5, 668), 18, 2, F_)
L.boite(-124, 304, 140, 430, 309, 312, F_); L.col(-124, 304, 142, 430, 300, 740)
L.fin()
for x in (-30, 210):
    L = Lot('Oeil'); L.rev([(30, -3), (30, 5), (24, 7), (22, 2)], (x, 141, 640), -UY, 'laiton_mat', 16, False); L.rev([(23, 0), (23, 1)], (x, 140, 640), -UY, 'vitre_sale', 16); [L.barreau((x-23*math.cos(a), 137, 640-23*math.sin(a)), (x+23*math.cos(a), 137, 640+23*math.sin(a)), 2, 2, F_, UY) for a in (0, pi/2)]; L.fin()
L = Lot('Oeil_lueur'); L.rev([(22, 0), (22, 1)], (210, 141, 640), -UY, ('lueur', .7), 14); L.fin()

# halle : pignon sur rue au fond (casernement vide : le peloton dort debout), murs de brique à contreforts
HX0, HX1, HY0, HY1, HE, HF = -212., 400., 430., 780., 720., 960.
XM = (HX0+HX1)/2; HC, HL = (HY0+HY1)/2, HY1-HY0
paroi('Halle_av', pan((XM, HY0, 0)), HX0-XM, HX1-XM, 300, HE, 11, patch=5)
def flanc(nom, x, d, z0, graine, allume):
    M_ = pan((x, HC, 0), (d, 0, 0))
    bs = [baie(u, z, l, h, gn) for u, z, l, h, gn in ((-92, 470, 84, 150, 'cintre'), (78, 505, 96, 108, 'arc'), (-60, 130, 70, 92, 'arc')) if z > z0]
    mur(M_, HL, HE-z0, bs, mat=('brique', .7), z=z0, chants='gd', col=False)
    for i, b in enumerate(bs): fenetre(M_, b, (3, 4), allumee=allume[i % 3], graine=graine+i, usure=.45)
    L = Lot('Contreforts_'+nom, M_)
    for u in (-160, -6, 160):
        L.boite(u-17, u+17, -26, 1, z0, z0+(HE-z0)*.55, 'brique'); L.boite(u-13, u+13, -16, 1, z0+(HE-z0)*.55, HE-14, 'brique')
        L.boite(u-20, u+20, -30, 1, z0+(HE-z0)*.55, z0+(HE-z0)*.55+9, 'pierre'); L.boite(u-16, u+16, -20, 1, HE-14, HE, 'pierre')
        L.boulon((u, -16, HE-70), -UY, 9, F_)
    for u0, u1 in ((-143, -23), (11, 143)): L.tube([(u0, -3, HE-70), (u1, -3, HE-70)], 2.2, F_, 5)
    L.fin()
flanc('g', HX0, -1, 300, 13, (.7, 0, 0))
flanc('d', HX1, 1, 0, 17, (0, .8, .3))
L = Lot('Pignons')
for y, s in ((HY0, -1), (HY1, 1)):
    tri = [(HX0, HE), (HX1, HE), (XM, HF)]
    L.prisme(tri, 8, N, T=base3((0, y+(8 if s < 0 else 0), 0), UX, -UY), dos=True)
    for xa, xb in ((HX0, XM), (XM, HX1)):
        za, zb = (HE, HF) if xa == HX0 else (HF, HE)
        L.barreau((xa, y+s*7, za+4), (xb, y+s*7, zb+4), 14, 12, F_, UY)
        L.rivets([V3((xa, y+s*13.4, za+4)).lerp(V3((xb, y+s*13.4, zb+4)), t) for t in np.linspace(.04, .96, 16)], (0, s, 0), 2, 'fonte', True)
for x in (XM-164, XM-54, XM+90, XM+206):
    h = HE+(HF-HE)*(1-abs(x-XM)/(HX1-XM))-14
    L.boite(x-4, x+4, HY0-4, HY0, HE-20, h, F_)
L.bande([(0, HE-16), (12, HE-14), (14, HE-4), (0, HE)], HX0, HX1, 'fonte', y=HY0)
L.col(HX0, HX1, HY0, HY1, 0, HE)
L.fin()

# travée des ateliers de tampons : plus basse, deux sheds vitrés au nord, mur de brique au sud
WX0, WX1, WY0, WY1, WE = -212., 436., 780., 1076., 500.
Md = pan((WX1, (WY0+WY1)/2, 0), (1, 0, 0))
bs = [baie(u, 120, 76, 170, 'cintre') for u in (-88, 28)]
mur(Md, WY1-WY0, WE, bs, mat=('brique', .8), chants='gd', col=False)
for i, b in enumerate(bs): fenetre(Md, b, (3, 5), allumee=.5*i, graine=31+i, usure=.5)
paroi('Atelier_ar', pan(((WX0+WX1)/2, WY1, 0), (0, 1, 0)), -324, 324, 0, WE, 37, patch=3, riv=60, pas=110)
mur(pan((WX0, (WY0+WY1)/2, 0), (-1, 0, 0)), WY1-WY0, WE, [], mat=('brique', .6), chants='', col=False)
L = Lot('Sheds')
for k in range(2):
    y0 = WY0+k*148; y1 = y0+148
    L.add('zinc' if k else T_, [(WX0-6, y0, WE), (WX1+8, y0, WE), (WX1+8, y1, WE+118), (WX0-6, y1, WE+118)], [(0, 1, 2, 3), (3, 2, 1, 0)])
    L.add('vitre_sale', [(WX0, y1-.6, WE), (WX1, y1-.6, WE), (WX1, y1-.6, WE+114), (WX0, y1-.6, WE+114)], [(0, 1, 2, 3), (3, 2, 1, 0)])
    for x in np.linspace(WX0, WX1, 9): L.barreau((x, y1, WE), (x, y1, WE+118), 6, 6, F_, UY); L.barreau((x, y0, WE+2), (x, y1, WE+120), 5, 5, F_)
    L.boite(WX0-8, WX1+10, y1-5, y1+5, WE+114, WE+124, F_)
    for x in (WX0, WX1): L.add(N, [(x, y0, WE), (x, y1, WE), (x, y1, WE+118)], [(0, 1, 2), (2, 1, 0)])
L.boite(WX0, WX1, WY0, WY1, WE-6, WE, 'bitume')
L.col(WX0, WX1, WY0, WY1, 0, WE); L.fin()
L = Lot('Sheds_lueur'); L.boite(WX0+180, WX0+262, WY0+148-2, WY0+148-1.4, WE+22, WE+96, ('lueur', .5)); L.fin()

# remise du fourgon : voûte de zinc basse, au fond à gauche, porte sur le flanc
RX0, RX1, RY0, RY1 = -444., 130., 1076., 1410.
Mf = pan((RX0, (RY0+RY1)/2, 0), (-1, 0, 0))
pf = baie_porte(10, 'P4', 'arc', fleche=30)
mur(Mf, RY1-RY0, 372, [pf], mat=('brique', .65), chants='', col=False); porte(Mf, pf, 'fermee', 'peinture_noire', matricule='F-92', graine=8, fond=True)
paroi('Remise_av', pan(((RX0-212)/2, RY0, 0)), -116, 116, 0, 372, 41, patch=3)
paroi('Remise_ar', pan(((RX0+RX1)/2, RY1, 0), (0, 1, 0)), -287, 287, 0, 372, 43, patch=2, riv=60, pas=110)
L = Lot('Remise_voute')
ym = (RY0+RY1)/2; hw = (RY1-RY0)/2
arc_ = [(ym-hw*math.cos(a), 370+105*math.sin(a)) for a in np.linspace(0, pi, 11)]
for i, ((ya, za), (yb, zb)) in enumerate(zip(arc_, arc_[1:])):
    L.add(('zinc', T_, 'zinc', R_, 'zinc')[i % 5], [(RX0-12, ya, za), (RX1, ya, za), (RX1, yb, zb), (RX0-12, yb, zb)], [(0, 1, 2, 3), (3, 2, 1, 0)])
for x in (RX0-12, RX0+130, RX0+270, RX0+420): L.tube([(x, y, z+2) for y, z in arc_], 3.4, F_, 4)
L.prisme(arc_[::-1], 8, N, T=base3((RX0+2, 0, 0), UY, UX), dos=True)
L.col(RX0, RX1, RY0, RY1, 0, 372); L.fin()
ang_t = math.degrees(math.atan2(HF-HE, HX1-XM))
pan_zinc(pan((HX0-14, HC, 0), (-1, 0, 0)), HL+16, HX1-XM+14, ang_t, z=HE-10, graine=1, usure=.15, pas=78, col=False, debord=10)
pan_zinc(pan((HX1+10, HC, 0), (1, 0, 0)), HL+16, HX1-XM+10, ang_t, z=HE-7, graine=2, usure=.25, pas=78, col=False, debord=6)
# compteur d'entrées à tambours sur le pignon, son câble vient de la galerie
horloge_tambours(pan((XM, HY0-6, 0)), 0, 800, valeur=2638, rangs=4, r=30, l=28, tours=.02, puissance=45)
L = Lot('Cable_compteur'); L.tube(coudes([(XM+70, HY0-8, 770), (XM+110, HY0-8, 720), (XM+110, HY0-8, 690), (270, 420, 690), (270, 300, 750)], 14), 2.2, F_, 5)
L.tube(coudes([(XM+96, HY0-6, 770), (XM+150, HY0-6, 730), (XM+150, HY0-6, 320)], 12), 5, 'cuivre', 7)
for z in (360, 480, 600, 700): L.boite(XM+143, XM+157, HY0-10, HY0, z-2.5, z+2.5, F_)
L.fin()
plaque_texte(XM, HY0-.2, 732, 150, 26, [('ENTRÉES À LA TOUR', 11)], 'laiton_mat')
# cloche sur son chevalet, au faîte avant : sonnée par le seuil
L = Lot('Campanile')
CX, CY = XM, HY0+40
for s in (-1, 1): L.barreau((CX+s*46, CY, HF-44), (CX+s*26, CY, HF+106), 8, 8, F_, UY); L.boite(CX+s*46-9, CX+s*46+9, CY-9, CY+9, HF-52, HF-40, F_)
L.boite(CX-36, CX+36, CY-6, CY+6, HF+104, HF+116, F_)
L.rev([(33, 0), (34, 5), (27, 12), (21, 36), (18, 50), (9, 58), (4, 60)], (CX, CY, HF+36), UZ, 'bronze', 16, False); L.rev([(6, 0), (6, 9)], (CX, CY, HF+32), UZ, F_, 8); L.cyl((CX, CY, HF+96), (CX, CY, HF+106), 4, F_, 6)
L.rev([(40, 113), (6, 146), (2, 164)], (CX, CY, HF), UZ, 'zinc', 4)
L.fin()
L = Lot('Fil_cloche'); L.tube([(-207, -12, 588), (-160, 120, 720), (CX-52, CY-6, HF+70), (CX-14, CY, HF+70)], .9, 'acier', 4); L.rev([(8, -2), (8, 2)], (-207, -12, 590), UX, 'bronze', 10); L.boite(-212, -202, -14, -10, 505, 590, F_); L.fin()

# annexe gauche : réserve du graisseur en brique, appentis de zinc, citerne et treuil
AX0, AX1, AY0, AY1 = -444., -212., 176., 1000.
L = Lot('Annexe_murs'); L.col(AX0, AX1, AY0, AY1, 0, 470); L.fin()
Mg_ = pan((AX0, (AY0+AY1)/2, 0), (-1, 0, 0))
pt = baie_porte(250, 'P2'); b1 = baie(-60, 140, 110, 130, 'arc', fleche=20); b2 = baie(-270, 250, 70, 90, 'cintre')
mur(Mg_, AY1-AY0, 430, [pt, b1, b2], mat=('brique', .6), chants='', col=False)
porte(Mg_, pt, 'fermee', 'peinture_noire', matricule='H-92', graine=4, fond=True)
fenetre(Mg_, b1, (3, 3), allumee=.5, graine=6, usure=.4); fenetre(Mg_, b2, (2, 3), allumee=0, graine=7, usure=.5)
soubassement(Mg_, AY1-AY0, 60, 5, 'pierre', baies=[pt], onglets='')
for y in (-400, -170, 180, 396):
    L = Lot('Pilastre', Mg_); L.boite(y-14, y+14, -12, 1, 0, 430, 'brique'); L.boite(y-18, y+18, -15, 1, 404, 430, 'pierre'); L.boulon((y, -12, 300), -UY, 7, F_); L.fin()
Ma = pan((-328, AY0, 0))
ja = baie(0, 320, 90, 90, 'rond')
mur(Ma, 232, 430, [ja], mat=('brique', .7), chants='g', col=False)
fenetre(Ma, ja, (2, 2), allumee=.9, graine=9)
mur(pan((-328, AY1, 0), (0, 1, 0)), 232, 430, [], mat=('brique', .5), chants='gd', col=False)
pan_zinc(pan((AX0-6, (AY0+AY1)/2, 0), (-1, 0, 0)), AY1-AY0+18, 240, 16., z=428, graine=5, usure=.2, pas=70, col=False, debord=8)
reservoir((-336, 640, 496), 270, 66, 90, lacet=90, mat=T_, graine=4)
L = Lot('Treuil')
for s in (-1, 1): L.boite(-420, -360, 300+s*34-5, 300+s*34+5, 440, 560, F_)
L.rev([(24, -28), (24, 28)], (-390, 300, 548), UY, 'fonte', 14); L.rev([(36, -31), (36, -27)], (-390, 300, 548), UY, F_, 14); L.rev([(36, 27), (36, 31)], (-390, 300, 548), UY, F_, 14)
L.tube([(-390+25*math.cos(.2*k), 275+.9*k, 548+25*math.sin(.2*k)) for k in range(0, 56)], 1.6, 'acier', 4)
L.barreau((-390, 345, 548), (-390, 345, 512), 5, 3, 'acier', UY); L.cyl((-390, 345, 512), (-390, 368, 512), 2.4, 'laiton', 8)
L.barreau((-380, 300, 470), (-448, 300, 700), 9, 9, F_, UY); L.barreau((-448, 300, 700), (-372, 300, 560), 3, 3, F_, UY)
L.rev([(12, -4), (12, 4)], (-437, 300, 694), UY, 'bronze', 12)
L.tube([(-390, 300, 573), (-437, 300, 707), (-449, 300, 694), (-449, 300, 372)], 1.2, 'acier', 4)
L.tube([(-449, 300, 372), (-449, 300, 362), (-446, 300, 352), (-443, 300, 362)], 2.4, 'laiton', 5)
L.boite(-449, -440, 282, 318, 312, 346, R_)
L.fin()

# séchoir à volets, au fond à droite
SX0, SX1, SY0, SY1 = 130., 440., 1076., 1410.
SXM, SYM = (SX0+SX1)/2, (SY0+SY1)/2
for Ms, l in ((pan((SXM, SY0, 0)), SX1-SX0), (pan((SX1, SYM, 0), (1, 0, 0)), SY1-SY0), (pan((SXM, SY1, 0), (0, 1, 0)), SX1-SX0), (pan((SX0, SYM, 0), (-1, 0, 0)), SY1-SY0)):
    paroi('Sechoir', Ms, -l/2, l/2, 0, 880, int(l), pas=104, riv=52, patch=3)
    L = Lot('Volets_sechoir', Ms)
    L.boite(-l/2, l/2, 30, 34, 880, 1150, 'encre')
    for u in (-l/2+6, 0, l/2-6): L.boite(u-6, u+6, -5, 30, 880, 1150, F_)
    for k in range(9):
        z = 894+k*28
        for a, b in ((-l/2+12, -6), (6, l/2-12)):
            tlt = 0 if (k+int(a)) % 5 else 7
            L.add(R_ if (k*3+int(a)) % 7 == 0 else 'zinc', [(a, -14, z), (b, -14, z-tlt), (b, 10, z+20-tlt), (a, 10, z+20)], [(0, 1, 2, 3), (3, 2, 1, 0)])
    L.boite(-l/2-8, l/2+8, -18, 8, 1150, 1166, F_); L.boite(-l/2-4, l/2+4, -8, 2, 868, 884, 'fonte')
    L.fin()
# le séchoir est une charpente : tirants à croix, ceintures de fonte, hublots de chauffe et ventilateur d'extraction
for Ms, l in ((pan((SXM, SY0, 0)), SX1-SX0), (pan((SX1, SYM, 0), (1, 0, 0)), SY1-SY0), (pan((SXM, SY1, 0), (0, 1, 0)), SX1-SX0), (pan((SX0, SYM, 0), (-1, 0, 0)), SY1-SY0)):
    L = Lot('Charpente_sechoir', Ms); a_ = l/2-7
    for u in (-a_, a_): L.boite(u-9, u+9, -9, 1, 0, 880, F_)
    for z0 in (0, 220, 440, 660):
        L.boite(-a_, a_, -8, 1, z0+212, z0+226, 'fonte')
        if z0 >= 220: L.barreau((-a_, -5, z0+4), (a_, -5, z0+214), 6, 3, F_, UY); L.barreau((a_, -6.5, z0+4), (-a_, -6.5, z0+214), 6, 3, F_, UY); L.boulon((0, -8, z0+109), -UY, 8, 'fonte')
        L.rivets([(u, -9, z0+219) for u in (-a_, a_)], (0, -1, 0), 3, 'acier', True)
    L.fin()
    L = Lot('Hublot_sechoir', Ms); o = V3((-l*.22, -3, 790))
    L.rev([(30, -5), (30, 5), (23, 8), (22, 2)], o, -UY, 'laiton_mat', 16, False); L.rev([(23, -2), (23, 1)], o, -UY, ('lueur', .5), 16)
    for t in (0, pi/2): L.barreau(o+V3((-23*math.cos(t), -3, -23*math.sin(t))), o+V3((23*math.cos(t), -3, 23*math.sin(t))), 2.4, 2, F_, UY)
    L.fin()
Mv = pan((SXM, SY0, 0)); L = Lot('Cage_ventilateur', Mv); o = V3((55, -10, 770))
L.rev([(62, -10), (62, 8), (54, 10), (54, -10)], o, -UY, 'fonte', 24, False); L.boite(47, 63, -12, 1, 700, 712, F_)
for t in (0, pi/3, 2*pi/3): L.barreau(o+V3((-58*math.cos(t), -11, -58*math.sin(t))), o+V3((58*math.cos(t), -11, 58*math.sin(t))), 3, 3, F_, UY)
L.cyl(o+V3((0, 11, 0)), o+V3((0, -12, 0)), 5, 'acier', 8); L.fin()
L = Lot('Helice', Mv)
for k in range(5): t = 2*pi*k/5; L.barreau(o, o+V3((50*math.cos(t), 0, 50*math.sin(t))), 22, 3, 'zinc', UY)
L.rev([(12, -4), (10, 7)], o, -UY, 'laiton', 12)
anime(L.fin(), Mv, o, (0, -1, 0), 'tourne', .6, nom='ventilateur')

L = Lot('Toit_sechoir')
q = [(SX0-18, SY0-18, 1166), (SX1+10, SY0-18, 1166), (SX1+10, SY1+10, 1166), (SX0-18, SY1+10, 1166), (SXM, SYM, 1300)]
L.add('zinc', q, [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)])
for i in range(4): L.tube([V3(q[i])+UZ*3, V3(q[4])+UZ*3], 4, F_, 5)
L.rev([(30, 0), (30, 40), (44, 46), (8, 78), (3, 100)], (SXM, SYM, 1280), UZ, 'cuivre', 12)
L.col(SX0, SX1, SY0, SY1, 0, 1150)
L.fin()
# conduit de chauffe du séchoir : de la travée basse, par-dessus les sheds
L = Lot('Gaine_sechoir'); L.tube(coudes([(SXM-40, WY0+90, WE+40), (SXM-40, WY0+90, WE+190), (SXM-40, SY0-26, WE+190), (SXM-40, SY0-26, 820), (SXM-40, SY0, 820)], 26), 17, T_, 10)
for y in (WY0+150, WY0+230): L.rev([(16, -4), (19, -4), (19, 4), (16, 4)], (SXM-40, y, WE+190), UY, F_, 10, False); L.boite(SXM-44, SXM-36, y-3, y+3, WE+40, WE+174, F_)
for z in (760,): L.rev([(16, -4), (19, -4), (19, 4), (16, 4)], (SXM-40, SY0-26, z), UZ, F_, 10, False)
L.fin()
vapeur((SXM, SYM, 1384), (0, 0, 1), .5, .25, .7, 'vapeur', .25)

# entre les stalles et la halle : passage de service du graisseur, sous la loge, fermé sur le flanc sud
Ms = pan((436, 286, 0), (1, 0, 0))
sp = baie(52, 36, 96, 54, 'arc', fleche=14, nu=True); pg = baie(-66, 172, 70, 90, 'cintre')
mur(Ms, 292, 306, [sp, pg], mat=('brique', .75), chants='gd', col=True)
soupirail(Ms, sp, lueur=.5, graine=5, vapeur_=False); fenetre(Ms, pg, (2, 3), allumee=.5, graine=23, usure=.5)
pan_zinc(pan((440, 286, 0), (1, 0, 0)), 296, 48, 28., z=302, graine=9, usure=.3, pas=60, col=False, debord=6)
L = Lot('Passage_toit'); L.boite(402, 438, 140, 432, 298, 306, F_); L.fin()

# ================================================================ 7. usure et gestes
L = Lot('Usure')
for i, c in enumerate(C):
    # coulures d'huile à la sortie des manchons, traces de pieds polies au seuil
    for s in (-1, 1):
        x = c+s*47.3
        for k in range(3): L.boite(x-.3, x+.3, SY-4+k*3.2, SY-2.4+k*3.2, AZ-10-rng.uniform(14, 62), AZ-9, 'encre')
    for u in (-12, 12): L.boite(c+u-6, c+u+6, -58+rng.uniform(-5, 5), -36, 1.4 if i != 2 else 2.2, 2.0 if i != 2 else 2.8, 'acier_poli')
# suie au-dessus des fentes et sous les tuyères
for c in C: L.boite(c-31-7, c-31+7, -4.5, -4.3, 288, 300, 'encre')
L.fin()
# brasero de réparation rangé, pompe à bras : quand le Capillaire est coupé
L = Lot('Brasero'); bx, by = -254, -70
for a in range(3): t = a*2*pi/3; L.barreau((bx+12*math.cos(t), by+12*math.sin(t), 0), (bx+8*math.cos(t), by+8*math.sin(t), 34), 3, 3, F_)
L.rev([(9, 30), (13, 34), (14, 52), (12.5, 53)], (bx, by, 0), UZ, R_, 10, False); L.rev([(13.6, 44), (13.6, 45)], (bx, by, 0), UZ, 'cendre', 10); L.rev([(14.8, 50), (14.8, 54)], (bx, by, 0), UZ, F_, 10, False)
L.col(bx-13, bx+13, by-13, by+13, 0, 54); L.fin()
chasse_roue((-432, -70, 0))
affiche(P0_, -168, 330, 'aff_quarante', 52, graine=5, y=GY+2)

# manœuvre : le monde déborde sur le flanc de la halle (conduites et échelle)
faisceau(pan((HX0, HC, 0), (-1, 0, 0)), 300, 560, rayons=(12., 6., 6.), lyres=(30.,), volants=(-80.,), graine=3)

exporter(dict(titre='Poste de la Haie', resume="poste d'Ordre : six stalles couplées à un arbre, galerie blindée, tour-lanterne qui compte la tour tiède", fiche='docs/ville/interieurs/poste-de-la-haie.md'), taille=(900, 1500, 1950), tolerer=('Texte',))
