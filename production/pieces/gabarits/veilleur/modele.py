"""Veilleur de nuit VEIL-7018, dit Grand-Falot. Fiche : docs/bestiaire/gabarits/veilleurs-de-nuit.md
Parti de forme.
  Silhouette : un héron en capote. Deux échasses au jarret retourné, une cloche de toile haute et ouverte, un col en crosse qui porte le falot en avant.
  Masses : le falot (tête, sans yeux), la cloche avec le four à briques au ventre, le râtelier de six couvertures qui hérisse le dos.
  Asymétrie : tige d'écoute à pavillon sur l'épaule gauche jusqu'au sol, clé carrée sur l'avant-bras droit, cheminée du four à droite, jambe gauche greffée.
  Énergie : deux accumulateurs derrière le four, machine à volant et train sur le flanc droit, pompe à huile vers les membres, batterie vers le falot.
  Geste : écouter, puis se redresser et lever le falot.
Côté droit de la créature = x négatif. L'avant regarde -Y."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
import random
from contextlib import contextmanager
demarrer('veilleur', 'creature', tol=.095)
import meca as _m
_vis0 = _m.vis
def _vis1(p, n, r=.3, mat='acier', tete='carree', rondelle=False):
    n = V3(n).normalized(); p = V3(p)
    return tour('Vis', [(r*1.25, -r*.7), (r*1.0, r*.95), (0, r*1.1)], repere(p, n, (p.x*7+p.z*13) % 3.1), mat, 4)
_m.vis = _vis1
import base as _b
_arr0 = _b.arrondir
def _arr1(pts, b=.05, s=None, ferme=False): return _arr0(pts, b, 1, ferme)
_b.arrondir = _m.arrondir = arrondir = _arr1; R['maxi'] = 6      # budget d'une créature de rue
_cour = _m.couronne_vis
def _cour2(Mx, R0, n, r, z=0.0, mat='acier', tete='carree', a0=0.0): return _cour(Mx, R0, max(3, (n+1)//2), r*1.1, z, mat, tete, a0)
_m.couronne_vis = couronne_vis = _cour2
_txt = _b.texte
def _txt1(*a, **k):
    o = _txt(*a, **k); o.data.resolution_u = 1; return o
_b.texte = _m.texte = texte = _txt1
rnd = random.Random(7018)

def art(p, axe, r, L, mat, gr=False):
    p = V3(p); ax = V3(axe).normalized(); h = L/2
    with rond(10 if r >= 3.6 else 6): tour('Moyeu', [(0, -h), (r, -h), (r, h), (0, h)], repere(p, ax), mat, 10 if r >= 3.6 else 6)
    s_ = -1 if p.x < -1 else 1
    if r >= 4: tour('Chapeau', [(r*.36, -.1), (r*.36, .4), (0, .5)], repere(p+ax*s_*h, ax*s_), 'acier', 5)
    if gr and p.x > 0 and r >= 4.9 and p.z < 100: d = UZ if abs(ax.z) < .8 else -UY; graisseur(p+d*r*.85, d, max(.3, r*.14))
def vis(p, n, r=.45, mat='acier', tete='carree'): return _vis1(p, n, r, mat)
def verin(p, q, D=4.4, tige=1.8, sortie=.45, mat='fer_noir', prises=False, pivots=None):
    p, q = V3(p), V3(q); d = (q-p).normalized(); L = (q-p).length; r = D/2; b0 = r*.9; b1 = b0+(L-b0-r*1.1)*(1-sortie); F = repere(p, d)
    av = set(bpy.data.objects)
    tour('Fut', [(0, b0-r*.2), (r*1.15, b0), (r, b0+r*.5), (r, b1-r*.6), (r*1.2, b1-r*.5), (r*1.2, b1), (0, b1+r*.3)], F, mat, 7)
    tour('Presse_etoupe', [(r*.9, b1), (r*.8, b1+r*.6), (tige*.4, b1+r*.7)], F, 'laiton', 6)
    ax = d.orthogonal().normalized()
    def chape(c): tour('Chape', [(0, -r*.6), (r*.8, -r*.45), (r*.8, r*.45), (0, r*.6)], repere(c, ax), 'acier', 6)
    chape(p); corps = set(bpy.data.objects)-av; av = set(bpy.data.objects)
    barre('Tige_verin', p+d*(b0+(b1-b0)*.3), q-d*r*.4, tige/2, 'acier_poli', .01, 6); chape(q); tg = set(bpy.data.objects)-av
    if pivots: viser(corps, pivots[0], p, pivots[1], q); viser(tg, pivots[1], q, pivots[0], p)
def joue(p, q, r0, r1, ep, mat, axe=UX, trous=2):
    p, q = V3(p), V3(q); L = (q-p).length; Mx = base3(p, q-p, axe)
    o = [(r0*math.cos(a), r0*math.sin(a)) for a in np.linspace(math.pi/2, 3*math.pi/2, 5)]+[(L+r1*math.cos(a), r1*math.sin(a)) for a in np.linspace(-math.pi/2, math.pi/2, 5)]
    lp = [o]; a, b = r0*1.35, L-r1*1.35; k = max(1, min(trous, 3)); st = (b-a)/k; ra = lambda x: (r0+(r1-r0)*x/L)*.52
    for i in range(k):
        x0 = a+st*i+st*.14; x1 = a+st*(i+1)-st*.14
        if x1 > x0+1.5: lp.append([(x0, -ra(x0)*.35), (x1, -ra(x1)), (x1, ra(x1)*.35)] if i % 2 else [(x0, -ra(x0)), (x1, -ra(x1)*.35), (x0, ra(x0)*.35)])
    return plaque('Longeron', lp, ep, Mx, mat, 0.0)
def rond(k):
    """les pièces que l'oeil suit (rouleaux, lentille, pavillon) ont droit à plus de pans"""
    a_ = R['maxi']; R['maxi'] = k; yield; R['maxi'] = a_
rond = contextmanager(rond)
def anneau(p, axe, R0, e, h, mat, n=14, nom='Cercle'):
    n = min(n, max(10, R['maxi']))
    tour(nom, [(R0, -h/2), (R0+e, -h/2), (R0+e, h/2), (R0, h/2), (R0, -h/2)], repere(p, axe), mat, n)
def flex(pts, r=.8, mat='fer_noir'):
    P = lissage(pts, 9)
    return tuyau('Flexible', P, r, mat, lisse=False, rayons=[1.2 if i % 2 else .9 for i in range(len(P))], n=6)

# ======================================================= AXES (au repos)
def H(s): return V3((s*11.5, 6, 114))
def K(s): return V3((s*14.0, 31, 65))
def A(s): return V3((s*16.0, 3, 11))
bas = pivot('bassin', (0, 6, 118))
bu = pivot('buste', (0, 8, 122), bas)
col = pivot('col', (0, -7, 180), bu)

# ======================================================= BASSIN
with pris(bas):
    barre('Axe_hanches', (-17, 6, 114), (17, 6, 114), 2.3, 'acier')
    for s in (1, -1):
        art(H(s)+V3((-s*3.2, 0, 0)), UX, 5.0, 3.4, 'laiton_mat', True)
        joue((s*6, 6, 112), (s*6, 8, 124), 4.6, 3.4, 1.0, 'fer_noir', UX, 1)
    boite('Traverse_bassin', (0, 8, 119), (13, 10, 6), 'fonte', 1.4)
    for x in (-4.5, 4.5): vis((x, 2.9, 119), -UY, .7); vis((x, 13.1, 119), UY, .7)
    # barillet K-E13, à l'arrière du bassin, rochet et carré de 9
    Mb = repere((0, 15.5, 115), UY)
    tour('Barillet', [(0, -3), (5.6, -3), (6.2, -2), (6.2, 2), (5.6, 3), (0, 3.2)], Mb, 'laiton', 20)
    couronne_vis(Mb, 4.6, 6, .42, 3.1, 'acier')
    barre('Carre_barillet', (0, 18, 115), (0, 21.4, 115), .65, 'acier_poli', n=4)

