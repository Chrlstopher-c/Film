"""Main courante de brume VIL-ARCHI-MOB-02, tronçon répétable de 4,8 m : on la suit du doigt quand la Purge ferme la vue à 40 m.
Aucune énergie fournie : le passant pousse ses doigts le long du laiton, les bossages lui rendent la rue en Grille à huit et la flèche
du poste ; le voisin frappe le maillet pendu, le tube porte le coup d'un potelet à l'autre. La chaleur du frottement et du choc
part dans le métal et la pierre. Entretien : la voirie resserre les colliers, rescelle les dés, refrappe la flèche quand le poste
déménage, et remplace le laiton volé par ce qu'elle a : du tube de fer, qui colle aux doigts, emmailloté de toile d'amiante.
Repère : l'avant (-Y) est le trottoir ; le tronçon va de x = -240 à +240, demi-manchon à chaque bout."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter; from archi import Lot; from machines import anime
demarrer('main_courante', 'objet')

ZA, R = 98.0, 2.0                       # axe du tube à 98 : le dessus à 1 000 mm du sol (fiche), Ø 40
def Q(x, th, r, dz=0.):
    """point autour de l'axe : th = 0 vers le trottoir, 90 dessus"""
    a = math.radians(th); return V3((x, -r*math.cos(a), ZA+dz+r*math.sin(a)))
def peau(nom, xs, rayon, mat, n=10, th0=0., dz=0., bouts=True):
    """gaine le long de X : rayon(x, th), mat(x_milieu, th_milieu)"""
    T = [th0+360*i/n for i in range(n)]; V = [Q(x, t, rayon(x, t), dz) for x in xs for t in T]; F = []; noms = []
    for k in range(len(xs)-1):
        for i in range(n):
            j = (i+1) % n; F.append((k*n+i, (k+1)*n+i, (k+1)*n+j, k*n+j)); noms.append(mat((xs[k]+xs[k+1])/2, (T[i]+180/n) % 360))
    if bouts: F += [tuple(range(n)), tuple(range(len(V)-1, len(V)-1-n, -1))]; noms += [noms[0], noms[-1]]
    ordre = list(dict.fromkeys(noms)); o = maillage(nom, V, F, ordre[0], lisse=50.)
    for m in ordre[1:]: o.data.materials.append(M[m])
    for f, m in zip(o.data.polygons, noms): f.material_index = ordre.index(m)
    return o

# ---------------------------------------------------------------- le tube : clair sous les doigts, gris au revers, maté là où l'on frappe
def bosselure(x, th):
    d = 0.
    for x0, t0, p, l in ((139, 75, .55, 3.0), (146, 55, .4, 2.2), (134, 100, .3, 2.0), (-196, 10, .5, 4.0)):
        d += p*math.exp(-((x-x0)/l)**2-((th-t0)/40)**2)
    return R-d
def teinte(x, th):
    if 128 < x < 152 and 25 < th < 115: return 'bronze'                       # le métal écroui par le maillet
    haut = 165+14*math.sin(x*.045); bas = 5+16*math.sin(x*.071+1.3)
    return 'laiton' if bas < th < haut else 'laiton_mat'
def pas_x(a, b, p): return list(np.linspace(a, b, max(2, int(round((b-a)/p))+1)))
for a, b in ((-240, -57), (47, 240)):
    xs = sorted(set([round(v, 2) for v in pas_x(a, b, 34)]+([] if a < 0 else [130., 135., 139., 143., 147., 151.])))
    peau('Tube_laiton', xs, bosselure, teinte)
# demi-manchons de raccord aux deux bouts : le tronçon suivant s'y emboîte
for x0, x1, s in ((-240, -235, -1), (235, 240, 1)):
    peau('Manchon', [x0, x1], lambda x, t: 2.55, lambda x, t: 'bronze', 10)
    vis(Q((x0+x1)/2, -40, 2.55), Q(0, -40, 1)-Q(0, 0, 0), .42, 'acier', 'carree', False)

