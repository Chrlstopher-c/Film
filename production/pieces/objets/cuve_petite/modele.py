"""Cuve de 1,5 kg : le petit accumulateur plombé que veut Soixante-Deux, en rayon au magasin des pièces (180 th).
Énergie : la vapeur vendue au poste, entrée par la bouche à baïonnette du fond bas. Transformation : détente de l'eau
surchauffée (1 kg). Mouvement : la vapeur part par le col de prise coudé vers le détendeur. Chaleur perdue : la tôle nue,
et le souffle de la soupape par sa cheminée de cuivre. Entretien : robinet de vidange à clé carrée de 9, coutures matées,
rivet remplacé poinçonné, soupape tarée sous plomb."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
demarrer('cuve_petite', 'objet')
rad = math.radians
def pol(a, r, z): return V3((r*math.cos(rad(a)), r*math.sin(rad(a)), z))
def dr(a): return V3((math.cos(rad(a)), math.sin(rad(a)), 0))

def tetes(P, N, r, mat='acier'):
    "têtes de rivets bombées, allégées (cinq pans, une seule pièce par couronne)"
    V = []; F = []
    for p, n in zip(P, N):
        p = V3(p); n = V3(n).normalized(); u = n.orthogonal().normalized(); w = n.cross(u); b = len(V)
        for rr, h in ((r, -.03), (r*.72, r*.62)):
            V += [p+u*(rr*math.cos(k*math.pi*.4))+w*(rr*math.sin(k*math.pi*.4))+n*h for k in range(5)]
        V.append(p+n*r*.9)
        for k in range(5):
            j = (k+1)%5; F += [(b+k, b+j, b+5+j, b+5+k), (b+5+k, b+5+j, b+10)]
    maillage('Rivets', np.array(V), F, mat, lisse=50)

def pave(nom, c, d, mat):
    "petit carré à vives arêtes (écrous, carrés de manœuvre) : douze triangles"
    V = [V3(c)+V3((i*d[0]/2, j*d[1]/2, k*d[2]/2)) for i in (-1, 1) for j in (-1, 1) for k in (-1, 1)]
    maillage(nom, np.array(V), [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)], mat, lisse=30)

def feuille(nom, a0, a1, z0, z1, R, mat, ep=.1, n=6, bord=None):
    "tôle cintrée sur la virole ; bord(t) : décalage du bas pour une découpe irrégulière"
    V = []; F = []
    for i in range(n+1):
        a = a0+(a1-a0)*i/n; zb = z0+(bord(i/n) if bord else 0)
        for r, z in ((R-.05, zb), (R+ep, zb), (R+ep, z1), (R-.05, z1)): V.append(pol(a, r, z))
    for i in range(n):
        b = 4*i
        for k in range(4): F.append((b+k, b+4+k, b+4+(k+1)%4, b+(k+1)%4))
    F.append((0, 1, 2, 3)); F.append((4*n+3, 4*n+2, 4*n+1, 4*n))
    maillage(nom, np.array(V), F, mat, lisse=40)

Z = tour
I = repere((0, 0, 0), UZ)
# ---------------- virole d'acier et deux fonds de cuivre emboutis, emboîtés par-dessus
RV = 4.85
tour('Virole', [(4.6, 5.0), (RV, 5.1), (RV, 16.5), (4.6, 16.6)], I, 'acier', 18)
tour('Fond_haut', [(4.8, 15.4), (5.08, 15.45), (5.08, 16.65), (4.95, 16.95), (4.4, 17.75), (2.6, 18.5), (0, 18.75)], I, 'cuivre', 18)
tour('Fond_bas', [(0, 3.15), (2.6, 3.4), (4.4, 4.15), (4.95, 4.9), (5.08, 5.25), (5.08, 6.2), (4.8, 6.25)], I, 'cuivre', 18)

# rivets des deux couronnes (Ø 3, pas 9 mm) ; une tête a été refaite, plus claire, et poinçonnée
def couronne(z, neuf=None):
    P = []; N = []
    for k in range(18):
        a = k*360/18+4
        if k == neuf: tetes([pol(a, 5.06, z)], [dr(a)], .26, 'acier_poli'); continue
        P.append(pol(a, 5.06, z)); N.append(dr(a))
    tetes(P, N, .2, 'acier')
couronne(15.95); couronne(5.7, neuf=13)
a9 = 13*360/18+4
boite('Poincon', pol(a9+9, RV+.02, 6.7), (.12, .5, .5), 'laiton', 0, Mx=None)

# couture longitudinale : recouvrement, deux rangs en quinconce, lèvre matée
feuille('Recouvrement', -68, -48, 6.2, 15.45, RV, 'acier', .14, 4)
P = []; N = []
for r, (a, z0) in enumerate(((-63, 6.6), (-53, 7.05))):
    for k in range(5): P.append(pol(a, RV+.13, z0+k*1.95)); N.append(dr(a))
tetes(P, N, .2, 'fer_noir')
tuyau('Matage', [pol(-48, RV+.1, 6.2), pol(-48, RV+.1, 15.45)], .09, 'cuivre', lisse=False, n=5)
# coulures de calcaire sous la couture et sous un rivet du fond haut
for a, z, L, w in ((-63, 8.3, 1.9, 1.6), (-53, 11.4, 2.6, 1.3), (-112, 15.3, 3.1, 2.0), (58, 15.3, 2.4, 1.7)):
    R = RV+(.19 if -68 < a < -48 else .04)
    # dépôt en nappe qui descend en deux langues inégales
    P = [(-1.5, 0), (1.5, 0), (.9, .35), (.55, .3), (.3, 1.0), (.05, .45), (-.35, .4), (-.6, .72), (-.9, .2)]
    maillage('Calcaire', np.array([pol(a+w*u, R, z-L*v) for u, v in P]), [tuple(range(len(P)-1, -1, -1))], 'cendre')

# rustine de cuivre vissée sur une piqûre, de travers
feuille('Rustine', -134, -108, 7.0, 9.6, RV, 'cuivre', .16, 5, bord=lambda t: .35*t)
RU = ((-131, 7.45), (-111, 7.75), (-131, 9.2), (-111, 9.2))
tetes([pol(a, RV+.15, z) for a, z in RU], [dr(a) for a, z in RU], .24, 'laiton')

# ---------------- deux sangles d'acier à vis de serrage, et les deux tirants qui la visseront dans le dos
for z in (7.0, 14.2):
    tour('Sangle', [(RV-.05, z-.42), (RV+.2, z-.38), (RV+.2, z+.38), (RV-.05, z+.42)], I, 'fer_noir', 16) if z > 10 else \
        tour('Sangle', [(RV-.05, z-.42), (5.14, z-.38), (5.14, z+.38), (RV-.05, z+.42)], I, 'fer_noir', 16)
    for s in (-1, 1):   # mâchoires de serrage au dos
        pave('Machoire', pol(90+s*7, 5.25, z), (.4, .75, .84), 'fer_noir')
    barre('Boulon', pol(90+10, 5.3, z), pol(90-10, 5.3, z), .16, 'acier_poli', n=4)
    for s in (-1, 1): pave('Ecrou', pol(90+s*10, 5.3, z), (.22, .46, .46), 'acier')
for s in (-1, 1):
    x = s*5.24
    Fm = base3((x, -.1 if s > 0 else .2, 7.0), UZ, (s, 0, 0))
    plaque('Tirant', [capsule(7.2, .72, .72), cercle(0, 0, .25, 8), cercle(7.2, 0, .25, 8), rectangle(4.2, .42, .2, 3.6, 0)], .26, Fm, 'acier', .05)
    for z in (7.0, 14.2): tetes([Fm@V3((z-7.0, 0, .12))], [(s, 0, 0)], .42, 'acier_poli' if (z > 10) == (s > 0) else 'bronze')
    # œil libre qui dépasse en bas, où le second boulon prendra la cage
    plaque('Oeil_tirant', [capsule(1.5, .5, .62), cercle(1.5, 0, .28, 8)], .26, base3((x, Fm.translation.y, 6.8), -UZ, (s, 0, 0)), 'acier', .05)

# ---------------- jupe de pose : cercle et trois pattes, pour protéger la robinetterie en rayon
tour('Cercle_pied', [(4.65, 0), (5.3, 0), (5.3, .55), (5.05, .7), (4.65, .6)], I, 'fer_noir', 16)
for a in (30, 150, 270):
    Fp = base3(pol(a, 5.0, 0), UZ.cross(dr(a)), dr(a))
    plaque('Patte', [[(-1.25, .4), (1.25, .4), (.7, 2.2), (.8, 5.3), (-.8, 5.3), (-.7, 2.2)], cercle(0, 2.3, .34, 8)], .28, base3(pol(a, 5.07, 0), UZ.cross(dr(a)), UZ) @ Matrix.Identity(4) if False else Matrix.Translation(pol(a, 5.07, 0)) @ Matrix.Rotation(rad(a+90), 4, 'Z') @ Matrix.Rotation(rad(90), 4, 'X'), 'fer_noir', .06)
    tetes([pol(a, 5.2, 4.9)], [dr(a)], .34, 'bronze')

# ---------------- bouche d'injection à baïonnette, tournée vers l'arrière (crépine au fond de la cuve)
tour('Bride_bas', [(0, 2.75), (1.25, 2.75), (1.25, 3.3), (.9, 3.45)], I, 'bronze', 14)

tuyau('Coude_injection', coudes([V3((0, 0, 2.9)), V3((0, 0, 1.75)), V3((0, 4.3, 1.75))], .9), .68, 'cuivre', lisse=False, n=10)
B = repere((0, 4.2, 1.75), UY)
tour('Bouche', [(.6, 0), (1.05, .05), (1.05, .5), (.9, .6), (.9, 1.25), (1.02, 1.35), (.98, 1.5), (.68, 1.5), (.62, .9)], B, 'bronze', 10)
tour('Levres', [(.68, 1.46), (.82, 1.55), (.97, 1.46)], B, 'acier_poli', 10)
tour('Tartre', [(.9, .6), (1.04, .65), (.9, .8)], B, 'cendre', 12)
tour('Trou_bouche', [(0, 1.1), (.64, 1.12)], B, 'trou', 12)
for s in (-1, 1): barre('Ergot', (s*.85, 5.15, 1.75), (s*1.35, 5.15, 1.75), .22, 'acier_poli', n=4)

# robinet de vidange : boisseau, carré de 9 poli par la clé, bec coudé vers l'arrière
tuyau('Piquage_vidange', coudes([V3((-2.4, 0, 3.5)), V3((-2.4, 0, 1.9)), V3((-2.4, -1.2, 1.9))], .5), .38, 'cuivre', lisse=False, n=8)
tour('Boisseau', [(0, -.75), (.62, -.7), (.72, .65), (.45, .75), (.45, 1.0), (0, 1.0)], repere((-2.4, -1.5, 1.9), -UY), 'bronze', 10)
pave('Carre_9', (-2.4, -2.52, 1.9), (.55, .55, .55), 'acier_poli')
tuyau('Bec', [V3((-2.6, -1.5, 1.9)), V3((-3.6, -1.3, 1.7)), V3((-3.9, -.2, 1.3)), V3((-3.8, 1.2, 1.0))], .3, 'bronze', lisse=False, n=7)

# ---------------- soupape sur le fond haut : bride carrée, siège, ressort visible, étrier, vis de tarage
boite('Bride_soupape', (0, 0, 18.85), (2.7, 2.7, .42), 'bronze', .12)
tetes([(sx*1.0, sy*1.0, 19.05) for sx in (-1, 1) for sy in (-1, 1)], [UZ]*4, .24, 'acier')
tour('Corps_soupape', [(1.05, 19.0), (1.05, 19.5), (.8, 19.65), (.8, 20.25), (1.0, 20.35), (1.0, 20.6), (0, 20.75)], I, 'bronze', 10)
barre('Tige', (0, 0, 20.6), (0, 0, 23.6), .2, 'acier_poli', n=8)
for z in (20.85, 22.45): tour('Coupelle', [(.2, z-.13), (.8, z-.1), (.8, z+.1), (.2, z+.13)], I, 'laiton', 8)
tuyau('Ressort', [V3((.62*math.cos(t), .62*math.sin(t), 20.95+t/(2*math.pi*4)*1.4)) for t in np.linspace(0, 2*math.pi*4, 29)], .15, 'acier_poli', lisse=False, n=3)
for s in (-1, 1): barre('Montant', (s*1.05, 0, 19.0), (s*1.05, 0, 23.0), .22, 'bronze', n=4)
boite('Traverse', (0, 0, 23.05), (2.7, .75, .45), 'bronze', .12)
pave('Contre_ecrou', (0, 0, 23.4), (.75, .75, .28), 'laiton')
pave('Vis_tarage', (0, 0, 23.76), (.46, .46, .48), 'acier')
# cheminée d'échappement de cuivre
tuyau('Cheminee_souffle', coudes([V3((.7, .2, 19.9)), V3((2.6, .8, 19.9)), V3((2.6, .8, 22.3))], .7), .42, 'cuivre', lisse=False, n=7)
tour('Pavillon', [(.4, -.1), (.68, .45), (.58, .5), (.36, .1)], repere((2.6, .8, 22.0), UZ), 'cuivre', 12)
tour('Noir_cheminee', [(0, .25), (.45, .27)], repere((2.6, .8, 22.0), UZ), 'trou', 10)

# plomb scellé : fil passé dans la vis de tarage et le montant, pastille écrasée et frappée
tuyau('Fil_plomb', [V3((0, -.25, 23.75)), V3((-.8, -.6, 23.2)), V3((-1.2, -.35, 22.3)), V3((-1.75, -1.0, 21.3))], .055, 'acier_poli', lisse=False, n=3)
tuyau('Fil_plomb', [V3((.1, -.28, 23.7)), V3((-.95, -.45, 22.9)), V3((-1.45, -.2, 22.1)), V3((-1.9, -1.0, 21.2))], .055, 'acier_poli', lisse=False, n=3)
Pl = repere((-1.9, -1.1, 20.75), (-.25, -1, .15))
tour('Plomb', [(0, -.22), (.6, -.21), (.68, 0), (.58, .22), (.36, .16), (0, .18)], Pl, 'zinc', 9)
texte('F', Pl@Matrix.Translation((0, 0, .185)), .55, 'encre')

# col de prise coudé, bouchonné : il ira au détendeur
tour('Bride_col', [(.95, 0), (.95, .3), (.6, .45)], repere((0, 2.9, 18.2), (0, .3, 1)), 'laiton', 14)
tuyau('Col_prise', coudes([V3((0, 2.85, 18.3)), V3((0, 3.25, 20.1)), V3((0, 5.0, 19.6)), V3((0, 5.0, 17.3))], .8), .45, 'cuivre', lisse=False, n=9)
pave('Bouchon', (0, 5.0, 17.15), (1.15, 1.15, .6), 'laiton')
pave('Carre_bouchon', (0, 5.0, 16.72), (.55, .55, .35), 'laiton_mat')
tour('Halo_tartre', [(.9, -.02), (1.4, -.08)], repere((0, 2.9, 18.26), (0, .3, 1)), 'porcelaine', 10)
# prise du manomètre, sa vanne et son bouchon (l'aiguille sera sur la poitrine)
a = -35; p0 = pol(a, 3.9, 17.75); d = (dr(a)*.55+UZ*.83).normalized()
barre('Piquage_mano', p0, p0+d*1.7, .34, 'laiton', n=8)
barre('Tige_vanne', p0+d*1.0, p0+d*1.0+dr(a+90)*.9, .14, 'acier_poli', n=6)
pave('Clef_vanne', p0+d*1.0+dr(a+90)*.95, (.5, .5, .5), 'peinture_rouge')
pave('Bouchon_mano', p0+d*1.85, (.6, .6, .35), 'laiton_mat')

# ---------------- plaque d'épreuve rivetée sur son assise, et les trous de l'ancienne plaque
boite('Assise', (0, -4.72, 10.5), (4.3, .5, 2.5), 'acier', .15)
plaque_id((0, -5.02, 10.5), -UY, [('CUVE 1 KG', .62), ('ÉPR. 25 BAR', .46)], 4.1, 2.3, 'laiton')
for x in (-1.6, 1.3): tetes([V3((x, -math.sqrt(RV*RV-x*x)+.09, 12.4))], [V3((x, -math.sqrt(RV*RV-x*x), 0))], .22, 'bronze')

# ---------------- étiquette de magasin : fer-blanc peint, pendue au fil, 180 th
tuyau('Fil_etiquette', [V3((.4, -.8, 19.3)), V3((.55, -3.6, 18.75)), V3((.6, -5.25, 17.2)), V3((.55, -5.75, 16.2)), V3((.75, -5.68, 15.65))], .08, 'fer_noir', lisse=False, n=3)
n = V3((-.06, -1, .06)).normalized(); x = V3((1, -.06, .13)).normalized()
E = base3((.75, -5.6, 14.0), x, n)
plaque('Etiquette', [[(-2.6, -1.7), (2.6, -1.7), (2.6, .9), (1.6, 1.85), (-1.6, 1.85), (-2.6, .9)], cercle(0, 1.3, .22, 8)], .16, E, 'peinture_creme', .03)
tour('Oeillet', [(.22, .05), (.4, .14), (.5, .08)], E@Matrix.Translation((0, 1.3, 0)), 'laiton', 10)
texte('180', E@Matrix.Translation((-.35, -.3, .09)), 2.15, 'encre')
texte('TH', E@Matrix.Translation((1.95, -1.15, .09)), .7, 'encre_rouge')
boite('Trait', (0, 0, 0), (3.9, .12, .04), 'encre_rouge', 0, Mx=E@Matrix.Translation((-.25, -1.38, .09)))

ancre('interaction', (0, -5.8, 14), (0, -1, 0), action='acheter')
ancre('poignee', (0, 0, 15), (0, -1, 0))
ancre('prise_vapeur', (0, 5.7, 1.75), (0, 1, 0))
for o in bpy.data.objects:
    if o.type == 'FONT': o.data.resolution_u = 1
exporter(dict(titre='Cuve de 1,5 kg', resume='petit accumulateur plombé, cuivre et acier, soupape tarée, étiquette 180 th', fiche='docs/societe/personnages/la-petite-coulee.md', prix_th=180), taille=(11, 0, 24))