# ======================================================= JAMBES
jambes = {}
for s in (1, -1):
    h, k, a = H(s), K(s), A(s)
    cu = pivot('cuisse_g' if s > 0 else 'cuisse_d', h, bas); ti = pivot('tibia_g' if s > 0 else 'tibia_d', k, cu); pi = pivot('pied_g' if s > 0 else 'pied_d', a, ti)
    jambes[s] = (cu, ti, pi)
    greffe = s > 0
    with pris(cu):
        for d in (-3.0, 3.0): joue(h+UX*d, k+UX*d, 5.2, 3.8, 1.1, 'fer_noir', UX, 3)
        art(h, UX, 4.2, 8.6, 'laiton')
        for u in (.3, .72): barre('Entretoise', h.lerp(k, u)-UX*3.4, h.lerp(k, u)+UX*3.4, .9, 'acier', n=6)
        # capot de cuisse rapporté, percé, sur la face externe
        Mc = base3(h.lerp(k, .48)+UX*s*3.65, k-h, UX*s)
        plaque('Capot_cuisse', [rectangle(27, 7.6, 3.4), cercle(-7, 0, 2.0), cercle(1, 0, 2.0), cercle(9, 0, 1.6)], .5, Mc, 'laiton_mat' if s < 0 else 'peinture_verte', .12)
        for x in (-11.5, 11.8):
            for y in (-2.7, 2.7): vis(Mc@V3((x, y, .3)), UX*s, .45, 'bronze')
        boite('Chape_genou', h.lerp(k, .55)+V3((0, -4.0, -1.8)), (4.2, 3.4, 4.4), 'fonte', .7)
    with pris(ti):
        art(k, UX, 4.8, 9.6, 'bronze' if greffe else 'laiton', True)
        anneau(k+UX*4.9, UX, 2.4, 1.4, .8, 'acier', 14); anneau(k-UX*4.9, -UX, 2.4, 1.4, .8, 'acier', 14)
        if greffe:
            # tibia greffé : un tube rouillé bridé à un vieux fourreau
            tour('Fourreau', [(0, 0), (3.1, 0), (3.5, 1.5), (3.1, 2.4), (2.9, 24), (3.6, 25), (3.6, 28), (0, 28)], repere(k, a-k), 'tole_rouillee', 14)
            barre('Tube_greffe', k.lerp(a, .42), a, 1.9, 'acier', n=10)
            bride(k.lerp(a, .46), a-k, 2.6, 'fonte', 6)
            for u in (.2, .34): collier(k.lerp(a, u), a-k, 3.1, 'laiton')
        else:
            for d in (-2.6, 2.6): joue(k+UX*d, a+UX*d, 3.9, 2.9, 1.0, 'fer_noir', UX, 4)
            for u in (.24, .5, .76): barre('Entretoise', k.lerp(a, u)-UX*3, k.lerp(a, u)+UX*3, .75, 'acier', n=6)
        # guêtre de mailles lacée sur l'avant du tibia (elle ne tinte pas, on écoute)
        d = (a-k).normalized(); av = V3((0, -d.z, d.y)); av = av if av.y < 0 else -av
        P = [k+d*7+av*4.4, k+d*18+av*4.9, k+d*30+av*4.3, k+d*41+av*3.6]
        balayage('Guetre', lissage(P, 9), [(-4.2, -2.2), (-2.6, .2), (0, .8), (2.6, .2), (4.2, -2.2), (2.3, -.8), (0, -.3), (-2.3, -.8)], 'mailles', haut=av)
        for u, w in ((9, 3.7), (21, 3.9), (34, 3.3)):
            c = k+d*u; balayage('Sangle_guetre', [c+UX*-w+av*2.6, c+UX*-w*.55+av*5.3, c+av*5.9, c+UX*w*.55+av*5.3, c+UX*w+av*2.6], [(-.8, -.15), (.8, -.15), (.8, .3), (-.8, .3)], 'laine_laitier', haut=d)
            vis(c+av*6.2, av, .5, 'bronze')
        boite('Chape_tibia', k.lerp(a, .24)+V3((0, 3.4, 1.6)), (4, 3.6, 4), 'fonte', .7)
    with pris(pi):
        art(a, UX, 3.6, 8.4, 'laiton_mat', True)
        for d in (-2.5, 2.5): joue(a+UX*d, V3((a.x+d, a.y-1, 4.4)), 3.0, 3.6, .9, 'fer_noir', UX, 1)
        c = V3((a.x, a.y-1, 3.4))
        tour('Socle_pied', [(0, -.6), (6.4, -.6), (6.8, .4), (5.0, 1.8), (2.6, 2.6), (0, 2.8)], repere(c, UZ), 'fonte', 16)
        couronne_vis(repere(c, UZ), 4.6, 6, .5, 1.6, 'acier')
        for ang, L, w in ((-28, 25, 3.0), (0, 30, 3.3), (30, 23, 2.8), (180, 17, 3.0)):
            r = math.radians(ang*s if ang != 180 else 180); d = V3((math.sin(r), -math.cos(r), 0))
            tuyau('Orteil', [c+d*4+UZ*.2, c+d*L*.6+UZ*.6, c+d*L-UZ*1.2], w, 'fer_noir', rayons=[1.0, .82, .66], n=5)
            boite('Patin', (0, 0, 0), (w*1.9, 7.5, 1.4), 'laine_laitier', 0, Matrix.Translation(c+d*(L-2)+V3((0, 0, -2.7)))@Matrix.Rotation(math.atan2(d.x, -d.y), 4, 'Z'))
            anneau(c+d*L*.6+UZ*.6, d, w*.8, .5, 1.2, 'laiton', 10)
            vis(c+d*(L-2.5)+UZ*1.1, UZ, .5, 'bronze')
    # vérin du jarret et vérin de hanche, à huile
    verin((h.x, 15.5, 119), h.lerp(k, .36)+V3((0, 5.4, 1.5)), D=3.6, tige=1.5, sortie=.42, mat='peinture_noire', prises=False, pivots=(bas, cu))
    with pris(bas): boite('Chape_hanche', (h.x*.75, 13.6, 119), (6, 4.4, 4), 'fonte', .7)
    with pris(cu): barre('Axe_verin', h.lerp(k, .36)+V3((-3, 4.6, 1.3)), h.lerp(k, .36)+V3((3, 4.6, 1.3)), .9, 'acier', n=6)
    verin(h.lerp(k, .55)+V3((0, -5.2, -2.2)), k.lerp(a, .24)+V3((0, 4.6, 2.2)), D=3.2, tige=1.3, sortie=.45, mat='laiton_mat', prises=False, pivots=(cu, ti))
    with pris(cu):
        flex([h+V3((s*4.6, 3, -3)), h.lerp(k, .25)+V3((s*5.4, 6, 3)), h.lerp(k, .62)+V3((s*5.6, 3, 2)), k+V3((s*5.6, 5.4, 4))], .85)
    with pris(ti):
        flex([k+V3((s*5.6, 5.4, -1)), k.lerp(a, .22)+V3((s*4.4, 6, 0)), k.lerp(a, .55)+V3((s*3.6, 1.5, 0)), a+V3((s*3.8, 3.5, 6))], .75)

# ======================================================= FOUR A BRIQUES (au ventre, suit le buste)
FX, FY, FZ = 36, 26, 28; FC = V3((0, -15, 127))
with pris(bu):
    boite('Four', FC+V3((0, 1.0, 0)), (FX, FY-2, FZ), 'fonte', 2.4)
    # façade violette de chauffe : cadre, bouche à grille, braise derrière
    yf = FC.y-FY/2+2
    Mf = base3((0, yf-1.0, FC.z), UX, -UY)
    plaque('Facade_four', [rectangle(FX-1, FZ-1, 2.6), rectangle(22, 15, 2.2, 0, 1.5)], 2.4, Mf, 'fer_noir', .35)
    boite('Lit_braise', (0, yf+.3, FC.z+1.5), (23, 1.2, 16), 'braise', .1)
    for i in range(7):
        x = -9.0+i*2.9+rnd.uniform(-.4, .4); z = FC.z-4+rnd.uniform(0, 3.4)
        tour('Charbon', [(0, -1.3), (1.2, -.6), (1.4, .5), (.5, 1.3), (0, 1.3)], repere((x, yf-.4, z), (rnd.uniform(-1, 1), -1, rnd.uniform(-1, 1))), 'charbon' if i % 3 else 'braise', 6)
    for i in range(9): barre('Barreau_grille', (-10+i*2.5, yf-2.1, FC.z-6.6), (-10+i*2.5, yf-2.1, FC.z+9.6), .5, 'fer_noir', n=6)
    for z in (FC.z-4, FC.z+5): barre('Traverse_grille', (-11.6, yf-2.3, z), (11.6, yf-2.3, z), .55, 'fer_noir', n=6)
    for x in (-15.5, 15.5):
        for z in (FC.z-12, FC.z+12.4): vis((x, yf-2.3, z), -UY, .8, 'bronze')
    for x in (-15.6, 15.6):
        for z in (FC.z-4, FC.z+5): vis((x, yf-2.3, z), -UY, .65, 'bronze')
    # chapiteau du four, lèvre et tablier à cendre
    boite('Levre_haute', (0, yf-1.8, FC.z+14.4), (30, 3.6, 2.2), 'laiton_mat', .7)
    boite('Tablier', (0, yf-3.4, FC.z-14.6), (27, 6.2, 1.2), 'tole', .3, sans='')
    boite('Rebord_tablier', (0, yf-6.6, FC.z-13.4), (27, .8, 2.6), 'tole', .25)
    for i in range(3): boite('Cendre', (rnd.uniform(-10, 10), yf-rnd.uniform(2.2, 5.2), FC.z-13.85), (rnd.uniform(1, 2.6), rnd.uniform(1, 2), rnd.uniform(.5, 1.1)), 'cendre', .25)
    for x in (-12.5, 12.5): barre('Chaine_tablier', (x, yf-6.4, FC.z-13), (x*1.25, yf-.8, FC.z-6), .35, 'fer_noir', n=4)
    # quatre tiroirs à briques, deux par flanc, poignées et tourillons
    for s in (1, -1):
        for j, z in enumerate((FC.z-6.6, FC.z+7)):
            tirant = 2.6 if (s > 0 and j == 1) else 0.0      # un tiroir mal poussé
            x = s*(FX/2+.6+tirant); boite('Tiroir', (x, FC.y+2, z), (1.6, 17, 11), 'fer_noir', .5)
            if tirant: boite('Brique_toile', (s*(FX/2+1.4), FC.y+2, z+1), (2.4, 13, 7.4), 'toile', 1.2); boite('Fond_tiroir', (s*(FX/2+1), FC.y+2, z-3.4), (3, 15, 1), 'fer_noir', .2)
            tuyau('Poignee', [(x+s*.6, FC.y-3, z), (x+s*3.2, FC.y-2, z), (x+s*3.2, FC.y+6, z), (x+s*.6, FC.y+7, z)], .6, 'laiton', lisse=False, n=6)
            for dy in (-4.6, 8.6): vis((x+s*.9, FC.y+dy, z+3.8), (s, 0, 0), .55); vis((x+s*.9, FC.y+dy, z-3.8), (s, 0, 0), .55)
    lampe((0, yf-5, FC.z+2), 32, (1.0, .42, .12), 3.5, parent=bu, groupe='signal')
    vapeur((0, yf-2, FC.z+10), (0, -.3, 1), .3, .12, .35, 'chaleur', parent=bu)
    vapeur((5, yf-4, FC.z-12), (0, -.2, -1), .15, .02, .3, 'braises', .4, parent=bu)
# registre de tirage : glisse devant la grille au rythme des pas
reg = pivot('registre', (0, FC.y-FY/2-1.4, FC.z-10), bu)
with pris(reg):
    plaque('Registre', [rectangle(25, 6, 1.2)]+[rectangle(1.3, 3.6, .5, -9+i*3.6, 0) for i in range(6)], .7, base3(reg.matrix_world.translation, UX, -UY), 'laiton', .15)
    barre('Bouton_registre', (12, FC.y-FY/2-1.4, FC.z-10), (14.6, FC.y-FY/2-3.6, FC.z-10), .8, 'acier_poli', n=8)

