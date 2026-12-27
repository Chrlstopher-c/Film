# La cage des Deux (BES-FIX-ASC-01), ASC-VI-0116. Origine au centre du plancher, devant = -Y. Gaine et machinerie : bâtiment « montee ».
# Silhouette : lanterne de fer à toit bombé sous un étrier en arc, quatre galets qui débordent, tête de liftier à casquette plantée à droite du linteau.
# Masses : bas plein (tôle rouge, mailles), haut à claire-voie, linteau lourd ; asymétrie : grille rangée à gauche, tête et peseur à droite, accus à l'arrière gauche.
# Énergie : galet de tête -> roue 36 / pignon 12 -> dynamo -> bocaux d'accumulateur -> moteur 12/36 -> chaîne -> grille. Aucune vapeur en gaine (R-M05).
# Fronton : deux étages de roues de laiton (module 20) en façade, le mouvement de la grille se lit depuis le quai.
# Geste : le bras pousse la manette, la chaîne tire, les ciseaux de la grille se redressent et claquent ; la tête suit des yeux.
import sys, os, math; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
from archi import rapiecage, pan, grille_huit
import numpy as np, random; rnd = random.Random(116)
demarrer('ascenseur', 'structure')

LA, LM, CU, BZ, FN, FO, AC, AP, RG = 'laiton', 'laiton_mat', 'cuivre', 'bronze', 'fer_noir', 'fonte', 'acier', 'acier_poli', 'peinture_rouge'
TAU = 2*math.pi; FACE = -UY

def B(nom, x0, x1, y0, y1, z0, z1, mat, bv=.3):
    return boite(nom, ((x0+x1)/2, (y0+y1)/2, (z0+z1)/2), (abs(x1-x0), abs(y1-y0), abs(z1-z0)), mat, bv)
def cyl(nom, a, b, r, mat, n=8, bv=.15): return barre(nom, a, b, r, mat, bv, n)
def F(x, y, z, roll=0.):
    """platine verticale face à la rue : x local = X, y local = Z, z local = -Y"""
    return base3((x, y, z), UX, FACE) @ Matrix.Rotation(roll, 4, 'Z')
def riv(pts, n=FACE, r=.8, mat=BZ):
    """têtes rondes à quatre pans, une seule pièce"""
    a = np.linspace(0, TAU, 4, endpoint=False)
    base = np.array([[r*1.1*math.cos(t), r*1.1*math.sin(t), -r*.25] for t in a]+[[r*.75*math.cos(t), r*.75*math.sin(t), r*.5] for t in a]+[[0, 0, r*.75]])
    Q = np.array(V3(n).to_track_quat('Z', 'Y').to_matrix()); VV = []; FF = []
    for i, p in enumerate(pts):
        o = i*9; VV.append(base@Q.T+np.array(p))
        for j in range(4): k = (j+1) % 4; FF += [[o+j, o+k, o+4+k, o+4+j], [o+4+j, o+4+k, o+8]]
    maillage('Rivets', np.concatenate(VV), FF, mat, lisse=70.)
def lig(a, b, pas=9., r=.8, mat=BZ, n=FACE):
    a, b = V3(a), V3(b); k = max(2, int(round((b-a).length/pas))+1); riv([a.lerp(b, i/(k-1)) for i in range(k)], n, r, mat)
def V(p, n=FACE, r=1.0, mat=AC, t='carree'):
    """vis légère à quatre pans ; les grosses têtes fendues gardent leur fente"""
    if r >= 1.4: return vis(V3(p), n, r, mat, t, rondelle=False)
    a, c = r*.95, r*.6; o = maillage('Vis', [(-a,-a,-r*.3), (a,-a,-r*.3), (a,a,-r*.3), (-a,a,-r*.3), (-c,-c,r*.8), (c,-c,r*.8), (c,c,r*.8), (-c,c,r*.8)], [(4,5,6,7), (0,1,5,4), (1,2,6,5), (2,3,7,6), (3,0,4,7)], mat, lisse=30.)
    o.matrix_world = repere(V3(p), n, (p[0]*7+p[2]*13) % 1.5)

# ================================================================ 1. PLANCHER PESEUR ET SOUS-CAISSE
# cadre de cornières, tôle striée creusée au seuil, poli à l'entrée
B('Plancher', -112, 112, -108, 108, -4, 1.0, 'plaque_sol', .4)
for x0, x1, y0, y1 in ((-114, 114, -112, -106), (-114, 114, 106, 112), (-114, -108, -106, 106), (108, 114, -106, 106)):
    B('Cadre_plancher', x0, x1, y0, y1, -14, 2.0, FN, .6)
lig((-108, -112, -6), (108, -112, -6), 9, 1.0); lig((-108, 112, -6), (108, 112, -6), 14, 1.0, BZ, UY)
for s in (-1, 1): lig((s*114, -102, -6), (s*114, 102, -6), 14, 1.0, BZ, UX*s)
B('Nez_seuil', -100, 104, -113.5, -105, .2, 2.4, AP, .5)          # seuil lustré
B('Seuil_creux', -56, 40, -105, -86, .6, 1.5, AP, .3)             # passages : la peinture n'y tient plus
for i, y in enumerate(np.arange(-78, 100, 14.)):
    for j, x in enumerate(np.arange(-98+(i % 2)*8, 100, 17.)):
        if abs(x+8) < 40 and y < -20: continue
        a = .75 if (i+j) % 2 else -.75; c, s = math.cos(a)*4, math.sin(a)*4
        maillage('Strie', [(x-c, y-s, .9), (x+s*.2, y-c*.2, .9), (x+c, y+s, .9), (x-s*.2, y+c*.2, .9), (x-c*.55, y-s*.55, 1.9), (x+c*.55, y+s*.55, 1.9)], [(0,1,5,4), (1,2,5), (2,3,4,5), (3,0,4)], FN if rnd.random() < .7 else AC, lisse=20.)
# quatre ressorts à lames 50 x 6 x 0,8 entre le plancher et l'étrier (peseur)
for x in (-62, 62):
    for y in (-55, 55):
        for k in range(5):
            L = 25-k*3.6; z = -15-k*1.7
            P = [(x+u*L, y, z-4.5*(u*u-.35)*(L/25)**2*-1) for u in np.linspace(-1, 1, 7)]
            balayage('Lame', P, [(-3, -.45), (3, -.45), (3, .45), (-3, .45)], AC if k % 2 else FN, haut=UZ)
        B('Bride_lame', x-3.5, x+3.5, y-4, y+4, -26, -16, BZ, .5); V((x, y-4, -20), FACE, .9)
        for s in (-1, 1): cyl('Oeil_lame', (x+s*24, y-4, -13.5), (x+s*24, y+4, -13.5), 2.0, FN); V((x+s*24, y-4, -13.5), FACE, .7, BZ)
# traverses basses de l'étrier
for y in (-55, 55): B('Traverse_basse', -118, 118, y-5, y+5, -34, -25.5, FN, .8); lig((-108, y-5, -30), (108, y-5, -30), 16, 1.0)
for x in (-115, 115): B('Longrine', x-4, x+4, -58, 58, -35, -24, FN, .8)

# ================================================================ 2. OSSATURE : cornières rivées, étrier, toit
for x in (-110, 110):
    for y in (-108, 108):
        sx, sy = (1 if x > 0 else -1), (1 if y > 0 else -1)
        B('Corniere', x-sx*7, x+sx*2, y, y+sy*2, 0, 215, FN, .4); B('Corniere2', x, x+sx*2, y-sy*7, y+sy*2, 0, 215, FN, .4)
        lig((x-sx*3, y+sy*2, 8), (x-sx*3, y+sy*2, 208), 9, .75, BZ, UY*sy)
        B('Gousset', x-sx*18, x-sx*5, y+sy*.2, y+sy*1.8, 188, 206, FN, .3); riv([(x-sx*11, y+sy*1.8, 196), (x-sx*15, y+sy*1.8, 202), (x-sx*7, y+sy*2, 190)], UY*sy, .9)
