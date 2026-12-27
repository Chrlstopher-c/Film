"""Le Guichet de la Fonderie et l'étude des Huissiers : 24 x 19,8 x 21,6 m, angle sud-ouest du carrefour (VIL-QTM ; VIL-INT-ETUD ; SOC-FOND-SYMB ; SOC-ECO-LIV).
Façade sur la rue des Chandeliers (-Y), chaussée lourde à -X, venelle à +X, rue des Cornues derrière (+Y).
Six corps : A tour du compteur, B salle au Moule fermé, C salle de la machine, D1 et D2 bureaux des Comptes, E étude, F cour à charbon.
Vapeur : Veine de la chaussée -> machine à volant (C) -> colonne d'échappement (D1). Effort : volant -> courroie -> poulie d'angle -> trains de la tour -> tambours.
Fumée : chaudière du calorifère sous la salle -> les quatre évents du Moule. Papier de cuivre : tubes à cartouches de la rue vers l'étude, de l'étude vers les cinq guichets.
Seules la façade et la chaussée sont en brique crème, lavées à chaque clôture ; la venelle et l'arrière gardent leur suie : personne n'y paie."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from archi import *; from machines import *; from export import exporter
import archi, machines as mc
demarrer('guichet', 'batiment')
_mur = mur
def mur(*a, **k): return _mur(*a, **{'pas': 420., **k})        # grandes mailles : le budget va aux organes
CREME, SALE, PI = 'brique_vernissee', 'brique', 'pierre'
XA, XB, YT = -1200., -756., 460.          # tour
XE, XF, YE = 756., 1200., 1212.           # étude
YC, YD, XD = 1512., 1980., 120.           # comptes : façade avant, arrière, coupure D1 / D2
HA, HC, HB, H1, H2, HE = 1640., 600., 905., 1110., 1480., 1010.
W = .27                                   # tours/s des arbres menés par le volant : 0,45 x 12 / 20

def cote(d, plan, a, b):
    """mur regardant d (av ar g d) dans le plan donné, de a à b : repère, longueur, et passage d'une cote du monde à x local"""
    c = (a+b)/2; p, n, s = dict(av=((c, plan, 0), (0,-1,0), 1), ar=((c, plan, 0), (0,1,0), -1), d=((plan, c, 0), (1,0,0), 1), g=((plan, c, 0), (-1,0,0), -1))[d]
    return pan(p, n), b-a, (lambda u: s*(u-c))
def pose(d, plan, a, b, z0, z1, B=(), mat=SALE, g=0, allumee=.4, usure=.1, barreaux=False, **k):
    """mur complet : B = [(cote, z, l, h, genre)] ; pose les croisées des baies qui ne sont pas des passages"""
    M, l, f = cote(d, plan, a, b); bs = [q if isinstance(q, dict) else baie(f(q[0]), *q[1:5], **(q[5] if len(q) > 5 else {})) for q in B]; mur(M, l, z1-z0, bs, mat, z=z0, **{'detail': 0, **k})
    for i, q in enumerate(bs):
        if q['passe'] or q.get('nu') or q.get('sans'): continue
        if q['genre'] == 'rond': oeil_de_boeuf(M, q, g+i, allumee); continue
        if q.get('muree'): fenetre_muree(M, q, graine=g+i); continue
        v = q.get('verre'); n = (max(1, round(q['l']/42)), max(1, round((q['h']-q['f']*(q['f'] > 25))/58))) if v else (2 if q['l'] < 100 else 3, max(1, round((q['h']-q['f']*(q['f'] > 25))/(55 if mat == CREME else 170))))
        fenetre(M, q, n, graine=g+i*3, allumee=allumee, usure=0 if v else usure, detail=0, fond=not v)
        if barreaux: L = Lot('Barreaux', M); [L.boite(u-1.2, u+1.2, 4, 6.4, q['z']-1, archi._haut(q, u)+1, 'fer_noir', '-z+z') for u in np.arange(q['x']-q['l']/2+9, q['x']+q['l']/2-4, 14)]; [L.boite(q['x']-q['l']/2-1, q['x']+q['l']/2+1, 3, 7.4, q['z']+q['h']*t-2, q['z']+q['h']*t+2, 'fer_noir') for t in (.25, .7)]; L.fin()
    return M, l, f, bs
def bossage(M, segs, z0, z1, n, ep=3.2, mat=PI):
    """assises de pierre à refends sur les trumeaux segs [(x0, x1)]"""
    L = Lot('Bossage', M); h = (z1-z0)/n
    for a, b in segs:
        for i in range(n):
            k = max(1, round((b-a)/95)); X = np.linspace(a, b, k+1); X = X if i % 2 or k == 1 else np.r_[a, X[1:-1]+22, b]
            for u, v in zip(X, X[1:]): L.bosse(u+.9, v-.9, z0+i*h+.9, z0+(i+1)*h-.9, ep, mat, 1.6)
    L.fin()
def chiffre(c, Q, h, mat):
    o = texte(c, Q, h, mat, 0.); o.name = 'Chiffre'; o.data.resolution_u = 1; o.data.fill_mode = 'FRONT'; return o
def tambours(M, x, y, z, txt, r, l, w, fond='email_blanc', encre='encre', pas=None, pivots=None, tous=2):
    """compteur : tambours d'émail sur un axe parallèle à x, l'unité à droite ; w en tours/s (négatif : le compte monte). Un blanc dans txt écarte deux tranches. Rend la demi-largeur"""
    p = pas or l+5; X = []; u = 0
    for c in txt: X.append((c, u+(p*.3 if c == ' ' else p)/2)); u += p*.3 if c == ' ' else p
    k = 0; A = Lot('Axe_tambours', M); A.cyl((x-u/2-36, y, z), (x+u/2+36, y, z), r*.13, 'acier_poli', 8); A.fin()
    for c, v in reversed(X):
        if c == ' ': continue
        q = x-u/2+v; T = Lot('Tambour', M); T.rev([(r*.11, -l/2), (r-1.5, -l/2), (r, -l/2+1.5), (r, l/2-1.5), (r-1.5, l/2), (r*.11, l/2)], (q, y, z), UX, fond, 16, False); T.rev([(r+.5, -l/2-.6), (r+.5, -l/2+1.8), (r-.2, -l/2+1.9)], (q, y, z), UX, 'laiton_mat', 14, False); O = T.fin(); Q = M@base3((q, y, z), UX, -UY)
        for d in (range(10) if k < tous and w else [(int(c)+i) % 10 for i in (-1, 0, 1, 2)]): O.append(chiffre(str(d), Q@R1(math.radians(36*(d-int(c))), 4, 'X')@Matrix.Translation((0, 0, r+.35)), r*.66, encre))
        anime(O, M, (q, y, z), UX, 'tourne', w/10**k, nom='tambour'); k += 1
    return u/2
R1 = Matrix.Rotation
def poulie(L, p, d, r, l=12, mat='fonte'):
    L.rev([(r-2.4, -l/2), (r, -l/2), (r+.8, 0), (r, l/2), (r-2.4, l/2), (r-2.4, -l/2)], p, d, mat, 18, False); mc._rayons(L, p, d, 2, r-1.6, 5, r*.16+2, 2.6, mat); L.rev([(5.5, -l*.6), (5.5, l*.6)], p, d, mat, 9)
def potence(M, x, z, sail, chute):
    """potence de levage : rail, contrefiche, moufle et élingue à la hauteur de la recette"""
    L = Lot('Potence', M); L.boite(x-5, x+5, -sail, 2, z, z+12, 'fer_noir'); L.barreau((x, 0, z-60), (x, -sail+8, z+2), 5, 5, 'fer_noir', UX); L.boite(x-14, x+14, -4, 1, z-74, z+30, 'fonte', '+y'); [L.boulon((x+a, -4, z+b), -UY, 2) for a in (-9, 9) for b in (-66, 22)]
    y = -sail+9; L.rev([(9, -3), (6, 0), (9, 3)], (x, y, z-12), UX, 'laiton_mat', 12); L.boite(x-4, x+4, y-2, y+2, z-24, z+2, 'acier'); [L.cyl((x+s*3, y+s*8, z-12), (x+s*3, y+s*3, z-chute*.4), .7, 'acier', 4) for s in (-1, 1)]; q = z-chute*.4; L.boite(x-6, x+6, y-5, y+5, q-14, q+3, 'peinture_rouge'); L.tube([(x, y, q-13), (x, y, q-24), (x+7, y, q-29), (x+9, y, q-22)], 1.6, 'acier', 5); L.fin()
def dallage(x0, x1, y0, y1, mat=PI, pas=(120, 80), g=0, z=0., col=True):
    L = Lot('Dallage'); r = np.random.default_rng(g+7); n = max(1, round((y1-y0)/pas[1])); h = (y1-y0)/n
    L.boite(x0, x1, y0, y1, z-6, z-1.2, 'bitume', '-z')
    for j in range(n):
        k = max(1, round((x1-x0)/pas[0])); X = np.linspace(x0, x1, k+1); X = np.r_[x0, X[1:-1]+(28 if j % 2 else -28)*(k > 1), x1]
        for a, b in zip(X, X[1:]): t = r.normal(-.15, .15); L.boite(a+.6, b-.6, y0+j*h+.6, y0+(j+1)*h-.6, z-3, z+min(t, 0), (mat, float(r.uniform(.15, .6))), '-z')
    if col: L.col(x0, x1, y0, y1, z-20, z)
    L.fin()

# ============ A. TOUR DU COMPTEUR : loggia de la fontaine, trois étages de tambours, beffroi de clôture
MA, lA, fA = cote('av', 0, XA, XB); MG, lG, fG = cote('g', XA, 0, YT)
bA = baie(fA(-960), 0, 300, 284, 'arc', 24, True); bG = baie(fG(240), 0, 280, 284, 'arc', 24, True)          # la fontaine à huile se tient à (-960, 120)
for M, l, b in ((MA, lA, bA), (MG, lG, bG)):
    mur(M, l, 340, [b], PI, 44, PI, arcs=PI, appui=None); bossage(M, [(-l/2, b['x']-b['l']/2-26), (b['x']+b['l']/2+26, l/2)], 34, 278, 6); soubassement(M, l, 34, 7, PI, [b], onglets='gd'); bandeau(M, l, 326, PI, 'larmier', onglets='gd')
mur(cote('av', 424, XA, XB)[0], lA, 600, [b := baie_porte(-70, 'P3')], PI, 36, PI, appui=None, linteau=PI); porte(cote('av', 424, XA, XB)[0], b, mat='peinture_noire', graine=4, fond=True, detail=1)
MR, lR, fR = cote('d', XB, 0, YT); mur(MR, lR, HA, [baie(fR(170), 0, 124, 250, 'cintre', passe=True), baie(fR(230), 1150, 90, 210, 'cintre'), ], CREME, 36, PI, arcs=PI); fenetre(MR, baie(fR(230), 1150, 90, 210, 'cintre'), (2, 3), graine=2, allumee=1, detail=0)
dallage(XA, XB, 0, 424, PI, (140, 106), 1); L = Lot('Plafond_loggia'); L.boite(XA+40, XB, 40, 430, 322, 330, 'peinture_creme', '+z'); [L.boite(XA+40, XB, y-7, y+7, 304, 323, 'fer_noir', '+z') for y in (150, 280)]; [L.couture((XA+60, y-7.2, 313), (XB-20, y-7.2, 313), 34, 1.5, 'fer_noir', fin=True) for y in (150, 280)]; L.col(XA, XB, 0, YT, 322, 340); L.fin(); lanterne((-960, 150, 306), 30, 110, 8)
# les trois compteurs : baies ouvertes dans la brique, châsse de fonte d'un seul tenant sur dix mètres
RANGS = ((1390., '04 17', 60., 62., 'email_blanc', 'encre', -W*15/60*12/40), (1030., '8412', 58., 66., 'peinture_noire', 'email_blanc', -W*15/60*12/40), (700., '9000', 44., 58., 'peinture_rouge', 'email_blanc', 0.))
B3 = [baie(0, z-r-8, 316, 2*r+16, 'droit', nu=True) for z, _, r, *_ in RANGS]
mur(MA, lA, HA-340, B3, CREME, 36, z=340); chaine_angle(MA, lA, 344, HA, 'd', PI, 44)
L = Lot('Chasse', MA); y0 = -34
L.boite(-160, 160, 60, 64, 560, 1560, 'trou')
for s in (-1, 1):
    a, b = sorted((s*158, s*182)); L.boite(a, b, y0, 2, 586, 1500, 'fonte', '+y'); L.bosse(a+4, b-4, 600, 1486, 2.2, 'fonte', 1.4, y0)
    L.bande([(0, 500), (10, 506), (16, 540), (-y0+4, 580), (-y0+4, 592), (0, 592)], a-3, b+3, 'fonte'); L.rev([(12, 1500), (14, 1506), (9, 1512), (11, 1524), (4, 1540), (1, 1566)], (s*170, y0+14, 0), UZ, 'laiton_mat', 10)
    L.couture((s*170, y0-2.4, 612), (s*170, y0-2.4, 1480), 58, 2., 'laiton', fin=True)
for z, t, r, *_ in RANGS:
    q = r*.62; hz = [(z+q, z+r+22), (z-r-22, z-q)]
    for a, b in hz: L.boite(-160, 160, y0+2, 2, a, b, 'fonte', '+y-x+x')
    L.bande([(-y0-2, z+r+18), (-y0+6, z+r+20), (-y0+9, z+r+30), (0, z+r+44)], -186, 186, 'zinc'); L.bande([(-y0-3, z-q-7), (-y0+3, z-q-7), (-y0+3, z-q), (-y0-3, z-q)], -158, 158, 'laiton'); L.bande([(-y0-3, z+q), (-y0+3, z+q), (-y0+3, z+q+5), (-y0-3, z+q+5)], -158, 158, 'laiton')