# ======================================================= THORAX : ossature, accumulateurs, machine, train
with pris(bu):
    for s in (1, -1):
        joue((s*13, 8, 122), (s*14, 6, 176), 4.6, 4.0, 1.4, 'fer_noir', UX, 3)
        art((s*13, 8, 122), UX, 3.8, 4.4, 'bronze')
        # accumulateurs K-E01 : eau saturée, calorifugés
        F = repere((s*9.6, 14, 128), UZ)
        tour('Cuve', [(0, -1.5), (4.5, -1.2), (6.8, 0), (7.4, 1.6), (7.4, 27), (6.8, 28.6), (4.5, 29.8), (0, 30.2)], F, 'cuivre', 18)
        tour('Calorifuge', [(7.4, 5), (8.2, 5.6), (8.2, 22.4), (7.4, 23)], F, 'toile', 18)
        for z in (3.6, 10, 18, 25): anneau((s*9.6, 14, 128+z), UZ, 7.3, 1.2, 1.3, 'laiton', 18, 'Frette')
    boite('Entretoise_basse', (0, 7, 143.5), (29, 3, 3), 'fer_noir', .6); boite('Entretoise_haute', (0, 5, 174), (31, 4, 3.4), 'fer_noir', .7)
    for x in (-10, 0, 10): vis((x, 2.9, 174), -UY, .7)
    # collecteur de vapeur, soupape, manomètre, purge (R-M10)
    conduite([(-9.6, 14, 157.5), (-9.6, 14, 162), (9.6, 14, 162), (9.6, 14, 157.5)], 1.5, 'cuivre', coude=2.6)
    tour('Soupape', [(1.6, 0), (2.4, .4), (2.4, 2.6), (1.5, 3.4), (1.5, 5), (2.0, 5.4), (0, 6)], repere((3, 14, 162.5), UZ), 'laiton', 12)
    barre('Levier_soupape', (3, 14, 168), (10, 10, 169), .45, 'acier', n=6); tour('Poids_soupape', [(0, -1.8), (1.9, -1), (1.9, 1), (0, 1.8)], repere((10.4, 9.8, 169), UZ), 'fonte', 10)
    vapeur((3, 14, 169), (0, .2, 1), .35, .06, 1.2, rythme=.18, parent=bu)
    cadran(repere((-4, -6.6, 147.5), (0, -1, .1)), 5.0, 24, 18, 15, animer=(.035, 2.6))
    tour('Fond_cadran', [(0, -.9), (5.6, -.9), (5.4, 2.15), (0, 2.15)], repere((-4, -6.6, 147.5), (0, -1, .1)), 'laiton_mat', 9)
    conduite([(-4, -6.9, 147.5), (-4, 6, 147.5), (-9.6, 8, 147.5)], .75, 'cuivre', coude=2)
    robinet((-4, 2, 147.5), UY, UX, .75, 'laiton')
    tuyau('Purge', [(9.6, 14, 127.5), (10, 17, 120), (13, 17, 110)], .7, 'cuivre')
    boite('Bec_purge', (13, 17, 109), (2.2, 2.2, 3), 'laiton', .6); vapeur((13, 17, 107), (.2, 0, -1), .25, .03, .5, 'goutte', .4, parent=bu)
    # plastron avant : platine de la machine, hublot de pompe
    Mp = base3((1, -5.5, 158), UX, -UY)
    plaque('Platine_avant', [rectangle(25, 30, 4), cercle(-5, -4.5, 5.6), cercle(6.5, 7, 3.6), cercle(6.5, -7, 3.2)], .9, Mp, 'fer_noir', .2)
    for x in (-11, 11):
        for z in (-13, 0, 13): vis(Mp@V3((x, z, .5)), -UY, .65, 'bronze')
    boite('Attache_platine', (0, -1, 171), (6, 9, 2.4), 'fer_noir', .4); boite('Attache_platine_bas', (0, -1, 144), (6, 9, 2.4), 'fer_noir', .4)
    # pompe à huile et ses départs vers les membres
    tour('Pompe', [(0, -3.6), (3.6, -3.6), (4.2, -2.6), (4.2, 2.6), (3.2, 3.6), (0, 4)], repere((7.5, -8.6, 151), -UY), 'laiton', 14)
    couronne_vis(repere((7.5, -8.6, 151), -UY), 2.6, 5, .4, 4, 'acier')
    barre('Bielle_pompe', (7.5, -10, 154), (7.5, -10, 163), .7, 'acier_poli', n=6)
    tour('Cylindre_pompe', [(0, 0), (2.4, 0), (2.4, 7), (1.4, 8.4), (0, 8.4)], repere((7.5, -8, 160), UZ), 'bronze', 12)
    for s in (1, -1):
        flex([(7.5, -8.5, 148), (s*7+3, -3, 144), (s*13, 1, 134), (s*14.5, 3, 122), (s*12, 4, 116)], 1.0)
        flex([(7.5, -7, 168), (s*8, -2, 171), (s*16, 0, 173), (s*22, 1, 170)], .95)
    # prise de vapeur du poste, flanc gauche bas
    conduite([(10, 18, 130), (18, 19, 128), (24, 16, 125)], 1.2, 'cuivre', coude=2.4); bride((23, 16.6, 125.6), (6, -3, -3), 1.2)
    ancre('prise_vapeur', (26, 14.8, 124), (1, -.3, -.3), parent=bu)

# --- train de poitrine : deux étages devant la platine, entre les deux ourlets de la cloche
with pris(bu):
    M1 = base3((-4.5, -20, 164), UX, -UY)
    roue('Poitrine_roue', .8, 28, 2.0, M1, 'laiton', .12, parent=bu, trou=1.3, bras=5, k=2)
    M2, f2 = engrener(M1, .8, 28, 12, math.radians(-20)); w2 = -.12*28/12
    roue('Poitrine_pignon', .8, 12, 2.2, M2@Matrix.Rotation(f2, 4, 'Z'), 'acier', w2, parent=bu, trou=.9, k=2)
    A2 = M2@Matrix.Translation((0, 0, -2.6))
    roue('Poitrine_grande', .4, 32, 1.4, A2, 'cuivre', w2, parent=bu, trou=1.1, bras=3, k=2)
    M3, f3 = engrener(A2, .4, 32, 14, math.radians(-102))
    roue('Poitrine_sortie', .4, 14, 1.8, M3@Matrix.Rotation(f3, 4, 'Z'), 'acier', -w2*32/14, parent=bu, trou=.8, k=2)
    plaque('Platine_train', [rectangle(28, 31, 8), cercle(-9, -10, 2.6), cercle(9.5, 10, 2.6), cercle(-9.5, 11, 1.8)], .8, base3((-1, -16.2, 160), UX, -UY), 'fer_noir', .25)
    for x_, z_ in ((-12, 148), (10, 148), (-12, 172.5), (10, 172.5)): vis((x_, -16.9, z_), -UY, .9, 'laiton')
    for x_ in (-9, 7): barre('Entretoise_platine', (x_, -5.5, 160), (x_, -16.2, 160), 1.2, 'fer_noir', n=6)
    axes_p = [M1.translation, M2.translation, V3((M3.translation.x, M2.translation.y, M3.translation.z))]
    for q_ in axes_p:
        barre('Arbre_poitrine', V3((q_.x, -5.0, q_.z)), V3((q_.x, -23.0, q_.z)), .85, 'acier_poli', n=6)
        tour('Ecrou_poitrine', [(1.7, 0), (1.4, 1.2), (0, 1.6)], repere((q_.x, -22.2, q_.z), -UY), 'bronze', 6)
    for a_, b_ in zip(axes_p, axes_p[1:]): barre('Pont_train', V3((a_.x, -22.4, a_.z)), V3((b_.x, -22.4, b_.z)), .9, 'fer_noir', n=4)

# --- train d'engrenages du flanc droit : machine à volant -> train -> pompe (roues dans des plans YZ)
with pris(bu):
    Mt = base3((-22, -3.5, 147), UY, -UX)
    axes = [Mt]; w = 1.4; ph = 0.0; dz = 0.0
    for k_, (m_, z1, z2, an) in enumerate([(.4, 12, 38, math.radians(48)), (.4, 14, 30, math.radians(-22))]):
        A_ = axes[-1]@Matrix.Translation((0, 0, dz))
        roue('Menante_%d' % k_, m_, z1, 1.25, A_@Matrix.Rotation(ph, 4, 'Z'), 'acier', w, parent=bu, trou=.75, k=2)
        B_, p2 = engrener(A_, m_, z1, z2, an, ph); w = -w*z1/z2
        roue('Menee_%d' % k_, m_, z2, 1.0, B_@Matrix.Rotation(p2, 4, 'Z'), ('laiton_mat', 'cuivre')[k_], w, parent=bu, trou=1.0, bras=3, k=2)
        ph = p2; axes.append(B_@Matrix.Translation((0, 0, -dz))); dz += 1.35
    for A_ in axes: barre('Arbre', A_@V3((0, 0, -1.6)), A_@V3((0, 0, dz+1.3)), .65, 'acier_poli', n=6)
    for Aa in axes:
        p = Aa.translation; barre('Palier_train', (-18.0, p.y, p.z), (-21.0, p.y, p.z), 1.5, 'bronze', n=10)
        tour('Ecrou_arbre', [(0, 0), (1.1, 0), (1.1, .9), (0, 1.2)], repere((-25.4, p.y, p.z), -UX), 'acier', 4)
        boite('Bras_palier', ((-18.0-13.5)/2, p.y, p.z), (5.4, 3, 3), 'fer_noir', .5)
    boite('Longrine_train', (-15, 5, 156), (3, 12, 3), 'fer_noir', .5)
    boite('Longrine_train_bas', (-15, 0, 147), (3, 14, 3), 'fer_noir', .5)
    # volant de la machine sur le premier arbre, avec manivelle et cylindre oscillant
    p0 = axes[0].translation
    vol = tour('Volant', [(6.2, -.9), (8.0, -.9), (8.4, 0), (8.0, .9), (6.2, .9), (6.2, -.9)], repere((-27.4, p0.y, p0.z), -UX), 'fonte', 18)
    moy = rotor(tour('Moyeu_volant', [(0, -1.4), (1.8, -1.4), (1.8, 1.4), (0, 1.4)], repere((-27.4, p0.y, p0.z), -UX), 'laiton', 10), 1.4, parent=bu)
    rb = [barre('Rayon_volant', V3((-27.4, p0.y, p0.z)), V3((-27.4, p0.y+6.6*math.cos(a), p0.z+6.6*math.sin(a))), .65, 'laiton_mat', n=6) for a in np.arange(5)*1.2566]
    vol.name = 'Jante_volant'; attacher([vol]+rb, moy)
    barre('Arbre_volant', (-18, p0.y, p0.z), (-28.8, p0.y, p0.z), .7, 'acier_poli', n=8)
    cyl = verin((-23.5, 11, 137), (-23.5, p0.y+2.0, p0.z-1.6), D=4.4, tige=1.5, sortie=.45, mat='laiton_mat', prises=False)
    barre('Axe_cylindre', (-15, 11, 137), (-23.5, 11, 137), 1.2, 'acier', n=8)
    conduite([(-9.6, 16, 131), (-18, 14, 131), (-23.5, 12, 134)], .9, 'cuivre', coude=2)
    # échappement vers la cheminée
    conduite([(-23.5, 10, 140), (-23, 19, 142), (-23, 24, 150)], 1.0, 'cuivre', coude=2.4)
    # manette de clé de barillet, batterie K-E10 à gauche
    boite('Batterie', (19.5, 4, 150), (7, 13, 14), 'peinture_noire', 1.0)
    for z in (146, 154): boite('Sangle_batt', (19.6, 4, z), (8, 13.8, 1.4), 'laiton_mat', .25)
    for y in (0, 8): tour('Borne', [(1.3, 0), (1.1, .6), (.8, 1.4), (1.0, 2.0), (0, 2.4)], repere((19.5, y, 157), UZ), 'porcelaine', 10)
    barre('Support_manometre', (-4, -6.6, 147.5), (-4, 6, 147.5), .9, 'fer_noir', n=5)
    boite('Support_batt', (15, 4, 143.5), (6, 8, 2), 'fer_noir', .4)
    tuyau('Cable_falot', [(19.5, 0, 159), (16, -6, 170), (8, -9, 178), (2.6, -9.6, 182)], .55, 'peinture_noire')
    ancre('prise_courant', (23.4, 4, 150), UX, parent=bu)