# montants de l'étrier (profil en U) de part et d'autre, ils portent les galets
for s in (-1, 1):
    for dy in (-6.5, 6.5): B('Etrier_montant', s*112.5, s*118, dy-1.6, dy+1.6, -34, 234, FN, .5)
    B('Etrier_ame', s*112.5, s*114, -6.5, 6.5, -34, 234, FN, .2)
    lig((s*118, -6.5, -10), (s*118, -6.5, 210), 13, .8, BZ, UX*s); lig((s*118, 6.5, -4), (s*118, 6.5, 214), 17, .8, BZ, UX*s)

# galets : quatre, sur les guides (faces à x = ±125), avec leurs deux galets de joue
def galet(s, z, gras=False):
    cx = s*117.2
    tour('Galet', arrondir([(2.2, -3), (6.6, -3), (7.8, -1.8), (7.8, 1.8), (6.6, 3), (2.2, 3)], .3), repere((cx, 0, z), UY), FO, 20)
    tour('Bandage', [(6.9, -2.2), (7.9, -1.6), (7.9, 1.6), (6.9, 2.2)], repere((cx, 0, z), UY), AP, 20)
    for i in range(5): t = i*TAU/5+.3; cyl('Lumiere', (cx+4.3*math.cos(t), -3.15, z+4.3*math.sin(t)), (cx+4.3*math.cos(t), -2.9, z+4.3*math.sin(t)), 1.25, 'trou', 8, .02)
    cyl('Axe_galet', (cx, -9, z), (cx, 9, z), 1.8, AP)
    for dy in (-5.6, 5.6):
        plaque('Fourche', [[(-9, -7), (2.5, -5), (4.5, 0), (2.5, 5), (-9, 7)]], 1.8, base3((cx, dy, z), UX*s, -UY*s), FN, .3)
        V((cx, dy+(1 if dy > 0 else -1)*1.2, z), UY*(1 if dy > 0 else -1), 1.6, BZ)
    graisseur(V3((cx-s*5, -6.5, z+5)), FACE, .9)
    for dy in (-5.2, 5.2):   # galets de joue sur les flancs du guide
        cyl('Galet_joue', (s*122, dy, z-12), (s*128, dy, z-12), 2.1, BZ, 10, .4); cyl('Axe_joue', (s*121, dy, z-12), (s*128.6, dy, z-12), .7, AP, 6)
        B('Patte_joue', s*112, s*122.5, dy-1.4 if dy < 0 else dy+2.0, dy-.2 if dy > 0 else dy-2.6, z-15, z-9, FN, .3)
    B('Support_joue', s*112, s*121.5, -8.5, 8.5, z-19, z-15, FN, .5)
for s in (-1, 1):
    galet(s, -17); galet(s, 222)
# parachute à cliquets sous l'étrier : mâchoires dentées autour de chaque guide
for s in (-1, 1):
    for dy in (-1, 1):
        o = [(0, -6), (7, -4), (7, -2.6), (5.6, -1.8), (7, -1), (5.6, -.2), (7, .6), (5.6, 1.4), (7, 2.2), (5.6, 3), (7, 3.8), (5, 6), (0, 4)]
        plaque('Machoire', [o], 2.4, base3((s*121, dy*6.2, -40.6), Vector((0, -dy, 0)), UZ), AC, .25)
        cyl('Pivot_machoire', (s*121, dy*8, -40.6), (s*121, dy*3, -39), 1.2, BZ)
    B('Boite_parachute', s*110, s*122, -10, 10, -40, -33, FO, .8)
    ressort((s*110, 0, -37), (s*88, 0, -37), 3, .55, 6, AC); cyl('Cablette_parachute', (s*89, 0, -37), (s*89, 0, -25), .5, AC, 6)
    V((s*116, -10, -36.5), FACE, 1.1, BZ)
cyl('Arbre_parachute', (-112, 0, -37), (112, 0, -37), 1.3, AP, 8)

# étrier supérieur : deux flasques en arc ajourées, chape des câbles à 250 cm
def arc_z(x): return 232+22*(1-(x/118.)**2)**1.0
haut = [(x, arc_z(x)+3) for x in np.linspace(118, -118, 17)]; bas = [(x, 232-8+17*(1-(x/118.)**2)) for x in np.linspace(-118, 118, 17)]
trous = [[(x0, 228.5+15*(1-(x0/118.)**2)), (x1, 228.5+15*(1-(x1/118.)**2)), (x1, 231+19*(1-(x1/118.)**2)), (x0, 231+19*(1-(x0/118.)**2))] for x0, x1 in ((-92, -66), (-58, -30), (30, 58), (66, 92))]
for y in (-7.0, 7.0):
    plaque('Flasque_etrier', [bas+haut]+trous, 2.2, F(0, y, 0), FN, .4)
    lig((-106, y-1.1, 231), (-70, y-1.1, 240), 9, .85); lig((70, y-1.1, 240), (106, y-1.1, 231), 9, .85); lig((-24, y-1.1, 247), (24, y-1.1, 247), 8, .85)
B('Semelle_etrier', -20, 20, -9, 9, 252, 255, BZ, .6)
for x in (-14, 14): V((x, -5, 255), UZ, 1.3, AC); V((x, 6, 255), UZ, 1.3, AC)
for dy in (-7, 11):   # chapes des deux câbles
    B('Chape_cable', -6, 6, dy-2.2, dy+2.2, 250, 263, AC, 1.0); cyl('Goupille', (-8, dy, 259), (8, dy, 259), 1.4, AP); V((8, dy, 259), UX, 1.2, BZ)
for x in (-60, -30, 30, 60): cyl('Entretoise', (x, -7, 237+10*(1-(x/118.)**2)-4), (x, 7, 237+10*(1-(x/118.)**2)-4), 1.6, BZ)

# toit bombé à lés de tôle, nervures, trappe de secours
def toit(x): return 213+19*(1-(x/114.)**2)
xs = np.linspace(-114, 114, 25)
plaque('Toit', [[(x, toit(x)-1.6) for x in xs]+[(x, toit(x)) for x in xs[::-1]]], 222, F(0, 0, 0), 'tole', .3)
for y in (-110, -55, 0, 55, 110):
    balayage('Nervure', [(x, y, toit(x)+.6) for x in xs], [(-2.4, -.8), (2.4, -.8), (1.6, 1.1), (-1.6, 1.1)], FN, haut=UZ)
    riv([(x, y, toit(x)+1.8) for x in np.linspace(-104, 104, 14)], UZ, .8)
for s in (-1, 1): B('Cheneau', s*108, s*116, -112, 112, 209, 215, LM, .8)
B('Cadre_trappe', 22, 78, 24, 86, 225, 232, FN, .6)
B('Trappe', 22, 78, 26, 84, 232, 234.5, LM, .6, ) ; B('Poignee_trappe', 70, 73, 45, 65, 234, 238, AP, .8)
for y in (32, 76): cyl('Gond', (23, y-6, 233), (23, y+6, 233), 1.6, AC); V((34, y, 234.5), UZ, 1.0)