for z, t, r, l, fo, en, w in RANGS: tambours(MA, 0, r-34, z, t, r, l, w, fo, en)
for z, t in ((RANGS[0][0]-60-12, 'HEURE'), (RANGS[1][0]-58-12, 'IMPAYÉS'), (RANGS[2][0]-44-12, 'VANNE À')): chiffre(t, MA@Matrix.Translation((0, y0+1.6, z+3))@archi._FA, 19, 'laiton')
for z, *_ , w in RANGS:
    r = _[1]; q = z+r+30
    for s in (-1, 1): L.tube([(s*88, y0, q), (s*88, y0-14, q+10), (s*88, y0-22, q-2)], 1.6, 'fer_noir', 5); L.rev([(3, 9), (9, 3), (15, -5), (14, -5.2), (2, 5)], (s*88, y0-22, q-8), V3((0, -.3, 1)), 'peinture_verte', 12, False); archi._ampoule(L, (s*88, y0-21, q-6), -UZ, 3)
    lampe(MA@V3((0, y0-60, q-14)), 75 if w else 40, portee=6, groupe='signal')
for s in (-1, 1): L.rev([(3.6, 0), (3.6, 3)], (s*96, y0-1, RANGS[2][0]-62), -UY, 'laiton', 8); L.tube([(s*96, y0-4, RANGS[2][0]-62), (s*60, y0-3, RANGS[2][0]-74), (0, y0-3, RANGS[2][0]-76)], .7, 'acier', 4)     # le seuil est plombé : seul un huissier le change
L.rev([(5, 0), (5.4, 1.2), (4.6, 2.4)], (0, y0-2, RANGS[2][0]-78), -UY, 'acier', 10); L.fin()
# face de la chaussée : la courroie monte de la machine et fait tourner deux trains
SX = XA-20; M = Matrix(); zh, zm = RANGS[0][0], RANGS[1][0]; yc = 141.
mur(MG, lG, HA-340, [baie(fG(330), 1180, 74, 250, 'cintre'), baie(fG(330), 760, 74, 200, 'cintre')], CREME, 36, z=340); [fenetre(MG, baie(fG(330), z, 74, h, 'cintre'), (2, n), graine=z, allumee=.8, detail=0) for z, h, n in ((1180, 250, 4), (760, 200, 3))]; chaine_angle(MG, lG, 344, HA, 'g', PI, 44)
G = -UX
for z, r in ((zh, 60.), (zm, 58.)):
    ya = r-34; a = ya; b = a+52; c = b+math.sqrt(75**2-20**2); zc = z+20
    mc._roue_dentee('Roue_tambour', M, (SX, a, z), G, 2., 40, 9, 'laiton_mat', W*15/60*12/40, x=UY); mc._roue_dentee('Pignon_moyen', M, (SX, b, z), G, 2., 12, 11, 'acier', -W*15/60, math.pi+math.pi/12, x=UY)
    mc._roue_dentee('Grande_roue', M, (SX-14, b, z), G, 2., 60, 8, 'laiton', -W*15/60, x=UY); A = math.atan2(zc-z, c-b); mc._roue_dentee('Pignon_courroie', M, (SX-14, c, zc), G, 2., 15, 11, 'bronze', W, math.pi+math.pi/15-A*0, x=V3((0, math.cos(A), math.sin(A))))
    P = Lot('Poulie_train'); poulie(P, (SX-32, c, zc), G, 18); P.cyl((SX-42, c, zc), (XA+30, c, zc), 4, 'acier_poli', 8); anime(P.fin(), M, (SX-32, c, zc), G, 'tourne', W, nom='poulie_train')
    L = Lot('Platine_train'); [L.cyl((XA+20, u, z), (SX-22, u, z), 3.6, 'acier_poli', 8) for u in (a, b)]
    for u, v in ((a, z), (b, z), (c, zc)): L.boite(XA-9, XA+1, u-13, u+13, v-13, v+13, 'fonte', '+x'); L.rev([(9, 0), (9, 5), (6, 7)], (XA-8, u, v), G, 'bronze', 10); [L.boulon((XA-9, u+s*9.5, v+t*9.5), G, 1.5) for s in (-1, 1) for t in (-1, 1)]
    for v in (z-74, z+74): L.boite(SX-31, XA+1, b-7, b+92, v-3, v+3, 'fer_noir', '+x')                                            # berceau du train
    L.boite(SX-31, SX-26, b-5, b+5, z-74, z+74, 'fonte'); L.rev([(8, 0), (8, 5), (4, 7)], (SX-29, b, z), G, 'bronze', 10); L.rev([(2, 0), (3, 1), (3, 5), (.5, 7)], (SX-32, b, z+8), UZ, 'laiton', 6); L.fin(); YCP = c
echelle(MG, fG(222), 345, 1500, crinoline=False); affiche(MA, 0, 452, 'coup_quartier', 190, 'fonte')                                        # l'échelle des trains : on y monte à la clôture, volant arrêté
for z in (548, 960, 1290): bandeau(MG, lG, z, PI, 'plat', [baie(fG(330), 1180, 74, 250, 'cintre'), baie(fG(330), 760, 74, 200, 'cintre')], onglets='g')
P0 = (490., 470.); D = (YCP, zm+20); courroie(M, SX-32, D, 18, P0, 18, 9); courroie(M, SX-32, (YCP, zh+20), 18, D, 18, 7)
# couronnement
for d, pl, a, b in (('av', 0, XA, XB), ('g', XA, 0, YT), ('d', XB, 0, YT), ('ar', YT, XA, XB)): corniche(cote(d, pl, a, b)[0], b-a, HA, 34, 62, PI, 'gd', 170, PI, 'zinc')
pose('ar', YT, XA, XB, 340, HA, [(-978, 1180, 110, 240, 'cintre'), (-1090, 880, 60, 150, 'arc')], CREME, allumee=.9, g=5)
L = Lot('Toit_tour'); L.boite(XA+4, XB-4, 4, YT-4, HA-4, HA+64, 'zinc'); L.fin(); cx, cy = -978., 230.; zb = HA+60
for n in ((0,-1,0), (1,0,0), (0,1,0), (-1,0,0)): MB = pan(V3((cx, cy, 0))+V3(n)*150, n); mur(MB, 300, 190, [baie(0, zb+34, 150, 132, 'cintre', nu=False, sans=True)], CREME, 34, CREME, z=zb, detail=0, col=False); bandeau(MB, 300, zb+178, PI, onglets='gd'); L = Lot('Appui_abat_son', MB); L.boite(-76, 76, 6, 20, zb+34, zb+37, 'zinc'); L.fin()
C = Lot('Cloche'); C.rev([(52, 0), (50, 4), (38, 26), (30, 52), (26, 66), (12, 74), (6, 76)], (cx, cy, zb+48), UZ, 'bronze', 20, False); C.rev([(49, 1), (30, 48), (4, 70)], (cx, cy, zb+48), UZ, 'trou', 14, False); C.boite(cx-150, cx+150, cy-7, cy+7, zb+169, zb+183, 'fer_noir'); C.cyl((cx, cy, zb+120), (cx, cy, zb+172), 6, 'fer_noir', 8); C.fin()
K = Lot('Marteau_cloture'); K.barreau((cx-84, cy, zb+174), (cx-62, cy, zb+66), 5, 4, 'acier', UY); K.rev([(9, -13), (11, -9), (11, 9), (9, 13)], (cx-62, cy, zb+66), UX, 'fonte', 10); anime(K.fin(), Matrix(), (cx-84, cy, zb+176), UY, 'bat', .2, .09, nom='marteau')
# le registre de clôture couronne la tour : quatre tambours de 2,2 m dans deux joues en roue, lisibles de tout le quartier
zr = 2014.; tambours(MA, 0, cy, zr, '0417', 112., 96., -W*15/60*12/40/6, 'email_blanc', 'encre', pas=106, tous=0)
L = Lot('Registre'); 
for s_ in (-1, 1):
    x = cx+s_*232; L.rev([(34, -9), (118, -9), (128, -5), (128, 5), (118, 9), (34, 9)], (x, cy, zr), UX, 'fonte', 20, False); L.rev([(34, 9), (.1, 9)], (x+0, cy, zr), UX, 'fonte', 20, False); L.rev([(34, -9), (.1, -9)], (x, cy, zr), UX, 'fonte', 20, False)
    L.rev([(108, 0), (124, 0), (124, 4), (108, 4)], (x+s_*8, cy, zr), UX*s_, 'laiton_mat', 20, False); L.rev([(30, 0), (30, 12), (18, 18)], (x+s_*9, cy, zr), UX*s_, 'laiton', 10)
    for k in range(6): a = k*math.pi/3; L.barreau((x+s_*10, cy+30*math.cos(a), zr+30*math.sin(a)), (x+s_*10, cy+110*math.cos(a), zr+110*math.sin(a)), 9, 5, 'laiton_mat', UX, False)
    L.barreau((x, cy, zr-120), (cx+s_*140, cy, 1868), 14, 14, 'fer_noir', UY); L.barreau((x, cy-70, zr-104), (cx+s_*146, cy-110, 1880), 8, 8, 'fer_noir', UY); L.barreau((x, cy+70, zr-104), (cx+s_*146, cy+110, 1880), 8, 8, 'fer_noir', UY)
L.boite(cx-245, cx+245, cy-8, cy+8, 1878, 1896, 'fer_noir'); L.boite(cx-232, cx+232, cy+30, cy+42, zr+112, zr+128, 'fonte')
L.add('zinc', [(cx-262, cy-140, zr+112), (cx+262, cy-140, zr+112), (cx+262, cy, zr+142), (cx-262, cy, zr+142), (cx-262, cy+140, zr+112), (cx+262, cy+140, zr+112)], [(0,1,2,3), (3,2,5,4), (3,4,0), (1,5,2)]); L.boite(cx-262, cx+262, cy-142, cy+142, zr+106, zr+113, 'zinc', '+z' if 0 else '')
for q in (-200, 0, 200): L.rev([(8, 0), (10, 6), (3, 10), (2, 24 if q else 30)], (cx+q, cy, zr+140), UZ, 'laiton_mat', 8)
# l'arbre monte des trains de la face chaussée jusqu'à la joue ouest
L.cyl((XA-30, cy, 1460), (XA-30, cy, zr), 6, 'acier_poli', 8); [L.boite(XA-42, XA+2, cy-10, cy+10, z-8, z+8, 'fonte') for z in (1500, 1760)]; L.cyl((XA-30, cy, zr), (cx-232, cy, zr), 6, 'acier_poli', 8); L.rev([(16, -12), (16, 12)], (XA-30, cy, zr), UZ, 'bronze', 10)
L.fin(); lampe((cx, cy-150, zr-90), 110, (1., .72, .36), 7, groupe='signal'); lampe((cx, cy, zb+110), 60, portee=7, groupe='signal')

# les tubes à cartouches sautent le toit : de l'étude à la tour, en trois arches portées par deux pylônes
def arche(y, r, mat, dz):
    P = [(978, y, 1080), (978, y, 1330+dz), (955, y, 1470+dz), (880, y, 1600+dz), (720, y, 1720+dz), (500, y, 1800+dz), (180, y, 1842+dz), (-180, y, 1830+dz), (-460, y, 1760+dz), (-640, y, 1660+dz), (-700, y, 1600+dz), (XB-6, y, 1570+dz)]
    L.tube(P, r, mat, 6)
    for i in (2, 4, 6, 9): a, b = V3(P[i-1]), V3(P[i+1]); d = (b-a).normalized(); L.rev([(r+4, -4), (r+4, 4)], P[i], d, 'fonte', 8, False)
    L.rev([(r+9, 0), (r+9, 8), (r+2, 14)], (XB, y, 1570+dz), UX, 'fonte', 10)
L = Lot('Arches_tubes'); arche(96, 17, 'laiton_mat', 0); arche(150, 13, 'cuivre', -46); arche(204, 15, 'laiton_mat', 14)
for x, zt_ in ((500, 1800), (-460, 1760)):
    z0 = HB+290*(1-abs(x)/756)-30
    for y in (80, 220): L.barreau((x, y, z0), (x, y, zt_+30), 9, 9, 'fer_noir', UY)
    for z in (z0+140, zt_-62, zt_-12): L.boite(x-7, x+7, 76, 224, z-5, z+5, 'fer_noir')
    n = 6; Z = np.linspace(z0+140, zt_-62, n)
    for i, (a, b) in enumerate(zip(Z, Z[1:])): L.barreau((x, 80 if i % 2 else 220, a), (x, 220 if i % 2 else 80, b), 5, 2, 'fer_noir', UX, False)
L.fin(); vapeur((500, 96, 1822), (0, -.2, 1), .5, .1, .8, 'vapeur')