# ======================================================= CLOCHE : capote de toile ouverte sur le four
def rayons(z):
    ZZ = [78, 86, 96, 108, 124, 150, 172, 182]
    rx = np.interp(z, ZZ, [44, 41, 36, 31, 27, 23, 20.5, 11])
    ry = np.interp(z, ZZ, [39, 36, 33, 30, 27, 24, 19, 10])
    cy = np.interp(z, [78, 134, 182], [4, 2, -2])
    return rx, ry, cy
def evase(a, z):     # la cloche s'évase vers l'arrière : les mains passent devant
    return 1+.24*np.maximum(0, -np.cos(a))*np.clip((128-z)/48, 0, 1)
def bell(u, v):
    a = 2*np.pi*u; z = 78+v*104; rx, ry, cy = rayons(z); k_e = evase(a, z)
    pli = 1+.045*np.sin(a*13)*(1-v)**1.4+.02*np.sin(a*29+v*5)*(1-v)
    return np.stack([rx*np.sin(a)*pli*k_e, cy-ry*np.cos(a)*pli*k_e, z], 1)
P, N, T = surface(bell, 60, 35)
x, y, z = P[:, 0], P[:, 1], P[:, 2]
a = np.arctan2(x, -(y-2))                                  # 0 devant, + à gauche de la créature
R_ = np.hypot(x, y-2)
OZ = [78, 100, 128, 144, 158, 170, 178, 190]; OA = [1.22, 1.12, .76, .68, .58, .42, .30, .30]
ouv = np.interp(z, OZ, OA)
f_av = (np.abs(a)-ouv)*R_
zb = 80+3.2*np.abs(((a*4.3+.3) % 2)-1)+1.4*np.sin(a*3.0)
f = np.minimum(np.minimum(f_av, z-zb), 181-z)
def fenetre_(a0, da, z0, z1): return np.maximum((np.abs(a-a0)-da)*R_, np.maximum(z0-z, z-z1))
f = np.minimum(f, fenetre_(-1.62, .52, 134, 167))           # flanc droit ouvert sur la machine
f = np.minimum(f, fenetre_(1.62, .28, 141, 160))            # flanc gauche : batterie
with pris(bu):
    haut_ = np.minimum(f, z-(118+1.6*np.sin(a*5)))
    tole('Capote_droite', P, N, T, np.minimum(haut_, -x+.6), 'toile', .1, .5, .35, (1.6, 70.0, .6), 3, .5)
    tole('Capote_gauche', P, N, T, np.minimum(haut_, x+.6), 'toile', .1, .5, .35, (1.6, 70.0, .6), 11, .5)
    tole('Jupe_goudronnee', P, N, T, np.minimum(f, (120+1.6*np.sin(a*5))-z), 'bitume', .45, .5, .4, (1.6, 80.0, .6), 17, 1.0)
    # pièces rapportées, cousues au fil de fer
    def piece(a0, da, z0, z1, mat, g):
        ff = np.minimum((da-np.abs((a-a0+np.pi) % (2*np.pi)-np.pi))*R_, np.minimum(z-z0, z1-z))
        tole('Piece_rapportee', P, N, T, np.minimum(ff, f+.4), mat, .75, .35, .3, (.8, 10.0, .32), g, .2, 'acier')
    piece(1.15, .28, 120, 134, 'laine_laitier', 5); piece(-2.3, .34, 122, 146, 'mailles', 8); piece(2.55, .3, 150, 166, 'tole_rouillee', 9)
    def pts_(a_, z_, e=.8):
        rx, ry, cy = rayons(z_); k_e = float(evase(a_, z_)); return V3((rx*k_e*math.sin(a_)+e*math.sin(a_), cy-(ry*k_e+e)*math.cos(a_), z_))
    # ourlets de laiton le long de l'ouverture, avec agrafes de fer
    for s in (1, -1):
        zz = [83, 100, 114, 128, 140, 152, 164, 173]
        pp = [pts_(s*(float(np.interp(z_, OZ, OA))+.03), z_, .9) for z_ in zz]
        tuyau('Ourlet', pp, 1.2, 'laiton', n=5)
        for z_ in (112, 146, 167):
            p = pts_(s*(float(np.interp(z_, OZ, OA))+.07), z_, 1.6); boite('Agrafe', p, (3.4, 2.0, 1.6), 'fer_noir', 0, Matrix.Identity(4)); vis(p+V3((0, -1.2, 0)), -UY, .5, 'bronze')
    # cercles d'armature visibles et sangle de poitrine
    for z_, m in ((176, 'fer_noir'), (132, 'fer_noir')):
        aa = np.linspace(.74 if z_ < 150 else .45, 2*math.pi-(.74 if z_ < 150 else .45), 26)
        tuyau('Armature', [pts_(a_, z_, .7) for a_ in aa if not (z_ > 150 and 0)], .8, m, lisse=False, n=6)
    # la lèvre de la cloche : un cercle de laiton et six baleines de fer qui la tiennent évasée
    o0 = float(np.interp(84, OZ, OA))+.04
    tuyau('Levre_cloche', [pts_(a_, 84.0, .9) for a_ in np.linspace(o0, 2*math.pi-o0, 24)], 1.9, 'laiton', lisse=False, n=6)
    for a_ in (1.45, 2.25, 2.95, -2.95, -2.25, -1.3):
        tuyau('Baleine', [pts_(a_, z_, .9) for z_ in (84, 100, 118, 132)]+[pts_(a_, 176, .7)] if abs(a_) > 2 else [pts_(a_, z_, .9) for z_ in (84, 100, 118, 132)], .75, 'fer_noir', lisse=False, n=4)
        vis(pts_(a_, 84.0, 3.0), V3((math.sin(a_), -math.cos(a_), 0)), .8, 'bronze')
    # col de toile roulé
    tuyau('Col_capote', [pts_(a_, 179.5, 1.0) for a_ in np.linspace(.6, 2*math.pi-.6, 20)], 2.2, 'laine_laitier', lisse=False, n=6)
    # plaques : propriété et matricule limé
    pm = pts_(.0+1.5, 171, 1.2)
    plaque_id(pts_(-.82, 171.5, 1.5), (-.73, -.68, .05), [('VEIL 7018', 2.0), ('A LA FONDERIE', 1.0)], 12, 5.6, 'fer_noir')

# ======================================================= EPAULES ET COL
with pris(bu):
    boite('Joug', (0, 0, 172.5), (44, 7, 5), 'fonte', 1.6)
    for s in (1, -1):
        tour('Rotule', [(0, -3), (4.6, -2.4), (5.4, 0), (4.6, 2.4), (0, 3)], repere((s*23, 0, 171), UX*s), 'bronze', 14)
        for x in (6,): vis((s*x, -3.6, 172.5), -UY, .9, 'bronze')
    # embase du col : bride boulonnée et deux montants
    tour('Embase_col', [(0, -2), (6.6, -2), (7.2, -.6), (5.0, 1.0), (4.0, 3.0), (0, 3)], repere((0, -6, 177), UZ), 'laiton', 18)
    couronne_vis(repere((0, -6, 177), UZ), 5.7, 8, .55, .6, 'acier')
    boite('Chaise_col', (0, -3, 173), (10, 9, 6), 'fer_noir', 1.0)
# col en crosse de héron, porteur du falot (« col fixe » : la tête ne tourne pas sur lui)
FL = V3((0, -50, 212))       # centre du falot
with pris(col):
    art((0, -7, 180), UX, 4.0, 9, 'laiton_mat', True)
    crosse = [(0, -7, 180), (0, 1, 193), (0, -6, 207), (0, -21, 205), (0, -33, 188), (0, -43, 183.5), (0, -50, 190)]
    tuyau('Col', crosse, 3.4, 'laiton', rayons=[1.15, 1.05, 1.0, .9, .85, .9, 1.15], n=10)
    PP = lissage([V3(p) for p in crosse], 24)
    for i in range(2, 23, 4): anneau(PP[i], PP[i+1]-PP[i-1], 3.0, 1.2, 1.3, 'fer_noir', 8, 'Vertebre')
    for s in (1, -1): tuyau('Tirant_col', [(s*4.6, -3, 179), (s*4.6, -3, 212), (s*4.8, -24, 210), (s*5.5, -46, 193.5)], .5, 'acier', n=5)
verin((0, 3, 172), (0, -1.2, 190), D=3.2, tige=1.3, sortie=.4, mat='peinture_noire', prises=False, pivots=(bu, col))
with pris(col): boite('Chape_col', (0, -2, 190), (4, 3.4, 3.2), 'fonte', .5)