# ---------------------------------------------------------------- le tronçon volé, remplacé en tube de fer plus maigre
peau('Tube_fer', pas_x(-59, 49, 36), lambda x, t: 1.65, lambda x, t: 'tole_rouillee' if (t > 180 or x < -30) else 'fer_noir', 10, dz=-.25)
for x, k in ((-57, 0), (47, 1)):                                        # brides fendues qui rattrapent l'écart de diamètre
    peau('Bride_reprise', [x-4.5, x-3.8, x+3.8, x+4.5], lambda xx, t: 2.45 if abs(xx-x) > 4 else 2.75, lambda xx, t: 'fer_noir', 10)
    for s in (-1, 1): boite('Oreille_bride', (x+s*2.4, 0, ZA-3.4), (2.2, 2.6, 2.2), 'fer_noir', .25)
    for s in (-1, 1): vis((x+s*2.4, -1.3, ZA-3.4), -UY, .6, 'acier' if (k+s) else 'laiton_mat', 'carree', False)
# toile d'amiante enroulée par un riverain pour ne pas y laisser la peau des doigts, ligaturée au fil de fer
xs = pas_x(7, 39, 2.7)
peau('Toile', xs, lambda x, t: 2.3+.28*(((x-7)/4.4-t/360) % 1.0)+(.12 if 18 < x < 27 and 40 < t < 150 else 0), lambda x, t: 'fer_noir' if 20 < x < 25 and 50 < t < 130 else 'laine_laitier', 10, dz=-.25)
for x in (8.4, 37.4):
    tuyau('Ligature', [Q(x+.5*i/8, 45*i, 2.5, -.25) for i in range(9)], .17, 'acier', False, n=4)
tuyau('Brin', [Q(37.4, -20, 2.4), V3((39.5, -2.9, 93.5)), V3((38.6, -3.4, 90.5))], .15, 'acier', n=4)

# ---------------------------------------------------------------- les bossages : la rue en Grille à huit, la flèche du poste
G8 = {'C': '16', 'H': '37', 'A': '3', 'N': '13', 'D': '15', 'E': '1', 'L': '24', 'I': '4', 'R': '14', 'S': '2'}
RB = 2.7
def bosse_point(L, x, th, mat, r=.5, h=.45):
    n = Q(0, th, 1)-Q(0, 0, 0); L.rivets([Q(x, th, RB-.04)], n, r, mat)
def relief(L, pts, mat, h=.3):
    """plage frappée en relief, contour (x, th) convexe"""
    n = len(pts); V = [Q(x, t, RB-.2) for x, t in pts]+[Q(x, t, RB+h) for x, t in pts]
    aire = sum(pts[i-1][0]*pts[i][1]-pts[i][0]*pts[i-1][1] for i in range(n))
    F = [(i, (i+1) % n, n+(i+1) % n, n+i) for i in range(n)]+[tuple(range(n, 2*n))]
    if aire < 0: F = [f[::-1] for f in F]
    L.add(mat, [tuple(v) for v in V], F)
def fleche(L, x, s, mat, h=.32):
    """flèche : hampe en deux plages et pointe, vers s (+1 ou -1) depuis x"""
    for a, b in ((12, 34), (34, 56)): relief(L, [(x-2.4*s, a), (x+.4*s, a), (x+.4*s, b), (x-2.4*s, b)] if (b == 34 or a == 34) else [], mat, h)
    relief(L, [(x+.3*s, -6), (x+3.0*s, 34), (x+.3*s, 34)], mat, h); relief(L, [(x+.3*s, 34), (x+3.0*s, 34), (x+.3*s, 74)], mat, h)