# ============ B. SALLE DES GUICHETS : portique de pierre en retrait, fronton au Moule fermé
MF = pan((0, 0, 0)); LB = XE-XB; ARC = [baie(0, 0, 560, 590, 'cintre', passe=True), baie(-520, 0, 240, 470, 'cintre', passe=True), baie(520, 0, 240, 470, 'cintre', passe=True)]
mur(MF, LB, 640, ARC, PI, 100, PI, arcs=PI, appui=None); soubassement(MF, LB, 58, 8, PI, ARC); bossage(MF, [(-756, -668), (-372, -308), (308, 372), (668, 756)], 60, 300, 5)
AT = [(-610, 742, 92, 116, 'arc'), (-400, 742, 92, 116, 'arc'), (400, 742, 92, 116, 'arc'), (610, 742, 92, 116, 'arc')]
pose('av', 0, XB, XE, 640, 892, AT, CREME, allumee=.7, usure=0, g=11); bandeau(MF, LB, 634, PI, 'larmier')
for s in (-1, 1): corniche(MF, 536, 884, 40, 52, PI, '', 150, PI, 'zinc', x=s*488); [pilastre(MF, s*u, 650, 884, 40, 9, PI, PI, 'cul') for u in (505, 712)]
fronton(MF, 0, LB, 930, 292, 'triangle', CREME, PI)
o = texte('GUICHET', MF@Matrix.Translation((0, -3, 730))@archi._FA, 66, 'laiton_mat', 3.5); o.data.resolution_u = 1; affiche(MF, 0, 654, 'aff_devise', 200, 'fonte')
L = Lot('Cadre_nom', MF); L.boite(-232, 232, -3, 2, 684, 778, 'fonte', '+y'); L.bosse(-226, 226, 689, 773, 3, 'peinture_noire', 1.4, -2.6); L.fin()
# le Moule fermé : deux coquilles, quatre évents droits, un point de braise sous la base
L = Lot('Moule', MF); z0, z1 = 832, 1372
for s in (-1, 1):
    O = [(9, z0), (234, z0), (234, z0+44), (200, z0+70)]+[(58+142*math.cos(t), z1-170+170*math.sin(t)) for t in np.linspace(0, math.pi/2, 8)]+[(9, z1)]; I = [(9+9 if x < 20 else 9+(x-9)*.83, z0+82+(z-z0)*(z1-z0-108)/(z1-z0)) for x, z in O]
    if s < 0: O = [(-x, z) for x, z in reversed(O)]; I = [(-x, z) for x, z in reversed(I)]
    L.prisme(O, 50, 'fonte', archi._ga(0, 0, 14)); L.suit(O, [(34, 0), (47, 2), (47, 15), (34, 17)], 'fonte', ferme=True); L.suit(I, [(34, 0), (43, 2), (43, 9), (34, 11)], 'laiton_mat', ferme=True)
    for z in (940, 1080, 1220): L.boite(*sorted((s*30, s*192)), -44, -35, z-7, z+7, 'fonte', '+y'); L.couture((s*44, -44, z), (s*180, -44, z), 34, 2.6, 'fer_noir', fin=True)
    for z in (930, 1070, 1190): L.rev([(15, -13), (15, 13)], (s*215, -26, z), UZ, 'fer_noir', 10); L.rev([(6, -20), (6, 20), (9, 22)], (s*215, -26, z), UZ, 'laiton', 8); L.boite(*sorted((s*194, s*218)), -40, -14, z-9, z+9, 'fer_noir')
    L.cyl((s*200, -30, 1300), (s*262, -30, 1300), 13, 'fonte', 10); L.rev([(20, 0), (20, 14), (13, 18)], (s*258, -30, 1300), UX*s, 'fer_noir', 10)                              # tourillons de coulée
    L.boite(*sorted((s*20, s*170)), 14, 90, z0, 960, 'fonte', '+y')
for z in (872, 985, 1115, 1250, 1340): L.boite(-34, 34, -56, -35, z-11, z+11, 'fer_noir', '+y'); L.boulon((-22, -56, z), -UY, 4.4, 'laiton'); L.boulon((22, -56, z), -UY, 4.4, 'laiton')                         # brides du joint
L.boite(-8.6, 8.6, -30, 8, z0, z1, ('lueur', .5)); L.bande([(0, 792), (26, 800), (46, 812), (54, 820), (54, 834), (0, 834)], -234, 234, PI)
L.rev([(25, 0), (27, 4), (22, 8), (19, 5)], (0, -50, 822), -UY, 'fonte', 16, False); L.rev([(20, 4), (13, 9), (.1, 11)], (0, -50, 822), -UY, 'braise', 14, False)
for i, x in enumerate((-150, -52, 52, 150)):
    h = (1520, 1545, 1545, 1505)[i]; L.rev([(27, z1-52), (27, z1+10), (20, z1+14), (20, h-26), (24, h-24), (24, h-14), (20, h-12), (20, h), (16, h), (16, h-20)], (x, -18, 0), UZ, 'tole_rouillee' if i == 3 else 'tole', 14, False); L.rev([(16.5, h-12), (.1, h-12)], (x, -18, 0), UZ, 'trou', 10, False); L.rev([(20, z1+70), (22.4, z1+70), (22.4, z1+78), (20, z1+78)], (x, -18, 0), UZ, 'laiton_mat', 14, False)
    if i != 1: vapeur((x, -18, h+4), (0, .1, 1), 1.6, .3, 1.4, 'fumee')
L.barreau((-170, -18, z1+96), (170, -18, z1+96), 5, 5, 'fer_noir'); L.fin(); lampe((0, -86, 806), 110, (1., .36, .1), 7)
# toit de la salle et lanterneau
pB = math.degrees(math.atan2(290, 756))
for d, x in (('g', XB), ('d', XE)): M, l, f = cote(d, x, 24, YC); T, S = pan_zinc(M, l, 756, pB, HB, graine=int(x) % 7, pas=130, col=False, debord=6); d == 'g' and garde_neige(T, l-500, S, 1)
L = Lot('Lanterneau'); y0, y1, zt = 420, 1120, HB+290; L.boite(-86, 86, y0, y1, zt-60, zt+12, 'zinc', '-z')
for s in (-1, 1):
    L.add(('lueur', .4), [(s*80, y0+4, zt+10), (s*80, y1-4, zt+10), (s*80, y1-4, zt+84), (s*80, y0+4, zt+84)], [(0,1,2,3) if s > 0 else (3,2,1,0)]); [L.boite(s*82-3, s*82+3, y-2.5, y+2.5, zt+8, zt+88, 'fer_noir', '-z+z') for y in np.linspace(y0+3, y1-3, 15)]; L.boite(s*82-3.4, s*82+3.4, y0, y1, zt+46, zt+50, 'fer_noir', '-x+x' if 0 else '')
    L.add('zinc', [(s*100, y0-14, zt+80), (s*100, y1+14, zt+80), (0, y1+14, zt+122), (0, y0-14, zt+122)], [(0,1,2,3) if s > 0 else (3,2,1,0)]); L.boite(*sorted((s*96, s*101)), y0-14, y1+14, zt+76, zt+82, 'zinc')
for y, n in ((y0, -1), (y1, 1)): L.add('zinc', [(-84, y, zt+8), (84, y, zt+8), (84, y, zt+84), (0, y, zt+118), (-84, y, zt+84)], [(0,1,2,3,4) if n < 0 else (4,3,2,1,0)])
L.cyl((0, y0-16, zt+122), (0, y1+16, zt+122), 5, 'zinc', 6); L.add(SALE, [(-756, YC-2, HB-10), (756, YC-2, HB-10), (0, YC-2, HB+288)], [(2,1,0)]); L.fin()
# mur du porche, porte grande ouverte, vitrages
MP = pan((0, 240, 0)); bD = baie(0, 0, 240, 440, 'cintre', passe=True); bV = [baie(s*520, 112, 200, 390, 'cintre', verre='verre') for s in (-1, 1)]
mur(MP, LB, 660, [bD]+bV, CREME, 36, CREME, arcs=PI); soubassement(MP, LB, 104, 6, PI, [bD]); [fenetre(MP, b, (4, 5), graine=3, usure=0, detail=0, fond=False) for b in bV]; fenetre(MP, baie(0, 321, 240, 119, 'cintre', verre='verre'), (4, 1), 'laiton_mat', 14, detail=0, fond=False)
L = Lot('Dormant', MP); L.boite(-120, 120, 6, 24, 312, 324, 'fonte'); [L.boite(*sorted((s*110, s*120)), 6, 26, 0, 313, 'fonte', '-z') for s in (-1, 1)]; L.boite(-120, 120, -14, 36, -4, 1, (PI, .1), '-z')
for s in (-1, 1): T = Matrix.Translation((s*110, 14, 0))@R1(math.radians(-s*86), 4, 'Z')@Matrix.Translation((-s*110, -14, 0)); a, b = sorted((s*1, s*110)); archi._vantail(L, a, b, 3, 310, 16, 'peinture_noire', 1, s, T); L.tube([T@V3((s*14, y, z)) for y, z in ((14, 90), (6, 92), (6, 148), (14, 150))], 1.8, 'laiton', 6)
L.fin(); ancre('porte', (0, 240, 0), (0,-1,0), classe='P4', largeur=218, hauteur=310, vers='interieur', etat='ouverte')
mur(cote('g', XE, 0, 240)[0], 240, 640, [], PI, 30); dallage(XB, XE, 0, 240, PI, (188, 120), 3)
L = Lot('Plafond_porche'); L.boite(XB, XE, 96, 244, 622, 632, 'peinture_creme', '+z'); [L.boite(x-8, x+8, 98, 242, 598, 623, 'fonte', '+z') for x in (-640, -400, 400, 640)]; L.fin(); lanterne((-210, 170, 624), 150, 120, 9)

# ============ C. SALLE DE LA MACHINE : volant du compte derrière la grande baie de la chaussée
MC, lC, fC = cote('g', XA, YT, YC); b1 = baie(fC(740), 46, 400, 500, 'cintre', verre='verre'); b2 = baie(fC(1226), 60, 236, 400, 'cintre', verre='verre')
mur(MC, lC, HC, [b1, b2], CREME, 36, 'peinture_creme', arcs=PI); soubassement(MC, lC, 60, 7, PI, [b1]); bandeau(MC, lC, 575, PI, 'larmier'); corniche(MC, lC, HC-4, 34, 50, PI, '', 170, PI, 'zinc')
fenetre(MC, b1, (7, 6), forts=2, w=6, usure=.03, detail=0, fond=False, graine=8); fenetre(MC, b2, (4, 5), forts=2, usure=.05, detail=0, fond=False, graine=9)
MACH = machine_a_volant(MC, fC(740), 0, 158, 135, 118, .45, -1, detail=0); sheds(XA, XB, YT, YC, HC+44, 3, 176, CREME, .8, 5)
L = Lot('Salle_machine'); L.boite(XA+30, XB, YT, YC, -6, -.5, 'plaque_sol', '-z', col=True); L.boite(XA+36, XB, YT, YC, HC-8, HC+46, 'fer_noir', '+z'); [L.boite(XA+36, XB, y-8, y+8, HC-44, HC-8, 'fer_noir', '+z') for y in (700, 980, 1260)]; L.boite(XB-4, XB, YT, YC, 0, 120, 'peinture_verte', '+x-z')
for y in (600, 1000, 1330): L.cyl((-960, y, HC-8), (-960, y, HC-90), 1, 'fer_noir', 5); L.rev([(4, -90), (24, -104), (24, -106), (3, -92)], (-960, y, HC), UZ, 'peinture_verte', 12, False); archi._ampoule(L, (-960, y, HC-94), -UZ, 4); y != 1000 and lampe((-960, y, HC-116), 190, portee=9, groupe='atelier')
L.fin(); xi = XA+190.; A = Lot('Arbre_coin'); poulie(A, (xi, *P0), G, 20); poulie(A, (SX-32, *P0), G, 18); A.cyl((xi+22, *P0), (SX-42, *P0), 4.4, 'acier_poli', 9); anime(A.fin(), Matrix(), (xi, *P0), G, 'tourne', W, nom='arbre_coin')
zv = 158*1.06; Q = Lot('Poulie_volant'); poulie(Q, (xi, 740, zv), G, 12); Q.cyl((xi+14, 740, zv), (XA+150, 740, zv), 5.4, 'acier_poli', 9); anime(Q.fin(), Matrix(), (xi, 740, zv), G, 'tourne', .45, nom='poulie_volant'); courroie(Matrix(), xi, P0, 20, (740, zv), 12, 10)
L = Lot('Chaises_coin'); [L.boite(xi+s*26-3, xi+s*26+3, YT-2, P0[0]+8, P0[1]-10, P0[1]+10, 'fonte') for s in (-1, 1)]; [L.rev([(8, -6), (8, 6)], (xi+s*26, *P0), UX, 'bronze', 9) for s in (-1, 1)]; L.boite(XA-10, XA+1, P0[0]-14, P0[0]+14, P0[1]-14, P0[1]+14, 'fonte', '+x'); L.rev([(10, 0), (10, 6), (6, 8)], (XA-9, *P0), G, 'bronze', 10); L.fin()

# ============ D. BUREAUX DES COMPTES : D1 bas à terrasse, D2 haut à comble et souches
pose('av', YC, XA, XB, 0, H1, [(-1090, 830, 90, 170, 'cintre'), (-870, 830, 90, 170, 'cintre')], SALE, allumee=.6, g=21)
MD, lD, fD, _ = pose('g', XA, YC, YD, 0, H1, [(1850, 120, 90, 180, 'arc'), (1620, 400, 96, 190, 'arc'), (1850, 400, 96, 190, 'arc'), (1620, 740, 96, 210, 'cintre'), (1850, 740, 96, 210, 'cintre')], CREME, allumee=.5, g=31, arcs=PI)
soubassement(MD, lD, 60, 7, PI); [bandeau(MD, lD, z, PI) for z in (330, 680)]; chaine_angle(MD, lD, 60, H1, 'g', PI); corniche(MD, lD, H1, 36, 60, 'brique', 'g', 170, CREME, 'zinc')
MK, lK, fK, _ = pose('ar', YD, XA, XD, 0, H1, [baie_porte(1320/2-270, 'P3')]+[(-1050, 130, 120, 170, 'arc'), (-560, 130, 100, 170, 'arc'), (-300, 130, 100, 170, 'arc')]+[(x, z, 92, h, 'arc') for x in (-1080, -900, -650, -430, -210, 0) for z, h in ((420, 180), (760, 190)) if (x, z) not in ((-900, 760), (-210, 420), (-430, 760), (-650, 420), (0, 760))]+[(-650, 420, 92, 180, 'arc', {'muree': True}), (-430, 760, 92, 190, 'arc', {'muree': True}), (0, 760, 92, 190, 'arc', {'muree': True})], SALE, allumee=.35, usure=.22, g=41)
porte(MK, _[0], mat='peinture_verte', graine=6, detail=1, matricule='C4'); soubassement(MK, lK, 60, 5, PI, _[:1]); bandeau(MK, lK, 360, PI, 'larmier', _[:1]); corniche(MK, lK, H1, 34, 60, 'brique', 'd', 160, SALE, 'zinc', detail=0)
terrasse(XA, XD, YC, YD, H1+36, 0); L = Lot('Garde_neige_D1'); L.fin()
MZ, lZ, fZ, _ = pose('ar', YD, XD, XE, 0, H2, [(x, z, 90, h, 'arc') for x in (200, 440, 660) for z, h in ((130, 160), (430, 190), (780, 190), (1130, 230)) if (x, z) not in ((200, 130), (200, 430), (200, 780), (440, 1130), (660, 430), (440, 780))]+[(440, 1130, 150, 250, 'cintre'), (660, 430, 90, 190, 'arc', {'muree': True}), (440, 780, 90, 190, 'arc', {'muree': True})], SALE, allumee=.35, usure=.2, g=51, arcs=None)
soubassement(MZ, lZ, 60, 5, PI); [bandeau(MZ, lZ, z, PI) for z in (360, 1080)]
pose('d', XE, YE, YD, 0, H2, [(1330, 420, 90, 180, 'arc'), (1870, 420, 80, 180, 'arc'), (1330, 780, 90, 190, 'arc'), (1870, 780, 80, 190, 'arc'), (1870, 1130, 80, 220, 'arc')], SALE, allumee=.3, usure=.25, g=61, arcs=None)
pose('av', YC, XD, XE, 880, H2, [(300, 1210, 100, 200, 'cintre'), (560, 1210, 100, 200, 'cintre')], CREME, allumee=.8, g=71); pose('g', XD, YC, YD, H1, H2, [(1746, 1200, 110, 200, 'cintre')], SALE, allumee=.8, g=81)
mur(cote('ar', YC, XD, XE)[0], XE-XD, 1, [], SALE, z=H2)
for d, pl, a, b in (('av', YC, XD, XE), ('ar', YD, XD, XE), ('g', XD, YC, YD), ('d', XE, YC, YD)): corniche(cote(d, pl, a, b)[0], b-a, H2, 32, 56, 'brique', 'gd', 160, CREME if d == 'av' else SALE, 'zinc', detail=0)
zc = H2+50; pD = 52.; rise = 234*math.tan(math.radians(pD))
for d, y in (('av', YC), ('ar', YD)):
    M, l, f = cote(d, y, XD, XE); pan_zinc(M, l, 234, pD, zc, graine=int(y) % 5, col=False, debord=16, pas=70)
    for u in ((300, 600) if d == 'ar' else (400,)): lucarne(dec(M, 0, 26), f(u), zc+30, 108, 126, 110, allumee=.7, graine=u)