# ================================================================ 3. PAROIS : bas plein, mailles lustrées, haut à claire-voie
def paroi(Mx, l, graine):
    """paroi en repère local : x le long, y hauteur, z vers l'extérieur"""
    def Q(nom, x0, x1, z0, z1, e0, e1, mat, bv=.4): return boite(nom, ((x0+x1)/2, (z0+z1)/2, (e0+e1)/2), (x1-x0, z1-z0, e1-e0), mat, bv, Mx)
    W = lambda x, z, e: Mx@V3((x, z, e)); N = (Mx.to_3x3()@V3((0, 0, 1))).normalized()
    h = l/2
    Q('Soubassement', -h, h, 1, 46, -1, 1.2, RG)
    Q('Traverse_bas', -h, h, 46, 52, -2, 2.4, FN); Q('Traverse_coude', -h, h, 118, 124, -2, 2.4, FN); Q('Traverse_haut', -h, h, 196, 215, -2, 2.0, FN)
    for z in (49, 121, 205):
        riv([W(x, z, 2.2) for x in np.arange(-h+6, h-4, 9.)], N, .75)
    riv([W(x, z, 1.2) for x in np.arange(-h+8, h-6, 13.) for z in (7, 40)], N, .75)
    for x in np.linspace(-h, h, 4)[1:-1]:
        Q('Montant', x-2.5, x+2.5, 1, 205, -1.5, 3.0, FN); riv([W(x, z, 3.0) for z in np.arange(12, 194, 14.)], N, .75)
    # panneaux moulurés du soubassement
    for a, b in zip(np.linspace(-h, h, 4)[:-1], np.linspace(-h, h, 4)[1:]):
        P = [(a+9, 13), (b-9, 13), (b-9, 35), (a+9, 35)]
        balayage('Moulure', [W(x, z, 1.5) for x, z in P], [(-.9, -.5), (.9, -.5), (.4, .6), (-.4, .6)], LM, haut=N, ferme=True)
    # mailles d'acier : natte épaisse et quadrillage de ronds en diagonale
    Q('Cotte', -h, h, 52, 118, -.7, .2, 'mailles', .1)
    for a, b in zip(np.linspace(-h, h, 4)[:-1], np.linspace(-h, h, 4)[1:]):
        x0, x1, z0, z1 = a+3, b-3, 52, 118
        for sens in (1, -1):
            for c in np.arange(-70, (x1-x0)+70, 12.):
                t0, t1 = max(0, -c), min(z1-z0, (x1-x0)-c)
                if t1-t0 > 3:
                    xa, xb = (x0+c+t0, x0+c+t1) if sens > 0 else (x1-c-t0, x1-c-t1)
                    cyl('Maille', W(xa, z0+t0, .6+.3*sens), W(xb, z0+t1, .6+.3*sens), .5, AC, 4, 0)
    # claire-voie haute : barreaux et un cercle de laiton par travée
    for a, b in zip(np.linspace(-h, h, 4)[:-1], np.linspace(-h, h, 4)[1:]):
        for x in np.linspace(a, b, 6)[1:-1]: cyl('Barreau', W(x, 122, 0), W(x, 198, 0), 1.0, FN, 6, 0)
        cx = (a+b)/2; rr = (b-a)*.2
        tuyau('Couronne', [W(cx+rr*math.cos(t), 160+rr*math.sin(t), 1.0) for t in np.linspace(0, TAU, 18)], 1.3, LA, lisse=False, n=4, bouts=False)
    # main courante lustrée à hauteur de coude (dedans)
    cyl('Main_courante', W(-h+6, 112, -8), W(h-6, 112, -8), 2.0, AP, 10)
    for x in np.linspace(-h+12, h-12, 4): cyl('Patte_main', W(x, 112, -8), W(x, 112, -1), 1.1, BZ, 6)
arriere = base3((0, 108.5, 0), -UX, UY)
droite = base3((110.5, 0, 0), UY, UX); gauche = base3((-110.5, 0, 0), -UY, -UX)
paroi(arriere, 214, 1); paroi(droite, 210, 2); paroi(gauche, 210, 3)
# rapiéçages : une cage a une histoire
for Mx, x, z, l, h, m in ((arriere, -40, 3, 62, 40, 'tole_rouillee'), (droite, 40, 6, 44, 36, 'tole'), (gauche, -52, 60, 40, 46, 'fer_blanc')):
    M2 = Mx@Matrix.Translation((x, z+h/2, 2.0))@Matrix.Rotation(rnd.uniform(-.07, .07), 4, 'Z')
    boite('Piece', (0, 0, 0), (l, h, 1.4), m, .4, M2)
    for u in (-1, 1):
        for w in (-1, 0, 1): vis(M2@V3((u*(l/2-4), w*(h/2-4), .7)), (M2.to_3x3()@V3((0, 0, 1))), 1.0, BZ if (u, w) == (1, 0) else AC)

# ================================================================ 4. FAÇADE : pilastres, rail, linteau
for x0, x1 in ((-112, -104), (105, 112)):
    B('Pilastre', x0, x1, -112, -99, 2, 208, FN, .8); lig(((x0+x1)/2, -112, 10), ((x0+x1)/2, -112, 200), 10, .9, LA)
    B('Socle_pil', x0-1.5, x1+1.5, -113.5, -99, 2, 16, LM, 1.0); B('Chapiteau', x0-1.5, x1+1.5, -113.5, -99, 201, 209, LM, 1.0)
B('Rail_haut', -108, 110, -108, -100, 204, 208, AC, .6); B('Gorge_bas', -108, 108, -106.8, -101.2, .6, 3.0, FN, .4)
B('Linteau_bas', -114, 114, -111, -99, 208, 212, LM, .8); lig((-108, -111, 210), (108, -111, 210), 8, .7, AC)
B('Linteau_haut', -114, 0, -106, -99, 228, 232, FN, .6)
B('Fond_linteau', -108, 108, -101, -99.5, 210, 230, FN, .3)

# ---- grille accordéon : quatorze barreaux, ciseaux à longueur constante (30 cm)
N = 14; XG = -100.; PAS_F = 15.74; PAS_O = 3.0; LB = 30.0; YG = -104.0
bars = []
for i in range(N):
    x = XG+i*PAS_F; p = pivot(f'barreau_{i}', (x, YG, 0)); bars.append(p)
    with pris(p):
        B('Lisse', x-1.1, x+1.1, YG-1.3, YG+1.3, 2.2, 204.2, FN, .4)
        B('Poli', x-1.25, x+1.25, YG-1.45, YG+1.45, 96, 132, AP, .5)   # lustré par les mains
        cyl('Galet_grille', (x, YG-2.4, 204), (x, YG+2.4, 204), 1.7, BZ, 8)
        riv([(x, YG-1.4, z) for z in (30, 100, 170)], FACE, .9, BZ)
        if i == N-1:
            B('Montant_tete', x-2.2, x+3.0, YG-2.4, YG+2.4, 3, 204, LM, .8)
            tuyau('Poignee_grille', [(x, YG-2.4, 92), (x-1, YG-7, 96), (x-1, YG-7, 124), (x, YG-2.4, 128)], 1.2, AP, lisse=False, n=8)
            B('Serrure', x-4.5, x+3.5, YG-4.0, YG-2.0, 134, 148, BZ, .8); cyl('Carre', (x-.5, YG-5.4, 141), (x-.5, YG-3.8, 141), 1.2, FN, 4)
            B('Attache_chaine', x-3, x+3, -105, -101.5, 204, 218, AC, .6); V((x, -105, 215), FACE, 1.0, BZ)