def bossage(xc, refrappe):
    # la voirie frappe un champ mat ; les doigts n'éclaircissent que ce qui dépasse, les points et la flèche
    peau('Bossage', [xc-14.6, xc-14.0, xc-13.6, xc+7.4, xc+14.0, xc+14.6], lambda x, t: RB-.25 if abs(x-xc) > 14.2 else RB,
         lambda x, t: 'bronze' if (xc-13.6 < x < xc+7.4 and 0 < t < 90) else ('laiton' if -5 < t < 150 else 'laiton_mat'), 12)
    for s in (-1, 1):
        peau('Frette_bossage', [xc+s*15.4-1., xc+s*15.4+1.], lambda x, t: 2.95, lambda x, t: 'bronze', 10)
        vis(Q(xc+s*15.4, -54, 2.75), Q(0, -54, 1)-Q(0, 0, 0), .45, 'acier', 'carree', False)
    L = Lot('Grille_rue')
    for i, c in enumerate('CHANDELIERS'):
        x = xc-12.4+i*1.82
        for q in G8[c]:
            q = int(q)-1; bosse_point(L, x+(q//4-.5)*.82, 82-25*(q % 4), 'laiton')
    relief(L, [(xc-13.4, -12), (xc+6.8, -12), (xc+6.8, -6), (xc-13.4, -6)], 'bronze', .18)          # filet qui donne la hauteur
    fleche(L, xc+10.6, 1, 'laiton')
    if refrappe:                                                   # le poste a déménagé : l'ancienne flèche barrée au burin
        relief(L, [(xc+7.2, 92), (xc+12.8, 92), (xc+12.8, 134), (xc+7.2, 134)], 'fer_noir', .06)
        relief(L, [(xc+10.4, 98), (xc+8.0, 113), (xc+10.4, 128)], 'laiton_mat', .2)
        relief(L, [(xc+7.6, 92), (xc+8.5, 92), (xc+12.6, 134), (xc+11.7, 134)], 'acier', .34)
    L.fin()
    ancre('interaction', Q(xc, 45, RB+.4), (0, -1, 0), action='lire_code', rue='CHANDELIERS', vers_poste=(1, 0, 0))
bossage(-102, False); bossage(98, True)

# ---------------------------------------------------------------- potelets de fer scellés tous les 1 600
def potelet(x, penche, manque, mat_collier):
    bas = V3((x, 0, 0)); haut = V3((x+penche, 0, 92.6))
    # dé de pierre affleurant, coulure de plomb, platine à vis carrées
    tour('De_scellement', [(0, 0), (10.6, 0), (9.6, 2.4), (8.2, 3.0), (0, 3.0)], repere(bas, UZ), 'pierre', 8)
    boite('Platine', (x, 0, 3.5), (11.5, 9.0, 1.2), 'fonte', .3)
    for i, (sx, sy) in enumerate(((-1, -1), (1, -1), (1, 1), (-1, 1))):
        p = (x+sx*4.3, sy*3.1, 4.1)
        if i == manque: tour('Trou_platine', [(0, 0), (.6, 0), (0, .08)], repere(p, UZ), 'trou', 6)
        else: vis(p, UZ, .65, 'acier', 'carree', False)
    tour('Collet', [(4.2, 3.7), (3.6, 5.2), (2.5, 8.4), (1.5, 8.4)], repere(bas, UZ), 'fonte', 10)
    p1 = bas.lerp(haut, .08); barre('Potelet', bas+UZ*3.2, haut, 2.1, 'fer_noir', .1, 8)
    tour('Bague', [(1.9, -1.2), (2.8, -.8), (2.8, .8), (1.9, 1.2)], repere(bas.lerp(haut, .62), haut-bas), 'fer_noir', 8)
    # fourche forgée et chapeau de collier qui pince le tube
    boite('Selle', (haut.x, 0, 93.9), (6.4, 3.2, 3.8), 'fer_noir', .5)
    for s in (-1, 1): tuyau('Contrefiche', [V3((bas.lerp(haut, .86).x, 0, 79.5)), V3((haut.x+s*5.5, 0, 90)), V3((haut.x+s*11, 0, ZA-1.7))], .75, 'fer_noir', False, n=5)
    r = 2.3 if mat_collier == 'laiton' else 2.0
    for dx in (0,):
        T = [-90+45*i for i in range(9)]
        V = [Q(haut.x+w, t, rr) for t in T for w, rr in ((-1.6, r-.45), (-1.6, r+.3), (1.6, r+.3), (1.6, r-.45))]
        F = [(i*4+j, i*4+(j+1) % 4, i*4+4+(j+1) % 4, i*4+4+j) for i in range(8) for j in range(4)]+[(3, 2, 1, 0), (32, 33, 34, 35)]
        maillage('Collier', V, F, 'fer_noir', lisse=35.)
    for s in (-1, 1): vis((haut.x, s*1.6, 93.7), (0, s, 0), .55, 'acier', 'carree', False)
potelet(-160, 0., -1, 'laiton'); potelet(0, -.3, 2, 'fer'); potelet(160, .5, -1, 'laiton')
# une équerre rapportée et boulonnée : le potelet de droite a été fauché par une roue puis redressé
boite('Eclisse', (160.2, -2.0, 33), (3.0, .9, 17), 'tole_rouillee', .2, Mx=Matrix.Translation((0, 0, 0)))
for z in (27, 39): vis((160.2, -2.45, z), -UY, .6, 'acier' if z < 30 else 'laiton_mat', 'carree', False)

# ---------------------------------------------------------------- plaque de voirie du tronçon
boite('Patte_plaque', (-160, -1.9, 66), (3.0, 1.4, 7.0), 'fer_noir', .2)
plaque_id((-160, -2.62, 66), -UY, [('TRONCON 0312', 1.9), ('MANQUE : LA RUE PAIE', 1.25)], 18, 6.4)

# ---------------------------------------------------------------- le maillet des voisins, pendu à son crochet
XM = 160.45
tuyau('Crochet', [V3((XM, -1.2, 82)), V3((XM, -5.2, 82)), V3((XM, -5.6, 84.4))], .55, 'fer_noir', False, n=5)
boite('Pied_crochet', (XM, -1.9, 82), (3.2, 1.2, 4.4), 'fer_noir', .25); vis((XM, -2.5, 80.8), -UY, .45, 'acier', 'carree', False)
def maillon(c, plan):
    u = UX if plan == 0 else UY
    return tuyau('Maillon', [V3(c)+u*(.95*math.cos(t))+UZ*(1.55*math.sin(t)) for t in np.linspace(0, 2*math.pi, 7)], .28, 'acier', False, n=4, bouts=False)
ch = [maillon((XM, -5.2, 80.6-2.45*i), i % 2) for i in range(4)]
m = [barre('Manche', (XM, -5.2, 72), (XM, -5.2, 49), .95, 'fer_noir', .2, 8),
     tour('Oeil', [(.9, -.5), (1.8, -.4), (1.8, .4), (.9, .5)], repere((XM, -5.2, 72.3), UY), 'acier', 8),
     tour('Poignee_usee', [(.95, 0), (1.35, 1), (1.15, 5), (1.35, 9), (.95, 10)], repere((XM, -5.2, 60), UZ), 'acier_poli', 8),
     tour('Tete', [(0, -6.2), (2.6, -6), (3.3, -4.2), (2.9, -3.4), (2.9, 3.4), (3.3, 4.2), (2.4, 6), (0, 6.2)], repere((XM, -5.2, 47), UX), 'bronze', 8),
     tour('Mate', [(0, 0), (2.3, 0), (1.6, .5), (0, .6)], repere((XM+6.0, -5.2, 47), UX), 'laiton', 8)]
anime(ch+m, Matrix(), (XM, -5.2, 82), (0, 1, 0), 'bat', .45, amp=.045, nom='maillet')

# ---------------------------------------------------------------- jeu
ancre('interaction', (XM, -6, 60), (0, -1, 0), action='frapper_code')
ancre('poignee', Q(143, 70, R), (0, -1, 0))
for i, x in enumerate((-240, -80, 80, 240)):
    lia = ','.join(f'mc{j}' for j in (i-1, i+1) if 0 <= j < 4)
    ancre('chemin', (x, -40, 0), (1, 0, 0), id=f'mc{i}', liens=lia)
boite_col((0, 0, 50), (480, 5, 100))
exporter(dict(titre='Main courante de brume', resume='Tube de laiton à bossages en Grille : on suit la rue du doigt quand on ne la voit plus, et le fer remplace ce qu\'on a volé.',
              fiche='docs/ville/architecture/mobilier-urbain.md'), taille=(480, 0, 101))