L = Lot('Pignons_D2'); zr = zc+rise; [L.add(SALE, [(x, YC, zc-4), (x, YD, zc-4), (x, (YC+YD)/2, zr-3)], [(2,1,0) if x == XD else (0,1,2)]) for x in (XD, XE)]; L.boite(XD, XE, YC, YD, zc-8, zc-3, 'zinc', '-z'); L.fin()

# ============ E. L'ÉTUDE : maison étroite à pignon à gradins, tubes à cartouches en éventail
ME, lE, fE, bE = pose('av', 0, XE, XF, 0, HE, [(850, 120, 82, 156, 'arc'), (832, 380, 60, 150, 'arc'), (1124, 380, 60, 150, 'arc'), (846, 842, 84, 128, 'cintre'), (978, 842, 84, 140, 'cintre'), (1110, 842, 84, 128, 'cintre')], CREME, allumee=.7, usure=0, g=91, arcs=PI, barreaux=True)
soubassement(ME, lE, 58, 6, PI); bandeau(ME, lE, 318, PI, onglets='d'); bandeau(ME, lE, 806, PI, 'dents'); chaine_angle(ME, lE, 324, HE, 'd', PI); corniche(ME, lE, HE-30, 26, 44, PI, 'd', 130, PI, 'zinc'); fronton(ME, 0, lE, HE+12, 236, 'pas', CREME, PI, 74)
tubes_cartouches(ME, 0, 344, 796, 8, 290, 5.2, graine=2)
MV, lV, fV, _ = pose('d', XF, 0, YE, 0, HE, [(y, 176, 70, 62, 'droit') for y in (500, 690, 1110)]+[(y, z, 84, h, 'arc') for y in (210, 430, 700, 1060) for z, h in ((400, 170), (730, 180)) if (y, z) not in ((430, 730), (700, 400))], SALE, allumee=.3, usure=.3, g=101, barreaux=True, interieur='peinture_creme')
soubassement(MV, lV, 58, 5, PI); bandeau(MV, lV, 318, PI, onglets='g'); fenetre_muree(MV, bm := baie(fV(700), 400, 84, 170, 'arc'), graine=3) if 0 else None
pose('ar', YE, XE, XF, 0, HE, [(1080, 420, 84, 170, 'arc'), (900, 730, 84, 180, 'arc')], SALE, allumee=.4, usure=.3, g=111); mur(cote('g', XE, 0, YE)[0], YE, HE-880, [], SALE, 30, z=880)
pE = math.degrees(math.atan2(165, 222))
for d, x in (('g', XE), ('d', XF)): M, l, f = cote(d, x, 26, YE); pan_zinc(M, l, 222, pE, HE, graine=int(x) % 11, usure=.2, pas=80, col=False, debord=14)
gouttiere(cote('d', XF, 20, YE)[0], YE-20, HE-4, 12, 'cuivre', graine=2); L = Lot('Pignon_etude'); L.add(SALE, [(XE, YE, HE-2), (XF, YE, HE-2), (978, YE, HE+163)], [(2,1,0)]); L.fin()

# ============ F. COUR À CHARBON, sur la venelle
dallage(XE, XF, YE, YD, 'pave', (90, 90), 9); bq = baie_porte(0, 'P3'); MQ, lQ, fQ = cote('d', XF, YE, YD); bq = baie_porte(fQ(1420), 'P3'); mur(MQ, lQ, 330, [bq], SALE, 36, SALE, appui=None); porte(MQ, bq, 'ouverte', 'tole_rouillee', graine=5, fond=False, detail=0); MW, lW, fW = cote('ar', YD, XE, XF); b4 = baie_porte(0, 'P4'); mur(MW, lW, 380, [b4], SALE, 36, SALE, appui=None); porte(MW, b4, 'fermee', 'peinture_verte', graine=7, fond=False, detail=0)
for M, l, z in ((MQ, lQ, 330), (MW, lW, 380)): L = Lot('Chaperon', M); L.bande([(7, z-2), (7, z+5), (-18, z+16), (-43, z+5), (-43, z-2)], -l/2, l/2, PI, bouts=True); L.fin()

# ============ G. RÉSEAUX ET TOITS : vapeur de la Veine au rejet, air des tubes, fumées, eau de pluie
S = Lot('Veine_arrivee'); yv, xv = 512., XA-17.; S.tube(coudes([(xv, yv, -2), (xv, yv, 392), (XA+60, yv, 392)], 16), 10, 'laine_laitier', 10); [S.rev([(10.6, -2), (10.6, 2)], (xv, yv, z), UZ, 'fer_blanc', 10) for z in (60, 200, 270, 340)]
S.rev([(17, 0), (17, 7), (11, 9)], (xv, yv, 0), UZ, 'fonte', 12); mc._vanne(S, (xv, yv, 128), UZ, -UX, 7, 15); mc._manometre(S, (xv-14, yv, 232), -UX, 8); S.cyl((xv, yv, 232), (xv-14, yv, 232), 1.6, 'laiton', 6); S.rev([(17, 0), (17, 4)], (XA-3, yv, 392), -UX, 'fonte', 12)
[S.boite(XA-28, XA+1, yv-12, yv-9, z-3, z+3, 'fer_noir', '+x') for z in (90, 300)]; S.fin(); affiche(MC, fC(494), 172, 'prop_veine', 26, 'fonte')
ad, ec = V3(MACH['admission']), V3(MACH['echappement']); S = Lot('Vapeur_machine'); S.tube(coudes([ad-UZ*6, V3((ad.x, ad.y, 512)), V3((-1120, ad.y, 512)), V3((-1120, yv, 512)), V3((-1120, yv, 392)), V3((XA+20, yv, 392))], 16), 6, 'laine_laitier', 9); S.tube(coudes([ec-UZ*4, V3((ec.x, ec.y, 470)), V3((ec.x, 1505, 470))], 18), 7.5, 'fer_noir', 9); [S.cyl((-1120, y, 512), (-1120, y, HC-8), 1, 'fer_noir', 5) for y in (640, 900)]; S.cyl((ec.x, 1300, 476), (ec.x, 1300, HC-8), 1, 'fer_noir', 5); S.fin()
echappement(MD, fD(1735), 0, H1+250, 15, 34, graine=3, detail=0)
# cinq tubes à cartouches passent de la tour aux Comptes par-dessus les sheds
S = Lot('Tubes_toit'); X5 = [-1005+i*30 for i in range(3)]
for i, x in enumerate(X5):
    S.tube(coudes([(x, YT-6, 930), (x, YT+70, 930), (x, YT+130, 890+(i % 2)*4), (x, YC-120, 890+(i % 2)*4), (x, YC-70, 940), (x, YC+4, 940)], 24), 6, 'laiton_mat' if i != 3 else 'cuivre', 5)
    for y in (YT-1, YC+1): S.rev([(10, -3), (10, 3)], (x, y, 930 if y < 900 else 940), UY, 'fonte', 9)
    [S.rev([(7.8, -1.6), (7.8, 1.6)], (x, y, 890+(i % 2)*4), UY, 'laiton', 8) for y in (700, 1290)]
for y in (YT+350.7, YT+701.3):
    for s in (-1, 1): S.barreau((-976+s*70, y, HC+40), (-976+s*46, y, 884), 6, 6, 'fer_noir', UY)
    S.boite(-1026, -926, y-4, y+4, 874, 882, 'fer_noir'); S.barreau((-1042, y, 700), (-926, y, 872), 4, 1.6, 'fer_noir', UY); S.barreau((-910, y, 700), (-1026, y, 872), 4, 1.6, 'fer_noir', UY)
S.boite(-980, -974, YT, YC, HC+96, HC+101, 'fer_noir'); S.fin()                                                    # tirant des sheds
# soufflante des tubes sur la terrasse : volute, roue visible, gaine vers les Comptes
zt = H1+36; o = V3((-960, 1720, zt+92)); S = Lot('Soufflante'); S.rev([(30, -20), (70, -20), (74, -17), (74, 17), (70, 20), (30, 20)], o, UX, 'peinture_verte', 24, False); S.rev([(30, -20), (34, -26), (38, -26), (40, -20)], o, UX, 'laiton_mat', 20, False); S.rev([(70, 19), (.1, 19)], o, UX, 'tole', 20, False); [S.boite(-985+q, -977+q, 1660, 1780, zt-1, zt+60, 'fonte', '-z') for q in (0, 48)]
S.boite(-978, -942, 1774, 1850, zt+120, zt+164, 'peinture_verte'); S.boite(-976, -944, 1846, 1884, zt-2, zt+162, 'tole'); [S.couture((-979, 1720+70*math.cos(t)*0+a, zt+92+b), (-979, 1720+a+.1, zt+92+b+.1), 30, 1.8, 'fer_noir') for t, a, b in ((0, 60, 34), (0, -60, 34), (0, 60, -34), (0, -60, -34))]; S.fin()
R = Lot('Roue_soufflante'); R.rev([(8, -9), (8, 40)], o, UX, 'fonte', 10); [R.boite(6, 58, -1, 1, -16, 12, 'laiton_mat', T=repere(o, UX)@R1(k*math.pi/4, 4, 'Z')) for k in range(8)]; anime(R.fin(), Matrix(), o, UX, 'tourne', .9, nom='soufflante')
S = Lot('Grille_soufflante'); [S.boite(-988, -985, 1720+q-1, 1720+q+1, o.z-38, o.z+38, 'fer_noir') for q in (-24, -8, 8, 24)]; S.boite(-990, -984, 1680, 1760, o.z-3, o.z+3, 'fer_noir'); S.fin()
citerne((-330, 1700, zt), 84, 130, 90, graine=4); ventilateur((-700, 1640, zt), 30, 84, (-1, 0, 0)); souche((-560, 1880, zt), 130, 60, 210, 2, SALE, graine=5, fumee=1); depot(-820, -620, 1720, 1900, zt+1, 6, 'cendre', 2); echelle(cote('ar', YC+3, XA, XB)[0] if 0 else cote('g', XD, YC, YD)[0], 150, zt, H2+30, crinoline=True)
for x, h, n in ((196, 270, 3), (682, 170, 2)): souche((x, 1746, 1798), 122, 66, h, n, SALE, graine=x, fumee=1)
S = Lot('Clé_ancrage', MF)                                                                                         # l'arcade s'est ouverte sous les tramways : ceinture de fer et croix d'ancrage
S.boite(-754, 754, -6, 1, 598, 612, 'fer_noir', '+y'); S.couture((-745, -6, 605), (745, -6, 605), 48, 2.2, 'fer_noir', fin=True)
for x in (-698, -340, 340, 698): [S.barreau((x-24*a, -9, 605-24), (x+24*a, -9, 605+24), 7, 3, 'fonte', UY) for a in (-1, 1)]; S.rev([(8, 0), (8, 5), (4, 7)], (x, -10, 605), -UY, 'laiton_mat', 8)
S.fin(); S = Lot('Clé_ancrage', MV); [[S.barreau((fV(y)-20*a, -3, z-20), (fV(y)+20*a, -3, z+20), 6, 3, 'fonte', UY) for a in (-1, 1)] for y in (320, 580, 880) for z in (640,)]; S.fin()
descente(MF, XB+16, 0, 880, 6, 'zinc', graine=1); descente(MV, fV(1160), 0, HE-10, 5.5, 'zinc', graine=3)
# arrière et venelle : ce que la Compagnie ne lave pas
gaine(MK, fK(-775), 300, H1+4, 74, 44, graine=2); auvent(MK, fK(-930), 268, 170, 62, graine=3); applique(MK, fK(-1010), 262, 'abat', 90); affiche(MK, fK(-820), 150, 'aff_quarante', 80, graine=2); potence(MZ, fZ(440), 1420, 56, 300); applique(MZ, fZ(330), 232, 'gaz', 66); rapiecage(MK, fK(-420), 250, 80, 60, graine=2); rapiecage(MV, fV(930), 560, 90, 60, graine=6)
gaine(MV, fV(330), 60, HE-20, 30, 17, graine=3); gaine(MV, fV(352+40), 300, 560, 20, 13, 'tole_rouillee', graine=4); compteur(MV, fV(610), 150, .85, graine=5); applique(MV, fV(800), 270, 'gaz', 60, sail=26); affiche(MV, fV(1010), 150, 'aff_nuit', 40, graine=1); affiche(MQ, fQ(1300), 170, 'cons_controle', 60, graine=2); bouche_purge(MV, fV(150), 22, debit=.8)
S = Lot('Reseaux_arriere', MK); S.tube(coudes([(fK(XD), -14, 640), (fK(-260), -14, 640), (fK(-260), -14, 300), (fK(-540), -14, 300), (fK(-540), -14, 0)], 24), 9, 'laine_laitier', 9); S.tube(coudes([(fK(XD), -10, 668), (fK(-1150), -10, 668), (fK(-1150), -10, 130), (fK(-1110), -10, 130), (fK(-1110), 4, 130)], 16), 4, 'fer_noir', 7)
for u in (-30, -110, -190): S.boite(fK(u)-3, fK(u)+3, -14, 1, 626, 634, 'fer_noir', '+y'); S.rev([(10, -2), (10, 2)], (fK(u), -14, 640), UX, 'fer_blanc', 9)
mc._vanne(S, (fK(-540), -14, 140), UZ, -UY, 9, 15); S.fin()
depot(-1150, -720, YD-4, YD+34, 0, 14, 'cendre', 3, n=(8, 3)); depot(-420, 60, YD-4, YD+26, 0, 9, 'cendre', 4, n=(8, 3)); depot(XF-4, XF+28, 260, 700, 0, 10, 'cendre', 6, n=(3, 6))
# l'arrière bouge : deux souches de 60 cm montent du sol à la corniche, la chambre d'archives passe au-dessus du trottoir
S = Lot('Souches_adossees')
for x, h, w in ((-1150, H1, 46), (-200, H1, 58)):
    u = x
    S.boite(u-w-10, u+w+10, YD-2, YD+66, 0, 90, PI, '-z', col=True); S.boite(u-w, u+w, YD-2, YD+56, 90, 620, SALE, '-z'); S.col(u-w, u+w, YD, YD+56, 90, 400)
    S.add(PI, [(u-w, YD+56, 620), (u+w, YD+56, 620), (u+w*.7, YD+40, 690), (u-w*.7, YD+40, 690), (u-w, YD-2, 620), (u+w, YD-2, 620), (u+w*.7, YD-2, 690), (u-w*.7, YD-2, 690)], [(0,1,2,3), (1,5,6,2), (4,0,3,7), (3,2,6,7)])
    S.boite(u-w*.7, u+w*.7, YD-2, YD+40, 690, h+170, SALE, '-z')
    for z in (340, 880, h+36, h+140): S.boite(u-w*.7-5, u+w*.7+5, YD-2, YD+46 if z > 620 else YD+61, z, z+9, 'fer_noir')
    for d in (-w*.33, w*.33): S.rev([(11, 0), (11, 46), (15, 50), (15, 62)], (u+d, YD+18, h+170), UZ, 'tole_rouillee', 8, False)
    vapeur((u, YD+18, h+240), (0, .2, 1), 1.2, .25, 1., 'fumee')