th_f = math.acos(PAS_F/LB); th_o = math.acos(PAS_O/LB); liens = []
for i in range(N-1):
    xa = XG+i*PAS_F
    for k, z in enumerate((8, 77, 146)):
        for sens in (1, -1):
            zz = z if sens > 0 else z+LB*math.sin(th_f); y = YG-1.9 if sens > 0 else YG+1.9
            pv = pivot(f'ciseau_{i}_{k}_{sens}', (xa, y, zz), bars[i], (0, -1, 0), x=(1, 0, 0)); liens.append((pv, sens))
            d = V3((math.cos(th_f), 0, math.sin(th_f)*sens)); a = V3((xa, y, zz))
            with pris(pv):
                balayage('Ciseau', [a-d*1.5, a+d*(LB+1.5)], [(-.75, -1.1), (.75, -1.1), (.75, 1.1), (-.75, 1.1)], AC if k != 1 else LA, haut=V3((-d.z, 0, d.x)))
                riv([a+V3((0, -.5 if sens > 0 else .5, 0))], FACE if sens > 0 else UY, .75, BZ)

# ---- entraînement : moteur, roues 12/36, chaîne tendue d'un bout à l'autre du linteau
RP = 8.0; CX0, CX1, CZ = -88., 100., 220.
pig = []
for i, x in enumerate((CX0, CX1)):
    o, r = pignon_chaine((x, -103.5, CZ), (0, -1, 0), 20, pas=TAU*RP/20, ep=1.4, mat=AC)
    pv = pivot(f'pignon_{i}', (x, -103.5, CZ), None, (0, -1, 0), x=(1, 0, 0)); attacher(o, pv); pig.append(pv)
    with pris(pv): cyl('Moyeu_pignon', (x, -105.4, CZ), (x, -101.6, CZ), 2.4, BZ); V((x+3, -105.4, CZ), FACE, .7)
    cyl('Axe_pig', (x, -106, CZ), (x, -100, CZ), 1.1, AP)
pts = [(CX0+RP*math.cos(t), -103.5, CZ+RP*math.sin(t)) for t in np.linspace(math.pi/2, 3*math.pi/2, 7)]+[(CX1+RP*math.cos(t), -103.5, CZ+RP*math.sin(t)) for t in np.linspace(-math.pi/2, math.pi/2, 7)]
chaine([V3(p) for p in pts], pas=4.2, w=1.2)
# fronton de levage : moteur -> pignon 16 / roue 24, pignon 12 / roue 24 sur l'arbre de la chaîne (module 20, deux plans), rapport 3
m = 2.0; A1, A2 = math.radians(56), math.radians(-6)
M0 = F(CX0, -116.0, CZ); Mb, phb = engrener(M0, m, 24, 12, A1)
Mb2 = Mb@Matrix.Translation((0, 0, 5.0)); Md, phd = engrener(Mb2, m, 24, 16, A2)
def mobile(nom, z, Mx, mat, **k):
    pv = pivot(nom+'_axe', Mx.translation, None, (0, -1, 0), x=(1, 0, 0)); attacher(roue(nom, m, z, 4.0, Mx, mat, **k), pv); return pv
p36 = mobile('roue_grille', 24, M0, LA, bras=5, trou=1.3, moyeu=6.0)
pB = mobile('pignon_renvoi', 12, Mb@Matrix.Rotation(phb, 4, 'Z'), AC, trou=1.3)
pC = mobile('roue_renvoi', 24, Mb2, LA, bras=6, trou=1.3, moyeu=6.0)
p12 = mobile('pignon_moteur', 16, Md@Matrix.Rotation(phd, 4, 'Z'), AC, trou=1.3)
pm = Md.translation; qb = Mb.translation
# platine ajourée : bielles de fonte entre les trois axes, paliers de bronze, écrous
axes3 = [V3((CX0, -110.5, CZ)), V3((qb.x, -110.5, qb.z)), V3((pm.x, -110.5, pm.z))]
for a, b in ((axes3[0], axes3[1]), (axes3[1], axes3[2]), (axes3[0], V3((-62, -110.5, 230))), (axes3[2], V3((-20, -108, 230)))):
    balayage('Bielle_fronton', [a, b], [(-3.2, -1.2), (3.2, -1.2), (3.2, 1.2), (-3.2, 1.2)], FN, haut=UY)
    lig(a.lerp(b, .25)+V3((0, -1.2, 0)), a.lerp(b, .75)+V3((0, -1.2, 0)), 9, .9, BZ)
for a, y1, pv in ((axes3[0], -119.0, p36), (axes3[1], -124.0, pC), (axes3[2], -124.0, p12)):
    cyl('Palier_fronton', (a.x, -112.5, a.z), (a.x, -108.5, a.z), 5.2, BZ, 10, .3)
    cyl('Arbre_fronton', (a.x, y1, a.z), (a.x, -101, a.z), 1.6, AP)
    with pris(pv): cyl('Ecrou_arbre', (a.x, y1+.6, a.z), (a.x, y1-1.8, a.z), 3.0, BZ, 6); V((a.x, y1-1.8, a.z), FACE, 1.1)
tour('Moteur', arrondir([(0, 0), (10, 0), (10, 2), (8.8, 2.5), (8.8, 21), (10, 21.5), (10, 23), (0, 23)], .4), repere((pm.x, -101, pm.z), UY), FO, 14)
for k in range(8): t = k*TAU/8; cyl('Enroulement_m', (pm.x+9*math.cos(t), -97, pm.z+9*math.sin(t)), (pm.x+9*math.cos(t), -82, pm.z+9*math.sin(t)), 1.3, CU, 6, 0)
tour('Collier_moteur', [(9.8, 0), (10.6, .3), (10.6, 2.0), (9.8, 2.3)], repere((pm.x, -80.8, pm.z), UY), LM, 14)
B('Berceau_moteur', pm.x-9, pm.x+9, -100, -84, 226, pm.z-7, FN, .6)
# ajours du linteau : cornière devant la chaîne et guides
for x in (-60, -20, 18):
    B('Fer_linteau', x-1.6, x+1.6, -110, -100, 210, 232, FN, .4); V((x, -110, 226), FACE, .9, BZ)
plaque_id((-40, -110.5, 222), FACE, [('ASC-VI-0116', 3.4), ('PROPRIÉTÉ DE LA FONDERIE', 1.7)], 34, 12)
B('Appui_plaque', -58, -22, -110.4, -100, 214.5, 216, FN, .3)
B('Plaque_charge', -16, 14, -110, -108.6, 214, 228, 'email_blanc', .4); texte('870 KG', F(-1, -110.02, 222), 5.0); texte('SIX. PAS SEPT.', F(-1, -110.02, 216.5), 2.5)
for x in (-13, 11): V((x, -110, 225), FACE, .6, BZ)
B('Appui_charge', -19, -16, -110, -100, 214, 228, FN, .3); B('Appui_charge2', 14, 19, -110, -100, 214, 228, FN, .3)

# ================================================================ 5. LA TÊTE DU LIFTIER (à droite du linteau)
HX, HY, HZ = 54., -112., 231.
AVANT_TETE = set(bpy.data.objects)
B('Embase_cou', HX-18, HX+18, -106, -99, 210, 230, LM, 1.2)
for dx in (-13, 13):
    for z in (214, 226): V((HX+dx, -106, z), FACE, 1.1, AC)