# ======================================================= FALOT SOURD 34 x 34 x 42
W = 17.0; Z0, Z1 = 193.0, 229.0
with pris(col):
    # culot : platine, régulateur derrière un hublot, came des volets
    def carre(z, demi, ep, mat, nom='Platine', r=3): plaque(nom, [rectangle(demi*2, demi*2, r)], ep, Matrix.Translation((0, FL.y, z)), mat, min(.5, ep*.3))
    tour('Cul_de_lampe', [(0, -4.6), (4, -4.4), (8, -3.0), (13, -.8), (15.5, .2), (0, .4)], repere((0, FL.y, Z0), UZ), 'cuivre', 24)
    carre(Z0+1.2, W+1.2, 2.4, 'laiton', 'Socle_falot', 3.6)
    carre(Z1-1, W+1.0, 2.4, 'laiton', 'Ciel_falot', 3.6)
    for sx in (1, -1):
        for sy in (1, -1):
            px, py = sx*(W-1.4), FL.y+sy*(W-1.4)
            barre('Montant', (px, py, Z0+1), (px, py, Z1-1), 1.5, 'cuivre', n=8)
            vis((px, py, Z1+.2), UZ, .8, 'bronze')
    # verres épais, enfumés en haut
    for d in ((0, -1, 0), (1, 0, 0), (-1, 0, 0), (0, 1, 0)):
        d = V3(d); side = V3((-d.y, d.x, 0)); c = V3((0, FL.y, 0))+d*(W-1.6)
        Mv = base3(c+UZ*((Z0+Z1)/2), side, d)
        plaque('Verre', [rectangle(2*W-4.4, Z1-Z0-10, .8, 0, -3.4)], .5, Mv, 'fer_noir' if d.y > 0 else ('verre_ambre' if d.y == 0 else 'verre'), .1)
        plaque('Verre_enfume', [rectangle(2*W-4.4, 6.4, .5, 0, 11.6)], .6, Mv, 'vitre_sale', .1)
        for z_ in (8.2,): barre('Petit_bois', Mv@V3((-W+2, z_, .1)), Mv@V3((W-2, z_, .1)), .55, 'laiton', n=6)
        barre('Petit_fer', Mv@V3((0, -15, .5)), Mv@V3((0, -13, .5)), .4, 'laiton', n=6)
    # lentille de rue : deux anneaux de laiton et leurs griffes, devant le verre clair (le seul nettoyé)
    cl_ = V3((0, FL.y-W+.6, Z0+14))
    Ml = repere(cl_, -UY)
    with rond(20):
        anneau(cl_, UY, 10.8, 2.0, 2.4, 'laiton', 20, 'Lentille')
        tour('Fresnel', [(10.9, 0), (10.0, 1.6), (8.2, 1.0), (7.4, 3.0), (5.6, 2.4), (4.8, 4.2), (3.2, 3.8), (2.2, 5.0), (0, 5.4)], Ml, 'verre_ambre', 20)
        for r_, h_ in ((7.4, 3.0), (4.8, 4.2)): anneau(cl_-UY*h_, UY, r_-.25, .65, .6, 'laiton', 20, 'Echelon')
    tour('Oeil_flamme', [(3.0, 0), (2.2, 1.1), (0, 1.5)], repere(cl_+UY*1.2, -UY), 'lampe', 10)
    for i in range(6):
        u_ = V3((math.cos(i*1.0472+.52), 0, math.sin(i*1.0472+.52)))
        barre('Griffe', cl_+u_*11.6-UY*.9, cl_+u_*15.0, .7, 'fer_noir', n=4); vis(cl_+u_*11.8-UY*1.4, -UY, .75, 'bronze')
    # filament, ampoule et réflecteur
    lampe_ampoule((0, FL.y, Z0+2.2), UZ, 5.6, False, 'laiton', 30, (1.0, .62, .22), 11.0)
    for i in range(4):
        an = i*math.pi/2+math.pi/4; cx_, cy_ = math.cos(an), math.sin(an)
        tuyau('Cage_ampoule', [(cx_*r_, FL.y+cy_*r_, Z0+2.2+h_) for r_, h_ in ((2.2, .3), (6.4, 7), (6.4, 12), (3.6, 16.5), (0, 17.6))], .25, 'fer_noir', lisse=False, n=4)
    tuyau('Filament_boucle', [(x_, FL.y-.3, Z0+z_) for x_, z_ in ((-2.2, 12), (-1.5, 18), (-.6, 14), (0, 18.6), (.6, 14), (1.5, 18), (2.2, 12))], .24, 'lampe', lisse=False, n=4)
    tour('Reflecteur', [(0, 0), (2.5, .2), (9.5, -2.4), (10.2, -2.0), (3, 1.4), (0, 1.6)], repere((0, FL.y, Z1-3.5), UZ), 'fer_blanc', 18)
    # toit : pavillon de cuivre, cheminée d'aération, anneau de portage, girouette
    tour('Toit', [(0, -.4), (21, -.4), (21.4, .6), (15, 2.6), (9, 6), (6.5, 6.6), (0, 6.6)], repere((0, FL.y, Z1), UZ), 'cuivre', 4).matrix_world = Matrix.Translation((0, FL.y, Z1))@Matrix.Rotation(math.pi/4, 4, 'Z')
    tour('Couronne_air', [(5.6, 5.8), (5.6, 9.4), (8.4, 9.8), (6.6, 11.4), (2, 12), (0, 12)], repere((0, FL.y, Z1), UZ), 'laiton', 20)
    for i in range(6):
        an = i*math.pi/3; boite('Ouie', (0, 0, 0), (1.3, .5, 2.4), 'trou', .1, Matrix.Translation((5.2*math.sin(an), FL.y-5.2*math.cos(an), Z1+7.6))@Matrix.Rotation(an, 4, 'Z'))
    for sx in (1, -1):
        for sy in (1, -1): tuyau('Aretier', [(sx*14.6, FL.y+sy*14.6, Z1+.6), (sx*9, FL.y+sy*9, Z1+3.6), (sx*4.6, FL.y+sy*4.6, Z1+6.6)], .8, 'laiton', n=4)
    with rond(14): anneau((0, FL.y, Z1+14.4), UY, 2.2, .9, 1.2, 'fer_noir', 14, 'Anneau_falot')
    vapeur((0, FL.y, Z1+11.5), (0, 0, 1), .25, .08, .5, 'chaleur', parent=col)
    # boîte du régulateur sous le falot, hublot côté rue : balancier 2,5 Hz et roues
    boite('Boite_regulateur', (0, FL.y-12.0, Z0-3.6), (16, 7, 8.4), 'laiton_mat', 1.2)
    boite('Fond_regulateur', (0, FL.y-15.4, Z0-3.6), (9.6, .5, 7), 'trou', .1)
    Mr = base3((-2.2, FL.y-16.1, Z0-3.2), UX, -UY)
    r1 = roue('Roue_reg', .2, 18, .5, Mr, 'laiton', .2, parent=col, trou=1.2, k=2)
    B_, ph_ = engrener(Mr, .2, 18, 14, math.radians(-8))
    roue('Pignon_reg', .2, 14, .6, B_@Matrix.Rotation(ph_, 4, 'Z'), 'acier', -.2*18/14, parent=col, trou=.4)
    bal = tour('Balancier', [(2.0, -.18), (2.4, -.18), (2.4, .18), (2.0, .18), (2.0, -.18)], repere((1.6, FL.y-16.8, Z0-4.2), -UY), 'laiton', 18)
    pbal = oscillant(tour('Axe_bal', [(0, -.4), (.5, -.4), (.5, .4), (0, .4)], repere((1.6, FL.y-16.8, Z0-4.2), -UY), 'acier', 8), 2.4, 2.5, parent=col)
    bb = barre('Bras_bal', (-.6, FL.y-16.8, Z0-4.2), (3.8, FL.y-16.8, Z0-4.2), .18, 'laiton', n=4); attacher([bal, bb], pbal)
    for p_ in ((-2.2, -16.1, -3.2), (1.6, -16.8, -4.2), (-2.2+.2*16*math.cos(math.radians(-8)), -16.1, -3.2+.2*16*math.sin(math.radians(-8)))):
        barre('Arbre_reg', (p_[0], FL.y+p_[1]-.9, Z0+p_[2]), (p_[0], FL.y-15.0, Z0+p_[2]), .45, 'acier_poli', n=5)
    anneau((0, FL.y-17.5, Z0-3.6), UY, 4.7, 1.1, 1.0, 'laiton', 24, 'Hublot')
    tour('Glace_hublot', [(0, 0), (4.8, 0)], repere((0, FL.y-17.8, Z0-3.6), -UY), 'verre', 20)
    for i in range(3): vis((5.2*math.cos(i*1.047+.3), FL.y-18.0, Z0-3.6+5.2*math.sin(i*1.047+.3)), -UY, .42, 'acier')
    # arbre à cames des volets et ses tringles
    barre('Arbre_cames', (-12, FL.y+4, Z0-2.4), (12, FL.y+4, Z0-2.4), .9, 'acier_poli', n=8)
    for x in (-9, -3, 3, 9):
        tour('Came', [(0, -.6), (2.6, -.6), (2.8, 0), (2.6, .6), (0, .6)], repere((x, FL.y+4, Z0-2.4), UX), 'bronze', 14, mod=lambda a_, k_: .9*np.maximum(0, np.cos(a_+x))*(k_ > 0)*(k_ < 4))
    for x in (-12, 12): boite('Palier_cames', (x, FL.y+4, Z0-.8), (2.2, 3, 4.6), 'fonte', .5)
    for s in (1, -1): tuyau('Tringle', [(s*9, FL.y+4, Z0-.4), (s*14, FL.y+3, Z0+.8), (s*18.8, FL.y+2, Z0+7), (s*18.8, FL.y+2, Z1-6)], .42, 'acier', n=5)
    ancre('regard', (0, FL.y-W-1, FL.z), -UY, parent=col)
    ancre('interaction', (0, FL.y-W-6, Z0-4), -UY, parent=col, action='regler_le_falot')
# les quatre volets : charnière en haut, construits ouverts
HV = 27.0
def volet(nom, d, ang, mat):
    d = V3(d); side = V3((-d.y, d.x, 0)); hinge = V3((0, FL.y, Z1-2))+d*(W+1.4)
    p = pivot(nom, hinge, col)
    t = math.radians(ang); dirp = d*math.sin(t)-UZ*math.cos(t); n = d*math.cos(t)+UZ*math.sin(t)
    with pris(p):
        M = base3(hinge+dirp*(HV/2+.8), side, n)
        yv = M.to_3x3()@UY
        sg = 1 if yv.dot(dirp) > 0 else -1
        plaque(nom, [[(x_, sg*y_) for x_, y_ in ((-13.5, -HV/2), (13.5, -HV/2), (15.6, HV/2-5), (9, HV/2), (-9, HV/2), (-15.6, HV/2-5))][::sg], cercle(0, sg*2, 3.4)], .7, M, mat, .2)
        for x_ in (0,): barre('Nervure', M@V3((x_, -sg*HV/2*.92, .5)), M@V3((x_*1.25, sg*HV/2*.75, .5)), .55, 'laiton', n=4)
        anneau(M@V3((0, sg*2, .3)), n, 3.3, .9, .9, 'laiton', 18, 'Oeillet_volet')
        for x_ in (-11.5, 11.5): vis(M@V3((x_, -sg*(HV/2-2), .5)), n, .5, 'bronze')
        barre('Gond', hinge-side*13, hinge+side*13, 1.0, 'acier', n=8)
        for x_ in (-10, 10): boite('Patte_gond', M@V3((x_, -sg*(HV/2+.2), 0)), (2.2, 2.2, 2.2), 'fer_noir', 0)
    with pris(col):
        for x_ in (-13.6, 13.6): boite('Charniere', hinge+side*x_-d*1.0, (2.4, 2.4, 2.4), 'laiton', 0)
    return p
v_av = volet('volet_av', (0, -1, 0), 112, 'cuivre')
v_g = volet('volet_g', (1, 0, 0), 48, 'laiton_mat')
v_d = volet('volet_d', (-1, 0, 0), 100, 'tole_rouillee')     # volet bloqué ouvert
v_ar = volet('volet_ar', (0, 1, 0), 28, 'cuivre')