S.fin(); S = Lot('Archives_saillie')
xa0, xa1, za, zb_ = 215., 685., 405., 1040.
S.boite(xa0, xa1, YD-2, YD+60, za, za+26, 'fonte'); S.boite(xa0, xa1, YD-2, YD+58, za+26, zb_-20, 'tole', '-z+z'); S.boite(xa0-10, xa1+10, YD-2, YD+66, zb_-20, zb_, 'fonte')
S.add('zinc', [(xa0-14, YD+68, zb_), (xa1+14, YD+68, zb_), (xa1+14, YD-2, zb_+74), (xa0-14, YD-2, zb_+74)], [(0,1,2,3)]); S.add('zinc', [(xa0-14, YD+68, zb_), (xa0-14, YD-2, zb_+74), (xa0-14, YD-2, zb_)], [(0,1,2)]); S.add('zinc', [(xa1+14, YD+68, zb_), (xa1+14, YD-2, zb_), (xa1+14, YD-2, zb_+74)], [(0,1,2)])
for x in (xa0+14, xa0+164, xa1-164, xa1-14): S.bande([(0, za-150), (6, za-146), (16, za-60), (60, za-6), (60, za+2), (0, za+2)], x-7, x+7, 'fonte', T=pan((0, YD, 0), (0,1,0)).inverted() if 0 else Matrix(((-1,0,0,0), (0,1,0,YD), (0,0,1,0), (0,0,0,1)))@Matrix.Translation((-2*x, 0, 0)) if 0 else None) if 0 else S.prisme([(0, za-150), (10, za-150), (60, za-8), (60, za+2), (0, za+2)], 14, 'fonte', base3((x-7, YD, 0), UY, UX), True)
for i, x in enumerate(np.linspace(xa0+62, xa1-62, 4)):
    for j, z in enumerate((za+100, za+360)):
        S.boite(x-42, x+42, YD+57, YD+61, z-6, z+186, 'fer_noir'); S.add(('lueur', .35) if (i*3+j) % 4 == 1 else 'vitre_sale', [(x-35, YD+62, z), (x+35, YD+62, z), (x+35, YD+62, z+178), (x-35, YD+62, z+178)], [(3,2,1,0)])
        S.boite(x-2, x+2, YD+61, YD+64, z, z+178, 'fer_noir'); S.boite(x-37, x+37, YD+61, YD+64, z+112, z+118, 'fer_noir')
for z in (za+62, za+318, zb_-48): S.couture((xa0+12, YD+58, z), (xa1-12, YD+58, z), 36, 2.4, 'fer_noir', fin=True)
S.fin(); lampe((450, YD+110, 700), 60, (1., .72, .36), 5, groupe='atelier')
# le mur de la salle, à nu derrière l'étude : peau de brique noircie et ses réseaux, côté cour
S = Lot('Mur_cour'); S.boite(790, 796, 1210, 1510, 0, 664, SALE, '-x-z'); S.boite(790, 804, 1210, 1510, 660, 672, PI); S.boite(794, 799, 1214, 1506, 0, 80, PI, '-x-z')
S.tube(coudes([(806, 1470, 0), (806, 1470, 420), (806, 1290, 420), (806, 1290, 690)], 14), 8, 'laine_laitier', 7); [S.boite(794, 806, 1466 if z < 420 else 1286, 1474 if z < 420 else 1294, z-3, z+3, 'fer_noir', '-x') for z in (110, 300, 560)]
mc._vanne(S, (806, 1470, 140), UZ, UX, 7, 12); S.fin()
# venelle, côté rue : colonne montante de chauffe de l'étude, à portée de main
S = Lot('Colonne_venelle', MV); u = fV(270); S.tube(coudes([(u, -14, 0), (u, -14, 250), (u+46, -14, 250), (u+46, -14, 330), (u, -14, 330), (u, -14, HE-20)], 14), 7, 'laine_laitier', 7)
for z in (60, 180, 480, 760): S.rev([(8.4, -3), (8.4, 3)], (u, -14, z), UZ, 'fer_blanc', 8); S.boite(u-3, u+3, -14, 1, z-2, z+2, 'fer_noir', '+y')
mc._vanne(S, (u, -14, 122), UZ, -UY, 7, 12); mc._manometre(S, (u, -26, 205), -UY, 9); S.cyl((u, -14, 205), (u, -26, 205), 1.6, 'laiton', 6); S.rev([(14, 0), (14, 8), (10, 10)], (u, -14, 0), UZ, 'fonte', 9); S.fin()
# cour : monte-charge des caisses saisies, soute, citerne d'eau d'alimentation
MX_ = cote('d', XE, YE, YD)[0]; fX = cote('d', XE, YE, YD)[2]; monte_charge(MX_, fX(1600), 0, 1190, 140, 110, 52, 'caisses', (0, 420, 800, 1160)); applique(MX_, fX(1470), 280, 'abat', 90)
S = Lot('Soute'); S.boite(1000, 1164, 1236, 1246, 0, 120, 'tole_rouillee', '-z'); S.boite(1000, 1008, 1212, 1380, 0, 110, 'tole_rouillee', '-z', col=True); S.fin(); depot(1008, 1164, 1214, 1360, 0, 74, 'cendre', 5); S = Lot('Charbon'); r = np.random.default_rng(4)
for i in range(30): x, y = r.uniform(1015, 1158), r.uniform(1220, 1350); h = 62*(1-abs(x-1086)/110)*(1-max(0, y-1290)/110); a = r.uniform(7, 15); S.boite(-a, a, -a*.8, a*.8, -a*.7, a*.7, 'charbon', T=Matrix.Translation((x, y, max(3, h)))@R1(r.uniform(0, 3), 4, V3((r.random(), r.random(), 1))))
S.fin()

# ============ H. HAUTEUR D'OEIL, façade : blason et tarif à droite de la porte, dans l'ordre de pose de la maison
S = Lot('Blason', dec(MF, 340, 0, 238)); S.bosse(-33, 33, -24, 24, 3.4, 'fonte', 1.6, -3)
for s in (-1, 1): a, b = sorted((s*1.2, s*22)); S.bosse(a, b, -15, 11, 2.6, 'email_blanc', 1.2, -6.4); [S.boite(s*u-2, s*u+2, -9, -6, 11, 19, 'email_blanc', '+y-z') for u in (6, 16)]
S.rev([(3.4, 0), (2, 1.4), (.1, 1.8)], (0, -6.4, -19), -UY, 'encre_rouge', 9, False); [S.boulon((x*29, -6.2, z*20), -UY, 1.7, 'laiton') for x in (-1, 1) for z in (-1, 1)]; S.fin()
affiche(dec(MF, y=-3.4), 340, 138, 'coup_quartier', 62, graine=1); affiche(dec(MF, y=-3.4), -698, 150, 'aff_jour', 54, graine=2); affiche(dec(MF, y=-3.4), 698, 160, 'aff_reclamer', 54, graine=4); boite_livrets(dec(ME, y=-2), -188, 128); compteur(dec(MF, y=-3), 706, 92, .55, graine=6)
banc_veine(MP, -292, 160, graine=2); banc_veine(MP, 320, 150, False, graine=5)
for s in (-1, 1): garde_corps([(s*152, 112, 0), (s*152, 214, 0)], 96, 102, 'fonte', 'tube', 'laiton')
S = Lot('Porche_reseau', MP); S.tube(coudes([(-744, -12, 0), (-744, -12, 556), (-180, -12, 556), (-180, -12, 470), (-148, -12, 470), (-148, 4, 470)], 14), 6, 'laine_laitier', 8); S.tube(coudes([(-744, -12, 90), (-700, -12, 90), (-430, -12, 90), (-430, -12, 40), (-380, -12, 40)], 8), 3.4, 'cuivre', 6)
for x in (-600, -420, -260): S.rev([(7.2, -2), (7.2, 2)], (x, -12, 556), UX, 'fer_blanc', 8); S.boite(x-3, x+3, -12, 1, 556, 562, 'fer_noir', '+y')
for z in (130, 330): S.rev([(7.4, -3), (7.4, 3)], (-744, -12, z), UZ, 'fonte', 8); S.boite(-748, -740, -12, 1, z-2, z+2, 'fer_noir', '+y')
mc._vanne(S, (-744, -12, 168), UZ, -UY, 6, 11); S.rev([(10, 0), (10, 5), (6, 9)], (-744, -12, 0), UZ, 'fonte', 9); S.fin(); compteur(MP, -670, 150, .7, graine=11)
for s in (-1, 1): S = Lot('Grille_porche'); x = s*430; [S.boite(x-34+k*9, x-30+k*9, 52, 96, -1, .9, 'fer_noir', '-z') for k in range(8)]; S.boite(x-37, x+37, 49, 99, -3, .4, 'fonte', '-z'); S.fin()
affiche(MP, -230, 150, 'tarif_contestation', 52); affiche(MP, 232, 150, 'aff_garant', 80, graine=3); affiche(MP, 700, 170, 'aff_livret_perdu', 40, graine=5)
S = Lot('Seuil'); S.boite(-150, 150, -26, 4, -4, 1.6, (PI, .15), '-z'); S.boite(-90, 90, 178, 226, -2, .6, 'fonte', '-z'); [S.boite(-86, 86, y, y+3, 0, 1.3, 'laiton_mat', '-z') for y in range(182, 224, 7)]
for s in (-1, 1): x = s*262; S.tube([(x-14, 88, 0), (x-14, 88, 20), (x+14, 88, 20), (x+14, 88, 0)], 1.8, 'fer_noir', 5); S.boite(x-14, x+14, 87.4, 88.6, 9, 12, 'acier_poli')     # gratte-pieds
S.fin(); chasse_roue((XA-10, -14, 0)); chasse_roue((XA-14, YT+8, 0))
affiche(cote('av', 424, XA, XB)[0], fA(-900), 150, 'aff_cinquieme', 40, graine=7); boite_livrets(cote('av', 424, XA, XB)[0], fA(-820), 128)