cou = pivot('cou', (HX, -110, HZ))
with pris(cou):
    tour('Rotule', arrondir([(0, -5), (6, -4), (7.5, 0), (6, 4), (0, 5)], 1.0), repere((HX, -109, HZ), UY), BZ, 16)
    # crâne : boîtier octogonal de laiton, joues rivées
    def octo(w, h, c): return [(-w+c, -h), (w-c, -h), (w, -h+c), (w, h-c), (w-c, h), (-w+c, h), (-w, h-c), (-w, -h+c)]
    plaque('Crane', [octo(25, 22, 9)], 13, F(HX, -118.5, HZ+1), LM, 1.6)
    plaque('Visage', [octo(23, 20, 8)], 2.0, F(HX, -125.8, HZ+1), LA, .6)
    riv([(HX+x, -126.8, HZ+1+z) for x, z in ((-21, -8), (-21, 8), (21, -8), (21, 8), (-13, -18), (13, -18), (-13, 18), (13, 18), (0, -18.5))], FACE, 1.0, AC)
    # grand oeil à diaphragme, petit oeil-loupe sur bras
    def oeil(x, z, r, y):
        tour('Orbite', arrondir([(r*.9, 0), (r*1.35, 0), (r*1.35, r*.3), (r*1.12, r*.55), (r*.95, r*.5), (r*.9, r*.2)], .3), repere((x, y, z), FACE), LM, 24)
        tour('Fond_oeil', [(0, 0), (r*.95, 0)], repere((x, y-.4, z), FACE), 'trou', 20)
        tour('Iris', [(r*.46, 0), (r*.68, .2), (r*.68, .8), (r*.46, 1.0)], repere((x, y-.2, z), FACE), AC, 20)
        o = tour('Pupille', [(0, 0), (r*.46, 0), (r*.34, .9), (0, 1.1)], repere((x, y-.3, z), FACE), 'lueur', 14); o['intensite'] = .8
        tour('Prunelle', [(0, 0), (r*.19, 0), (r*.14, .5), (0, .6)], repere((x, y-1.3, z), FACE), 'encre', 10)   # le point noir qui donne le regard
        tour('Cristal', [(r*.95, r*.34), (r*.6, r*.52), (0, r*.62)], repere((x, y, z), FACE), 'verre', 20)
        for i in range(8): t = i*TAU/8+.2; V((x+r*1.2*math.cos(t), y-r*.5, z+r*1.2*math.sin(t)), FACE, .55, AC, 'fendue')
    oeil(HX-8.5, HZ+4, 8.6, -126.6); oeil(HX+12, HZ+1, 5.0, -126.6)
    # porte-voix sur la joue droite
    tuyau('Cornet_col', [(HX+22, -119, HZ-8), (HX+31, -119, HZ-9), (HX+35, -121, HZ-7), (HX+36, -122, HZ-4)], 2.4, LA, n=10)
    tour('Pavillon', [(2.3, 0), (2.8, 3), (4.6, 7), (8.0, 10), (8.6, 10.4), (7.6, 10.4), (4.0, 7.4), (2.0, 3), (1.6, 0)], repere((HX+36, -122, HZ-4), (.75, -.65, .2)), LA, 20)
    tour('Gorge', [(0, 0), (2.5, 0)], repere(V3((HX+36, -122, HZ-4))+V3((.75, -.65, .2)).normalized()*2.0, (.75, -.65, .2)), 'trou', 12)
    collier((HX+29, -120.5, HZ-9), (1, -.3, 0), 2.4, BZ)
    # index des étages : demi-cadran d'émail en front, sous la visière
    plaque('Ecusson_index', [[(-13, 0)]+[(13*math.cos(t), 13*math.sin(t)) for t in np.linspace(0, math.pi, 13)][:]], 2.6, F(HX+4, -123, HZ+22.5), LM, .5)
    plaque('Email_index', [[(10.8*math.cos(t), 10.8*math.sin(t)) for t in np.linspace(0, math.pi, 17)]], .6, F(HX+4, -124.5, HZ+23.5), 'email_blanc', .1)
    for i, t in enumerate(np.linspace(.18, math.pi-.18, 9)):
        r0 = 7.2 if i in (0, 4, 8) else 8.6
        cyl('Graduation', (HX+4+r0*math.cos(t), -124.9, HZ+23.5+r0*math.sin(t)), (HX+4+10*math.cos(t), -124.9, HZ+23.5+10*math.sin(t)), .28, 'encre', 4, .02)
    texte('CENDRE', F(HX-2.5, -125.0, HZ+25.0), 1.5); texte('PRESSES', F(HX+11, -125.0, HZ+25.0), 1.5)
    # casquette de liftier : calot rouge cerclé de laiton, visière, de travers
    Mc = repere((HX-12, -115, HZ+24), (-.24, -.06, 1))
    tour('Calot', arrondir([(0, 0), (12.5, 0), (13, 5), (14.8, 8.6), (14, 10.4), (0, 11.6)], .8), Mc, RG, 24)
    tour('Jonc', [(12.6, 1.2), (13.5, 1.6), (13.6, 3.8), (12.8, 4.2)], Mc, LA, 24)
    tour('Bouton', [(0, 11), (2.4, 11.2), (2.0, 12.8), (0, 13.2)], Mc, LA, 10)
    plaque('Visiere', [[(13*math.cos(t), 13*math.sin(t)) for t in np.linspace(-2.5, -.65, 9)]+[(18.5*math.cos(t), 18.5*math.sin(t)) for t in np.linspace(-.75, -2.4, 9)]], 1.0, Mc@Matrix.Translation((0, 0, .9)), FN, .3)
    V(Mc@V3((0, -13.2, 6.5)), (Mc.to_3x3()@V3((0, -1, 0))), 2.0, BZ, 'fendue')
    B('Menton', HX-15, HX+9, -128.5, -122, HZ-21.5, HZ-18, FN, .8)
# aiguille de l'index
aig = pivot('aiguille_index', (HX+4, -125.6, HZ+23.5), cou, (0, -1, 0), x=(1, 0, 0))
with pris(aig):
    plaque('Aiguille_i', [[(-1.0, -2), (1.0, -2), (.35, 9.6), (-.35, 9.6)]], .5, F(HX+4, -125.6, HZ+23.5, .95), 'encre_rouge', .05)
    cyl('Moyeu_i', (HX+4, -124.6, HZ+23.5), (HX+4, -126.6, HZ+23.5), 1.5, BZ)
# paupières : deux volets à charnière au-dessus du grand oeil et du petit
paup = []
for x, z, r, roll in ((HX-8.5, HZ+4, 8.6, .10), (HX+12, HZ+1, 5.0, -.16)):
    pv = pivot('volet_oeil', (x, -131.6, z+r*1.08), cou, (1, 0, 0)); paup.append(pv)
    with pris(pv):
        M2 = base3((x, -131.8, z+r*1.08), (math.cos(roll), 0, math.sin(roll)), (0, -1, .25))
        plaque('Paupiere', [[(-r*1.2, 0), (r*1.2, 0)]+[(r*1.2*math.cos(t), -r*.62*math.sin(t)) for t in np.linspace(0, math.pi, 9)]], .9, M2, LM, .25)
        cyl('Charniere', (x-r*1.35, -131.6, z+r*1.08), (x+r*1.35, -131.6, z+r*1.08), .8, AC, 8)
        riv([M2@V3((u*r*.7, -r*.12, .45)) for u in (-1, 0, 1)], FACE, .6, BZ)
    with pris(cou):
        for s in (-1, 1): B('Oreille_volet', x+s*r*1.3-.8, x+s*r*1.3+.8, -132.6, -126, z+r*1.08-1.2, z+r*1.08+1.2, FN, .3)
with pris(cou):
    # bouche : quatre lames de persienne qui battent quand il parle
    B('Caisse_voix', HX-15, HX+9, -127.6, -125, HZ-18, HZ-6.5, 'trou', .2)
    for dx in (-15.6, 9.6): B('Joue_voix', HX+dx-1.2, HX+dx+1.2, -131, -125, HZ-18.5, HZ-6, FN, .6)
    B('Levre', HX-16, HX+10, -131, -125, HZ-6.6, HZ-5, LM, .5)