# ======================================================= RATELIER : six couvertures roulées, en épis
def rouleau(c, L, r, incl, mat, graine):
    c = V3(c); ax = V3((1, 0, incl)).normalized(); F = repere(c-ax*L/2, ax)
    def mod(a_, k_): return (.35*np.sin(3*a_+graine)+.25*np.sin(7*a_+k_*2))*((k_ > 1)*(k_ < 8))
    o = tour('Couverture', [(0, 1.4), (r*.6, .2), (r*.93, 0), (r*1.04, 2.2), (r*.9, L*.16), (r*1.02, L*.24), (r*.88, L*.3), (r*1.06, L*.5), (r*.88, L*.7), (r*1.02, L*.76), (r*.9, L*.86), (r*1.04, L-2.2), (r*.93, L), (r*.6, L-.2), (0, L-1.4)], F, mat, 12, mod)
    bas_l = F.to_3x3().inverted()@V3((0, 0, -1))
    def affaisse(z_): return 4.2*max(0., abs(z_/L-.5)-.22)/.28 * max(0., abs(z_/L-.5)-.22)/.28 + 1.1*max(0., 1-(abs(z_/L-.5)/.22)**2)
    for v_ in o.data.vertices:
        d_ = affaisse(v_.co.z); e_ = v_.co.dot(bas_l)-V3((0, 0, v_.co.z)).dot(bas_l)
        v_.co += bas_l*(d_-.12*e_)       # la section s'écrase sous son poids
    anneau(c+ax*L*(.39 if graine % 3 < 1.5 else -.39), ax, r-.3, .7, 2.6+graine % 2, ('email_blanc', 'peinture_rouge')[int(graine*3) % 2], 12, 'Marque')
    for e, d_ in ((0, -1), (L, 1)):
        sp = [c+ax*((e-L/2)-d_*.3)+(UY*math.cos(t)+ax.cross(UY)*math.sin(t))*(r*.82*(1-t/17))-UZ*affaisse(e) for t in np.linspace(graine, graine+4.0*math.pi, 13)]
        tuyau('Spirale', sp, .6, 'laine_laitier' if mat != 'laine_laitier' else 'toile', lisse=False, n=3)
    for u in (-.27, .27):
        p = c+ax*L*u; anneau(p, ax, r-.45, 1.0, 3.2, 'fer_noir' if u < 0 else 'mailles', 8, 'Sangle')
        boite('Agrafe_fer', p+V3((0, r+.9, 1)), (2.6, 1.4, 4), 'fer_noir', 0); vis(p+V3((0, r+1.7, 1)), UY, .6, 'laiton')
    return c, ax
with pris(bu):
    ROL = [((-3, 36, 132), 66, 9.4, .05, 'toile'), ((5, 37, 150.5), 74, 9.0, -.07, 'bitume'), ((-6, 35, 167.5), 80, 8.6, .11, 'laine_laitier'),
           ((4, 33, 183.5), 68, 8.2, -.13, 'toile'), ((2, 52, 141.5), 58, 8.6, -.03, 'laine_laitier'), ((-4, 50.5, 160), 62, 8.0, .19, 'bitume')]
    for i, (c, L, r, inc, m) in enumerate(ROL):
        with rond(10): c_, ax = rouleau(c, L, r, inc, m, i*1.7)
        if i == 1:
            if 0: texte(['', '7018', '', '7018-4', '7018-5'][i], base3(c_+V3((ax.x*3, r*1.02+.7 if i > 3 else r*1.0+.6, 0)), -ax, UY), 3.4, 'email_blanc', .1)
# un pan mal roulé pend derrière : toile lourde à plis, sur sa tringle, qui bat au pas
pan_p = pivot('pan', (-3, 61.6, 140), bu)
def drap(u, v):
    z = 140-v*(41+3.5*np.sin(u*9.4)+2.0*np.sin(u*23)) ; x = -3+(u-.5)*(40-5*v+2*np.sin(v*7))
    calme = 1-.8*np.exp(-((u-.57)**2/.03+(v-.66)**2/.02))
    y = 61.4+3.6*np.sin(u*np.pi*5+.6)*(v**.7)*calme+2.2*v*v+.5*np.sin(v*11+u*4)*v
    return V3((float(x), float(y), float(z)))
with pris(pan_p):
    NU, NV = 17, 8
    Vp = [drap(i/(NU-1), j/(NV-1))+UY*e_ for e_ in (.35, -.35) for i in range(NU) for j in range(NV)]
    Fp = []
    for i in range(NU-1):
        for j in range(NV-1):
            a_ = i*NV+j; q_ = (a_, a_+NV, a_+NV+1, a_+1); Fp.append(q_[::-1]); Fp.append(tuple(k_+NU*NV for k_ in q_))
    bord = [j for j in range(NV)]+[i*NV+NV-1 for i in range(1, NU)]+[(NU-1)*NV+j for j in range(NV-2, -1, -1)]+[i*NV for i in range(NU-2, 0, -1)]
    for a_, b_ in zip(bord, bord[1:]+bord[:1]): Fp.append((a_, b_, b_+NU*NV, a_+NU*NV))
    maillage('Pan_couverture', Vp, Fp, 'toile')
    tuyau('Liseré', [drap(i/10, 1.0) for i in range(11)], .55, 'laine_laitier', lisse=False, n=4)
    for u_ in (.12, .5, .88):
        p_ = drap(u_, .06); boite('Agrafe_pan', p_+UY*.7, (1.6, 1.0, 6), 'fer_noir', 0); vis(p_+UY*1.6-UZ*2, UY, .8, 'laiton')
    # pièce de toile rapportée, tendue sur les plis : le matricule y reste lisible
    q_ = drap(.57, .66); yn = max(drap(.34+.46*i/12, .55+.22*j/6).y for i in range(13) for j in range(7))+.5
    boite('Ecusson_pan', (q_.x, yn-1.6, q_.z), (19, 3.0, 10.5), 'bitume', 0)
    for dx_ in (-8.2, 8.2): vis((q_.x+dx_, yn, q_.z+3.8), UY, .7, 'laiton'); vis((q_.x+dx_, yn, q_.z-3.8), UY, .7, 'laiton')
    texte('7018', base3((q_.x, yn+.1, q_.z), -UX, UY), 6.2, 'email_blanc', .1)
with pris(bu):
    barre('Tringle_pan', (-24, 61.4, 140.4), (18, 61.4, 140.4), 1.1, 'acier', n=6)
    for x in (-17, 17):
        tuyau('Montant_ratelier', [(x, 14, 122), (x, 26, 124), (x, 29, 140), (x, 27, 190), (x, 22, 196)], 1.5, 'fer_noir', n=5)
        tuyau('Bras_ratelier', [(x, 28, 128), (x, 45, 130), (x, 61, 141), (x, 61, 166), (x, 50, 173), (x, 30, 166)], 1.1, 'fer_noir', n=4)
        for p in ((x, 14, 122), (x, 27, 176), (x, 29, 140)): art(p, UX, 2.4, 3.8, 'bronze')
        boite('Attache_ratelier', (x*.82, 20, 172), (7, 17, 2.6), 'fer_noir', .5)
    for y, z_ in ((28, 141.5), (28, 159), (27, 176), (61, 150)): barre('Barre_ratelier', (-18.5, y, z_), (18.5, y, z_), 1.1, 'acier', n=6)
    # seau à charbon pendu, pince à briques
    tour('Seau', [(0, 0), (6.2, 0), (7.4, 11), (7.9, 11.6), (7.0, 11.8), (6.0, 1.2), (0, 1.2)], repere((24, 35, 106), UZ), 'tole', 16)
    for z_ in (114.5,): anneau((24, 35, z_), UZ, 6.0+(z_-106)*.11, .5, 1.0, 'fer_noir', 16, 'Frette_seau')
    tour('Lit_charbon', [(0, 0), (6.1, 0), (6.9, 9.5), (3, 10.4), (0, 10.8)], repere((24, 35, 106.6), UZ), 'charbon', 10)
    for i in range(3):
        an = i*2.4; rr = 1.5+(i % 4)*1.2
        tour('Charbon_seau', [(0, -1.5), (1.6, -.8), (1.8, .6), (.7, 1.6), (0, 1.6)], repere((24+rr*math.cos(an), 35+rr*math.sin(an), 116+(i % 3)*.7), (math.cos(an), math.sin(an), 1)), 'charbon', 5)
    tuyau('Anse_seau', [(17.0, 35, 117), (19, 35, 124), (24, 35, 127), (29, 35, 124), (31, 35, 117)], .55, 'fer_noir', n=5)
    tuyau('Crochet_seau', [(17, 29, 135), (24, 31, 134), (24, 35, 129), (24, 35, 126.4)], .7, 'fer_noir', n=5)
    for s_ in (1, -1):
        tuyau('Pince', [(-21+s_*2.0, 33, 106), (-21-s_*1.1, 33, 116), (-21-s_*.4, 32, 130), (-20+s_*1.6, 29.5, 137)], .65, 'acier', n=5)
    barre('Axe_pince', (-23, 33, 120), (-19, 33, 120), .8, 'laiton', n=6)
    tuyau('Crochet_pince', [(-17, 27, 141), (-21, 29.5, 140), (-20, 29.8, 135.5)], .8, 'fer_noir', n=5)
    plaque_id((0, 61.8, 150), UY, [('COUVERTURE 1 TH', 1.8), ('INSCRITE AU LIVRET', 1.2)], 24, 5.6, 'fer_blanc')
    ancre('interaction', (0, 68, 150), UY, parent=bu, action='demander_couverture')

# ======================================================= CHEMINEE du four (flanc droit, dans le dos)
with pris(bu):
    conduite([(-12, -3, 138), (-22, 12, 138), (-26, 24, 143), (-27, 29, 154)], 2.6, 'tole', coude=4)
    cheminee((-27, 29, 153), 52, 3.0, 'tole', 0, True)
    for z_ in (168, 194): anneau((-27, 29, z_), UZ, 2.6, 1.2, 1.6, 'laiton_mat', 9, 'Bride_chem')
    anneau((-27, 29, 184), UZ, 3.0, .8, 2.2, 'laiton', 12, 'Collier_chem'); barre('Patte_chem', (-27, 29, 184), (-17, 28, 180), .9, 'fer_noir', n=5)
    vapeur((-27, 29, 208), (0, .1, 1), .5, .09, .6, 'fumee', parent=bu)