# ============ I. SALLE DES GUICHETS, 14,4 x 12 x 6,5 m
def salle():
    X0, X1, Y0, Y1, HS = -720., 720., 276., 1476., 650.
    Mg, lg, fg = cote('d', X0, 240, YC); Md, ld, fd = cote('g', X1, 240, YC); Mf, lf, ff = cote('av', Y1, XB, XE)
    bw = baie(fg(740), 96, 300, 380, 'cintre', verre='verre'); mur(Mg, lg, HB, [bw], CREME, 36, CREME, arcs=PI, appui=PI); fenetre(Mg, bw, (5, 5), 'laiton_mat', 14, usure=0, detail=0, fond=False)
    be = baie_porte(fd(346), 'P3'); mur(Md, ld, 662, [be], CREME, 72, 'peinture_creme', linteau='fer'); porte(Md, be, 'battante', 'peinture_noire', fond=False, graine=8, detail=1, matricule='H39')
    bs = baie_porte(ff(628), 'P3'); mur(Mf, lf, 662, [bs], CREME, 36, None, linteau='fer'); porte(Mf, bs, 'fermee', 'peinture_verte', fond=True, graine=9, detail=0)
    for M, l, B in ((Mg, lg, []), (Md, ld, [be]), (Mf, lf, [bs])): soubassement(M, l, 96, 5, 'fonte', B); bandeau(M, l, 560, 'email_bleu', 'plat'); bandeau(M, l, 612, PI, 'plat')
    T = pan((0, 276, 0), (0,1,0)); soubassement(T, 1440, 96, 5, 'fonte', [bD]); bandeau(T, 1440, 560, 'email_bleu', 'plat')
    sol_carreau(X0, X1, Y0, Y1, 0, graine=3, usure=.04); voutains(X0, X1, Y0, Y1, HS, 360, 22, 'brique_vernissee')
    L = Lot('Faux_grenier'); L.boite(X0-20, X1+20, Y0-30, Y1+20, HS+24, HS+30, 'bitume'); L.col(X0, X1, Y0, Y1, HS, HS+20); L.fin()
    for y in (600, 1000): poutre_i((X0, y, 604), (X1, y, 604), 42, 20, 'fer_noir', 60)
    for x in (-410, 410):
        for y in (600, 1000): colonne((x, y, 0), 604, 15, 'fonte', 2, 60, cannelee=False, n=6); L = Lot('Bague'); L.rev([(24, 0), (24, 60), (20, 66)], (x, y, 0), UZ, 'fonte', 12, False); L.rev([(23, 55), (24.8, 56), (24.8, 60), (23, 61)], (x, y, 0), UZ, 'laiton', 12, False); L.fin()
    # --- cinq guichets
    G = pan((0, 1100, 0)); L = Lot('Guichets', G); XG = [-576., -288., 0., 288., 576.]
    for i, x in enumerate(XG):
        ouvert = i != 3; comptoir(G, x, 236, 105, 56, graine=i); L.boite(x-34, x+34, -36, 24, 104, 107, 'laiton'); L.boite(x-11, x+11, -34, -12, 106.8, 108, 'trou')                                # tiroir de 220 x 60 poli par les livrets
        for u in np.arange(-108, 109, 12): (abs(u) < 38 and L.boite(x+u-1, x+u+1, -1, 1, 172, 226, 'fer_noir', '-z+z')) if ouvert and abs(u) < 38 else L.boite(x+u-1, x+u+1, -1, 1, 104, 226, 'fer_noir', '-z+z')
        L.boite(x-120, x+120, -2.4, 2.4, 196, 200, 'laiton'); L.boite(x-120, x+120, -2.4, 2.4, 138, 141, 'laiton') if not ouvert else [L.boite(*sorted((x+s*38, x+s*120)), -2.4, 2.4, 138, 141, 'laiton') for s in (-1, 1)]
        if ouvert: L.suit([(x-38, 104), (x-38, 150), (x-27, 168), (x, 176), (x+27, 168), (x+38, 150), (x+38, 104)], [(4, -3), (5, 0), (4, 3), (-4, 3), (-4, -3)], 'laiton')
        else: [L.boite(x-40, x+40, 3, 5, 106+j*11, 116+j*11, 'tole', '+y') for j in range(9)]; L.boulon((x-30, 2, 112), -UY, 2, 'laiton')
        L.rev([(19, 0), (20, 2), (17, 3.4)], (x, -22, 252), -UY, 'laiton', 14); L.rev([(17, 3.3), (.1, 3.6)], (x, -22, 252), -UY, ('email_blanc', .04), 14, False); o = chiffre(str(i+1), G@Matrix.Translation((x, -26, 252))@archi._FA, 24, 'encre' if ouvert else 'encre_rouge')
        if ouvert:
            L.tube([(x-60, -6, 232), (x-60, -30, 226), (x-60, -44, 212)], 1.2, 'laiton', 5); L.rev([(2, 8), (6, 5), (15, -4), (14, -4.2), (2, 4)], (x-60, -45, 205), UZ, 'peinture_verte', 12, False); archi._ampoule(L, (x-60, -45, 207), -UZ, 2.6); lampe(G@V3((x-54, -48, 196)), 34, (1., .72, .36), 4, groupe='atelier')
            ancre('interaction', G@V3((x, -40, 110)), (0,-1,0), action='guichet', numero=i+1)
        ancre('poste', G@V3((x, 74, 0)), (0,-1,0), metier='guichetier')
        # arrivée de tube : clapet, panier de fil, cartouche en attente
        q = x+84; L.boite(q-13, q+13, 44, 72, 102, 128, 'fonte'); L.bosse(q-9, q+9, 106, 124, 2, 'laiton', 1, 44); L.boite(q-15, q+15, 40, 76, 60, 64, 'fer_noir'); L.boite(q-2, q+2, 56, 60, 0, 104, 'fer_noir', '-z'); i % 2 == 0 and L.cyl((q-12, 58, 69), (q+13, 54, 69), 4.4, 'peinture_rouge', 8)
    for x in [-706]+[(a+b)/2 for a, b in zip(XG, XG[1:])]+[706]:
        w = 14 if abs(x) > 700 else 26; L.boite(x-w, x+w, -34, 30, 0, 236, 'fonte', '-z+z', col=True); L.boite(x-w-3, x+w+3, -38, 34, 0, 20, 'fonte', '-z'); L.bosse(x-w+5, x+w-5, 30, 218, 2.4, 'peinture_verte', 1.6, -34); L.bosse(x-w+5, x+w-5, 112, 150, 1.6, 'laiton_mat', 1, -36) if w > 20 else None
    L.boite(-720, 720, -20, 26, 228, 268, 'fonte'); L.bande([(20, 262), (30, 266), (34, 274), (20, 280), (-26, 280)], -720, 720, 'laiton_mat'); L.couture((-712, -20, 236), (712, -20, 236), 24, 1.5, 'laiton', fin=True); L.col(-720, 720, -8, 8, 0, 280); L.fin()
    affiche(dec(G, y=-3), 288, 132, 'ens_reclamations', 74, None); affiche(dec(G, y=-24), -144, 172-28, 'tarif_jetons', 30, None) if 0 else None
    # --- compteur géant : le solde des 230 corps du quartier
    zc = 442.; Mc = dec(G, y=16); r = 62.; dm = tambours(Mc, 0, 0, zc, '2 318 640', r, 64, -.02, pas=70); L = Lot('Chasse_solde', Mc); a = dm+14
    for s in (-1, 1): x0, x1 = sorted((s*a, s*(a+26))); L.boite(x0, x1, -78, 74, 268, 556, 'fonte', '-z'); L.bosse(x0+5, x1-5, 284, 540, 2.6, 'laiton_mat', 1.6, -78); L.rev([(15, 0), (15, 6), (9, 10)], (s*(a+26), 0, zc), UX*s, 'bronze', 12); L.barreau((s*(a+13), 40, 552), (s*(a+13), 40, 640), 8, 5, 'fer_noir', UY)
    for z0, z1 in ((268, zc-40), (zc+40, 556)): L.boite(-a, a, -76, -72, z0, z1, 'fonte', '-x+x')
    for z in (zc-40, zc+40): L.bande([(74, z-3), (81, z-3), (81, z+3), (74, z+3)], -a, a, 'laiton')
    L.boite(-a-1, a+1, 70, 74, 268, 556, 'tole', '-y'); L.bande([(70, 548), (82, 552), (88, 566), (70, 584), (-76, 584)], -a-30, a+30, 'fonte'); L.rev([(30, 0), (32, 4), (26, 7)], (0, -74, 566), -UY, 'laiton', 18); L.boite(-9, -1, -86, -80, 552, 582, 'fer_noir'); L.boite(1, 9, -86, -80, 552, 582, 'fer_noir'); L.rev([(3, 0), (.1, 2)], (0, -73, 545), -UY, 'braise', 8, False)
    for x in np.linspace(-a+30, a-30, 9): L.boulon((x, -76, 288), -UY, 2.2, 'laiton_mat'); L.boulon((x, -76, 534), -UY, 2.2, 'laiton_mat')
    for s in (-1, 0, 1): x = s*180; L.tube([(x, -76, 540), (x, -104, 536), (x, -112, 522)], 1.5, 'fer_noir', 5); L.rev([(3, 8), (9, 3), (14, -5), (13, -5.2), (2, 5)], (x, -112, 514), V3((0, -.4, 1)), 'peinture_verte', 12, False); archi._ampoule(L, (x, -112, 517), -UZ, 2.6)
    L.fin(); [lampe(Mc@V3((s*170, -140, 505)), 70, (1., .72, .36), 5, groupe='atelier') for s in (-1, 1)]; chiffre('SOLDE DU QUARTIER', Mc@Matrix.Translation((0, -76.4, 300))@archi._FA, 22, 'laiton')
    # l'arbre du compte vient de la salle de la machine, pignon de 15 sur roue de 48 au bout des tambours
    A = Matrix(); yd = 1116.; xr = -a-60; mc._roue_dentee('Roue_solde', A, (xr, yd, zc), UX, 2., 48, 9, 'laiton', -.02, x=UY); th = math.radians(60); py, pz = yd+63*math.cos(th), zc+63*math.sin(th); mc._roue_dentee('Pignon_solde', A, (xr, py, pz), UX, 2., 15, 11, 'acier', .064, math.pi+math.pi/15, x=V3((0, math.cos(th), math.sin(th))))
    P = Lot('Arbre_solde'); P.cyl((X0-20, py, pz), (xr+14, py, pz), 3.4, 'acier_poli', 8); [P.rev([(7, -4), (7, 4)], (x, py, pz), UX, 'laiton_mat', 8) for x in (-600,)]; anime(P.fin(), A, (xr, py, pz), UX, 'tourne', .064, nom='arbre_solde'); L = Lot('Paliers_solde'); L.cyl((xr-8, yd, zc), (-a-20, yd, zc), 6, 'acier_poli', 9)
    for x in (-690, xr-22): mc._palier(L, (x, py, pz), UX, 4, 0); L.boite(x-3, x+3, py-4, py+4, pz+5, 640, 'fonte', '-z+z')
    L.fin()
    # --- tubes à cartouches : de l'étude (mur de droite) aux cinq guichets, sous le plafond
    L = Lot('Tubes_plafond'); ZT = 574.
    for i, x in enumerate(XG):
        q = x+84; y0 = 420+i*20; z = ZT-(i % 2)*3; yb = 1158.; P = [(X1+4, y0, z), (q, y0, z), (q, yb, z), (q, yb, 126)] if q < 640 else [(X1+4, y0, z), (q, y0, z), (q, yb, z), (q, yb, 126)]
        L.tube(coudes(P, 22), 4.6, 'laiton' if i != 1 else 'cuivre', 6); L.rev([(9, 0), (9, 4), (6, 5)], (X1, y0, z), -UX, 'fonte', 10)
        for y in (640, 860, 1040): L.cyl((q, y, z+4), (q, y, 640), .8, 'fer_noir', 4, False); L.rev([(6, -2), (6, 2)], (q, y, z), UY, 'laiton_mat', 9)
        for zz in (520, 330, 210): L.rev([(6, -1.6), (6, 1.6)], (q, yb, zz), UZ, 'laiton_mat', 9)
        L.cyl((q, 700, z), (q, 830, z), 5.6, 'verre', 7, False); K = Lot('Cartouche'); K.rev([(3.4, -9), (4.9, -8), (4.9, -6), (4, -5.6), (4, 5.6), (4.9, 6), (4.9, 8), (3.4, 9)], (q, 765, z), UY, 'peinture_rouge', 8); anime(K.fin(), A, (q, 765, z), UY, 'glisse', .11+.03*i, 420 if False else 52, i*.23, nom='cartouche')
    L.fin()
    # --- file entre deux rails, pesée au départ
    for s in (-1, 1): garde_corps([(s*62, 486, 0), (s*62, 960, 0)], 96, 118, 'fonte', 'tube', 'laiton')
    L = Lot('Pesee'); L.boite(-46, 46, 520, 612, -1, .4, 'fer_noir', '-z'); L.boite(-42, 42, 524, 608, 0, 1.2, 'plaque_sol', '-z'); [L.boulon((a*37, 566+b*37, 1), UZ, 1.6, 'acier') for a in (-1, 1) for b in (-1, 1)]; L.boite(-100, -46, 560, 572, -1, .8, 'plaque_sol', '-z')
    c = (-98, 566); L.boite(c[0]-19, c[0]+19, c[1]-19, c[1]+19, 0, 14, 'fonte', '-z', col=True); L.rev([(14, 14), (11, 20), (8, 34), (7, 130), (10, 138), (12, 142)], (*c, 0), UZ, 'fonte', 12, False); d = V3((.55, -.83, .12)).normalized(); o = V3((*c, 170)); D = repere(o, d)
    L.rev([(31, -9), (33, -7), (33, 5), (30, 7)], o, d, 'laiton', 26, False); L.rev([(31, -9), (.1, -9)], o, d, 'laiton', 26, False); L.rev([(30, 4), (.1, 4)], o, d, ('email_blanc', .03), 26, False)
    for k in range(31): t = math.radians(225-270*k/30); e = 5 if k % 5 == 0 else 2.6; L.boite(26-e*1.2, 27, -.7 if k % 5 else -1.3, .7 if k % 5 else 1.3, 3.8, 4.4, 'encre' if k < 24 else 'encre_rouge', '-z', T=D@R1(t, 4, 'Z'))
    [chiffre(str(k*50), D@Matrix.Translation((14.5*math.cos(t), 14.5*math.sin(t), 4.5)), 7, 'encre') for k in range(7) for t in (math.radians(225-45*k),)]; L.rev([(3, 4), (3, 6.5), (1, 7.5)], o, d, 'laiton', 9); L.fin(); K = Lot('Aiguille_pesee'); K.add('encre', [(-9, -2.2, 5.2), (25, 0, 5.2), (-9, 2.2, 5.2)], [(0,1,2)], T=D@R1(math.radians(95), 4, 'Z')); anime(K.fin(), A, o, d, 'bat', .16, .035, nom='aiguille_pesee')
    affiche(pan((c[0], c[1]-20, 0)), 0, 60, 'graf_porte', 26, None) if 0 else None; ancre('interaction', (0, 566, 2), (0,-1,0), action='peser')
    for k in range(8): ancre('file', (0, 1012-k*70, 0), (0,1,0), rang=k)
    L = Lot('Usure_file'); r = np.random.default_rng(12)                                                                 # la file a creusé ses carreaux, la Compagnie les a couverts de tôle
    for k in range(7): w = r.uniform(34, 44); y = 640+k*50; L.boite(-w, w, y+.6, y+49.4, -.5, .5+r.uniform(0, .3), ('plaque_sol', .1), '-z'); L.rivets([(s*(w-4), y+u, .8) for s in (-1, 1) for u in (6, 44)], UZ, 1.1, 'acier', True)
    L.fin()
    # --- derrière les barreaux : 230 casiers, un par corps, et la porte du coffre
    L = Lot('Casiers', Mf); r = np.random.default_rng(230); xc = -330.; L.boite(xc-316, xc+316, -34, 0, 0, 262, 'fonte', '+y-z', col=True); L.bande([(34, 256), (40, 260), (40, 268), (0, 274)], xc-320, xc+320, 'laiton_mat')
    L.boite(xc-310, xc+309, -37.4, -34, 14, 94, 'peinture_verte', '+y')
    for n in range(80, 230):
        i, j = n % 20, n//20; x = xc-310+i*31; z = 14+j*20; k = 3.4 if r.random() > .05 else r.uniform(10, 26); m = 'peinture_verte' if r.random() > .06 else 'encre_rouge'; L.bosse(x+1.2, x+29.8, z+1, z+19, k, m, k, -34); (j > 3 and n % 6 == 1) and L.boite(x+11, x+20, -36-k, -33.6-k, z+8, z+11, 'laiton', '+y-z-x+x'); j > 3 and L.add('email_blanc', [(x+9, -33.9-k, z+13), (x+22, -33.9-k, z+13), (x+22, -33.9-k, z+16.6), (x+9, -33.9-k, z+16.6)], [(0,1,2,3)])
    L.fin(); L = Lot('Coffre', Mf); x, z = 330., 124.; F = -UY; L.boite(x-128, x+128, -14, 1, 0, 256, 'fonte', '+y-z'); L.rev([(112, 12), (112, 20), (104, 24), (100, 24), (98, 14)], (x, 0, z), F, 'acier', 24, False); L.rev([(97, 14), (97, 32), (90, 38), (62, 40), (58, 36), (30, 36), (.1, 36)], (x, 0, z), F, 'acier_poli', 24, False); L.rev([(97.4, 26), (97.4, 30)], (x, 0, z), F, 'laiton', 24, False)
    for k in range(12): t = k*math.pi/6; L.rev([(5.4, 36), (4, 44)], (x+78*math.cos(t), 0, z+78*math.sin(t)), F, 'laiton', 6)
    L.rev([(10, 34), (10, 56), (6, 60)], (x, 0, z), F, 'laiton', 12); L.tube([(x+34*math.cos(t), -54, z+34*math.sin(t)) for t in np.arange(16)*math.pi/8], 2.4, 'laiton', 6, True); mc._rayons(L, (x, -54, z), F, 6, 34, 5, 4, 3, 'laiton'); [L.boite(x-124, x-96, -42, -12, z+q-14, z+q+14, 'acier') for q in (-56, 56)]; [L.cyl((x-112, -44, z+q-20), (x-112, -44, z+q+20), 6, 'laiton', 9) for q in (-56, 56)]; L.fin()
    ancre('interaction', (330, 1046, 124), (0,1,0), action='coffre')        # on le regarde de la file, à travers les barreaux; L = Lot('Vapeur_calorifere', Mf); [(L.cyl((-700, -14, z), (560, -14, z), q, 'laine_laitier', 8), [L.rev([(q+.7, -2), (q+.7, 2)], (x, -14, z), UX, 'fer_blanc', 8) for x in range(-600, 560, 380)]) for z, q in ((318, 8), (338, 5))]; [L.boite(x-2, x+2, -24, 1, 306, 346, 'fer_noir', '+y') for x in (-640, -240, 160, 520)]; L.fin()
    # --- murs : table des trois peignes, pupitres, tarifs, règlement de la maison
    L = Lot('Peignes', dec(Mg, fg(1000), 0, 0)); L.boite(-62, 62, -58, -4, 78, 84, 'fonte'); [L.boite(s*56-3, s*56+3, y-3, y+3, 0, 79, 'fonte', '-z') for s in (-1, 1) for y in (-52, -10)]; L.boite(-60, 60, -56, -6, 22, 25, 'fonte'); [L.boite(s*61-1, s*61+1, -57, -5, 84, 134, 'laiton') for s in (-1, 1)]; [L.boite(-61, 61, y-1, y+1, 132, 134.6, 'laiton') for y in (-56, -6)]
    L.add('verre', [(-60, -56, 85), (60, -56, 85), (60, -56, 132), (-60, -56, 132)], [(0,1,2,3)]); L.boite(-50, 50, -40, -20, 84, 88, 'acier_poli'); L.boite(-46, 46, -24, -16, 84, 122, 'laiton_mat'); L.boite(-46, 46, -37.4, -34.6, 119, 122, 'laiton'); [L.boite(s*44-2, s*44+2, -37, -20, 100, 122, 'laiton') for s in (-1, 1)]; L.col(-62, 62, -58, -4, 0, 134); L.fin(); Mp = dec(Mg, fg(1000)); L = Lot('Chariot_peigne', Mp); L.boite(-13, 13, -46, -26, 87.4, 91, 'laiton'); L.boite(-9, 9, -42, -29, 91, 91.6, 'cuivre'); anime(L.fin(), Mp, (0, -36, 90), UX, 'glisse', .07, 26, nom='chariot_peigne')
    for k, u in enumerate((-26, 0, 26)): L = Lot('Peigne', Mp); L.boite(u-9, u+9, -38, -33, 110, 116, 'acier'); [L.cyl((u-7.7+j*2.2, -35.5, 95), (u-7.7+j*2.2, -35.5, 111), .5, 'acier_poli', 4) for j in range(8)]; L.boite(u-2, u+2, -36, -34, 115, 126, 'bronze'); anime(L.fin(), Mp, (u, -35, 112), UZ, 'glisse', .5, 2., k/3, nom='peigne')
    mc._roue_dentee('Roue_peigne', Mp, (-24, -13, 128), -UY, .4, 24, 2.4, 'laiton', .05, x=UX); mc._roue_dentee('Pignon_peigne', Mp, (-24+7.2, -13, 128), -UY, .4, 12, 3, 'acier', -.1, math.pi+math.pi/12, x=UX); L = Lot('Compteur_peigne', Mp); L.cyl((-24, -20, 128), (-24, -4, 128), 1.2, 'acier_poli', 6); L.cyl((-16.8, -20, 128), (-16.8, -4, 128), 1, 'acier_poli', 6); L.boite(-40, 6, -8, -5, 112, 146, 'fonte'); L.fin()
    ancre('interaction', Mp@V3((0, -62, 95)), (1,0,0), action='peigner_livret'); affiche(Mg, fg(1000), 170, 'aff_livret_perdu', 40, graine=3); affiche(Mg, fg(1160)*0+fg(455), 150, 'tarif_dette_coulee', 70, graine=4); affiche(Md, fd(640), 160, 'aff_quarante', 80, graine=5); affiche(Md, fd(500), 150, 'aff_tampon', 56, graine=6); affiche(Md, fd(860), 168, 'aff_garant', 80, graine=8)
    for y in (640, 860):
        L = Lot('Pupitre', dec(Md, fd(y))); L.boite(-46, 46, -52, 1, 92, 97, 'fonte', T=Matrix.Translation((0, 0, 95))@R1(math.radians(15), 4, 'X')@Matrix.Translation((0, 0, -95))); [L.prisme([(0, 40), (0, 92), (44, 84), (44, 78)], 4, 'fonte', base3((s*36+2, 0, 0), -UY, -UX), True) for s in (-1, 1)]; L.boite(-46, 46, -54, -50, 80, 87, 'laiton'); L.boite(-6, 2, -30, -18, 90, 91.6, 'cuivre', T=R1(.02, 4, 'X')); L.rev([(4, 90), (4, 97), (1.5, 99), (1.5, 104)], (30, -16, 4), UZ, 'laiton', 8); L.tube([(28, -18, 95), (20, -30, 88), (24, -48, 78), (18, -56, 60)], .5, 'acier', 4); L.col(-46, 46, -54, 0, 0, 98); L.fin(); ancre('interaction', Md@V3((fd(y), -60, 95)), (-1,0,0), action='pupitre')
    grille_huit('ÉTUDE', dec(Md, fd(346), -6, 262), False, 5, .9, 'laiton', 'fonte'); affiche(Md, fd(255+26) if 0 else fd(432), 172, 'aff_seuil', 30, None)
    # radiateurs : du côté de ceux qui comptent
    L = Lot('Radiateur', Mg); [L.rev([(4, 12), (6, 16), (6, 78), (4, 82)], (fg(1400)+k*11, -16, 0), UZ, 'fonte', 6) for k in range(-3, 4)]; [L.cyl((fg(1400)-50, -16, z), (fg(1400)+50, -16, z), 3, 'fonte', 7) for z in (20, 74)]; L.tube(coudes([(fg(1400)-50, -16, 20), (fg(1400)-62, -16, 20), (fg(1400)-62, -16, 330), (fg(1400)-62, 4, 330)], 6), 2.4, 'cuivre', 6); L.fin()
    for x, y, p in ((-560, 440, 150), (560, 440, 120), (-205, 800, 170), (205, 800, 170)): L = Lot('Globe'); L.cyl((x, y, 470), (x, y, 652), 1.3, 'laiton_mat', 6); L.rev([(1, 474), (6, 470), (24, 452), (26, 448), (25, 447), (1, 466)], (x, y, 0), UZ, 'peinture_verte', 12, False); L.rev([(1, 472), (4, 462), (12, 452), (14, 442), (8, 432), (1, 429)], (x, y, 0), UZ, 'lampe', 8); L.fin(); lampe((x, y, 424), p, (1., .72, .36), 10, groupe='atelier', ombre=y == 800 and x < 0)
    L = Lot('Lampe_casiers'); [(L.cyl((x, 1380, 420), (x, 1380, 652), .7, 'fer_noir', 5), L.rev([(.5, 424), (20, 410), (19, 409), (.5, 420)], (x, 1380, 0), UZ, 'peinture_verte', 12, False), archi._ampoule(L, (x, 1380, 420), -UZ, 3)) for x in (-330, 330)]; L.fin(); [lampe((x, 1370, 400), 90, (1., .72, .36), 6, groupe='atelier') for x in (-330, 330)]
    for n, p, l in (('entree', (0, 200, 0), 'salle'), ('salle', (0, 420, 0), 'entree,gauche,droite,file'), ('file', (0, 1000, 0), 'salle,gauche,droite'), ('gauche', (-230, 1000, 0), 'salle,file'), ('droite', (230, 1000, 0), 'salle,file,porte_etude'), ('porte_etude', (640, 346, 0), 'salle,droite,sas')): ancre('chemin', p, (0,1,0), id=n, liens=l)