lames = []
for k in range(4):
    z = HZ-8.0-k*3.1; pv = pivot(f'lame_{k}', (HX-3, -128.8, z), cou, (1, 0, 0)); lames.append(pv)
    with pris(pv):
        boite('Lame_voix', (0, 0, 0), (23, .8, 2.6), LA if k % 2 else LM, .25, Matrix.Translation((HX-3, -129.2, z-.4))@Matrix.Rotation(math.radians(-28), 4, 'X'))
        cyl('Axe_lame', (HX-15, -128.8, z), (HX+9, -128.8, z), .45, AC, 6)
# soufflet de joue (diaphragme) sur le flanc gauche
souf = pivot('soufflet_joue', (HX-24.5, -118, HZ-4), cou)
with pris(souf):
    for k in range(5): r = 8.0 if k % 2 == 0 else 6.2; tour('Pli', [(r*.7, 0), (r, .5), (r, 1.3), (r*.7, 1.8)], repere((HX-25.0-k*1.75, -118, HZ-4), -UX), 'toile' if k % 2 == 0 else FN, 16)
    cyl('Ame_souf', (HX-22, -118, HZ-4), (HX-34, -118, HZ-4), 4.9, FN, 8)
    tour('Disque_souf', arrondir([(0, 0), (8.6, 0), (8.6, 2), (0, 2.8)], .4), repere((HX-33.6, -118, HZ-4), -UX), LM, 18); V((HX-36.3, -118, HZ-4), -UX, 1.4, BZ, 'fendue')

# la tête reste en retrait du plan des traverses de la gaine (y = -125)
# tête au format d'un visage qu'on lit depuis le quai : un quart plus grande, autour du cou
KT = 1.26; CT = V3((HX, -110, HZ)); TETE = [o for o in bpy.data.objects if o not in AVANT_TETE]
bpy.context.view_layer.update(); W0_ = {o: o.matrix_world.copy() for o in TETE}
def rang(o): return 0 if o.parent is None else 1+rang(o.parent)
for o in sorted(TETE, key=rang):
    q = W0_[o].to_quaternion(); ech = W0_[o].to_scale(); loc = CT+(W0_[o].translation-CT)*KT
    taille_ = None if o.type == 'EMPTY' else ech                       # tôles et textes (courbes) : échelle portée par l'objet
    if o.type == 'MESH':
        if o.data.users > 1: o.data = o.data.copy()
        o.data.transform(Matrix.Diagonal((*(ech*KT), 1))); taille_ = None
        for md_ in o.modifiers:
            if md_.type == 'BEVEL': md_.width *= KT
    elif o.type != 'EMPTY': taille_ = ech*KT
    o.matrix_world = Matrix.LocRotScale(loc, q, taille_); bpy.context.view_layer.update()
    if o.type == 'EMPTY': o['repos'] = [list(l) for l in o.matrix_local]
def tete(p): return CT+(V3(p)-CT)*KT+V3((0, 13, 0))
cou.matrix_world = Matrix.Translation((0, 13, 0))@cou.matrix_world; bpy.context.view_layer.update(); cou['repos'] = [list(l) for l in cou.matrix_local]

# ================================================================ 6. PESEUR : cadran d'émail sur le pilastre droit, tringle jusqu'aux lames
C0 = V3((96, -114.6, 160))
B('Support_peseur', 94, 110, -115, -111, 152, 168, FN, .5)
cadran(repere(C0, FACE), 13.5, 8, 6, 2, divisions=32)
texte('LES DEUX PÈSENT', F(96, -116.38, 143.5), 2.0, mat='encre'); B('Plaquette_peseur', 83, 109, -116.4, -114, 141.5, 147.5, 'email_blanc', .4); B('Patte_plaquette', 100, 107, -115, -111, 140, 153, FN, .3)
cyl('Tringle_peseur', (101, -114, -20), (101, -114, 148), .9, AP, 8)
for z in (30, 76, 120): B('Guide_tringle', 99, 106, -116, -111, z-1.6, z+1.6, BZ, .4); V((104.5, -116, z), FACE, .6)
cyl('Levier_lame', (101, -114, -20), (86, -55, -20), 1.1, AC, 8); tourillon((101, -114, -20), UX, 2.4, 5, BZ, gr=False)
# bouton d'appel et de départ sur le pilastre gauche
B('Boite_boutons', -112, -103, -117, -111, 118, 148, LM, 1.2)
for z, m_ in ((141, LA), (131, LA), (123, RG)): cyl('Bouton', (-107.5, -117, z), (-107.5, -120, z), 2.6, m_, 12, .5)
for z in (146, 120): V((-107.5, -117, z), FACE, .8, AC)

# ================================================================ 7. INTÉRIEUR : manette, bras du liftier, lampes, cornet, tarif
# secteur à crans et manette : l'ordre part au tiroir par la chaînette qui monte à l'étrier
MP = V3((76, -80, 116)); KN = V3((66, -80, 150))
B('Console_manette', 73, 109, -88, -72, 100, 110, FN, .8); B('Colonne_manette', 73, 83, -85, -75, 108, 119, LM, 1.0)
o = [(0, 0)]+[((19 if i % 2 else 17)*math.cos(t), (19 if i % 2 else 17)*math.sin(t)) for i, t in enumerate(np.linspace(.7, 2.55, 17))]
plaque('Secteur', [o], 1.6, F(MP.x, -76, MP.z), BZ, .2)
man = pivot('manette', MP, None, (0, -1, 0), x=(1, 0, 0))
with pris(man):
    cyl('Levier', MP, KN, 1.5, AP, 8); tour('Pommeau', arrondir([(0, -4), (2.8, -3), (3.4, 0), (2.4, 3.4), (0, 4.2)], .6), repere(KN, KN-MP), LA, 12)
    cyl('Axe_manette', MP+V3((0, -4, 0)), MP+V3((0, 6, 0)), 2.6, AC, 10); V(MP+V3((0, -4, 0)), FACE, 1.5, BZ, 'fendue')
chaine([V3((104, -74, 110)), V3((106, -73, 205)), V3((108, -73, 205)), V3((106, -74, 110))], pas=4.0, w=1.0)
cyl('Renvoi_bas', (76, -73.5, 110), (108, -73.5, 110), 1.0, AC, 6); cyl('Renvoi_haut', (102, -73, 205), (110, -73, 205), 2.6, BZ, 10)
# bras : épaule sur la cornière, coude, pince à trois doigts
S = V3((100, -50, 162)); W0 = KN+V3((5, 4, 1)); E = cinematique2(S, W0, 38, 36, pli=(-.2, .6, -1))
B('Platine_epaule', 104, 112, -62, -38, 150, 176, FN, .8)
for y in (-58, -42):
    for z in (154, 172): V((104, y, z), -UX, 1.1, BZ)
tourillon(S, UY, 5, 10, BZ); cyl('Potence_epaule', S, (106, -50, 162), 3.4, FO, 10)
ep = pivot('epaule_liftier', S)
with pris(ep):
    for dy in (-5.0, 5.0): balayage('Humerus', [S+V3((0, dy, 0)), E+V3((0, dy, 0))], [(-3.4, -1.3), (3.4, -1.3), (3.4, 1.3), (-3.4, 1.3)], LA, haut=UY)
    ressort(S.lerp(E, .15)+V3((0, 0, 6)), S.lerp(E, .85)+V3((0, 0, 6)), 2.8, .7, 8, AC)
    for t in (.15, .85): cyl('Traverse_bras', S.lerp(E, t)+V3((0, -5.4, 0)), S.lerp(E, t)+V3((0, 5.4, 0)), 1.5, AC, 6)
    for t in (.15, .85): cyl('Ergot', S.lerp(E, t), S.lerp(E, t)+V3((0, 0, 6.6)), 1.1, BZ, 6)