# ======================================================= BRAS, MAINS-THERMOMETRES, CLE, TIGE
L1, L2 = 40.0, 44.0
SH = {1: V3((26, 0, 171)), -1: V3((-26, 0, 171))}
WR = {1: V3((38.5, -14, 106)), -1: V3((-40, -15, 101))}
bras_ = {}; doigts = []
for s in (1, -1):
    sh, wr = SH[s], WR[s]; el = cinematique2(sh, wr, L1, L2, (s*.4, 1, 0))
    ep = pivot('epaule_%s' % ('g' if s > 0 else 'd'), sh, bu); co = pivot('coude_%s' % ('g' if s > 0 else 'd'), el, ep); po = pivot('poignet_%s' % ('g' if s > 0 else 'd'), wr, co)
    bras_[s] = (ep, co, po, sh, el, wr)
    d1 = (el-sh).normalized(); d2 = (wr-el).normalized()
    lat1 = d1.cross(UY).cross(d1).normalized()
    with pris(ep):
        art(sh+V3((s*1.2, 0, 0)), UX, 4.4, 6.2, 'laiton', True)
        for d_ in (-2.0, 2.0): joue(sh+UX*d_, el+UX*d_, 3.4, 2.8, .8, 'fer_noir', UX, 3)
        for u in (.3, .7): barre('Entretoise', sh.lerp(el, u)-UX*2.3, sh.lerp(el, u)+UX*2.3, .7, 'acier', n=6)
        # épaulière dépareillée
        tour('Epauliere', [(0, 4.6), (4.6, 3.8), (7.0, 1.6), (7.8, -1.4), (7.0, -1.2), (6.2, .8), (0, 3.2)], repere(sh+V3((s*1.6, 0, 2.6)), (s*.35, 0, 1)), 'cuivre' if s > 0 else 'tole', 18)
        couronne_vis(repere(sh+V3((s*1.6, 0, 2.6)), (s*.35, 0, 1)), 3.6, 4, .6, 4.2, 'bronze')
        flex([sh+V3((s*4, 3, -2)), sh.lerp(el, .5)+V3((s*4.6, 2, 0)), el+V3((s*4, 2, 4))], .7)
    with pris(co):
        art(el, UX, 3.6, 7.0, 'bronze', True)
        for d_ in (-1.7, 1.7): joue(el+UX*d_, wr+UX*d_, 3.0, 2.5, .7, 'laiton_mat' if s < 0 else 'fer_noir', UX, 4)
        for u in (.74,): collier(el.lerp(wr, u), d2, 2.0, 'fer_noir' if s < 0 else 'laiton')
        balayage('Manchon', [el.lerp(wr, .42), el.lerp(wr, .66)], [(math.cos(t)*3.3, math.sin(t)*3.3) for t in np.linspace(0, 2*math.pi, 10)[:-1]], 'toile' if s < 0 else 'laine_laitier', haut=UX)
        flex([el+V3((s*3.6, 2, -3)), el.lerp(wr, .4)+V3((s*4, 2, 0)), wr+V3((s*3, 2.4, 3))], .65)
    verin(sh+V3((0, 6.5, -5)), sh.lerp(el, .7)+V3((0, 3.8, 0)), D=2.8, tige=1.1, sortie=.45, mat='peinture_noire', prises=False, pivots=(bu, ep))
    with pris(bu): boite('Chape_epaule', sh+V3((-s*3, 5, -4)), (6, 5, 4), 'fonte', .6)
    with pris(ep): boite('Chape_bras', sh.lerp(el, .7)+V3((0, 2.2, 0)), (3.4, 4, 3), 'fonte', .5)
    # main : paume ronde sous grille (bilame), trois doigts à deux phalanges et un pouce
    fw = d2; side = UX; nn = (-UY-fw*(-UY).dot(fw)).normalized()
    pc = wr+fw*7.0
    with pris(po):
        art(wr, UX, 2.6, 6.2, 'laiton')
        with rond(12): tour('Paume', [(0, -1.8), (4.6, -1.8), (5.6, -.6), (5.6, .8), (4.6, 1.6), (0, 1.6)], repere(pc, nn), 'laiton_mat', 12)
        barre('Col_paume', wr, pc, 2.0, 'fer_noir', n=8)
        # bilame laiton-acier sous grille
        for i, m in enumerate(('laiton', 'acier_poli')): boite('Bilame', (0, 0, 0), (1.0, .5, 7.6), m, .1, base3(pc+nn*1.85+UX*(i*.9-.45), UX, nn))
        for i in (-3, -1.5, 0, 1.5, 3):
            h_ = math.sqrt(max(18-i*i, 1)); tuyau('Grille_main', [pc+nn*1.7+UX*i+fw*-h_, pc+nn*3.0+UX*i+fw*-h_*.5, pc+nn*3.0+UX*i+fw*h_*.5, pc+nn*1.7+UX*i+fw*h_], .28, 'acier', lisse=False, n=5)
        anneau(pc+nn*1.7, nn, 4.4, .7, .8, 'laiton', 20, 'Bord_paume')
        couronne_vis(repere(pc, -nn), 4.0, 5, .45, 1.8, 'bronze')
    for i, off in enumerate((-3.6, 0, 3.6)):
        b0 = pc+fw*4.6+UX*off; L_ = 9.5 if i == 1 else 8.2
        d = pivot('doigt_%d_%s' % (i, 'g' if s > 0 else 'd'), b0, po, UX); doigts.append((d, s))
        b1 = b0+fw*L_*.55+nn*(1.0 if s < 0 else 3.0); b2 = b1+(fw*.6+nn*(.3 if s < 0 else 1.0)*(1 if s < 0 else 1)-UX*0).normalized()*L_*.6
        if s > 0:
            b2 = b1+(fw*.15+nn*.6-UX*.75).normalized()*L_*.6   # les doigts se referment sur la tige
        with pris(d):
            art(b0, UX, 1.45, 2.6, 'bronze'); barre('Phalange', b0, b1, 1.05, 'fer_noir', n=8)
            art(b1, UX, 1.15, 2.3, 'laiton'); barre('Phalangette', b1, b2, .9, 'acier', n=8)
            tour('Bout_doigt', [(0, -.6), (1.15, 0), (.8, 1.4), (0, 1.9)], repere(b2, b2-b1), 'laine_laitier', 8)
    with pris(po):
        t0 = pc+UX*(-s*5.0); t1 = t0+fw*3.4+nn*3.2; t2 = t1+fw*3+nn*1.4+UX*s*1.2
        art(t0, fw, 1.6, 2.6, 'bronze'); barre('Pouce', t0, t1, 1.15, 'fer_noir', n=8); art(t1, fw, 1.2, 2.2, 'laiton'); barre('Pouce_bout', t1, t2, .95, 'acier', n=8)
        ancre('main', pc+fw*4+nn*2, nn, parent=po, cote='gauche' if s > 0 else 'droite')
    # aiguille de chaleur au poignet : secteur de 96 dents et pignon de 12 (module 0,3 mm)
    with pris(po if s > 0 else co):
        base_p = (wr-d2*4) if s < 0 else wr-d2*4
    if s < 0:
        with pris(co):
            q = wr-d2*6+V3((-3.6, -1.0, 0))
            Mm = base3(q, UY, -UX)
            dev = _m._developpante(.03, 96)[0]; n_ = len(dev)//96
            plaque('Secteur_bilame', [dev[:n_*14]+[(.25, -.25), (-.25, -.25)]], .35, Mm@Matrix.Rotation(math.radians(58), 4, 'Z'), 'laiton', .02)
            a_ = math.radians(100); c_ = .03*(96+12)/2
            plaque('Pignon_aiguille', _m._developpante(.03, 12), .5, Mm@Matrix.Translation((c_*math.cos(a_), c_*math.sin(a_), 0)), 'acier', .02)
            barre('Arbre_secteur', q, q+V3((2.5, 0, 0)), .4, 'acier_poli', n=6)
            cadran(repere(q+V3((-1.5, 4.0, 2.0)), (-1, -.4, .1)), 2.6, 40, 32, 21, animer=(.03, 1.3))
            tour('Fond_cadran_p', [(0, -.6), (2.9, -.6), (2.7, 1.15), (0, 1.15)], repere(q+V3((-1.5, 4.0, 2.0)), (-1, -.4, .1)), 'laiton', 9)
            barre('Patte_cadran', q+V3((-1.5, 4.0, 2.0)), el.lerp(wr, .74)+V3((-1.7, 0, 0)), .7, 'fer_noir', n=5)
            barre('Support_cadran', q+V3((-1.2, 4.0, 2.0)), q+V3((3.4, .5, 0)), .7, 'fer_noir', n=6)

# clé de poignet K-E14 : arbre carré de 9 qui sort de l'avant-bras droit, queue de 140
ep, co, po, sh, el, wr = bras_[-1]
with pris(co):
    c0 = el.lerp(wr, .62); c1 = c0+V3((-6, 0, 0))
    tour('Boitier_cle', arrondir([(0, -.5), (3.6, -.5), (3.6, 2.6), (2.2, 3.8), (0, 3.8)], .4), repere(c0, -UX), 'laiton', 14)
    couronne_vis(repere(c0, -UX), 2.6, 4, .45, 3.0, 'acier')
    barre('Arbre_cle', c1+V3((2.4, 0, 0)), c1+V3((-1.0, 0, 0)), 1.1, 'acier', n=8)
    c2 = c1+V3((-1.0, 0, 0)); tip = c2+V3((-.8, -13.5, -3.0))
    barre('Queue_cle', c2, tip, .85, 'acier_poli', n=8); barre('Embout_cle', tip-(tip-c2).normalized()*.6, tip+(tip-c2).normalized()*1.0, 1.0, 'acier', n=8)
    barre('Carre_cle', tip, tip+(tip-c2).normalized()*3.2, 1.25, 'acier_poli', n=4)
    tuyau('Manette_cle', [c2+V3((-.6, 0, 4)), c2, c2+V3((-.6, 0, -4))], .7, 'acier', lisse=False, n=6)
    for dz in (4, -4): tour('Bouton', [(0, -1.2), (1.2, 0), (0, 1.2)], repere(c2+V3((-.6, 0, dz)), UZ), 'laiton', 8)

# tige d'écoute : pend à une rotule de l'épaule gauche, pavillon au sol
TT = V3((33, -8, 178)); TB = V3((43, -40, 9.5))
tige = pivot('tige', TT, bu)
def surt(z): return TT.lerp(TB, (TT.z-z)/(TT.z-TB.z))
with pris(bu):
    boite('Patte_tige', (27, -5, 176.5), (9, 7, 3.4), 'fonte', .8)
    art(TT, UX, 2.6, 5.4, 'bronze'); barre('Axe_patte_tige', (28, -6, 177), TT, 1.3, 'acier', n=6)
with pris(tige):
    d = (TB-TT).normalized()
    barre('Tige', TT, TB, 1.05, 'acier', n=10)
    # diaphragme au sommet : tambour à membrane, anche et cornet tourné vers le falot
    c = TT+V3((0, 0, 6.4)); tour('Caisse_diaphragme', arrondir([(0, -3), (5.4, -2.6), (6.2, -.6), (6.2, 1.4), (5.0, 2.4), (0, 2.6)], .4), repere(c, -UY), 'laiton', 14)
    tour('Membrane', [(0, .1), (4.6, -.2), (5.0, -.5)], repere(c+V3((0, -2.9, 0)), -UY), 'fer_blanc', 14)
    anneau(c+V3((0, -2.8, 0)), UY, 4.8, .9, 1.0, 'laiton_mat', 10, 'Cerclage_diaph')
    couronne_vis(repere(c+V3((0, -3.3, 0)), -UY), 5.2, 8, .42, 0, 'acier')
    barre('Queue_diaph', TT, c, 1.4, 'laiton', n=8)
    tuyau('Cornet', [c+V3((0, 2, 2)), c+V3((-3, 1, 9)), c+V3((-10, -6, 12)), c+V3((-14, -12, 11))], 1.0, 'laiton', rayons=[.9, 1, 1.4, 2.8], n=10)
    for u in (.12, .62): anneau(TT.lerp(TB, u), d, .9, .9, 2.0, 'laiton', 10, 'Bague_tige')
    for z_ in (112, 92):
        anneau(surt(z_), d, 1.0, .8, 1.4, 'fer_noir', 10, 'Butee_prise')
    # garde de la prise et manchon
    balayage('Manchon_tige', [surt(109), surt(95)], [(math.cos(t)*1.9, math.sin(t)*1.9) for t in np.linspace(0, 2*math.pi, 9)[:-1]], 'laine_laitier', haut=UX)
    Mz = repere(TB, d); R['maxi'] = 11
    tour('Pavillon', [(1.0, -5), (1.4, -2), (2.6, .8), (6.0, 4.4), (6.6, 5.0), (5.8, 5.0), (2.4, 2.0), (.8, -.6)], Mz, 'laiton', 18)
    tour('Feutre', [(6.0, 4.6), (6.6, 5.2), (6.0, 6.4), (4.6, 6.0), (4.4, 4.4)], Mz, 'laine_laitier', 14); R['maxi'] = 6
    ancre('interaction', surt(20), -UY, parent=tige, action='ecouter')