salle()

# ============ J. L'ÉTUDE DES HUISSIERS, 9 x 3,6 x 2,6 m : on chauffe les comptes, non les clients
def membre(L, p, genre, m, r):
    """bras ou jambe saisi, pendu par sa bride d'épaule ou de hanche"""
    p = V3(p); k = 1. if genre == 'bras' else 1.25; t = r.uniform(-3, 3); a = p-UZ*8*k; b = p+V3((t, 1, -30*k)); c = b+V3((-t*.6, -4 if genre == 'bras' else 3, -28*k))
    L.tube([p+UZ*6, p+UZ*2+UY*3, p-UZ*2], .8, 'acier', 4); L.rev([(4*k, -2), (5.2*k, 0), (5.2*k, 4), (3.4*k, 7)], a+UZ*2, UZ, 'bronze', 5); L.rev([(3.2*k, 0), (4.6*k, 4*k), (4.2*k, 16*k), (2.6*k, 21*k)], a, b-a, m, 5, False); L.cyl(b-UX*4*k, b+UX*4*k, 3.2*k, 'laiton_mat', 6); L.rev([(2.6*k, 2), (3.8*k, 6*k), (3.*k, 20*k), (2.1*k, 26*k)], b, c-b, m, 6, False); L.cyl(a+V3((3*k, -3, -4)), b+V3((3*k, -3, 4)), .8, 'acier_poli', 5)
    if genre == 'bras': L.boite(-3, 3, -2, 2, -7, 1, 'laiton_mat', T=Matrix.Translation(c)); [L.tube([c+V3((q, -.5, -6)), c+V3((q*1.3, -2, -11)), c+V3((q*1.2, .5, -15+abs(q)))], .9, 'laiton', 4) for q in (-2.2, 2.2)]
    else: L.boite(-4.4, 4.4, -13, 5, -4, 0, 'fer_noir', T=Matrix.Translation(c)); L.boite(-4, 4, -9, 3, 0, 4, m, T=Matrix.Translation(c))
    L.boite(-2.6, 2.6, -.2, .2, -8, 0, 'fer_blanc', T=Matrix.Translation(a+V3((5*k, -5.5, 0)))); L.cyl(a+V3((5*k, -5.5, 0)), a+V3((3.4*k, -3, 5)), .2, 'acier', 3)
