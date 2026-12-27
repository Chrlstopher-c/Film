"""Ernestine la Goutte, bras de forge de série V, 1,9 t, pendue au plafond (SOC-FACT-SYND-06, BES-BRAS-FORGE).
Parti de forme
  Silhouette : un grand V de minium sous un disque denté, les tenailles noires relevées devant, une boucle de flexible qui pend sous le coude.
  Masses : platine et couronne en haut (la plus large), épaule à deux flasques et deux vérins, bras épais, avant-bras plus sec, tête-poignet à lentille.
  Asymétrie : pignon et moteur à l'arrière droit, multiplicateur à l'arrière gauche, barillet d'un seul côté, train de laiton de l'autre, flexible à droite seul.
  Énergie : Veine 10 bar -> détendeur -> cylindre vapeur 253 mm -> piston d'huile 80 mm -> joint tournant -> vérins et moteur d'azimut ; retour des condensats, purge.
  Geste : elle frappe la langue de sa platine, attend trois secondes, frappe encore.
  Travail : elle décroche la bride ratée de sa broche, la présente à la cisaille, la raccroche (prise et dépose à l'écran).
Entretien : graisseurs aux axes, clé carrée de 9 mm au barillet, clés de rechange au flanc de la platine. Origine à la platine (z = 0 au plafond)."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
demarrer('ernestine_la_goutte', 'creature', tol=.14)
rad, deg = math.radians, math.degrees
rng = np.random.default_rng(58)
import meca; _pl = meca.plaque       # dentures : arête vive (le chanfrein ne se voit pas à l'échelle du jeu)
meca.plaque = lambda nom, c, ep, Mx, mat, b=.05: _pl(nom, c, ep, Mx, mat, 0. if 'Couronne' in nom or 'Pignon' in nom or 'Distribution' in nom or 'Roue' in nom else b)
def couronne_vis(Mx, R0, n, r, z=0., mat='acier'):
    nn = Mx.to_3x3()@UZ
    for t in np.arange(n)*2*math.pi/n+.2: p = Mx@V3((R0*math.cos(t), R0*math.sin(t), z)); tour('Tete', [(r*1.25, -.3), (r*1.2, r*.9), (0, r*1.05)], repere(p, nn, t), mat, 6)
def manometre(Mx, r, maxi, rouge, val, anime=None):
    tour('Boitier_mano', [(0, -.6), (r*1.1, -.6), (r*1.1, r*.42), (r*1.18, r*.5), (r*1.1, r*.62), (r*.93, r*.6), (r*.93, r*.3)], Mx, 'laiton', 18); z = r*.36; tour('Email_mano', [(r*.98, z), (0, z)], Mx, 'email_blanc', 14); tour('Verre_mano', [(r*.97, r*.5), (r*.55, r*.62), (0, r*.66)], Mx, 'verre', 12)
    an = lambda v: rad(225-270*v/maxi); L = {False: [], True: []}
    for k in range(11):
        v = maxi*k/10; c, s_ = math.cos(an(v)), math.sin(an(v)); w = r*.03; L[v > rouge] += [(r*.64*c-w*s_, r*.64*s_+w*c, z-.03), (r*.64*c+w*s_, r*.64*s_-w*c, z-.03), (r*.87*c+w*s_, r*.87*s_-w*c, z+.14), (r*.87*c-w*s_, r*.87*s_+w*c, z+.14)]
    for k, q in L.items():
        if q: maillage('Graduation', np.array(q), np.arange(len(q)).reshape(-1, 4), 'encre_rouge' if k else 'encre').matrix_world = Mx
    o = maillage('Aiguille', [(-.25*r, -.05*r, -.1), (.74*r, 0, 0), (-.25*r, .05*r, -.1), (0, 0, -.5)], [(0, 1, 2), (0, 3, 1), (2, 1, 3)], 'encre'); o.matrix_world = Mx@Matrix.Rotation(an(val), 4, 'Z')@Matrix.Translation((0, 0, z+.35))
    if anime: oscillant(o, *anime)
U = lambda a: V3((0, -math.cos(rad(a)), math.sin(rad(a))))          # le long du membre (angle depuis l'avant horizontal)
Wn = lambda a: V3((0, math.sin(rad(a)), math.cos(rad(a))))          # au-dessus du membre
ZS, L1, L2 = -62., 160., 140.
S = V3((0, 0, ZS)); R0 = dict(a1=-68., a2=8., a3=-32.)
E = S+U(R0['a1'])*L1; Wp = E+U(R0['a2'])*L2; a1, a2, a3 = R0['a1'], R0['a2'], R0['a3']

def local(o, a, u=0., w=0., x=0.): return o+U(a)*u+Wn(a)*w+UX*x
def rm(o, a, u=0., w=0., x=0.): return base3(local(o, a, u, w, x), U(a), -UX)      # plan (u, w) du membre, épaisseur en travers
def huile(o, q=.8, s=.6): o['huile'] = q; o['suie'] = s; return o
def boulon(p, n, r=1.1, mat='acier'): return tour('Boulon', [(r*1.35, -.4), (r*1.35, r*.3), (r*1.05, r*.35), (r*.95, r*1.15), (0, r*1.2)], repere(p, n, (p[0]*7+p[2]*13) % 1.5), mat, 6)
def clous(P, n, r=.9, mat='acier'):
    V, T = [], []
    for p in P:
        Q = repere(p, n); b = len(V); V += [Q@V3((r*q*math.cos(t), r*q*math.sin(t), h)) for q, h in ((1.05, -.2), (.7, r*.55)) for t in np.arange(6)*1.0472]; T += [[b+i, b+(i+1) % 6, b+6+(i+1) % 6, b+6+i] for i in range(6)]+[[b+6+i for i in range(6)]]
    return maillage('Rivets', V, T, mat, lisse=70.)
def rang(a, b, k, n, r=.9, mat='acier'): a, b = V3(a), V3(b); return clous([a.lerp(b, t) for t in np.linspace(0, 1, k)], V3(n), r, mat)
def tube(pts, r, mat, coude=0., n=8): return tuyau('Tube', coudes(pts, coude) if coude else [V3(p) for p in pts], r, mat, lisse=not coude, n=n)
def raccord(p, d, r, mat='laiton'): return tour('Raccord', [(r*1.2, -r), (r*1.65, -r*.8), (r*1.65, r*.6), (r*1.15, r*.9), (r*1.15, r*1.5)], repere(p, d), mat, 6)
def axe_travers(p, r, L, mat='fer_noir', n=6):
    """axe de travers : manchon, bagues de bronze, chapeaux boulonnés, graisseur"""
    p = V3(p); h = L/2; tour('Manchon', [(r*.75, -h), (r*.75, h)], repere(p, UX), mat, 14)
    for s in (1, -1):
        F = repere(p+UX*s*h, UX*s); tour('Bague', [(r*1.1, -1.6), (r*1.1, .2), (r*.9, .9), (r*.6, .9)], F, 'bronze', 20); tour('Chapeau', [(r*.7, .3), (r*.7, 1.6), (r*.55, 2.2), (0, 2.3)], F, 'acier', 16); couronne_vis(F, r*.86, n, max(.55, r*.09), .9)
    graisseur(p+UX*(h+2.2), UX, max(.5, r*.09))

# ====================== 1. PLATINE (fixe) : fonte 900 x 900 x 80, huit boulons de 36
plaque('Platine', [rectangle(90, 90, 7)], 8, Matrix.Translation((0, 0, -4)), 'fonte', .7)
for x, y in ((-39, -39), (39, -39), (39, 39), (-39, 39), (0, -40), (40, 0), (0, 40), (-40, 0)):
    tour('Rondelle_36', [(4.4, -.2), (4.4, .8), (3.8, 1.0)], repere((x, y, -8), -UZ), 'fer_noir', 14); boulon((x, y, -8.9), -UZ, 2.9, 'acier' if (x, y) != (39, -39) else 'laiton_mat')
for s in (1, -1): boite('Nervure_bord', (s*43.6, 0, -8.8), (2.2, 76, 2.4), 'fonte', .4); boite('Nervure_bord', (0, 43.6*s, -8.8), (76, 2.2, 2.4), 'fonte', .4)
# broche centrale et chemin de roulement fixes
tour('Broche', [(9, -7.6), (13, -8.5), (13, -12), (8, -13), (8, -27), (10, -28), (10, -30), (0, -30)], Matrix.Identity(4), 'acier', 20)
tour('Chemin', [(31, -7.8), (36, -7.8), (36, -13.4), (31, -13.4), (31, -7.8)], Matrix.Identity(4), 'acier_poli', 40)
couronne_vis(repere((0, 0, -13.4), -UZ), 34, 10, .8, 0)

# le premier écrou, gardé dans un creux de la platine
XN = -27.
plaque('Creux', [rectangle(17, 11, 1.5), rectangle(11.5, 6.6, 1.2)], 4.4, base3((XN, -46.6, -4.6), UX, -UY), 'fonte', .5)
boite('Fond_creux', (XN, -45.0, -4.6), (12, .5, 7), 'trou', .05)
tour('Premier_ecrou', [(1.2, -.9), (2.5, -.9), (2.9, -.5), (2.9, .5), (2.5, .9), (1.2, .9), (1.2, -.9)], repere((XN-.6, -47.0, -5.0), (.15, -1, .1)), 'acier_poli', 6)
[vis((XN+x, -48.8, -4.6+z), -UY, .6, 'laiton') for x in (-7, 7) for z in (-4, 4)]

# plaque de matricule et clés de rechange au flanc
plaque_id((17, -45.2, -4.2), -UY, [('SERIE V  No 0291', 2.1), ('VEINE 10 BAR', 1.5)], 30, 7.2)
for k, z in enumerate((-3.6, )):
    for j, y in enumerate((-22, -11, 1)):
        boite('Gache_cle', (-46.2, y, -5.2), (2.8, 3.4, 3), 'fer_noir', .3)
        if j != 1:
            barre('Cle_tige', (-47, y, -5), (-47, y, -20.5-j), .55, 'acier'); barre('Cle_T', (-47, y-4.5, -5.4), (-47, y+4.5, -5.4), .75, 'fer_noir' if j else 'acier'); boite('Cle_carre', (-47, y, -21.4-j), (1.2, 1.2, 2.4), 'acier_poli', .15)

# ====================== 2. MOTEUR D'AZIMUT et couronne (112 / 14 au module 8 : entraxe 504 mm)
MC = Matrix.Translation((0, 0, -15.6)); MP, ph = engrener(MC, .8, 112, 14, rad(45), 0.)
pc = MP.translation.copy()
pig = pivot('pignon', pc, None)
with pris(pig):
    roue('Pignon_azimut', .8, 14, 5.6, MP@Matrix.Rotation(ph, 4, 'Z'), 'acier', trou=1.7)
    barre('Arbre_pignon', pc+UZ*6, pc-UZ*8, 1.8, 'acier_poli', n=10); boite('Clavette', (pc.x+1.6, pc.y, pc.z), (1.2, 1, 6.4), 'laiton', .1)
tour('Palier_haut', [(3.4, 0), (5, .5), (5, 2.6), (2, 2.8)], repere((pc.x, pc.y, -10.4), UZ), 'bronze', 14)
tour('Moteur_huile', [(2.4, 0), (5.5, 0), (6.5, 1), (6.5, 3), (8.6, 3.2), (8.6, 5), (7.4, 5.4), (7.4, 13), (8.6, 13.4), (8.6, 15.4), (5, 16.5), (3, 19), (0, 19)], repere((pc.x, pc.y, -19.5), -UZ), 'fonte', 22)
tour('Ceinture_moteur', [(7.5, -1.6), (8, -1.4), (8, 1.4), (7.5, 1.6)], repere((pc.x, pc.y, -28.5), UZ), 'laiton', 22)
couronne_vis(repere((pc.x, pc.y, -22.4), UZ), 7.2, 6, .7, 0); couronne_vis(repere((pc.x, pc.y, -34.8), -UZ), 7, 6, .7, 0)
for s in (1, -1): plaque('Etrier_moteur', [[(-1, 0), (5, 0), (5, -25), (2, -30), (-1, -30)]], 1.4, base3((pc.x+s*7.6-2*s, pc.y+5.4*(1), -7.6), UX*s, -UY*s), 'fer_noir', .2)
boite('Bride_etrier', (pc.x, pc.y+6.6, -28.5), (16, 2, 5), 'fer_noir', .3)

# ====================== 3. MULTIPLICATEUR 10:1 pendu à l'arrière, Veine et retour
YM, ZM = 59., -31.
FM = repere((-30, YM, ZM), UX)
tour('Cylindre_vapeur', arrondir([(0, 0), (10, 0), (14.6, 2), (14.6, 5.5), (12.6, 6), (12.6, 29), (14.6, 29.5), (14.6, 33), (9, 35), (3.6, 35.5), (3.4, 39)], .4), FM, 'fonte', 26)
tour('Enveloppe_laiton', [(12.4, 8), (13.4, 8.3), (13.4, 26.7), (12.4, 27)], FM, 'laiton_mat', 26)
for z in (11, 17.5, 24): tour('Cerclage', [(13.3, z-.8), (14, z-.6), (14, z+.6), (13.3, z+.8)], FM, 'fer_noir', 26)
couronne_vis(repere((-30+33, YM, ZM), UX), 12.6, 8, 1.0, 0); couronne_vis(repere((-30+2, YM, ZM), -UX), 12.6, 8, 1.0, 0)
tour('Cylindre_huile', [(0, 0), (4.6, 0), (6, 1), (6, 3), (5, 3.4), (5, 17), (6.4, 17.4), (6.4, 20.6), (2.4, 22), (0, 22)], repere((34, YM, ZM), -UX), 'laiton', 18)
tige_m = barre('Tige_multiplicateur', (2, YM, ZM), (15, YM, ZM), 2.0, 'acier_poli', n=10); piston(tige_m, 4.0, .9)
cross = boite('Crosse', (0, 0, 0), (7, 7, 3.4), 'acier', .6); cross.matrix_world = repere((8.5, YM, ZM), UX); piston(cross, 4.0, .9)
for dz in (5.4, -5.4): barre('Glissiere', (2, YM, ZM+dz), (16, YM, ZM+dz), .9, 'acier', n=6)
tour('Emmaillotage', [(3, -3), (4.4, -2), (4.8, 0), (4.3, 2.2), (3, 3)], repere((4, YM, ZM), UX), 'toile', 12); tour('Fil', [(4.5, -.25), (5.1, -.2), (5.1, .2), (4.5, .25)], repere((3, YM, ZM), UX), 'cuivre', 12)
for x in (-24, -2, 24):
    plaque('Berceau', [[(-18, 0), (7, 0), (7, -23), (1, -27), (-4, -38), (-16, -38), (-18, -33)], [(-12, -8), (1, -8), (1, -15), (-12, -15)]], 2.0, base3((x, 49, -1.5), UY, UX), 'fer_noir', .3)
    tour('Sangle', [(12.7 if x < 0 else 5.1, -1.2), (15.0 if x < 0 else 7.2, -1.2), (15.0 if x < 0 else 7.2, 1.2), (12.7 if x < 0 else 5.1, 1.2)], repere((x if x < 20 else 24, YM, ZM), UX), 'fer_noir', 24)
    clous([V3((x-1.1, 43.5, -5.6)), V3((x-1.1, 38, -9.2))], -UX, 1.0)
# Veine : descente, vanne d'isolement à volant rouge, détendeur, manomètre, soupape, purge
tube([(22, 74, 9), (22, 74, -52), (-14, 74, -52), (-14, 68, -42), (-14, YM+8, ZM-7)], 2.7, 'cuivre', 5, 10)
tour('Manchon_voute', [(2.5, 0), (5.4, 0), (5.4, 2.4), (3.4, 3)], Matrix.Translation((22, 74, -3)), 'fonte', 14); boite('Patte_veine', (22, 59, -3.5), (7, 30, 3), 'fer_noir', .4)
robinet((22, 74, -20), UZ, UY, 2.8, 'laiton')
tour('Detendeur', [(2.6, -6), (4.4, -6), (4.4, -4), (7, -2.4), (7, 2.4), (4.4, 4), (4.4, 6), (2.6, 6)], repere((6, 74, -52), UX), 'laiton', 16); tour('Chapeau_det', [(4, 0), (4, 4), (2.2, 5.4), (1, 6), (1, 9), (0, 9)], repere((6, 74, -56), -UZ), 'bronze', 12)
for x in (-1, 13): raccord((x, 74, -52), UX, 2.7)
manometre(repere((34, 70, -40), (.25, 1, -.25)), 7.2, 16, 11, 9.3, (.05, 1.8)); tube([(22, 74, -36), (29, 74, -40), (34, 70.2, -40)], .8, 'cuivre', 0, 6)
tour('Soupape', [(2, -1), (2, 3), (3, 3.4), (3, 5), (1.4, 6), (1.4, 9), (2.4, 9.4), (2.4, 11), (0, 11.4)], repere((-20, YM, ZM+13.5), UZ), 'laiton', 10)
barre('Levier_soupape', (-20, YM, ZM+22), (-36, YM, ZM+23), .7, 'fer_noir', n=5); tour('Masselotte', [(0, -2), (2.4, -2), (2.4, 2.4), (0, 2.4)], repere((-35, YM, ZM+21.4), UZ), 'fonte', 10)
tube([(-33, YM, ZM), (-40, YM, ZM), (-40, YM, 9)], 2.2, 'fer_noir', 5, 8); raccord((-40, YM, -12), UZ, 2.2, 'bronze'); tour('Manchon_retour', [(2, 0), (4.4, 0), (4.4, 2), (2.6, 2.6)], Matrix.Translation((-40, YM, -1)), 'fonte', 12); boite('Patte_retour', (-40, 50, -4), (6, 20, 3), 'fer_noir', .4)
tube([(-24, YM, ZM-13), (-24, YM, ZM-21), (-24, YM+8, ZM-23)], 1.1, 'cuivre', 2, 6); robinet((-24, YM, ZM-19), UZ, -UY, 1.1); vapeur((-24, YM+9, ZM-23.5), (0, .5, -1), .35, .05, 1.0, rythme=.25)
for k in range(3): huile(tour('Calcaire', [(0, 0), (1.9-k*.4, .1), (0, .5+k*.1)], repere((-24+k*.9-.9, YM+8, ZM-23.5-k*.3), -UZ), 'porcelaine', 8), 0, .4)
# huile sous pression : du cylindre au joint tournant par-dessus la couronne
tube([(34.5, YM, ZM), (39, YM, ZM), (39, 49, -10.6), (10, 47, -10.6), (8, 14, -10.6)], 1.2, 'cuivre', 4, 8); tube([(34.5, YM, ZM-3), (43, YM, ZM-3), (43, 46, -32), (36, 40, -37), (pc.x, pc.y, -38.6)], .9, 'fer_noir', 3, 6)

# ====================== 4. TOURELLE (azimut)
az = pivot('azimut', (0, 0, -15), None)
with pris(az):
    roue('Couronne_azimut', .8, 112, 5.0, MC, 'laiton', trou=36.4)
    tour('Plateau', [(10.4, -18), (40, -18), (41, -19), (41, -23), (39, -24.4), (14, -25), (10.4, -25), (10.4, -18)], Matrix.Identity(4), 'fer_noir', 40)
    couronne_vis(repere((0, 0, -23.8), -UZ), 37.6, 16, .9, 0)
    tour('Joint_tournant', [(10.4, -25), (13.5, -25.5), (13.5, -30), (11, -31), (11, -36), (13, -36.4), (13, -39), (6, -41), (0, -41)], Matrix.Identity(4), 'bronze', 22); couronne_vis(repere((0, 0, -39), -UZ), 10, 8, .8, 0)
    # deux flasques d'épaule, ajourées
    prof = [(-27, -23), (27, -23), (24, -34), (16, -52), (14, -66), (8, -75), (-6, -77), (-15, -68), (-20, -44), (-30, -34)]
    for s in (1, -1):
        M = base3((s*24, 0, 0), UY, UX)        # plan (y, z)
        M = Matrix(((0, 0, 1, s*24), (1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 0, 1)))
        plaque('Flasque', [prof, [(-18, -29), (-4, -29), (-4, -43), (-13, -44)], [(2, -29), (18, -29), (11, -44), (2, -44)], [(c, d-62) for c, d in cercle(0, 0, 7.4, 20)][::-1]], 2.5, M, 'peinture_rouge', .4)
        plaque('Semelle_flasque', [rectangle(56, 8, 2, 0, 0)], 2, Matrix.Translation((s*24, 0, -24.6))@Matrix.Rotation(math.pi/2, 4, 'Z'), 'fer_noir', .3)
        rang((s*25.4, -23, -26.8), (s*25.4, 23, -26.8), 8, UX*s, 1.0); rang((s*25.4, -26, -34), (s*25.4, -14.6, -64), 6, UX*s, 1.0); rang((s*25.4, 22, -34), (s*25.4, 12, -62), 6, UX*s, 1.0)
        tour('Palier_epaule', [(7.4, -2.2), (12.5, -2.2), (12.5, 1.2), (10.6, 2), (7.4, 2)], repere((s*25, 0, ZS), UX*s), 'bronze', 24); couronne_vis(repere((s*26.6, 0, ZS), UX*s), 10, 6, 1.0, 0)
        # chape du vérin d'épaule : bossage sur la face avant
        axe_travers((s*22, -31, -30), 3.4, 9, 'acier', 4); boite('Oreille', (s*23, -30, -30), (3, 11, 12), 'fer_noir', .8)
    boite('Entretoise', (0, 18, -38), (46, 4, 12), 'fer_noir', .8); rang((-18, 20.2, -34), (18, 20.2, -34), 6, UY, 1.0)
    # pièce rapportée sur la flasque droite, et les dettes de tours rayées dans le minium
    plaque('Rustine', [[(-12, -30), (3, -31.5), (5, -48), (-9, -46)]], .9, Matrix(((0, 0, 1, 25.6), (1, 0, 0, 14), (0, 1, 0, -4), (0, 0, 0, 1))), 'tole_rouillee', .15)
    for g in range(4):
        for k in range(5 if g < 3 else 2):
            y = -19+g*8.4+k*1.25; z0 = -46-(g % 2)*1.2
            if k < 4: barre('Entaille', (-25.45, y, z0), (-25.45, y+.3+rng.uniform(-.2, .2), z0-6.5), .22, 'acier_poli', n=4)
            else: barre('Entaille', (-25.5, y-6, z0-4.8), (-25.5, y+.6, z0-1.6), .22, 'acier_poli', n=4)
    # barillet à gauche : tambour, rochet, cliquet, carré de 9 mm
    BX, BY, BZ = -26., 9., -34.
    tour('Barillet', [(0, 0), (9, 0), (10.4, 1), (10.4, 8.4), (9, 9.4), (4, 9.6), (3.6, 11.6), (0, 11.6)], repere((BX+1, BY, BZ), -UX), 'laiton', 26)
    tour('Cercle_barillet', [(10.3, -.8), (10.9, -.5), (10.9, .5), (10.3, .8)], repere((BX-3.8, BY, BZ), UX), 'fer_noir', 26)
    rochet = [((9.6 if k % 2 else 7.4)*math.cos(2*math.pi*(k//2)/18+(0 if k % 2 else .06)), (9.6 if k % 2 else 7.4)*math.sin(2*math.pi*(k//2)/18+(0 if k % 2 else .06))) for k in range(36)]
    plaque('Rochet', [rochet], 1.4, repere((BX-9.6, BY, BZ), -UX), 'acier', .2); couronne_vis(repere((BX-10.3, BY, BZ), -UX), 5, 5, .65, 0)
    boite('Carre_9mm', (BX-12.6, BY, BZ), (4, 1.8, 1.8), 'acier_poli', .2)
    plaque('Cliquet', [[(-1.6, -1.6), (1.6, -1.6), (9.6, .2), (9.8, 1), (1.4, 1.8), (-1.6, 1.4)]], 1.2, base3((BX-9.6, BY-12, BZ+5), (0, 1, -.28), -UX), 'fer_noir', .2); barre('Axe_cliquet', (-24, BY-12, BZ+5), (BX-11, BY-12, BZ+5), 1.1, 'acier', n=8)
    ressort((BX-9.6, BY-11, BZ+9), (BX-9.6, BY-4, BZ+10.6), 1, .28, 6); barre('Picot', (BX-6, BY-4, BZ+9.4), (BX-10.4, BY-4, BZ+10.6), .5, 'acier', n=6)
    ancre('interaction', (BX-15, BY, BZ), (-1, 0, 0), action='remonter', parent=az)
    # tringle d'esprit : de la tourelle à la boîte du toit
    tube([(-13, 27, -24), (-13, 30, -8), (-13, 30, -6)], .6, 'acier', 0, 6)
    # train de laiton du distributeur d'huile, flanc droit
    plaque('Platine_train', [[(-15, -26), (8, -26), (10, -42), (2, -56), (-10, -54), (-16, -40)]], 1.4, Matrix(((0, 0, 1, 25.6), (1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 0, 1))), 'fer_noir', .3)
    M0 = repere((28.4, -7, -36), UX)
    axes, _ = train('Distribution', M0, [(.4, 14, 40, rad(-62)), (.4, 14, 34, rad(40))], .5, ep=1.6, pas_z=2.0)
    for A in axes:
        p = A.translation; tour('Palier_train', [(0, -.6), (2.4, -.6), (2.4, 1.6), (1.6, 2.2), (0, 2.2)], repere((26.2, p.y, p.z), UX), 'bronze', 12); barre('Arbre_train', (26, p.y, p.z), (p.x+4, p.y, p.z), .7, 'acier_poli', n=8)
    boite('Distributeur', (29.4, 12, -30), (9, 14, 11), 'laiton_mat', 1.2); boite('Embase_dist', (25.6, 12, -30), (2.4, 16, 13), 'fer_noir', .4)
    for y in (8, 12, 16): barre('Tiroir_dist', (29.4, y, -35), (29.4, y, -40.5-(y % 3)), .8, 'acier_poli', n=8); raccord((29.4, y, -25), UZ, .9)
    conduite([(10, 0, -38), (20, 14, -46), (29.4, 16, -43), (29.4, 12, -36)], .8, 'cuivre')
    conduite([(29.4, 8, -25), (26, 2, -20), (10, -16, -28), (6, -22, -46)], .7, 'cuivre')
    for s in (1, -1): conduite([(s*8, -10, -38), (s*18, -20, -44), (s*19, -33, -38), (s*18, -36, -32)], .8, 'cuivre')

# ====================== 5. BRAS (épaule)
ep_ = pivot('epaule', S, az)
B_lug = local(S, a1, 42, 12); E_lug1 = local(S, a1, 96, 14)
def joue(o, a, L, r0, r1, x, ep, mat, trous, nom='Joue'):
    lp = [capsule(L, r0, r1), cercle(0, 0, r0*.4, 18), cercle(L, 0, r1*.4, 18)]
    for x0, x1, k in trous:
        ra = lambda u: (r0+(r1-r0)*u/L)*.56
        lp.append([(x0, -ra(x0)*(1 if k else .2)), (x1, -ra(x1)*(.2 if k else 1)), (x1, ra(x1)*(1 if k else .2)), (x0, ra(x0)*(.2 if k else 1))])
    return plaque(nom, lp, ep, rm(o, a, x=x), mat, .45)
with pris(ep_):
    axe_travers(S, 8.4, 57, 'acier', 8)
    for s in (1, -1):
        joue(S, a1, L1, 20, 16.5, s*15, 2.8, 'peinture_rouge', [(22, 46, 1), (54, 80, 0), (88, 114, 1), (122, 142, 0)])
        for w, u0, u1 in ((13.2, 20, 140), (-13.2, 20, 140)):
            boite('Semelle_bras', (0, 0, 0), (u1-u0, 2.0, 3.6), 'fer_noir', .4, rm(S, a1, (u0+u1)/2, w*1.16, s*14.4))
        rang(local(S, a1, 22, 12.4, s*16.5), local(S, a1, 142, 11, s*16.5), 13, UX*s, 1.15); rang(local(S, a1, 22, -12.4, s*16.5), local(S, a1, 142, -11, s*16.5), 13, UX*s, 1.15)
    for u in (20, 70, 138): boite('Traverse_bras', (0, 0, 0), (7, 22, 28), 'fer_noir', 1.2, rm(S, a1, u, -1))
    for s in (1, -1): boite('Patte_verin', (0, 0, 0), (9, 9, 4), 'fer_noir', 1, rm(S, a1, 42, 12.5, s*17.2))
    axe_travers(B_lug, 3.6, 49, 'acier', 4)
    barre('Axe_verin_coude', E_lug1-UX*16, E_lug1+UX*16, 2.6, 'acier', n=10)
    boite('Gousset_coude', (0, 0, 0), (12, 2, 7), 'fer_noir', .8, rm(S, a1, 96, 13, 13)); boite('Gousset_coude', (0, 0, 0), (12, 2, 7), 'fer_noir', .8, rm(S, a1, 96, 13, -13))
    # minium mangé jusqu'au métal et rustine boulonnée
    for u, w, r in ((34, 6, 5.5), (105, -8, 4.4), (150, 4, 6), (64, -10, 3.4), (128, 9, 3)):
        for s in (1, -1):
            if (u+s) % 3 == 0 and s < 0: continue
            pts = [(r*rng.uniform(.5, 1.25)*math.cos(t), r*.62*rng.uniform(.5, 1.25)*math.sin(t)) for t in np.linspace(0, 2*math.pi, 11)[:-1]]
            plaque('Minium_mange', [pts], .25, rm(S, a1, u+s*4, w*1.25, s*16.4), 'acier' if (u % 2) else 'tole_rouillee', .03)
    plaque('Rustine_bras', [[(-13, -8), (14, -9), (12, 9), (-11, 8)]], 1.0, rm(S, a1, 62, 1, 17.0), 'tole', .2); [boulon(local(S, a1, 62+u, 1+w, 17.5), UX, 1.1, 'acier' if u < 0 else 'laiton_mat') for u in (-9.5, 9.5) for w in (-5.6, 5.6)]
    # huile : conduites rigides le long du bras, des deux côtés
    conduite([local(S, a1, 10, 13, 5), local(S, a1, 25, 8, 19.6), local(S, a1, 108, 7, 19.6), local(S, a1, 122, 4, 18)], 1.0, 'cuivre')
    conduite([local(S, a1, 10, -13, -5), local(S, a1, 26, -7, -18.6), local(S, a1, 132, -6, -18.6), E+UX*-17], .9, 'cuivre')
    for u in (40, 72, 100):
        for s, w in ((1, 7), (-1, -6.4)): boite('Collier_tube', (0, 0, 0), (2.4, 3, 3), 'laiton', .5, rm(S, a1, u, w, s*(18.4 if s > 0 else 17.8)))
    # flexible qui suinte, première moitié : du bras au joint tournant du coude, par une longue boucle pendante
    A0 = local(S, a1, 122, 4, 18.5); bas = E+V3((27, -4, -37))
    boucle = [A0, local(S, a1, 140, -10, 27), E+V3((27, 16, -24)), bas, E+V3((27, -27, -20)), E+V3((25, -14, -3)), E+V3((20, -2, 0))]
    huile(flexible(boucle, 2.3, 'fer_noir', pas=4.2), .75, .5)
    raccord(A0, U(a1), 2.2)
    PL = lissage(boucle, 200); low = min(PL, key=lambda p: p.z); i_low = int(min(range(200), key=lambda i: PL[i].z))
    q = PL[i_low-14]; dq = (PL[i_low-11]-q).normalized()
    huile(tour('Pansement', [(2.6, -4), (3.5, -3), (3.8, 0), (3.4, 3), (2.6, 4)], repere(q, dq), 'toile', 12), 1., .8)
    for d in (-2.4, 0, 2.2): tour('Fil_pansement', [(3.5, -.25), (4.05, -.2), (4.05, .2), (3.5, .25)], repere(q+dq*d, dq), 'cuivre', 12)
    for dz, rr in ((-2.2, .9), (-3.6, .65), (-5.4, .95)): huile(tour('Goutte', [(0, -rr*1.5), (rr*.75, -rr*.7), (rr, 0), (rr*.65, rr*.9), (.25, rr*1.8), (0, rr*2.6)], Matrix.Translation(low+V3((0, 0, dz))), 'bronze', 8), 1., .2)
    vapeur(low+V3((0, 0, -8)), (0, 0, -1), .25, .012, .1, genre='goutte', rythme=.25, parent=ep_)

# ====================== 6. AVANT-BRAS (coude)
co = pivot('coude', E, ep_)
E_lug2 = local(E, a2, 40, 10)
PW = local(Wp, a2, 0, 0); angP = 148.                                      # position du pignon de poignet autour de l'axe
pp = Wp+U(a2)*(11.0*math.cos(rad(angP)))+Wn(a2)*(11.0*math.sin(rad(angP)))
with pris(co):
    axe_travers(E, 10.5, 38, 'acier', 8)
    tour('Joint_coude', [(0, 0), (3.6, 0), (4.4, .8), (4.4, 4), (3, 5), (0, 5)], repere(E+UX*18.8, UX), 'laiton', 14)
    for s in (1, -1):
        joue(E, a2, L2, 17, 11.5, s*10, 2.6, 'peinture_rouge', [(20, 36, 1), (50, 72, 0), (80, 102, 1), (108, 122, 0)])
        rang(local(E, a2, 18, 11, s*11.4), local(E, a2, 124, 8, s*11.4), 11, UX*s, 1.0); rang(local(E, a2, 18, -11, s*11.4), local(E, a2, 124, -8, s*11.4), 11, UX*s, 1.0)
    for u, h in ((18, 22), (62, 18), (112, 14)): boite('Traverse_ab', (0, 0, 0), (5, h, 18), 'fer_noir', 1, rm(E, a2, u, -1))
    barre('Axe_verin_coude2', E_lug2-UX*11, E_lug2+UX*11, 2.4, 'acier', n=10)
    boite('Gousset_ab', (0, 0, 0), (14, 6, 2), 'fer_noir', .8, rm(E, a2, 40, 10, 9)); boite('Gousset_ab', (0, 0, 0), (14, 6, 2), 'fer_noir', .8, rm(E, a2, 40, 10, -9))
    for u, w, r in ((30, -5, 4), (92, 3, 4.6), (130, -3, 3.4)):
        pts = [(r*rng.uniform(.5, 1.3)*math.cos(t), r*.55*rng.uniform(.5, 1.2)*math.sin(t)) for t in np.linspace(0, 2*math.pi, 10)[:-1]]
        for s in (1, -1): plaque('Minium_mange', [pts], .25, rm(E, a2, u-s*5, w*1.2, s*11.35), 'acier' if s > 0 else 'tole_rouillee', .03)
    # flexible, seconde moitié : du joint tournant au poignet
    huile(flexible([E+V3((22, -3, 1)), local(E, a2, 14, -21, 22), local(E, a2, 40, -23, 18), local(E, a2, 66, -11, 12.6)], 1.9, 'fer_noir'), .55, .5)
    conduite([local(E, a2, 66, -11, 12.6), local(E, a2, 80, -7, 13), local(E, a2, 126, -5, 13)], .9, 'cuivre'); raccord(local(E, a2, 66, -11, 12.6), U(a2), 1.6)
    flexible([local(E, a2, 8, -12, -12), local(E, a2, 30, -18, -15), local(E, a2, 56, -10, -12)], 1.2, 'toile')
    conduite([local(E, a2, 56, -10, -12), local(E, a2, 122, -6, -12.6)], .7, 'cuivre')
    # palier du pignon de poignet, moteur à huile
    for s in (1, -1): boite('Corbeau_pignon', (0, 0, 0), (19, 7, 1.6), 'fer_noir', .6, base3(Wp.lerp(pp, 1.0)+U(a2)*-4+UX*s*11.6-UX*0, U(a2), -UX))
    boite('Entretoise_pignon', (0, 0, 0), (7, 7, 22), 'fer_noir', .8, rm(E, a2, 122, 7))
    tour('Moteur_poignet', [(0, 0), (4, 0), (5.2, 1), (5.2, 9), (4, 10), (1.6, 11), (0, 11)], repere(pp-UX*11, -UX), 'fonte', 16); tour('Ceinture_mp', [(5.1, -1), (5.6, -.8), (5.6, .8), (5.1, 1)], repere(pp-UX*17, UX), 'laiton', 16)
    conduite([pp-UX*21, pp-UX*22+U(a2)*-6, local(E, a2, 100, -4, -17), local(E, a2, 92, -6, -12.6)], .7, 'cuivre')
    # l'oeil de poignet : lentille à mosaïque de sélénium sous verre fumé, dans sa coquille de bronze
    KO = 1.42; OE = local(E, a2, 110, 27); nO = V3((0, -1, .02)).normalized(); FO = repere(OE, nO)@Matrix.Scale(1.12*KO, 4)
    boite('Col_oeil', (0, 0, 0), (17, 20, 15), 'fer_noir', 2, rm(E, a2, 108, 13))
    tour('Coquille', [(0, -13), (5, -12.6), (8.6, -9.5), (10, -5), (10, 2), (11.4, 2.6), (11.4, 4.6), (9.6, 5.4), (8, 4.6), (7.6, 2.4)], FO, 'laiton_mat', 26)
    tour('Fond_oeil', [(7.8, 2.2), (0, 2.2)], FO, 'trou', 20)
    for i, (x, y) in enumerate([(0, 0)]+[(2.3*math.cos(t), 2.3*math.sin(t)) for t in np.arange(6)*1.0472]+[(4.5*math.cos(t), 4.5*math.sin(t)) for t in np.arange(12)*.5236]):
        tour('Selenium', [(1.12, 0), (.9, .3), (0, .34)], FO@Matrix.Translation((x, y, 2.15)), 'lueur' if i < 7 else ('peinture_noire' if i % 3 else 'acier'), 6)['intensite'] = 1.8
    tour('Bague_lentille', [(5.8, 2.6), (6.2, 3.6), (7.4, 3.8), (7.7, 2.8)], FO, 'bronze', 26)
    tour('Verre_fume', [(5.9, 3.3), (4.2, 4.5), (2.2, 5.1), (0, 5.3)], FO, 'verre_ambre', 22)
    couronne_vis(FO@Matrix.Translation((0, 0, 4.6)), 10.4, 8, .65, 0, 'acier')
    lampe(FO@V3((0, 0, 8)), 9, (1., .55, .2), 2.2, d=None, parent=co)
    ancre('regard', FO@V3((0, 0, 5.5)), nO, parent=co)
    for s in (1, -1): barre('Tourillon_paupiere', OE+UX*s*9*KO, OE+UX*s*13.2*KO, 1.8, 'acier', n=10); boulon(OE+UX*s*13.4*KO, UX*s, 1.7, 'laiton')
    plaque('Bosse_coquille', [cercle(0, 0, 3.6, 10)], 1.0, repere(OE+V3((15.6, 5, -1)), (1, .1, 0)), 'tole_rouillee', .2)

# paupière : casque de tôle à demi tombé (une bosse, une vis manquante)
OE_ = OE
pau = pivot('paupiere', OE_, co)
with pris(pau):
    def arcp(t, r, y): return OE_+V3((r*math.sin(t), y, r*math.cos(t)))*KO
    T = np.linspace(-1.2, 1.2, 13); V = []; Fc = []
    for k, (r, y) in enumerate(((12.9, 2.5), (13.6, -2), (13.4, -8), (14.0, -8), (14.3, -2), (13.6, 2.8))):
        V += [arcp(t, r, y-(0 if k in (2, 3) else 1.8*math.cos(t*1.1))) for t in T]
    n = len(T)
    for j in range(6):
        for i in range(n-1): Fc.append([j*n+i, j*n+i+1, ((j+1) % 6)*n+i+1, ((j+1) % 6)*n+i])
    for i in (0, n-1): Fc.append([j*n+i for j in range(6)][::1 if i else -1])
    maillage('Paupiere', V, Fc, 'peinture_rouge', lisse=40.)
    tube([arcp(t, 13.5, .8-1.8*math.cos(t*1.1)) for t in np.linspace(-1.2, 1.2, 15)], .75, 'laiton', 0, 6)
    for s in (1, -1): barre('Branche_paupiere', arcp(s*1.15, 13.6, -1), OE_+UX*s*12.3*KO, 1.5, 'fer_noir', n=6)
    for t in (-.9, -.3, .9): boulon(arcp(t, 14.2, -3), V3((math.sin(t), 0, math.cos(t))), .8)

# volets thermiques : six lames émaillées qui protègent les flexibles, sur le dessus de l'avant-bras
volets = []
with pris(co):
    for i in range(6):
        u = 30+i*12.4; c = local(E, a2, u, 19)
        for s in (1, -1): barre('Support_volet', local(E, a2, u, 10, s*10), local(E, a2, u, 19.6, s*11.6), .7, 'fer_noir', n=6)
        for s in (1, -1): boulon(local(E, a2, u, 19, s*11.6), UX*s, .85, 'laiton')
        v = pivot(f'volet_{i}', c, co); volets.append(v)
        with pris(v):
            M = base3(c, U(a2), Wn(a2))
            boite('Lame', (0, 0, 0), (10.6, 22, .9), ['email_blanc', 'peinture_noire'][i == 3] if i != 1 else 'tole', .35, M)
            boite('Nez_lame', (-5.2, 0, -.2), (1.0, 22.6, 1.6), 'fer_noir', .3, M); barre('Axe_volet', c-UX*12.2, c+UX*12.2, .6, 'acier_poli', n=6)
            if i in (0, 2, 5):
                pts = [(rng.uniform(1.2, 3)*math.cos(t), rng.uniform(1.5, 4)*math.sin(t)) for t in np.linspace(0, 6.28, 8)[:-1]]
                plaque('Email_saute', [pts], .2, M@Matrix.Translation((rng.uniform(-1.5, 1.5), rng.uniform(-6, 6), .5)), 'tole_rouillee', .03)
    tube([local(E, a2, 30, 11, -11), local(E, a2, 30, 19, -12), local(E, a2, 96, 19, -12)], .3, 'acier', 0, 5)

# vérins (épaule x2, coude x1)
for s in (1, -1):
    verin((s*22, -31, -30), B_lug+UX*s*22, 10, 4.4, .42, 'fer_noir', True, pivots=(az, ep_))
verin(E_lug1, E_lug2, 9.6, 4.2, .4, 'fer_noir', True, pivots=(ep_, co))

# ====================== 7. POIGNET, TENAILLES NOIRES
po = pivot('poignet', Wp, co)
FW = repere(Wp+UX*13, UX)
Mw = base3(Wp+UX*13.2, U(a2), UX)
xp = U(a2)
MW = repere(Wp+UX*14.4, UX)
# repère de la roue : engrènement calculé dans le plan du poignet
loc = MW.inverted()@pp; angle = math.atan2(loc.y, loc.x)
Mp, php = engrener(MW, .4, 40, 14, angle, 0.)
pip = pivot('pignon_poignet', Mp.translation, co)
with pris(po):
    roue('Roue_poignet', .4, 40, 2.6, MW, 'laiton', trou=3.0, bras=5, moyeu=4.2)
    axe_travers(Wp, 7, 27, 'acier', 6); barre('Arbre_roue', Wp, Wp+UX*17.4, 2.6, 'acier_poli', n=12); boulon(Wp+UX*17.4, UX, 2.0)
    boite('Corps_poignet', (0, 0, 0), (16, 15, 13), 'fer_noir', 2.4, rm(Wp, a3, 8, 0))
    for s in (1, -1): rang(local(Wp, a3, 3, -5, s*6.8), local(Wp, a3, 13, -5, s*6.8), 3, UX*s, .9)
with pris(pip):
    roue('Pignon_poignet', .4, 14, 3.0, Mp@Matrix.Rotation(php, 4, 'Z'), 'acier', trou=.9); barre('Arbre_pp', Mp.translation-UX*20, Mp.translation+UX*2.4, 1.1, 'acier_poli', n=8); boulon(Mp.translation+UX*2.4, UX, .7)
rot = pivot('tenaille', local(Wp, a3, 16), po, U(a3))
def FT(u): return repere(local(Wp, a3, u), U(a3))
with pris(rot):
    tour('Bague_A5', [(0, -2), (9, -2), (10.4, -.6), (10.4, 2), (8, 3), (8, 4)], FT(17), 'bronze', 24); couronne_vis(FT(19.2), 8.8, 8, .8, 0)
    tour('Verin_pince', [(0, 3), (6.2, 3), (6.2, 5), (5.2, 5.6), (5.2, 14), (6.4, 14.4), (6.4, 16.4), (2.4, 17.4), (0, 17.4)], FT(16), 'laiton', 18)
    for s in (1, -1):
        boite('Flasque_pince', (0, 0, 0), (24, 16, 2.2), 'fer_noir', 1.0, rm(Wp, a3, 43, 0, s*8.5))
        for u in (35, 40): boulon(local(Wp, a3, u, -5, s*9.6), UX*s, 1.0)
        boulon(local(Wp, a3, 50, 5.6, s*9.6), UX*s, 1.8, 'acier'); boulon(local(Wp, a3, 50, -5.6, s*9.6), UX*s, 1.8, 'acier')
    for w in (-7, 7): boite('Liaison_pince', (0, 0, 0), (7, 2.4, 18), 'fer_noir', .6, rm(Wp, a3, 33, w))
    barre('Guide', local(Wp, a3, 32), local(Wp, a3, 48), 1.4, 'acier', n=8)
    flexible([local(Wp, a3, 2, -7, 6), local(Wp, a3, 16, -14, 9), local(Wp, a3, 28, -9, 6), local(Wp, a3, 30, -2, 5)], .9, 'toile')
cou = pivot('coulisse', local(Wp, a3, 38), rot)
with pris(cou):
    boite('Traverse_coulisse', (0, 0, 0), (6, 8, 10), 'acier', 1.2, rm(Wp, a3, 39)); barre('Tige_pince', local(Wp, a3, 31), local(Wp, a3, 38), 1.8, 'acier_poli', n=10)
    barre('Axe_coulisse', local(Wp, a3, 39, 0, -7.6), local(Wp, a3, 39, 0, 7.6), 1.2, 'acier_poli', n=8)
mors = []
for s in (1, -1):                              # s = 1 : mors du dessus
    m = pivot('mors_h' if s > 0 else 'mors_b', local(Wp, a3, 50, s*5.6), rot, UX); mors.append(m)
    with pris(m):
        prof = [(46, 3), (49, 10.5), (58, 14.5), (70, 14), (80, 9.5), (86.5, 5.6), (91, 4.6), (92.4, 1.6), (89.5, .4), (84, .9), (76, 4.6), (66, 8), (57, 7), (52, 1.4), (47, 1.0)]
        pts = [(u, s*w*1.22) for u, w in prof]
        plaque('Machoire', [pts if s < 0 else pts[::-1]], 11.0, rm(Wp, a3), 'fer_noir', 1.3)
        plaque('Nervure_mors', [[(u, s*w) for u, w in ((52, 11), (60, 15.1), (70, 14.6), (80, 9.8), (80, 8.5), (68, 12.7), (58, 12.2), (53, 7.3))][::(1 if s < 0 else -1)]], 13.0, rm(Wp, a3), 'fer_noir', .5)
        # pointe écrasée par les coups : matée en champignon, acier à nu
        tour('Pointe_matee', [(0, -3.4), (3.6, -3.4), (4.6, -1.6), (5.4, -.6), (5.0, .6), (3.0, 1.2), (0, 1.4)], repere(local(Wp, a3, 90, s*3.2), U(a3+s*3))@Matrix.Diagonal((1.35, 1.35, 1.2, 1)), 'acier', 12, mod=lambda t, k: .55*np.sin(3*t+s)*(k >= 2)*(k <= 4))
        barre('Axe_mors', local(Wp, a3, 50, s*5.6, -10.4), local(Wp, a3, 50, s*5.6, 10.4), 1.5, 'acier_poli', n=10)
        barre('Queue_mors', local(Wp, a3, 50, s*5.6), local(Wp, a3, 47, s*10), 2.2, 'fer_noir', n=8)
    for x in (-6.5, 6.5): bielle(local(Wp, a3, 39, 0, x), local(Wp, a3, 47, s*10, x), UX, 2.0, 2.0, 1.2, 'acier', pivots=(cou, m))
with pris(rot): ancre('main', local(Wp, a3, 82), U(a3), cote='droite', parent=rot)

# ====================== 8. LANGUE DE FRAPPE (le serment : la pince sur sa propre platine) et la bride ratée
def ik(tip, a3k, coude_bas=True):
    """angles du bras et de l'avant-bras pour que la pointe des tenailles (90 cm) touche tip avec l'inclinaison a3k"""
    w = tip-U(a3k)*90; d = w-S; L = min(d.length, L1+L2-.5); base = math.atan2(d.z, -d.y); beta = math.acos(max(-1, min(1, (L1*L1+L*L-L2*L2)/(2*L1*L)))); b1 = base-beta; e = S+U(deg(b1))*L1; q = w-e
    return deg(b1), deg(math.atan2(q.z, -q.y)), a3k
FRAPPE = V3((0, -88, -17))
langue = [(-44, -8), (-70, -8), (-86, -10), (-88.6, -13), (-88.6, -22), (-85, -24.6), (-78, -24), (-62, -17), (-44, -15)]
for x in (-7.5, 7.5):
    plaque('Langue', [[(y, z) for y, z in langue], [(-52, -10.4), (-66, -10.8), (-56, -13)]], 3.4, Matrix(((0, 0, 1, x), (1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 0, 1))), 'fonte', .7)
boite('Enclumette', (0, -84.5, -17), (19, 6.4, 13), 'fonte', 1.6)
tour('Point_de_frappe', [(0, -.6), (5.8, -.4), (6.2, .1), (5.0, .6), (2.0, .25), (0, .2)], repere(FRAPPE+V3((0, .4, 0)), -UY), 'acier_poli', 20)
boite('Patte_langue', (0, -46, -11), (26, 4, 8), 'fonte', .8); [boulon((x, -48, -11), -UY, 1.6) for x in (-11, 11)]
for x in (-9.2, 9.2): rang((x, -50, -11), (x, -74, -11), 4, UX*np.sign(x), .9)

# bride ratée, coupée de travers : pendue à sa broche devant le coin droit, là où la pince vient la prendre
TH, RH, ZH = 38., 84., -27.
QH = Matrix.Rotation(rad(TH), 4, 'Z'); H = QH@V3((0, -RH, ZH))
def Qh(x, y, z): return QH@V3((x, y, z))
BH = 8.6*1.3                                                  # trou de pendaison, au-dessus du centre
tube([(40, -42, -6), Qh(0, -66, -6), Qh(0, -74, ZH+BH), Qh(0, -88, ZH+BH), Qh(0, -89, ZH+BH+3)], 1.6, 'fer_noir', 0, 8)
boite('Patte_broche', (39, -41, -7.5), (8, 8, 3), 'fer_noir', .5); [boulon((39+x, -41, -9), -UZ, 1.0) for x in (-2.4, 2.4)]
br = pivot('bride', H, None)
with pris(br):
    BF = base3(H, QH@UX, QH@(-UY))
    contour_ = [(c*1.3, d*1.3) for c, d in cercle(0, 0, 14.5, 30) if c+d*.55 < 9.4]
    huile(plaque('Bride_ratee', [contour_, cercle(-1, 0, 6, 16), cercle(0, BH, 2.2, 10), cercle(-11.7, 0, 2.1, 10), cercle(0, -BH, 2.1, 10)], 3.6, BF, 'tole_rouillee', .35), .5, .5)
    tour('Collet', [(6, -.2), (8.6, -.2), (8.3, 3), (6, 3)], BF@Matrix.Translation((-1, 0, 1.7)), 'acier', 16)

# ====================== 9. CYCLES
NEUTRE = dict(az=0., a1=a1, a2=a2, a3=a3, pince=2., a5=0., pau=14., vol=[24.]*6, coul=None)
def pose(az_=0., b1=a1, b2=a2, b3=a3, pince=2., a5=0., pau_=-10., vol=None):
    tourner(az, z=az_); tourner(pig, z=-8*az_)
    d1 = b1-a1; d2 = (b2-a2); d3 = b3-a3
    tourner(ep_, x=-d1); tourner(co, x=-(d2-d1)); tourner(po, x=-(d3-d2))
    tourner(pip, x=(d3-d2)*40/14)
    tourner(rot, z=a5)
    tourner(mors[0], z=-pince); tourner(mors[1], z=pince); placer(cou, dz=-pince*.22)
    tourner(pau, x=pau_)
    for i, v in enumerate(volets): tourner(v, x=(vol[i] if vol else 24.))
def mel(a, b, k): return {n: ([x+(y-x)*k for x, y in zip(a[n], b[n])] if isinstance(a[n], list) else a[n]+(b[n]-a[n])*k) for n in a}
def P(az_=0., b=(a1, a2, a3), pince=2., a5=0., pau_=-10., vol=24.): return dict(az_=float(az_), b1=b[0], b2=b[1], b3=b[2], pince=float(pince), a5=float(a5), pau_=float(pau_), vol=[float(vol)]*6 if np.isscalar(vol) else list(vol))
def cles(t, K):
    """interpolation de poses clés [(t, pose, profil)] : 'doux' (départ et arrivée lents), 'chute' (accélère jusqu'au choc), 'vif' (freine)"""
    for (t0, p0, _), (t1, p1, m) in zip(K, K[1:]):
        if t <= t1:
            k = 0 if t1 == t0 else (t-t0)/(t1-t0)
            k = k*k*(3-2*k) if m == 'doux' else k**2.6 if m == 'chute' else 1-(1-k)**2.2
            return mel(p0, p1, k)
    return dict(K[-1][1])

BASE = P()
def repos(t):
    """elle balance son premier axe d'un sixième de tour, lentement, et réfléchit ; le bras suit avec du retard"""
    s = onde(t)
    p = P(30*math.sin(2*math.pi*t), (a1+2.4*onde(t, 2, -.12), a2+4*onde(t, 2, -.2), a3+5*onde(t, 1, -.22)), 2.5+1.5*onde(t, 3), 3*onde(t, 1, .3), -12+30*max(0, onde(t, 1, .1))**6+3*onde(t, 2), [24+10*onde(t, 2, -i*.07) for i in range(6)])
    pose(**p)

K_vote_frappe = P(0, ik(FRAPPE, 162), 0, 0, 0, 6)
K_arme = P(0, ik(FRAPPE+V3((0, -34, -12)), 150), 0, 0, -22, 46)
K_rebond = P(0, ik(FRAPPE+V3((0, -5, -2)), 159), 0, 0, 8, 14)
K_attente = P(0, ik(FRAPPE+V3((0, -22, -10)), 148), 0, 0, -10, 24)
def vote(t):
    """coup mat, trois secondes de silence, coup mat"""
    T = 7.6; s = t*T
    K = [(0, BASE, ''), (1.25, K_arme, 'doux'), (1.55, K_arme, 'doux'), (1.75, K_vote_frappe, 'chute'), (1.95, K_rebond, 'vif'), (2.5, K_attente, 'doux'), (4.35, K_attente, 'doux'), (4.6, K_arme, 'doux'), (4.75, K_vote_frappe, 'chute'), (4.98, K_rebond, 'vif'), (6.0, K_attente, 'doux'), (7.6, BASE, 'doux')]
    pose(**cles(s, K))

K_pa = P(0, ik(FRAPPE+V3((0, -9, -3)), 160), 0, 0, -10, 34)
def parle(t):
    """des coups roulés sur la langue de frappe : deux roulements, un coup appuyé"""
    p = dict(K_pa)
    T = t*4
    roule = max(0, 1-abs((T % 2)-.6)/.55) if T < 3.0 else 0
    bond = abs(math.sin(math.pi*T*7))
    coup = max(0, 1-abs(T-3.35)/.3)
    a = ik(FRAPPE+V3((0, -9+9*roule*bond-16*max(0, 1-abs(T-3.05)/.3)+9*coup**.5, -3+3*roule*bond-6*max(0, 1-abs(T-3.05)/.3)+3*coup**.5)), 160+2*roule*bond)
    p.update(b1=a[0], b2=a[1], b3=a[2], a5=14*onde(t, 1), pau_=-14+12*roule+18*coup, vol=[30+22*max(0, onde(t, 4, i/6))*(roule+coup) for i in range(6)])
    pose(**p)

K_tr0 = P(0, (-66, -4, -34), 9, 0, -8, 30)
def Kb(dy, dz, pince, a3k=90, vers=TH): return P(vers, ik(V3((0, -RH-dy, ZH-13+dz)), a3k), pince, 0, -16, 10)    # ik travaille dans le plan du bras : l'azimut est à part
K_av, K_prise, K_serre = Kb(0, -25, 10), Kb(0, 0, 10), Kb(0, 0, 1.5)
K_leve, K_sorti = Kb(0, 5, 1.5), Kb(13, 3, 1.5)                  # soulever hors de la broche, puis tirer
K_bas = Kb(18, -46, 1.5, 55)                                     # descendre sous la langue avant de tourner
K_tr1 = P(-36, (-50, -12, -14), 1.5, 0, -16, 4)
K_tr2 = P(-36, (-54, -15, -18), 1.5, 0, -20, 4)
def travail(t):
    """elle décroche la bride ratée, la présente à la cisaille d'un quart de tour, encaisse le coup de lame, la raccroche"""
    s = t*6
    K = [(0, K_tr0, ''), (0.8, K_av, 'doux'), (1.15, K_prise, 'vif'), (1.35, K_serre, 'doux'), (1.55, K_leve, 'doux'), (1.75, K_sorti, 'doux'), (2.1, K_bas, 'doux'), (2.8, K_tr1, 'doux'), (3.2, K_tr1, 'doux'), (3.3, K_tr2, 'chute'), (3.55, K_tr1, 'vif'), (3.8, K_tr1, 'doux'), (4.5, K_bas, 'doux'), (4.85, K_sorti, 'doux'), (5.05, K_leve, 'doux'), (5.2, K_serre, 'doux'), (5.35, K_prise, 'doux'), (5.55, K_av, 'vif'), (6, K_tr0, 'doux')]
    pose(**cles(s, K))
    bpy.context.view_layer.update()
    br.matrix_world = rot.matrix_world@rot_prise.inverted()@br_repos if 1.35 < s < 5.2 else br_repos.copy()

def froid(t):
    """repliée contre la voûte, le coude pendant, les volets fermés ; elle grelotte par bouffées"""
    v = onde(t, 14)*max(0, onde(t, 2))**2
    pose(**P(6*onde(t), (-84+1.2*onde(t)+.6*v, 22+1.5*onde(t, 1, -.15)+v, 92+3*onde(t, 1, -.2)+1.4*v), 0, 2*v, 24+3*onde(t, 2), [-2+1.5*v]*6))

bpy.context.view_layer.update()
br_repos = br.matrix_world.copy(); pose(**K_serre); bpy.context.view_layer.update(); rot_prise = rot.matrix_world.copy(); pose(**BASE)
cycle('repos', 14, repos); cycle('travail', 6, travail); cycle('vote', 7.6, vote, boucle=False); cycle('parle', 4, parle); cycle('froid', 10, froid)
ancre('prise_vapeur', (22, 74, -4), (0, 0, 1))
for o in bpy.data.objects:
    if o.type == 'FONT' and o.data.size < 5: o.data.resolution_u = 1
if os.environ.get('COMPTE'):
    dg = bpy.context.evaluated_depsgraph_get(); d = {}
    for o in bpy.context.scene.objects:
        if o.type in ('MESH', 'CURVE', 'FONT'): d[o.name.split('.')[0]] = d.get(o.name.split('.')[0], 0)+sum(len(p.vertices)-2 for p in o.evaluated_get(dg).to_mesh().polygons)
    print(sorted(d.items(), key=lambda q: -q[1])[:30], sum(d.values()))
exporter(dict(titre='Ernestine la Goutte', espece='Bras de forge', code='SOC-FACT-SYND-06', metier='ouvre et ferme les votes', resume="Bras de forge de série V pendue au plafond de la Loge : son flexible suinte depuis des années, et elle refuse la réparation hors des heures payées.", fiche='docs/societe/factions/syndicat-des-bras.md'), au_sol=False)