# ======================================================= MOUVEMENT
bpy.context.view_layer.update()
bu_inv0 = bu.matrix_world.inverted(); tg_inv0 = tige.matrix_world.inverted()
lis = lambda x: max(0., min(1., x))**2*(3-2*max(0., min(1., x)))
def rampe(t, *cles):
    for (a_, x_), (b_, y_) in zip(cles, cles[1:]):
        if t <= b_: return x_+(y_-x_)*lis((t-a_)/max(b_-a_, 1e-6))
    return cles[-1][1]
def monde_bu(p): return bu.matrix_world@bu_inv0@V3(p)
def monde_tige(p): return tige.matrix_world@tg_inv0@V3(p)
def bras(s, but, pli=None):
    ep, co, po, sh, el, wr = bras_[s]
    s1 = monde_bu(sh); but = V3(but); pli = pli or (s*.4, 1, 0)
    e1 = cinematique2(s1, but, L1, L2, pli); orienter(ep, sh, el, s1, e1); orienter(co, el, wr, e1, but)
G = V3((38.5, -14, 106))           # poignet gauche : la prise suit la tige
def tenir(): bpy.context.view_layer.update(); bras(1, monde_tige(G))
def poser(leve=0.):
    """la tige coulisse dans sa rotule : le pavillon touche le sol (ou s'en lève de « leve » cm)"""
    for _ in range(3):
        bpy.context.view_layer.update()
        b_ = monde_tige(TB); ax_ = (b_-monde_tige(TT)).normalized()
        k_ = (TB.z+leve-b_.z)/min(ax_.z, -.3)
        v_ = tige.parent.matrix_world.to_3x3().inverted()@(ax_*k_)
        tige.matrix_local = Matrix.Translation(v_)@tige.matrix_local
def poignet_d(dx=0, dy=0, dz=0): return monde_bu(WR[-1]+V3((dx, dy, dz)))
def volets(av=0., g=0., d=0., ar=0.):
    """0 = position ouverte de repos ; 1 = fermé (le volet droit reste bloqué)"""
    tourner(v_av, x=112*av); tourner(v_g, y=48*g); tourner(v_d, y=-12*d); tourner(v_ar, x=-28*ar)
def doigts_(o_d=0., o_g=0.):
    for d_, s in doigts: tourner(d_, x=(o_g if s > 0 else o_d))
def pieds_au_sol(dx=0, dy=0, dz=0):
    placer(bas, dx, dy, dz); bpy.context.view_layer.update()
    for s in (1, -1):
        cu, ti, pi = jambes[s]; h1 = H(s)+V3((dx, dy, dz)); k1 = cinematique2(h1, A(s), (K(s)-H(s)).length, (A(s)-K(s)).length, (0, 1, 0))
        orienter(cu, H(s), K(s), h1, k1); orienter(ti, K(s), A(s), k1, A(s))
        W_ = Matrix([list(r) for r in pi['repos']]);
        q = pi.parent
        while q is not None: W_ = (Matrix([list(r) for r in q['repos']]) if 'repos' in q else q.matrix_local)@W_; q = q.parent
        pi.matrix_world = W_; bpy.context.view_layer.update()

def repos(t):
    neutre()
    pieds_au_sol(1.6*onde(t, 1), 0, -1.4-1.0*onde(t, 2))
    # il penche la tête du falot, écoute, se reprend
    ec = rampe(t, (0, 0), (.3, 0), (.45, 1), (.7, 1), (.86, 0), (1, 0))
    tourner(bu, x=1.2*onde(t, 2, .1)+7*ec, z=4*ec)
    tourner(col, x=5*ec+1.4*onde(t, 1, .3), z=9*ec, y=-4*ec)
    tourner(tige, x=-5*ec, y=-3*ec)
    poser(); tenir()
    bras(-1, poignet_d(0, 1.5*onde(t, 1, .2), 1.6*onde(t, 2)))
    doigts_(6*onde(t, 3), 0)
    volets(g=.25*max(0, onde(t, 2))**4, ar=.5*max(0, onde(t, 1, .4)))
    placer(reg, dx=1.6*onde(t, 2))
    tourner(pan_p, x=1.5*onde(t, 1, .2))

T_M, APPUI, FOULEE = 2.3, .64, 84.0
AVANCE = FOULEE/APPUI/100
def marche(t):
    neutre()
    dz = -5.0+2.2*math.cos(4*math.pi*(t-.07)); dx = 2.8*math.sin(2*math.pi*(t+.07)); d = (dx, 0, dz)
    placer(bas, *d); bpy.context.view_layer.update()
    for s, ph in ((1, 0.), (-1, .5)):
        cu, ti, pi = jambes[s]; patte(cu, ti, pi, H(s), K(s), A(s), t+ph, FOULEE, 27, APPUI, (0, 1, 0), d)
    # la tête d'un héron reste stable : le buste accompagne, le col compense
    b = 3.0*math.cos(4*math.pi*(t-.16))
    tourner(bu, x=4+b, z=3.5*math.sin(2*math.pi*t), y=2.0*math.sin(2*math.pi*(t+.1)))
    tourner(col, x=-b*1.25, z=-2.5*math.sin(2*math.pi*t))
    # la tige sert de canne d'aveugle : elle tâte devant à chaque pas
    k = math.sin(2*math.pi*t)
    tourner(tige, x=8*k-14, y=3*k)
    poser(7*max(0, math.cos(2*math.pi*t))**2); tenir()
    bras(-1, poignet_d(-2*abs(k), -13*k, 4*abs(k)))
    doigts_(3*k, 0)
    volets(ar=.4+.4*math.sin(4*math.pi*t), g=.1*abs(k))
    placer(reg, dx=2.4*math.sin(4*math.pi*(t-.1)))
    tourner(pan_p, x=5+5*math.sin(4*math.pi*(t-.3)))

def travail(t):
    """il se redresse et lève le falot sur l'alcôve, puis se penche et pose la paume sur la cuve le temps de compter"""
    neutre()
    h = rampe(t, (0, 0), (.06, -.14), (.22, 1.08), (.28, 1), (.38, 1), (.52, 0), (1, 0))
    m = rampe(t, (0, 0), (.4, 0), (.56, 1.06), (.61, 1), (.84, 1), (.96, -.03), (1, 0))
    pieds_au_sol(0, -3*h-6*m, 11.5*h-1.2-13*m)
    tourner(bu, x=-12*h+17*m, z=-9*m)
    tourner(col, x=2*h+8*m, z=7*m*math.sin(2*math.pi*t*3))
    tourner(tige, x=4*h-6*m, y=-5*h)
    poser(); tenir()
    W0 = WR[-1]; but = W0.lerp(V3((-40, -54, 176)), max(0., min(1.0, h))).lerp(V3((-24, -66, 112)), max(0., min(1.0, m)))
    bras(-1, monde_bu(but), (-.8, .3, -1))
    doigts_(-24*max(0, h, m), 0)
    volets(g=-.6*h, ar=-.8*h, av=.3*m)
    placer(reg, dx=3*h)

def parle(t):
    """il chante l'heure : quatre claquements de volets, la main qui compte"""
    neutre()
    pieds_au_sol(0, 0, -1.2+.8*onde(t, 2))
    g = rampe(t, (0, 0), (.14, 1), (.82, 1), (1, 0))
    tourner(bu, x=-3*g+1.6*onde(t, 4)*g, z=-4*g*onde(t, 1))
    tourner(col, x=-9*g+4*g*onde(t, 4), z=8*g*onde(t, 1, .2))
    poser(); tenir()
    but = WR[-1].lerp(V3((-36, -42, 138)), g)
    bras(-1, monde_bu(but+V3((0, 0, 3*onde(t, 4)*g))), (-.7, .6, -.5))
    doigts_(-18*g+12*onde(t, 8)*g, 0)
    cl = max(0, math.sin(2*math.pi*t*4))**6
    volets(av=.55*cl*g, g=cl*g, ar=cl*g, d=cl*g)
    placer(reg, dx=2*onde(t, 2))

def froid(t):
    """four baissé : il se tasse contre lui-même, les volets à demi clos"""
    neutre()
    r = onde(t)
    pieds_au_sol(0, 6, -24+.8*r)
    tourner(bu, x=17+1.4*r)
    tourner(col, x=20+2*r, z=3*onde(t, 1, .25))
    tourner(tige, x=-19)
    poser(); tenir()
    bras(-1, monde_bu((-19, -36+r, 118)), (-1, .5, 0))
    doigts_(22, 0)
    volets(av=.62, g=.8, ar=1, d=1)

def peur(t):
    """les volets se ferment tous les quatre, il reste immobile dans son noir, la tige en l'air"""
    neutre()
    q = rampe(t, (0, 0), (.12, 1.08), (.2, 1), (.85, 1), (1, 0))
    pieds_au_sol(0, 4*q, -10*q)
    tourner(bu, x=6*q)
    tourner(col, x=10*q)
    tourner(tige, x=-21*q, y=-7*q)
    poser(13*max(0, min(q, 1))); tenir()
    bras(-1, poignet_d(-6*q, -10*q, 22*q), (-.6, 1, -.3))
    doigts_(-26*q, 0)
    c = rampe(t, (0, 0), (.08, 1), (.84, 1), (.92, 0), (1, 0))
    volets(av=c, g=c, ar=c, d=c)

cycle('repos', 5.6, repos); cycle('marche', T_M, marche, avance=AVANCE); cycle('travail', 4.4, travail); cycle('parle', 3.2, parle); cycle('froid', 6.0, froid); cycle('peur', 3.6, peur)

ancre('poste', (0, -70, 0), (0, 1, 0), metier='veilleur')
exporter(dict(titre='Veilleur de nuit', espece='Gabarit veilleur, les Falots', metier='Veilleur de nuit', matricule='VEIL-7018', surnom='Grand-Falot',
              resume='Un héron en capote : un falot sourd à quatre volets pour tête, un four à briques au ventre, six couvertures sur le dos et une tige pour écouter.',
              fiche='docs/bestiaire/gabarits/veilleurs-de-nuit.md', masse_kg=290, voix='anche sur diaphragme'), taille=(0, 0, 240), tolerer=('Texte', 'Filament_boucle', 'Graduation', 'Aiguille', 'Pivot'))