def etude():
    X0, X1, Y0, Y1, HP = 792., 1164., 276., 1176., 260.; r = np.random.default_rng(39); dallage(X0, X1, Y0, Y1, 'beton', (186, 150), 11)
    Mo, lo, fo = cote('d', X0, 240, YE); Me, le, fe = cote('g', X1, 240, YE); Mn = pan((978, Y0, 0), (0,1,0)); Mb = pan((978, Y1, 0)); mur(Mn, 372, HP+20, [], 'beton', 36); L = Lot('Peinture_etude')
    L.add('peinture_creme', [(X1-.3, Y0, 120), (X1-.3, Y1, 120), (X1-.3, Y1, HP), (X1-.3, Y0, HP)], [(3,2,1,0)]) if 0 else None
    for M, l, B in ((Mo, lo, [baie_porte(fo(346), 'P3')]), (Me, le, []), (Mn, 372, []), (Mb, 372, [])):
        for a, b in archi._pleins(l, B, 4, 110, 1): L.bande([(0, 0), (3, 0), (3, 12), (1, 14), (1, 112), (2.6, 113), (2.6, 118), (0, 119)], a, b, 'peinture_verte', T=pan((0,0,0)).inverted()@M)
    L.boite(X0-1, X1+1, Y0-1, YE-30, HP, HP+14, 'peinture_creme', '+z'); [L.boite(X0, X1, y-5, y+5, HP-14, HP+1, 'fer_noir', '+z') for y in (420, 560, 700, 840, 980, 1110)]; L.col(X0, X1, Y0, Y1, HP, HP+14); L.fin()
    # sas : la bascule qui pèse sans le dire, sa tringle file sous grille jusqu'au greffe
    L = Lot('Bascule'); L.boite(812, 890, 311, 389, -1, .5, 'fer_noir', '-z'); L.boite(816, 886, 315, 385, 0, 1.6, 'plaque_sol', '-z'); L.boite(872, 884, 389, 800, -1, .7, 'plaque_sol', '-z'); L.rivets([(878, y, .8) for y in range(400, 800, 40)], UZ, 1.2, 'acier', True); L.fin(); ancre('interaction', (850, 346, 2), (0,-1,0), action='bascule_cachee')
    # banc de fonte : 4 m, haut de 650, huit places polies
    L = Lot('Banc'); L.boite(1139, 1163, 366, 766, 60, 65, 'fonte', col=False); L.boite(1136, 1140, 366, 766, 55, 65.4, 'fonte'); [L.prisme([(0, 0), (22, 0), (18, 20), (20, 61), (0, 61)], 5, 'fonte', base3((1163, y-2.5, 0), -UX, UY)@Matrix(), True) for y in (376, 470, 566, 662, 756)]; [L.boite(1141, 1161, 372+i*49+4, 372+i*49+42, 64.6, 65.5, 'acier_poli', '-z') for i in range(2, 8)]; [L.boite(1141, 1161, 372+i*49+4, 372+i*49+42, 64.6, 65.3, 'peinture_verte', '-z') for i in range(2)]; L.col(1136, 1164, 366, 766, 0, 65); L.fin()
    [ancre('assise', (1150, 396+i*49, 65), (-1,0,0)) for i in range(8)]; affiche(Me, fe(470), 145, 'aff_reclamer', 60, graine=2); affiche(Me, fe(600), 145, 'aff_garant', 74, graine=3); affiche(Mn, -60, 140, 'coup_quartier', 66, graine=5); affiche(Mn, 90, 150, 'ref_vii_1187', 46, graine=6); affiche(Mo, fo(560), 145, 'ref_40_jours', 60, graine=7)
    # grille du greffe : tablette à 920, passage de 110 à gauche
    L = Lot('Grille_greffe'); y = 784.; L.boite(906, 1164, y-28, y+14, 88, 92, 'zinc'); L.boite(906, 1164, y-30, y-27, 86, 93, 'laiton'); L.boite(906, 1164, y-6, y+6, 0, 88, 'fonte', '-z'); [L.bosse(a, a+54, 14, 76, 2.4, 'peinture_verte', 1.6, y-6) for a in (914, 976, 1038, 1100)]; L.boite(902, 908, y-4, y+4, 0, HP, 'fer_noir', '-z+z'); L.boite(792, 1164, y-3, y+3, 222, 230, 'fer_noir')
    for x in np.arange(920, 1160, 12): h0 = 122 if abs(x-1040) < 30 else 92; L.boite(x-1, x+1, y-1, y+1, h0, 223, 'fer_noir', '-z+z')
    L.boite(1006, 1074, y-3, y+3, 119, 124, 'laiton'); [L.boite(x-2, x+2, y-3, y+3, 92, 122, 'laiton') for x in (1008, 1072)]; L.boite(1029, 1051, y-27, y-4, 92, 93.4, 'laiton'); L.rev([(3, 0), (9, 9), (9, 10), (2, 2)], (964, y-4, 142), V3((0, -1, .1)), 'laiton', 12, False); L.col(906, 1164, y-28, y+14, 0, 230)
    V = Matrix.Translation((906, y, 0))@R1(math.radians(80), 4, 'Z'); [L.boite(4+k*11, 5.8+k*11, -1, 1, 6, 218, 'fer_noir', '-z+z', T=V) for k in range(10)]; [L.boite(0, 106, -1.8, 1.8, z, z+5, 'fer_noir', T=V) for z in (4, 100, 214)]; L.boite(92, 104, -4, 4, 98, 112, 'laiton', T=V); L.fin(); ancre('interaction', (1040, y-34, 100), (0,-1,0), action='contester_report'); ancre('poste', (1010, 850, 0), (0,-1,0), metier='greffier')
    # meuble aux douze tiroirs dans son caisson vitré, seul coin chaud
    L = Lot('Meuble', pan((1052, 962, 0))); L.boite(-90, 90, 0, 60, 10, 200, ('email_blanc', .06), col=True); L.boite(-86, 86, 4, 58, 0, 12, 'fer_noir', '-z+z'); 
    for i in range(4):
        for j in range(3):
            if (i, j) in ((1, 1), (2, 0)): L.boite(-86+i*43, -46+i*43, -.4, 1, 24+j*58, 76+j*58, 'trou', '+y'); continue
            x = -86+i*43; z = 24+j*58; q = 'peinture_noire' if (i, j) == (3, 2) else ('email_blanc', .06); L.bosse(x+1, x+40, z, z+52, 3, q, 1.4); L.boite(x+12, x+29, -8, -5, z+30, z+34, 'laiton'); [L.boite(x+s-1, x+s+1, -7, -2, z+31, z+33, 'laiton', '+y') for s in (13, 28)]; L.boite(x+13, x+28, -4, -2.6, z+40, z+46, 'fer_blanc', '+y')
    L.rev([(6, 0), (13, 10), (14, 12), (12, 12), (4, 2)], (-40, 6, 208), V3((0, -1, .3)), 'laiton', 14, False); L.boite(-90, 90, -2, 60, 200, 204, 'laiton_mat'); L.cyl((-40, 16, 200), (-40, 10, 210), 3, 'laiton', 8); L.fin()
    for i, j, ph in ((1, 1, 0.), (2, 0, .4)): Mt = pan((1052, 962, 0)); L = Lot('Tiroir', Mt); x = -86+i*43; z = 24+j*58; L.boite(x+1, x+40, -16, -13, z, z+52, 'email_blanc'); L.boite(x+3, x+38, -14, 30, z+6, z+9, 'tole'); [L.boite(x+s, x+s+1.4, -14, 30, z+6, z+36, 'tole') for s in (3, 36.6)]; [L.boite(x+7, x+34, y, y+1, z+9, z+38+(k % 2)*4, 'cuivre') for k, y in enumerate(range(-10, 26, 6))]; L.boite(x+12, x+29, -23, -20, z+30, z+34, 'laiton'); L.boite(x+13, x+28, -21, -15, z+31, z+33, 'laiton'); anime(L.fin(), Mt, (x+20, 0, z+20), UY, 'glisse', .07+.03*i, 12, ph, nom='tiroir')
    L = Lot('Caisson_chaud'); y = 872.; [L.boite(x-2, x+2, y-2, y+2, 0, 216, 'laiton_mat', '-z') for x in (958, 1060, 1162)]; [L.boite(956, 1164, y-2, y+2, z, z+4, 'laiton_mat') for z in (84, 212)]; L.boite(956, 960, y, 1024, 212, 216, 'laiton_mat'); L.boite(956, 960, y, 1024, 84, 88, 'laiton_mat'); L.boite(958, 1162, y-1, y+1, 0, 84, 'peinture_verte', '-z')
    [L.add('verre', [(a, y, 88), (a+98, y, 88), (a+98, y, 212), (a, y, 212)], [(0,1,2,3)]) for a in (960, 1062)]; L.add('verre', [(958, y, 88), (958, 1022, 88), (958, 1022, 212), (958, y, 212)], [(3,2,1,0)]); L.tube([(957, 890, 40)]+[(970+k*12, 890, 10 if k % 2 else 70) for k in range(16)]+[(1163, 890, 40)], 1.8, 'cuivre', 5); L.boite(956, 1164, y-2, 1024, 214, 218, 'tole'); L.col(956, 1164, y-3, y+3, 0, 216); L.col(955, 961, y, 1024, 0, 216); L.fin(); lampe((1060, 915, 200), 80, (1., .6, .24), 4, groupe='forge')
    # huit tubes de la rue, huit paniers de fil
    L = Lot('Tubes_etude')
    for i in range(8): x = 972+i*25; L.tube([(x, 838, HP+2), (x, 838, 226), (x, 832, 214)], 3, 'laiton', 7); L.rev([(4.4, -1.4), (4.4, 1.4)], (x, 838, 240), UZ, 'laiton_mat', 7); L.rev([(5, 190), (9, 206)], (x, 828, 0), UZ, 'mailles', 7, False); L.rev([(8.6, 204.6), (9.8, 205), (9.8, 206.6), (8.6, 207)], (x, 828, 0), UZ, 'acier', 7, False); L.rivets([(x+a, 828+b, 192+c+(6 if i == 5 else 0)) for a, b, c in ((0, 0, 0), (3, 2, 1), (-3, 1, 2))[:1+(i*3) % 4]], UZ, 2.2, 'laiton')
    L.boite(960, 1160, 836, 840, 246, 250, 'fer_noir'); L.boite(960, 1160, 826, 830, 188, 191, 'fer_noir'); [L.boite(x-1, x+1, 826, 838, 189, 250, 'fer_noir') for x in (961, 1159)]; L.fin()
    # alvéoles des membres saisis, le long du passage : on les voit depuis le banc
    L = Lot('Alveoles', dec(Mo, fo(946))); [L.boite(-150+k*60-1.5, -150+k*60+1.5, -34, 0, 0, 236, 'fer_noir', '+y-z') for k in range(6)]; [L.boite(-150, 150, -34, 0, z-1.5, z+1.5, 'fer_noir', '+y') for z in (4, 82, 160, 236)]; L.boite(-150, 150, -1, 0, 4, 236, 'tole_rouillee', '+y'); L.col(-150, 150, -34, 0, 0, 236)
    for k in range(5):
        for j in range(3):
            if (k, j) in ((1, 2), (3, 0)): L.boulon((-120+k*60, -34, 6+j*78+2), -UY, 1.6, 'laiton'); continue
            g = 'jambe' if (k+j) % 3 == 0 and j < 2 else 'bras'; n = 1 if g == 'jambe' or j == 1 or k == 4 else 2; [membre(L, (-120+k*60+(q-(n-1)/2)*24, -17, 76+j*78-(2 if j < 2 else 4)), g, str(r.choice(['peinture_bleue', 'tole', 'peinture_rouge', 'fer_blanc', 'peinture_creme', 'fonte', 'tole_rouillee'])), r) for q in range(n)]; L.boite(-132+k*60, -108+k*60, -35.6, -33, 1.6+j*78, 8+j*78, 'email_blanc')
    L.fin(); ancre('interaction', (840, 946, 120), (1,0,0), action='membres_saisis')
    # râtelier à jambes au fond : 24 alvéoles de charge, une aiguille par alvéole
    L = Lot('Ratelier', Mb); xr = 34.; L.boite(xr-150, xr+150, -48, 0, 0, 14, 'fonte', '-z', col=False); [L.boite(xr+s*148-3, xr+s*148+3, -48, 0, 10, 210, 'fonte', '-z') for s in (-1, 1)]; L.boite(xr-150, xr+150, -4, 0, 10, 210, 'peinture_noire', '+y'); L.col(xr-150, xr+150, -48, 0, 0, 210)
    for j in range(3):
        L.boite(xr-148, xr+148, -46, -2, 40+j*46, 43+j*46, 'fer_noir')
        for i in range(8):
            x = xr-129+i*36.8; z = 43+j*46
            if (i*3+j*5) % 7 > 1: L.boite(x-15, x+15, -40, -8, z, z+24, 'peinture_noire', '-z'); L.boite(x-15.6, x+15.6, -40.6, -30, z+18, z+20, 'laiton_mat', '-z'); L.boite(x-9, x+9, -26, -22, z+24, z+26, 'cuivre', '-z')
            else: L.boite(x-14, x+14, -8, -4.5, z+2, z+20, 'cuivre', '+y')
            L.rev([(4.6, 0), (4.6, 1.6)], (x, -4, z+34), -UY, 'laiton', 5); L.rev([(3.8, 1.5), (.1, 2.2)], (x, -4, z+34), -UY, ('email_blanc', .02), 5, False); L.barreau((x, -6.3, z+34), (x+2.4*(-1 if (i*3+j*5) % 7 > 1 else 1), -6.3, z+36), .7, .4, 'encre_rouge', UY, False)
    L.cyl((xr-150, -44, 196), (xr+150, -44, 196), 3, 'acier_poli', 8); L.fin(); lampe((985, 1090, 200), 70, (.95, .8, .55), 4, groupe='atelier'); ancre('interaction', (1010, 1110, 120), (0,-1,0), action='ratelier')
    for x, y, p in ((960, 480, 46), (1040, 720, 60)): L = Lot('Lampe_etude'); L.cyl((x, y, 196), (x, y, HP+2), .6, 'bitume', 4); L.rev([(.4, 200), (5, 197), (19, 184), (18, 183), (.4, 196)], (x, y, 0), UZ, 'peinture_verte', 14, False); archi._ampoule(L, (x, y, 194), -UZ, 3); L.fin(); lampe((x, y, 178), p*2.6, (1., .78, .5), 7, d=(0,0,-1), angle=150, groupe='atelier'); lampe((x, y, 214), p*.7, (1., .78, .5), 4, groupe='atelier')
    ancre('regard', (1012, 950, 208), (0,-1,0)) if 0 else None
    for n, p, l in (('sas', (860, 346, 0), 'porte_etude,attente'), ('attente', (930, 600, 0), 'sas,greffe'), ('greffe', (880, 830, 0), 'attente,depot'), ('depot', (880, 1095, 0), 'greffe')): ancre('chemin', p, (0,1,0), id=n, liens=l)
etude()
exporter(dict(titre='Le Guichet de la Fonderie', resume="Salle des guichets, tour du compteur et étude des Huissiers : on y paie, on y attend, on y laisse un bras.", metier='guichet', fiche='docs/ville/interieurs/bureau-de-l-huissier.md'), taille=(2400, 1980, 2160), tolerer=('Chiffre', 'Aiguille_pesee', 'Casiers'))