cd = pivot('coude_liftier', E, ep)
with pris(cd):
    tourillon(E, UY, 6, 14, AC); cyl('Radius', E, W0, 4.0, LA, 10); cyl('Manchette', E.lerp(W0, .62), E.lerp(W0, .92), 5.4, RG, 10, .4); cyl('Cable_doigt', E+V3((0, -4, 0)), W0+V3((0, -3, 0)), .45, FN, 5)
    tour('Poignet', arrondir([(0, -2.5), (5.8, -2.5), (5.8, 2.5), (0, 2.5)], .4), repere(W0, KN-W0), BZ, 12)
    u = (KN-W0).normalized(); v = u.orthogonal().normalized(); w = u.cross(v)
    for k in range(3):
        a = k*TAU/3; d = v*math.cos(a)+w*math.sin(a)
        p0 = W0+d*4.6; p1 = KN+d*7.6-u*1.5; p2 = KN+d*3.4+u*5.5
        cyl('Phalange', p0, p1, 2.0, LA, 6); cyl('Phalange2', p1, p2, 1.6, AC, 6); cyl('Noeud', p1-w*2.4, p1+w*2.4, 1.7, BZ, 6)
# plafonnier grillagé et lampe de fond
lampe_ampoule((-18, 20, toit(-18)-6), (0, 0, -1), 6.0, puissance=110.0, portee=7.0)
cyl('Rosace', (-18, 20, toit(-18)-1), (-18, 20, toit(-18)-7), 5.0, LM, 14)
cyl('Douille', (-18, 20, toit(-18)-10), (-18, 20, toit(-18)-13), 4.1, LM, 12)
lampe_ampoule((-92, 101, 180), (0, -.5, -1), 3.6, puissance=45.0, portee=4.0)
_d = V3((0, -.5, -1)).normalized(); cyl('Douille2', V3((-92, 101, 180))+_d*2.4, V3((-92, 101, 180))+_d*4.4, 2.5, LM, 10)
B('Applique', -98, -86, 101, 110, 180, 190, LM, 1.0)
# cornet intérieur relié à la tête par un tube
tuyau('Tube_voix', [(HX, -101, 214), (HX, -94, 210), (HX+30, -92, 206), (104, -80, 205), (104, 20, 205), (80, 70, 205), (60, 90, 196)], 2.0, CU, n=8)
for p, d in (((104, -40, 205), (0, 1, 0)), ((104, 10, 205), (0, 1, 0))): collier(p, d, 2.0, BZ)
tour('Cornet_dedans', [(1.9, 0), (2.6, 3), (5.0, 7), (8.0, 9), (6.8, 9), (3.8, 7), (1.6, 3)], repere((60, 90, 196), (-.45, -.6, -.65)), LA, 18)
B('Patte_cornet', 56, 64, 88, 108, 196, 200, FN, .5)
# tarif émaillé sur la paroi du fond
B('Plaque_tarif', -30, 30, 101, 108.6, 120, 198, FN, .8); B('Email_tarif', -28, 28, 100, 101.2, 122, 196, 'email_blanc', .3)
panneau('tarif_ascenseur', (0, 99.8, 159), (0, -1, 0), 54)
for x in (-26, 26):
    for z in (125, 193): V((x, 100, z), FACE, .9, BZ)

# ================================================================ 8. TOIT ET DOS : accumulateur, dynamo de galet, câbles sur porcelaine
for k in range(4):
    x = -86+k*17; z = toit(x+0)+1
    tour('Bocal', arrondir([(0, 0), (6.8, 0), (7.2, 1), (7.2, 15), (5.4, 18), (0, 18)], .7), repere((x, 70, 229), UZ), 'verre_ambre' if k != 2 else 'porcelaine', 14)
    cyl('Plaque_bocal', (x, 70, 229.2), (x, 70, 247), 3.4, FN, 6); tour('Couvercle', [(0, 0), (6.0, 0), (5.6, 2.2), (0, 2.6)], repere((x, 70, 246.6), UZ), FO, 14)
    for dx in (-3, 3): cyl('Borne', (x+dx, 70, 248), (x+dx, 70, 253), 1.0, CU, 6)
for k in range(3): x = -86+k*17; tuyau('Pont', [(x+3, 70, 252), (x+8.5, 70, 255), (x+14, 70, 252)], .7, CU, lisse=False, n=6)
B('Berceau_accus', -96, -26, 60, 80, 224, 229.6, FN, .8); B('Sangle_accus', -95, -27, 61.5, 63, 236, 240, BZ, .4)
for x in (-95, -61, -27): B('Pied_berceau', x-2, x+2, 61, 79, toit(x)-2, 226, FN, .4); B('Tige_sangle', x-1, x+1, 61, 63, 229, 238, FN, .2)
# dynamo menée par le galet de tête droit : 36 dents sur l'axe du galet, 12 sur la dynamo
md = .4; G0 = F(114.2, -11.0, 222)
Gd, ph2 = engrener(G0, md, 42, 14, 2.25)
roue('Roue_dynamo', md, 42, 2.0, G0, LA, bras=5, trou=1.8, moyeu=3.0)
roue('Pignon_dynamo', md, 14, 2.6, Gd@Matrix.Rotation(ph2, 4, 'Z'), AC, trou=.8)
pd = Gd.translation
cyl('Arbre_galet_long', (114.2, -13, 222), (114.2, -6, 222), 1.6, AP); V((114.2, -13, 222), FACE, 1.4, BZ)
B('Patin_arbre', 112, 118, -8, -5, 218, 226, FN, .4)
cyl('Arbre_dynamo', (pd.x, -13, pd.z), (pd.x, -6, pd.z), .9, AP); V((pd.x, -13, pd.z), FACE, .8)
tour('Dynamo', arrondir([(0, 0), (8, 0), (8, 2), (7, 2.5), (7, 20), (8, 20.5), (8, 23), (0, 23)], .4), repere((pd.x, -8.6, pd.z), UY), FO, 18)
for k in range(8): t = k*TAU/8; cyl('Enroulement', (pd.x+7*math.cos(t), -3, pd.z+7*math.sin(t)), (pd.x+7*math.cos(t), 9, pd.z+7*math.sin(t)), 1.0, CU, 6)
B('Socle_dynamo', pd.x-8, pd.x+8, -4, 12, toit(pd.x)-1, pd.z-6, FN, .6)
for p in ([(pd.x, 14, pd.z), (80, 24, 240), (40, 22, 235), (-10, 40, 236), (-35, 70, 250), (-35, 70, 253)],
          [(-86-3, 70, 253), (-100, 40, 236), (-104, -20, 225), (-100, -76, 228), (pm.x, -80, pm.z+4)],
          [(-83, 70, 253), (-70, 50, 236), (-18, 20, toit(-18)+1)]):
    flexible(p, 1.1, FN)
for p in ((40, 22), (-10, 40), (-102, -20)):
    cyl('Isolateur', (p[0], p[1], toit(p[0])-1), (p[0], p[1], toit(p[0])+4 if p[0] > -100 else 225), 2.2, 'porcelaine', 10)
# dos : plaque d'entretien
B('Plaque_entretien', 30, 70, 110, 112.4, 190, 208, LM, .5)
texte('GRAISSER', base3((50, 112.42, 202), -UX, UY), 3.6); texte('CHAQUE MATIN', base3((50, 112.42, 195), -UX, UY), 3.0)
for x in (33, 67): V((x, 112.4, 199), UY, .8, AC)
# burette du liftier pendue au dos
cyl('Crochet', (-80, 108, 89.6), (-80, 119, 89.6), 1.1, FN, 6)
tour('Burette', arrondir([(0, 0), (7, 0), (7.6, 1.4), (7.6, 13), (5.4, 16), (1.8, 17.6), (1.8, 20), (0, 20.2)], .6), repere((-80, 119, 64), UZ), CU, 16)
tuyau('Anse', [(-80, 119, 83), (-80, 122, 89), (-80, 117, 90), (-80, 113, 84), (-80, 114, 77)], .8, LM, n=6)
tuyau('Bec', [(-85, 119, 76), (-92, 121, 84), (-97, 122, 93)], .6, LA, n=6)
# grille à huit : numéro de cage riveté sur le flanc droit
grille_huit('0116', base3((113.5, 0, 26), UY, UX)@Matrix.Rotation(-math.pi/2, 4, 'X'), pas=2.4, r=.55)

# ================================================================ 9. ANCRES, COLLISIONS, ÉMETTEURS
boite_col((0, 0, -7), (228, 224, 16))
boite_col((0, 109, 107), (228, 8, 215)); boite_col((-112, 0, 107), (8, 224, 215)); boite_col((112, 0, 107), (8, 224, 215))
ancre('regard', tete((HX-8.5, -124, HZ+4)), FACE, parent=cou)
ancre('porte', (4, -110, 1.5), FACE, classe='P4', largeur=200, vers='interieur')
ancre('interaction', (-107.5, -121, 131), FACE, action='ascenseur')
ancre('interaction', (60, -122, 120), FACE, action='parler')
ancre('accroche', (0, 2, 262), UZ, sorte='cable')
for i, (x, y) in enumerate(((-60, 55), (0, 55), (55, 45), (-60, -20), (0, -25), (45, -15))):
    ancre('poste', (x, y, 1.5), FACE, metier='passager', rang=i)
vapeur((pm.x, -90, pm.z+10), (0, 0, 1), .15, .08, .25, 'chaleur')
vapeur((pd.x+2, -10, pd.z), (.3, -1, .4), .2, .03, .8, 'etincelles', .3)
vapeur((118, -6, -24), (0, 0, -1), .2, .02, .3, 'goutte', .4)

# ================================================================ 10. MOUVEMENT
def grille(o):
    """o : 0 fermée, 1 ouverte. Ciseaux à longueur constante : l'angle suit le pas des barreaux"""
    s = PAS_F+(PAS_O-PAS_F)*o; th = math.acos(max(-1, min(1, s/LB)))
    for i, p in enumerate(bars): placer(p, dx=i*(s-PAS_F))
    for pv, sens in liens: tourner(pv, z=math.degrees(th-th_f)*sens)
    course = (N-1)*(PAS_F-s)        # la tête recule vers -X : brin du bas, sens horaire vu de la rue
    a = -math.degrees(course/RP)
    for p in pig: tourner(p, z=a)
    tourner(p36, z=a); tourner(pB, z=-a*2); tourner(pC, z=-a*2); tourner(p12, z=a*3)
def bras(a):
    """manette inclinée de a degrés vers la gauche, la main suit"""
    R_ = Matrix.Rotation(math.radians(-a), 4, 'Y'); k = MP+R_.to_3x3()@(KN-MP); tourner(man, z=a)
    W1 = k+(W0-KN); E1 = cinematique2(S, W1, (E-S).length, (W0-E).length, (-.2, .6, -1))
    orienter(ep, S, E, S, E1); orienter(cd, E, W0, E1, W1)
def visage(rx=0, ry=0, rz=0, volet=0., bouche=0., souffle=0., index=0.):
    tourner(cou, x=rx, y=ry, z=rz)
    for i, p in enumerate(paup): tourner(p, x=volet*(1.0 if i == 0 else .8))
    for k, p in enumerate(lames): tourner(p, x=bouche*(1-.12*k))
    placer(souf, dx=-souffle); tourner(aig, z=index)
def lis(t, a, b): u = max(0., min(1., (t-a)/(b-a))); return u*u*(3-2*u)
def repos(t):
    grille(0.); bras(1.2*onde(t, 1))
    blink = 58*max(0, 1-abs(t-.62)/.05)+40*max(0, 1-abs(t-.70)/.035)
    visage(rx=1.6*onde(t, 1), ry=2.2*onde(t, 1, .2), rz=4*onde(t, 1, .6), volet=3+blink, souffle=1.6*(onde(t, 2)+1)/2, index=-4+2.0*onde(t, 5)*max(0, onde(t, 1)))
def course_grille(u):
    """départ lent, plein élan, butée et rebond"""
    if u < .8: v = u/.8; return 1.015*v*v*(3-2*v)
    v = (u-.8)/.2; return 1.015-.015*v-.03*math.sin(math.pi*min(1, v*1.6))*(1-v)
def ouvre(t):
    a = lis(t, .04, .22)-lis(t, .86, 1.0)*.3
    grille(course_grille(lis(t, .14, .94) if False else max(0, min(1, (t-.14)/.80))))
    bras(28*a)
    k = lis(t, 0, .2)*(1-lis(t, .82, 1))
    visage(rx=8*k-3*lis(t, .9, 1)*(1-lis(t, .97, 1)), ry=-6*k, rz=-18*lis(t, .1, .55)*(1-lis(t, .8, 1)), volet=4+14*k, souffle=3*math.sin(math.pi*t), index=-4)
def ferme(t):
    u = max(0, min(1, (t-.16)/.78))
    grille(1-course_grille(u) if u < .8 else max(0, 1-course_grille(u)) + .02*abs(math.sin(math.pi*3*(u-.8)/.2))*(1-(u-.8)/.2))
    bras(28*.7*(1-lis(t, .06, .24))-10*math.sin(math.pi*lis(t, .06, .9)))
    clac = max(0, 1-abs(t-.93)/.06)
    visage(rx=5*clac+4*math.sin(math.pi*t), ry=5*math.sin(math.pi*t), rz=-16*math.sin(math.pi*lis(t, .1, .95)), volet=4+50*clac, souffle=3*math.sin(math.pi*t), index=-4-8*lis(t, .9, 1)*(1-lis(t, .96, 1)))
def parle(t):
    grille(0.); bras(0)
    syll = [1, .2, .8, 0, .6, 1, .1, .7, .9, 0, 0, .0]
    x = t*len(syll); i = int(x) % len(syll); f = x-int(x); v = syll[i]+(syll[(i+1) % len(syll)]-syll[i])*f
    visage(rx=3*v-1.5*onde(t, 2), ry=5*onde(t, 1), rz=-10*math.sin(math.pi*t)**2+4*onde(t, 3)*math.sin(math.pi*t), volet=2+10*(1-v)*math.sin(math.pi*t)**2, bouche=27*v, souffle=4*v, index=42*math.sin(math.pi*t)**2*onde(t, 2))
cycle('repos', 4.0, repos)
cycle('ouvre', 2.6, ouvre, boucle=False)
cycle('ferme', 2.4, ferme, boucle=False)
cycle('parle', 3.0, parle)
neutre()
exporter(dict(titre='Ascenseur des Deux', resume='cage vivante de la Montée, à visage de liftier et grille accordéon', fiche='docs/bestiaire/fixes/ascenseurs.md', matricule='ASC-VI-0116'), au_sol=False, tolerer=('Graduation',))   # graduations : encre posée sur l'émail
