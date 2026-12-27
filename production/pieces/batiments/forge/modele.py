"""Forge des Trois-Marteaux (VIL-QTM), 24 x 19,8 x 16,8 m.
Masses : halle des marteaux à pignon vitré (ouest), tour du Gros Marteau (la contre-tige du pilon bat sur le toit, entre les jambes d'un bâti en A coiffé de son cylindre de rappel), appentis
de l'ajusteur sur la venelle, chaufferie sous berceau vitré, cour à charbon et sa haute cheminée, magasin aux lingots. L'angle du carrefour est rendu
à la rue : le timbre du carrefour s'y loge, sous la vigie du chef de cadence.
Énergie : piquage sur l'Artère (mur ouest) -> séparateur d'eau -> collecteur pendu aux fermes -> trois pilons et une machine à volant.
Mouvement : volant -> pignon 18 -> grande roue 170 -> pignon 36 -> renvoi conique -> arbre de transmission et ses excentriques de distribution,
soufflet du foyer, meule de l'ajusteur. Un tour d'arbre = un coup de marteau, les trois calés à un tiers de tour.
Rejets : une colonne d'échappement par pilon, hotte et carneau vers la haute cheminée, lanterneau pour la fumée d'huile. Entretien : graisseurs, échelles, palan."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from archi import *; from machines import *; from export import exporter
import archi as ar, machines as mk, meca as mc
demarrer('forge', 'batiment')
R1 = Matrix.Rotation; T1 = lambda x=0., y=0., z=0.: Matrix.Translation((x, y, z)); PI = math.pi
_n = [0]
def compte(nom):
    """bilan des triangles par organe, avec COMPTE=1"""
    if not os.environ.get('COMPTE'): return
    dg = bpy.context.evaluated_depsgraph_get(); t = sum(sum(len(p.vertices)-2 for p in o.evaluated_get(dg).to_mesh().polygons) for o in bpy.context.scene.objects if o.type in ('MESH', 'CURVE', 'FONT') and o.get('col') != 2)
    print(f'{nom:24s} {t-_n[0]:6d}  total {t}'); _n[0] = t

# ---------------- cotes maîtresses
G, D, P = -1200., 1200., 1980.; YR = 1300.                 # rives, profondeur, mur de fond de la salle
T0, T1_ = 380., 860.; XF, HE, HF = -410., 760., 1140.      # tour ; axe, égout et faîte de la halle
BR = ('brique', .5); INT = ('brique', .85); FEU = (1., .40, .11); CADENCE = .4
toit = lambda x: HF-(HF-HE)*abs(x-XF)/790.                 # dessous du toit de la halle
AV = pan((0, 0, 0)); OU = pan((G, 0, 0), (-1, 0, 0)); ES = pan((D, 0, 0), (1, 0, 0)); AR = pan((0, P, 0), (0, 1, 0))   # OU : x local = -y ; ES : x local = y ; AR : x local = -x

# ================================================================ 1. MASSES
# ---------------- sol : plaques de fonte, brique de bout au foyer, pavé à l'entrée ouest
S = Lot('Sol'); S.boite(G, D, 0, YR, -12, -1.2, 'pave', '-z', col=True); S.boite(G, D, YR, P, -12, 0, 'pave', '-z', col=True); g = np.random.default_rng(4)
for i in range(16):
    for j in range(8):
        x0, y0 = -1164+i*145.5, 36+j*153.5; foyer_ = -520 < x0+70 < 0 and y0 > 800; m = 'refractaire' if foyer_ else 'pave' if x0 < -1000 and y0 < 600 else 'tole_rouillee' if g.random() < .08 else 'plaque_sol'; e = g.uniform(-.25, .25); S.boite(x0+.5, x0+145, y0+.5, y0+153, -2, e, m, '-z')
S.boite(G, D, 0, 36, -2, .2, 'pierre', '-z'); S.boite(G, G+36, 36, YR, -2, .2, 'pierre', '-z')
for a, b in ((-1000, -340), (-260, 340), (460, 820)): S.boite(a, b, 4, 12, -1, .9, 'fer_noir', '-z'); S.boite(a, b, 28, 33, -1, .9, 'fer_noir', '-z')
for y in (455, 515): S.boite(G, -380, y-3, y+3, -1, .8, 'acier_poli', '-z'); S.boite(G, -380, y+4, y+8, -1, .3, 'trou', '-z')      # rails noyés du chariot à lingots, de la chaussée à l'enclume
S.fin()

# ---------------- halle : façade sur rue, angle ouvert, mur ouest, mur de fond
WA = pan((-357.5, 0, 0)); xa = lambda x: x+357.5
b1 = baie(xa(-670), 0, 660, 640, 'arc', 95, True); b2 = baie(xa(40), 0, 600, 640, 'arc', 88, True)
mur(WA, 1475, HE, [b1, b2], BR, 36, INT, chants='g'); WO = pan((G, 745, 0), (-1, 0, 0)); yo = lambda y: 745-y
bo = baie(yo(480), 0, 480, 560, 'arc', 76, True); f1 = baie(yo(930), 150, 150, 350, 'arc'); f2 = baie(yo(1170), 150, 150, 350, 'arc')
mur(WO, 1110, HE, [bo, f1, f2], BR, 36, INT, chants='d')
mur(pan((-1147.5, 0, 0)), 105, HE-600, [], BR, 36, INT, z=600, col=False); mur(pan((G, 95, 0), (-1, 0, 0)), 190, HE-600, [], BR, 36, INT, z=600, col=False)
K = Lot('Linteau_angle'); K.boite(G-3, -1060, -3, 37, 578, 601, 'fer_noir'); K.boite(G-3, G+37, -3, 222, 578, 601, 'fer_noir')
K.couture((G, -3, 584), (-1064, -3, 584), 22, 1.6, 'fonte'); K.couture((G-3, 4, 584), (G-3, 218, 584), 22, 1.6, 'fonte', (-1, 0, 0)); K.fin()
mur(pan((0, YR, 0), (0, 1, 0)), 2400, 700, [], BR, 36, INT, chants=''); mur(pan((XF, YR, 0), (0, 1, 0)), 1580, 60, [], BR, 36, INT, z=700, chants='', col=False)
K = Lot('Pignon_fond'); [K.add(BR, [(G, y, HE), (T0, y, HE), (XF, y, HF)], [(2,1,0) if y == YR else (0,1,2)]) for y in (YR, YR-36)]; K.fin()
for M_, l_, z_ in ((WA, 1475, 90), ):
    soubassement(M_, l_, z_, 7, 'pierre', [b1, b2], onglets='')
soubassement(WO, 1110, 90, 7, 'pierre', [bo], onglets='d'); bandeau(WA, 1475, 690, 'pierre', 'dents'); bandeau(WO, 1110, 690, 'pierre', 'dents')

# ---------------- halle : toit, fermes, pignon vitré, lanterneau
K = Lot('Toit_halle'); yc, lt = (-70+YR+12)/2, YR+82.
for i in (0, 1): mk._pan_toit(K, T1(XF, yc)@R1(PI/2+i*PI, 4, 'Z'), lt, (-822, HE-14+8), (0, HF+8), pas=78, graine=3+i)
K.cyl((XF, -74, HF+9), (XF, YR+16, HF+9), 8, 'zinc', 8)
for s in (-1, 1): [K.boite(XF+s*u-5, XF+s*u+5, 0, YR, toit(XF+u)-17, toit(XF+u)-3, 'fer_noir', '+z-y+y') for u in (160, 330, 500, 670)]
def coupe(poly, f):
    out = []
    for p, q in zip(poly, poly[1:]+poly[:1]):
        a, b = f(p), f(q)
        if a >= 0: out.append(p)
        if (a > 0) != (b > 0) and abs(a-b) > 1e-9: t = a/(a-b); out.append((p[0]+(q[0]-p[0])*t, p[1]+(q[1]-p[1])*t))
    return out
g = np.random.default_rng(8); U = np.linspace(G, T0, 21); Z = np.arange(HE+4, HF+60, 58.)
for u0, u1 in zip(U, U[1:]):
    for w0, w1 in zip(Z, Z[1:]):
        q = coupe([(u0, w0), (u1, w0), (u1, w1), (u0, w1)], lambda p: toit(p[0])-4-p[1])
        if len(q) < 3: continue
        r = g.random(); c = tuple(range(len(q))); d = (sum(p[0] for p in q)/len(q), sum(p[1] for p in q)/len(q))
        if r < .07: K.add('tole_rouillee', [(u, 11, w) for u, w in q], [c]); continue
        if r > .965: continue
        K.add('vitre_sale', [(u, 12, w) for u, w in q], [c]); K.add(('lueur', float(.05+.17*max(0, 1-abs(d[0]+330)/900)*g.uniform(.4, 1.1))), [(u, 25, w) for u, w in q], [c])
for u in U[1:-1]: K.boite(u-2.2, u+2.2, 6, 26, HE, toit(u)-2, 'fer_noir', '-z')
for w in Z[1:]:
    a = 790*(1-(w-HE)/(HF-HE))
    if a > 20: K.boite(XF-a, XF+a, 8, 26, w-1.8, w+1.8, 'fer_noir', '-x+x')
K.boite(-1095, T0, -8, 30, HE-14, HE+5, 'fer_noir')
for y in (-58, -20):                                        # ferme de rive, en avant du pignon
    B = [V3((G-22, y, HE-16)), V3((XF, y, HF-6)), V3((T0-2, y, HE-8))]; [K.barreau(p, q, 9, 15, 'fer_noir') for p, q in zip(B, B[1:])]; K.barreau((G-22, y, HE-4), (T0-2, y, HE-4), 8, 10, 'fer_noir'); K.barreau((XF, y, HE), (XF, y, HF-8), 8, 8, 'fer_noir', UY)
    for u0, u1 in ((-.33, 0), (.33, 0), (-.33, -.33), (.33, .33), (-.66, -.33), (.66, .33), (-.66, -.66), (.66, .66)): K.barreau((XF+u0*790, y, toit(XF+u0*790)-14), (XF+u1*790, y, HE), 6, 5, 'fer_noir', UY)
    if y == -58:
        for u, w in ((-.66, toit(XF+520)-16), (-.33, toit(XF+260)-16), (0, HF-26), (.33, toit(XF+260)-16), (.66, toit(XF+520)-16), (0, HE), (-.33, HE), (.33, HE)): x = XF+u*790; K.boite(x-19, x+19, y-7, y+7, w-16, w+12, 'fer_noir'); K.rivets([(x+i, y-7, w+j) for i in (-12, 0, 12) for j in (-9, 5)], -UY, 2, 'laiton_mat', True)
[K.boite(x-5, x+5, -66, 6, HE-10, HE+2, 'fer_noir') for x in (-300, 0, 330)]
x0, x1, u0, u1 = XF-62, XF+62, 260, 1080; zb = HF-34                      # lanterneau à lames : la fumée d'huile sort là
for s in (-1, 1): [K.boite(*sorted((XF+s*58, XF+s*70)), u0, u1, zb+12+15*i, zb+14.5+15*i, 'zinc') for i in range(5)]; K.boite(*sorted((XF+s*52, XF+s*55)), u0, u1, zb-10, zb+84, 'trou'); [K.boite(*sorted((XF+s*52, XF+s*66)), y-4, y+4, zb-10, zb+88, 'fonte', '-z') for y in np.linspace(u0+4, u1-4, 7)]; K.boite(*sorted((0, s*92)), u0-20, u1+20, -4, 0, 'zinc', T=T1(XF, 0, zb+112)@R1(s*.3, 4, 'Y'))
[K.boite(XF-56, XF+56, *sorted((y, y+s*5)), zb-10, zb+92, 'tole_rouillee' if s > 0 else 'zinc') for y, s in ((u0, -1), (u1, 1))]; K.cyl((XF, u0-24, zb+114), (XF, u1+24, zb+114), 5, 'zinc', 7)
K.col(G, T0, 0, YR, HE, HE+230); K.fin(); [vapeur((XF, y, zb+70), (0, .2, 1), 1.4, .7, .7, 'fumee') for y in (420, 900)]
for y in (310, 560, 900, 1235): ferme((-1166, y, HE-8), (T0-12, y, HE-8), HF-HE-14, n=5)
gouttiere(WO, 1110, HE-26, 34, 'zinc', graine=2); compte('halle')

# ---------------- tour du Gros Marteau : pied ouvert, étage en encorbellement, beffroi à claire-voie
TA = pan((620, 0, 0)); b3 = baie(20, 0, 360, 650, 'cintre', None, True); mur(TA, 480, 704, [b3], BR, 36, INT, chants=''); soubassement(TA, 480, 90, 7, 'pierre', [b3], onglets='')
Y0 = -50.; ZT = 1190.; TV = {}
faces_t = dict(av=(pan((620, Y0, 0)), 480), g=(pan((T0, 275, 0), (-1, 0, 0)), 650), d=(pan((T1_, 275, 0), (1, 0, 0)), 650), ar=(pan((620, 600, 0), (0, 1, 0)), 480))
bv = dict(av=[baie(0, 790, 270, 320, 'cintre', verre='verre')], g=[baie(150, 900, 90, 200, 'cintre'), baie(-110, 900, 90, 200, 'cintre')], d=[baie(-150, 830, 90, 250, 'cintre'), baie(180, 830, 90, 250, 'cintre')], ar=[baie(-110, 850, 100, 240, 'cintre'), baie(110, 850, 100, 240, 'cintre')])
for k, (M_, l_) in faces_t.items():
    mur(M_, l_, ZT-704, bv[k], BR, 36, INT, z=704, chants='h', col=k == 'av'); [fenetre(M_, b, (5, 6) if k == 'av' else (2, 5), fond=False if k == 'av' else True, graine=11+int(b['x']), allumee=.8, forts=1 if k == 'av' else 0) for b in bv[k]]
    corniche(M_, l_, ZT-62, 28, 62, 'brique', 'gd', pas=108); bandeau(M_, l_, 764, 'pierre', 'larmier', (), 'gd'); [chaine_angle(M_, l_, 790, ZT-64, c, 'pierre', 42) for c in ('g' if k in ('av', 'ar') else 'd',)+(('d',) if k in ('av', 'ar') else ())] if k in ('av', 'ar') else None
K = Lot('Tour'); K.boite(T0-6, T1_+6, Y0-6, 4, 690, 706, 'fonte'); K.trajet([(T0, 2, 0), (T0, Y0, 0), (T1_, Y0, 0), (T1_, 2, 0)], [(4, 688), (12, 692), (12, 702), (5, 708)], 'pierre', bouts=False)
for x in (T0+16, 442, 838): K.bande([(-2, 540), (9, 543), (13, 572), (24, 630), (46, 676), (52, 680), (52, 691), (-2, 691)], x-9, x+9, 'fonte'); K.bosse(x-14, x+14, 520, 575, 3, 'fonte', 1); K.boulon((x, -3, 531), -UY, 3, 'acier'); K.rev([(9, -10), (12, -8), (12, 8), (9, 10)], (x, -18, 650), UX, 'fonte', 12, False)
z = ZT+14; K.boite(T0-10, T1_+10, Y0-10, 610, z-12, z, 'zinc', '-z'); K.boite(T0+20, T1_-20, Y0+20, 580, z-1, z+3, 'bitume', '-z'); K.col(T0, T1_, 0, 600, 704, ZT); xc, yc = 620., 285.
# bâti en A d'un marteau-pilon, à découvert sur le toit : la masse de la contre-tige y bat, le cylindre de rappel la coiffe
ZC = 1512.
jambe = [(240, z), (208, z+140), (146, ZC), (112, ZC), (140, z+180), (166, z+80), (176, z)]
for s in (-1, 1):
    P_ = [(xc+s*u, w) for u, w in jambe]; P_ = P_ if s > 0 else P_[::-1]
    for y in (yc-92, yc+92):
        K.prisme(P_, 26, 'fer_noir', T1(0, y+13)@ar._FA, True)
        q = y-13.4 if y < yc else y+13.4
        K.boite(*sorted((xc+s*158, xc+s*244)), y-24, y+24, z-2, z+16, 'fonte', '-z'); [K.boulon((xc+s*u, y+v, z+16), UZ, 3, 'acier') for u in (184, 228) for v in (-17, 17)]
        K.couture((xc+s*208, q, z+44), (xc+s*128, q, ZC-30), 28, 2.6, 'laiton_mat', (0, -1 if y < yc else 1, 0), True)
    for t, u in ((z+120, 190), (ZC-60, 142)): K.barreau((xc+s*u, yc-92, t), (xc+s*u, yc+92, t), 18, 14, 'fonte')
K.boite(xc-154, xc+154, yc-112, yc+112, ZC, ZC+36, 'fonte'); K.boite(xc-162, xc+162, yc-118, yc+118, ZC+32, ZC+42, 'fer_noir')
[K.boulon((xc+u, yc-118, ZC+18), -UY, 4.5, 'laiton_mat') for u in (-134, -100, 100, 134)]
K.rev([(90, ZC+42), (90, ZC+54), (74, ZC+58), (74, ZC+164), (92, ZC+168), (92, ZC+182), (38, ZC+200), (14, ZC+206)], (xc, yc, 0), UZ, 'peinture_rouge', 18)
[K.rev([(73, w-5), (78, w-5), (78, w+5), (73, w+5)], (xc, yc, 0), UZ, 'laiton', 18, False) for w in (ZC+82, ZC+138)]
K.tube(coudes([(846, 470, 700), (846, 470, ZC+110), (846, yc, ZC+110), (xc+72, yc, ZC+110)], 24), 11, 'laine_laitier', 9); mk._bride(K, (846, 470, 1215), UZ, 11); mk._bride(K, (xc+86, yc, ZC+110), UX, 11)
K.tube(coudes([(xc, yc, ZC+200), (xc, yc, ZC+226), (xc-96, yc, ZC+226), (xc-96, yc, ZC+262)], 14), 9, 'fer_noir', 8); vapeur((xc-96, yc, ZC+266), (-.2, 0, 1), 1.5, .5, 1.8, 'vapeur', CADENCE); K.fin()
garde_corps([(T0+6, Y0+6, z), (T1_-6, Y0+6, z), (T1_-6, 594, z), (T0+6, 594, z)], 100, 130, 'fer_noir', ferme=True, col=False)
compte('tour')

# ---------------- appentis de l'ajusteur, murs de la venelle, terrasse aux réservoirs
TC = pan((1030, 0, 0)); bc = baie(15, 88, 250, 300, 'arc', 40, verre='verre'); mur(TC, 340, 510, [bc], BR, 36, INT, chants='d'); fenetre(TC, bc, (5, 5), fond=False, usure=.1, graine=5, forts=2); soubassement(TC, 340, 90, 7, 'pierre', [bc], onglets='d')
K = Lot('Appentis'); [K.add(BR, [(860, y, 508), (1200, y, 508), (860, y, 690)], [(0,1,2) if y == 0 else (2,1,0)]) for y in (0, 36)]
mk._pan_toit(K, T1(0, 285)@R1(PI/2, 4, 'Z'), 640, (-1226, 502), (-858, 697), pas=64, graine=9); K.bande([(-1, 690), (6, 694), (6, 716), (-1, 720)], 0, 600, 'zinc', T=T1(860, 0, 0)@R1(PI/2, 4, 'Z')); K.trajet([(1204, -32, 0), (856, -32, 190)], [(0, 496), (4, 496), (4, 516), (0, 520)], 'fer_noir')
[K.barreau((1170, y, 490), (872, y, 676), 9, 14, 'fer_noir') for y in (60, 200, 340, 480)]; K.fin()
E1 = pan((D, 300, 0), (1, 0, 0)); E2 = pan((D, 950, 0), (1, 0, 0)); e1 = [baie(-90, 210, 110, 190, 'arc'), baie(150, 210, 110, 190, 'arc')]; e2 = [baie(-230, 230, 120, 300, 'arc'), baie(150, 230, 120, 300, 'arc')]
mur(E1, 600, 510, e1, BR, 36, INT, chants='h'); mur(E2, 700, 700, e2, BR, 36, INT, chants=''); [fenetre(E1, b, (3, 4), graine=int(b['x']), allumee=.5) for b in e1]; [fenetre(E2, b, (3, 6), graine=int(b['x']), allumee=.9) for b in e2]
soubassement(E1, 600, 80, 6, 'pierre', onglets='g'); soubassement(E2, 700, 80, 6, 'pierre'); mur(pan((1030, 600, 0)), 340, 205, [], BR, 30, INT, z=500, chants='', col=False); [pilastre(E2, x, 0, 694, 44, 14) for x in (-326, -40, 326)]; pilastre(E1, 30, 0, 500, 40, 12)
gouttiere(E1, 620, 500, 16, 'zinc', graine=5); terrasse(T0, D, 600, YR, 712, 58, col=True); voutains(T0, D, 600, YR-36, 690, 137); compte('appentis, terrasse')

# ---------------- chaufferie (nord-ouest), cour à charbon, magasin aux lingots (nord-est)
D1 = dict(o=(pan((G, 1640, 0), (-1, 0, 0)), 680), n=(pan((-750, P, 0), (0, 1, 0)), 900), e=(pan((-300, 1640, 0), (1, 0, 0)), 680))
B1 = dict(o=[baie(150, 130, 230, 380, 'cintre'), baie(-170, 130, 230, 380, 'cintre')], n=[baie(-250, 120, 260, 400, 'cintre'), baie(60, 120, 260, 400, 'cintre'), baie_porte(320, 'P4', imposte=60)], e=[baie(-180, 330, 110, 200, 'arc')])
for k, (M_, l_) in D1.items():
    mur(M_, l_, 620, B1[k], BR, 36, chants='h'); [verriere(M_, b, graine=21+i, allumee=1, usure=.14) if b['h'] > 260 and b['l'] > 200 and not b['passe'] else porte(M_, b, 'fermee', 'peinture_rouge', graine=3, detail=1) if b['passe'] else fenetre(M_, b, graine=i, allumee=.7) for i, b in enumerate(B1[k])]
    if k != 'e': soubassement(M_, l_, 100, 7, 'pierre', [b for b in B1[k] if b['passe']], onglets='d' if k == 'o' else 'gd'); corniche(M_, l_, 556, 30, 64, 'brique', 'g' if k == 'o' else 'gd', pas=150)
[pilastre(D1['o'][0], x, 0, 556, 46, 14) for x in (-312, -10, 312)]; [pilastre(D1['n'][0], x, 0, 556, 46, 14) for x in (-422, -92, 214, 422)]
verriere_halle(G+14, -314, YR+6, P-14, 632, 190, 150, graine=6)
D3 = dict(n=(pan((850, P, 0), (0, 1, 0)), 700), e=(pan((D, 1640, 0), (1, 0, 0)), 680), o=(pan((500, 1640, 0), (-1, 0, 0)), 680))
facade(*D3['n'], 2, 'cendre', ['QF.', 'DDF'], graine=14, allumee=.5, onglets='gd', h_niveau=345, rdc=400, corniche_=False, conduites=False, descentes='g')
facade(*D3['e'], 2, 'cendre', ['F.S', 'DF.'], graine=9, allumee=.4, onglets='gd', h_niveau=345, rdc=400, corniche_=False, conduites=False, descentes='')
mur(*D3['o'], 745, [baie(120, 420, 110, 190, 'arc')], BR, 36, chants=''); fenetre(D3['o'][0], baie(120, 420, 110, 190, 'arc'), graine=3, allumee=1)
K = Lot('Toit_magasin'); [mk._pan_toit(K, T1(850, 0)@R1(a, 4, 'Z'), 752, p, q, pas=68, graine=i) for i, (a, p, q) in enumerate(((0, (1284, 738), (1640, 925)), (PI, (-2004, 733), (-1640, 925))))]; K.cyl((472, 1640, 927), (1228, 1640, 927), 6, 'zinc', 8)
[K.add(BR, [(x, 1300, 742), (x, P, 742), (x, 1640, 918)], [(0,1,2) if x == D else (2,1,0)]) for x in (500, D)]; K.fin()
gm = baie(0, 0, 320, 300, 'droit', passe=True, nu=True); mur(pan((100, P, 0), (0, 1, 0)), 800, 330, [gm], BR, 40, 'brique', chants='h'); CO = pan((100, P, 0), (0, 1, 0)); soubassement(CO, 800, 70, 6, 'pierre', [gm])
K = Lot('Cour', CO); K.bande([(-46, 328), (6, 328), (8, 336), (-20, 346), (-48, 336)], -400, 400, 'pierre'); K.boite(-172, 172, -4, 44, 300, 330, 'fer_noir')
for s in (-1, 1): [K.boite(*sorted((s*(6+15*i), s*(8.4+15*i))), 16, 18.4, 8, 292, 'fer_noir') for i in range(11)]; [K.boite(*sorted((s*3, s*160)), 14, 20, w-3, w+3, 'fer_noir') for w in (14, 100, 190, 286)]; K.barreau((s*6, 17, 18), (s*158, 17, 284), 5, 2, 'fer_noir', UY); K.boite(*sorted((s*4, s*60)), 13, 21, 14, 100, 'tole_rouillee')
K.boite(-10, 10, 10, 20, 128, 150, 'laiton'); K.col(-160, 160, 10, 24, 0, 300); K.fin()
haute_cheminee((-60, 1610, 0), 1640, 104, 63, 250, 18, graine=3)
K = Lot('Carneau'); a, b = V3((-215, 1240, 590)), V3((-90, 1530, 590)); K.cyl(a, b, 40, 'tole', 14); [K.rev([(40, -4), (46, -4), (46, 4), (40, 4)], a.lerp(b, t), b-a, 'fer_noir', 14, False) for t in (.26, .5, .74)]; K.barreau((-160, 1385, 0), (-160, 1385, 552), 12, 12, 'fer_noir'); K.boite(-190, -130, 1355, 1415, -2, 8, 'fonte', '-z'); K.fin()
g = np.random.default_rng(2); n = 9; V = []                                                                          # tas de charbon de la cour
for j in range(n):
    for i in range(n): u, v = i/(n-1), j/(n-1); h_ = 150*max(0, math.sin(PI*u))**.8*max(0, math.sin(PI*v))**.8*g.uniform(.75, 1.15); V.append((200+280*u+g.uniform(-8, 8), 1370+400*v+g.uniform(-8, 8), h_-2))
maillage('Tas_charbon', V, [(j*n+i, j*n+i+1, (j+1)*n+i+1, (j+1)*n+i) for j in range(n-1) for i in range(n-1)], 'charbon', lisse=10.); boite_col((340, 1570, 60), (240, 340, 120))
noria(D1['e'][0], 140, 0, 700, coups=.12); compte('arrières')

# ---------------- vigie du chef de cadence, à l'angle du carrefour, au-dessus du timbre
K = Lot('Vigie', T1(-1150, 64)); o = (0, 0, 0); w8 = PI/8; r = 104.                                          # lanterne de fonte à huit pans : le chef de cadence y règle les trois coups
K.rev([(7, 560), (13, 566), (13, 578), (30, 600), (52, 640), (88, 690), (r+8, 702), (r+8, 716)], o, UZ, 'fonte', 8); [K.barreau((13*math.cos(t), 13*math.sin(t), 572), ((r+2)*math.cos(t), (r+2)*math.sin(t), 698), 7, 9, 'fonte', V3((-math.sin(t), math.cos(t), 0))) for t in np.arange(8)*PI/4]
K.rev([(r, 716), (r, 806), (r+7, 808), (r+7, 818), (r-2, 820)], o, UZ, 'peinture_verte', 8, False); K.rev([(r-10, 816), (r-10, 950)], o, UZ, 'vitre_sale', 8, False); K.rev([(r-22, 816), (r-22, 950)], o, UZ, ('lueur', .2), 8, False)
for i in range(8):
    t = i*PI/4; A = R1(t+PI/8, 4, 'Z')@base3((r*math.cos(PI/8), 0, 0), UY, UX); K.cyl((r*math.cos(t), r*math.sin(t), 806), (r*math.cos(t), r*math.sin(t), 954), 4.5, 'fonte', 6); K.suit([(-28, 730), (28, 730), (28, 794), (-28, 794)], [(0, -3), (2.4, -3), (2.4, 2), (0, 3)], 'fonte', True, T=R1(t+PI/8, 4, 'Z')@pan((r*math.cos(PI/8), 0, 0), (1, 0, 0)))
    for u in (-14, 14): K.boite(u-1, u+1, 818, 950, -11, -7, 'fer_noir', T=A)
    K.boite(-38, 38, 884, 887, -11, -7, 'fer_noir', T=A)
K.rev([(r-8, 948), (r+5, 950), (r+5, 962), (r+20, 970), (r+20, 976), (46, 1022), (22, 1034)], o, UZ, 'zinc', 8); [K.tube([((r+20)*math.cos(t), (r+20)*math.sin(t), 977), (46*math.cos(t), 46*math.sin(t), 1023)], 2.4, 'zinc', 4) for t in np.arange(8)*PI/4]
K.rev([(22, 1030), (22, 1062), (30, 1064), (30, 1068), (8, 1086), (3, 1088)], o, UZ, 'zinc', 10); K.rev([(23, 1032), (23, 1066)], o, UZ, 'trou', 10, False); K.fin()
compte('vigie')

# ================================================================ 2. MACHINES
I4 = Matrix(); PXZ = lambda x, y, z=0.: T1(x, y, z)@ar._FA; PYZ = lambda x, y, z=0.: base3((x, y, z), UY, UX)
def bords(L, C, T, w, e, mat, ferme=True, sauf=()):
    """semelles rivées sur la tranche d'un flasque : contour C du plan de T, largeur w selon la normale"""
    n = T.to_3x3()@UZ; Q = [T@V3((u, v, 0)) for u, v in C]
    for i, (a, b) in enumerate(zip(Q, Q[1:]+Q[:1])):
        if i in sauf or (not ferme and i == len(Q)-1): continue
        L.barreau(a, b, w, e, mat, (b-a).cross(n), False)
def manette(x, y, z0, z1, d=(0, -1, 0)):
    """levier de conduite d'un pilon, poignée de laiton polie par la pince du pilonnier"""
    L = Lot('Manette'); L.boite(x-9, x+9, y-7, y+7, 0, 6, 'fonte', '-z'); L.cyl((x, y, 4), (x, y, z0-6), 3, 'fer_noir', 7); L.rev([(6, -5), (6, 5)], (x, y, z0-4), UX, 'fonte', 10); L.barreau((x, y, z0-4), V3((x, y, z0-4))+V3(d)*34+UZ*30, 4, 2.4, 'acier'); L.rev([(1.6, 0), (2.6, 3), (2.6, 15), (1.4, 18)], V3((x, y, z0-4))+V3(d)*30+UZ*27, V3(d)*.75+UZ*.66, 'laiton', 8); L.cyl((x+4, y, z0-2), (x+4, y, z1), 1.5, 'acier_poli', 6); L.fin()
    ancre('interaction', V3((x, y, z0+20))+V3(d)*34, V3(d)*-1, action='marteau')
def cylindre(L, x, y, z0, z1, r, mat='peinture_verte'):
    """cylindre à vapeur debout, cerclé de laiton : presse-étoupe dessous, couvercle boulonné, graisseur"""
    L.rev([(r*1.28, z0), (r*1.28, z0+5), (r, z0+6), (r, z1-7), (r*1.26, z1-6), (r*1.26, z1), (r*.95, z1+2), (r*.6, z1+9), (.3, z1+11)], (x, y, 0), UZ, mat, 18); mk._cercles(L, (x, y, 0), UZ, r-.2, np.linspace(z0+.2*(z1-z0), z1-.2*(z1-z0), 3), 'laiton', 18, 1.8, 1.3); [L.boulon((x+r*1.14*math.cos(t), y+r*1.14*math.sin(t), z1), UZ, 2, 'acier') for t in np.arange(10)*PI/5]
    L.rev([(r*.42, z0-12), (r*.42, z0-3), (r*.6, z0-2), (r*.6, z0+1)], (x, y, 0), UZ, 'bronze', 10); L.rev([(1.6, 0), (1.6, 5), (4, 6), (4, 14), (.3, 16)], (x+r*.4, y-r*.4, z1+6), UZ, 'laiton', 8)
def echap(x, y, z0, z1, r=11., mat='tole', coups=CADENCE):
    """colonne d'échappement d'un pilon : traverse le toit par une souche de zinc, crache à chaque coup"""
    L = Lot('Echappement_pilon'); zt = toit(x) if x < T0 else 712; L.cyl((x, y, z0), (x, y, z1), r, mat, 12); [mk._bride(L, (x, y, z), UZ, r) for z in (z0+30, zt-60, zt+90) if z < z1-30]; L.rev([(r*3, zt-14), (r*2.2, zt+16), (r*1.05, zt+34)], (x, y, 0), UZ, 'zinc', 12, False); L.rev([(r*1.02, z1-8), (r*1.4, z1-5), (r*1.4, z1+2), (r*.9, z1+4)], (x, y, 0), UZ, 'fer_noir', 12, False); L.rev([(r*1.1, z1+1), (.1, z1+1)], (x, y, 0), UZ, 'trou', 10, False)
    [L.barreau((x+r*1.1*math.cos(t), y+r*1.1*math.sin(t), z1-4), (x+r*1.5*math.cos(t), y+r*1.5*math.sin(t), z1+22), 2.4, 1, 'fer_noir') for t in (.4, 2.5, 4.6)]; L.rev([(r*1.9, z1+19), (r*1.8, z1+22), (.3, z1+40)], (x, y, 0), UZ, 'zinc', 12); [L.cyl((x, y, zt+(z1-zt)*.62), (x+s*95, y+u*60, toit(x+s*95)+4 if x < T0 else 712), .8, 'acier', 4) for s, u in ((-1, -1), (1, -1), (0, 1.6))]; L.fin(); vapeur((x, y, z1+14), (0, 0, 1), 2.4, .3, 3., 'vapeur', coups)
def frappe(x, y, z, l=16., w=48., h=12.):
    """lingot au rouge sur l'enclume, éclats à chaque coup"""
    L = Lot('Lingot'); L.boite(x-l/2, x+l/2, y-w*.45, y+w*.55, z, z+h, ('braise', .9)); L.boite(x-l/2+3, x+l/2-3, y+w*.5, y+w*.5+24, z+2, z+h-2, ('braise', .35)); L.cyl((x, y+w*.5+20, z+h/2), (x, y+w*.5+170, z+h/2-2), 3, 'fer_noir', 7); L.barreau((x, y+w*.5+140, z+h/2-4), (x, y+w*.5+140, 0), 6, 6, 'fer_noir', UY); L.boite(x-18, x+18, y+w*.5+126, y+w*.5+154, -1, 4, 'fonte'); L.fin(); lampe((x, y-28, z+16), 90, FEU, 5, groupe='forge'); vapeur((x, y, z+h), (0, -.35, 1), 1.3, .05, 3.2, 'etincelles', CADENCE)

def pilon_arcade(x, y, ph):
    """pilon n° 1, double jambage en arcade, fonte grise : le plus vieux, un jambage éclissé"""
    L = Lot('Pilon_1', T1(x, y)); L.boite(-172, 172, -58, 58, -2, 14, 'fonte', '-z'); C = [(108,14), (152,14), (147,60), (122,200), (106,330), (102,432), (46,432), (46,250), (62,180), (92,110), (106,60)]; C2 = [(-a, b) for a, b in C[::-1]]
    for c in (C, C2): L.prisme(c, 22, 'fonte', PXZ(0, 11), True); bords(L, c, PXZ(0, 0), 52, 6, 'fonte', sauf=(5, 0) if c is C else (4, 9))
    [L.boulon((s*u, v, 14), UZ, 4, 'acier') for s in (-1, 1) for u in (112, 160) for v in (-44, 44)]
    L.boite(-128, 128, -40, 40, 430, 470, 'fonte'); L.boite(-134, 134, -44, 44, 462, 474, 'fonte'); [L.boulon((s*u, -41, 451), -UY, 4, 'acier') for s in (-1, 1) for u in (60, 112)]
    L.boite(118, 134, -30, -11, 180, 300, 'tole_rouillee', T=R1(-.11, 4, 'Y')@T1(-30, 0, 0)); [L.boulon((116+a, -31, b), -UY, 2.6, 'laiton') for a, b in ((-1, 196), (12, 200), (-8, 284), (5, 288))]             # éclisse posée après la fissure de 91
    L.rev([(78, -2), (70, 30), (52, 62), (50, 66)], (0, 0, 0), UZ, 'fonte', 4); L.boite(-34, 34, -30, 30, 60, 80, 'acier'); L.boite(-24, 24, -27, 27, 79, 92, 'acier_poli')
    for s in (-1, 1): L.boite(*sorted((s*36, s*47)), -12, 12, 176, 432, 'acier_poli')
    cylindre(L, 0, 0, 474, 632, 36); L.boite(36, 70, -18, 18, 512, 612, 'peinture_verte'); L.boite(33, 73, -21, 21, 556, 562, 'laiton'); L.cyl((52, 0, 612), (52, 0, 690), 7, 'cuivre', 10); mk._vanne(L, (52, 0, 640), UZ, -UY, 6, 14); mk._manometre(L, (-20, -44, 610), -UY, 8); L.cyl((-20, -42, 610), (-20, -30, 596), 1.2, 'cuivre', 5)
    L.tube(coudes([(-34, 0, 600), (-78, 0, 600), (-78, 40, 600), (-78, 40, 660)], 12), 11, 'fer_noir', 10, bouts=True); L.bosse(-46, 46, 438, 460, 1.6, 'laiton_mat', .5, -39.6); L.fin(); grille_huit('AINE', T1(x, y-41.1, 449), pas=2.6, r=.7, plaque=None)
    A = Lot('Masse_1', T1(x, y)); zb = 104+58; A.boite(-35, 35, -25, 25, zb+16, zb+108, 'fonte'); A.boite(-24, 24, -20, 20, zb, zb+17, 'acier_poli'); [A.boite(*sorted((s*33, s*36.4)), -17, 17, zb+q, zb+q+22, 'bronze') for s in (-1, 1) for q in (24, 78)]; A.boite(-30, 30, -26, 26, zb+58, zb+66, 'laiton_mat'); A.rev([(18, 0), (12, 10), (7, 12)], (0, 0, zb+106), UZ, 'acier', 10, False); A.cyl((0, 0, zb+106), (0, 0, zb+360), 7, 'acier_poli', 10); anime(A.fin(), I4, (x, y, zb), UZ, 'glisse', CADENCE, 56, ph, nom='masse_1')
    echap(x-78, y+40, 655, 1240, 11); frappe(x, y, 92); vapeur((x+8, y-20, 466), (.2, -.5, -.6), .8, .08, 1.2, 'vapeur', CADENCE); manette(x-168, y-66, 108, 180); L = Lot('Tringle'); L.cyl((x-164, y-66, 176), (x-164, y-66, 520), 2.2, 'acier_poli', 6); L.barreau((x-164, y-66, 518), (x-36, y-6, 545), 4, 2.4, 'acier'); L.fin()
    [boite_col((x+s*128, y, 210), (54, 60, 420)) for s in (-1, 1)]; boite_col((x, y, 50), (120, 90, 100)); ancre('poste', (x-168, y-150, 0), (.3, 1, 0), metier='pilonnier')
def pilon_cygne(x, y, ph):
    """pilon n° 2, bâti en col de cygne peint en rouge : on tourne autour, la pièce entre de trois côtés"""
    L = Lot('Pilon_2', T1(x, y)); C = [(-84,14), (150,14), (150,70), (126,130), (118,260), (112,380), (92,440), (50,476), (-76,476), (-84,456), (-84,398), (-46,384), (4,350), (30,290), (30,190), (6,120), (-30,80), (-84,70)]
    L.boite(-92, 92, -110, 172, -2, 14, 'fonte', '-z'); [L.boulon((s*78, v, 14), UZ, 4, 'acier') for s in (-1, 1) for v in (-90, 30, 150)]
    for q in (-34, 26): L.prisme(C, 8, 'peinture_rouge', PYZ(q, 0), True)
    bords(L, C, PYZ(0, 0), 92, 7, 'peinture_rouge', sauf=(0,)); [L.boulon((-34.6, a, b), -UX, 2.6, 'acier') for a, b in ((74, 40), (96, 160), (84, 260), (78, 360), (30, 430), (-50, 430))]; [L.boulon((34.6, a, b), UX, 2.6, 'acier') for a, b in ((74, 40), (96, 160), (84, 260), (78, 360), (30, 430), (-50, 430))]
    L.rev([(66, 12), (58, 40), (46, 70), (44, 72)], (0, -40, 0), UZ, 'fonte', 4); L.boite(-26, 26, -66, -14, 70, 92, 'acier_poli')
    for s in (-1, 1): L.boite(*sorted((s*33, s*42)), -52, -28, 200, 396, 'acier_poli'); L.barreau((s*38, -38, 212), (s*38, 40, 226), 12, 9, 'fonte'); L.boite(*sorted((s*30, s*46)), -58, -24, 384, 400, 'fonte')
    cylindre(L, 0, -40, 478, 640, 32, 'peinture_noire'); L.boite(32, 66, -56, -20, 512, 606, 'peinture_noire'); L.boite(30, 69, -59, -17, 556, 562, 'laiton'); L.cyl((50, -38, 606), (50, -38, 690), 7, 'cuivre', 10); mk._vanne(L, (50, -38, 638), UZ, -UY, 6, 14); L.tube(coudes([(-30, -40, 600), (-64, -40, 600), (-64, 40, 600), (-64, 40, 660)], 12), 10, 'fer_noir', 10, bouts=True); mk._manometre(L, (0, -80, 560), -UY, 9); L.cyl((0, -78, 560), (0, -70, 560), 1.4, 'cuivre', 5)
    L.fin(); A = Lot('Masse_2', T1(x, y-40)); zb = 104+46; A.boite(-31, 31, -23, 23, zb+14, zb+92, 'acier'); A.boite(-22, 22, -19, 19, zb, zb+15, 'acier_poli'); A.boite(-34, 34, -26, 26, zb+46, zb+54, 'laiton_mat'); A.rev([(16, 0), (10, 9), (6.4, 11)], (0, 0, zb+90), UZ, 'acier', 10, False); A.cyl((0, 0, zb+90), (0, 0, zb+370), 6.4, 'acier_poli', 10); anime(A.fin(), I4, (x, y-40, zb), UZ, 'glisse', CADENCE, 45, ph, nom='masse_2')
    echap(x-64, y+40, 655, 1120, 10, 'tole_rouillee'); frappe(x, y-40, 92, 12, 34, 11); vapeur((x, y-60, 470), (-.3, -.6, -.4), .7, .08, 1.2, 'vapeur', CADENCE); manette(x+112, y-90, 108, 150); boite_col((x, y+90, 230), (84, 110, 460)); boite_col((x, y-30, 48), (110, 150, 96)); ancre('poste', (x+112, y-168, 0), (-.4, 1, 0), metier='pilonnier')
def gros_marteau(x, y, ph):
    """le Gros Marteau : portique riveté de 7 m, cylindre logé dans la tour, contre-tige qui sort par le toit et porte la tête en T"""
    L = Lot('Gros_marteau', T1(x, y)); A0, B0, A1, B1_, ZH = 122, 104, 92, 72, 660; pt = lambda sx, sy, t: V3((sx*(A0+(A1-A0)*t), sy*(B0+(B1_-B0)*t), 8+(ZH-8)*t))
    L.boite(-160, 160, -134, 134, -2, 8, 'fonte', '-z')
    for sx in (-1, 1):
        for sy in (-1, 1):
            a, b = pt(sx, sy, 0), pt(sx, sy, 1); L.barreau(a, b, 24, 24, 'fer_noir', UY); [L.barreau(a+V3((sx*u, sy*v, 0)), b+V3((sx*u, sy*v, 0)), 5, 5, 'fonte', UY, False) for u, v in ((11, 11), (-11, 11), (11, -11))]; L.boite(a.x-22, a.x+22, a.y-22, a.y+22, 7, 20, 'fonte'); [L.boulon((a.x+u, a.y+v, 20), UZ, 2.6, 'acier') for u in (-16, 16) for v in (-16, 16)]; L.couture(a+V3((0, sy*12.4, 30)), b+V3((0, sy*12.4, -10)), 26, 1.7, 'laiton_mat', (0, sy, 0), True)
        for t0, t1 in ((.14, .5), (.5, .97)): L.barreau(pt(sx, -1, t0), pt(sx, 1, t1), 8, 2.4, 'fer_noir', UX, False); L.barreau(pt(sx, 1, t0), pt(sx, -1, t1), 8, 2.4, 'fer_noir', UX, False)
        for t in (.14, .5): L.barreau(pt(sx, -1, t), pt(sx, 1, t), 12, 10, 'fer_noir')
        L.boite(*sorted((sx*61, sx*75)), -17, 17, 240, ZH, 'acier_poli'); [L.boite(*sorted((sx*70, sx*110)), -9, 9, z-8, z+8, 'fonte') for z in (330, 470, 610)]
    for sy in (-1, 1): L.barreau(pt(-1, sy, .66), pt(1, sy, .98), 9, 2.4, 'fer_noir', UY, False); L.barreau(pt(1, sy, .66), pt(-1, sy, .98), 9, 2.4, 'fer_noir', UY, False); L.barreau(pt(-1, sy, .64), pt(1, sy, .64), 13, 12, 'fer_noir'); L.bosse(-46, 46, 414, 440, 2, 'laiton_mat', .6, (-B0-(B1_-B0)*.64-7) if sy < 0 else 60)
    L.boite(-120, 120, -96, 96, ZH-2, ZH+48, 'fonte'); L.boite(-128, 128, -104, 104, ZH+40, ZH+52, 'fonte'); L.couture((-114, -96, ZH+20), (114, -96, ZH+20), 24, 2.4, 'laiton_mat')
    L.rev([(104, -2), (92, 40), (70, 74), (68, 78)], (0, 0, 0), UZ, 'fonte', 4); L.boite(-44, 44, -38, 38, 72, 96, 'acier'); L.boite(-32, 32, -33, 33, 95, 106, 'acier_poli'); cylindre(L, 0, 0, ZH+54, ZH+300, 56, 'peinture_rouge')
    L.rev([(22, ZH+306), (22, ZH+322), (14, ZH+326)], (0, 0, 0), UZ, 'bronze', 12); L.boite(54, 92, -22, 22, ZH+110, ZH+250, 'peinture_rouge'); L.boite(52, 95, -25, 25, ZH+176, ZH+184, 'laiton'); L.tube(coudes([(74, 0, ZH+248), (74, 0, ZH+300), (74, 185, ZH+300), (74, 185, 690)], 16), 10, 'cuivre', 10, bouts=True); mk._manometre(L, (0, -68, ZH+190), -UY, 16); L.cyl((0, -66, ZH+190), (0, -50, ZH+180), 2, 'cuivre', 6); L.rev([(30, 1178), (30, 1212), (16, 1218)], (0, 0, 0), UZ, 'bronze', 12, False)
    L.fin(); A = Lot('Masse_3', T1(x, y)); zb = 120+70; A.boite(-58, 58, -42, 42, zb+20, zb+160, 'fonte'); A.boite(-34, 34, -34, 34, zb, zb+21, 'acier_poli'); [A.boite(*sorted((s*56, s*61)), -24, 24, zb+q, zb+q+30, 'bronze') for s in (-1, 1) for q in (28, 124)]; A.boite(-60, 60, -44, 44, zb+84, zb+96, 'laiton_mat'); A.rivets([(u, -44, zb+90) for u in (-48, -16, 16, 48)], -UY, 2.6, 'acier'); A.rev([(26, 0), (17, 14), (10, 17)], (0, 0, zb+158), UZ, 'acier', 12, False); A.cyl((0, 0, zb+158), (0, 0, 1590), 15, 'acier_poli', 10)
    A.boite(-92, 92, -56, 56, 1316, 1444, 'acier'); A.boite(-102, 102, -60, 60, 1284, 1318, 'fonte'); A.boite(-66, 66, -46, 46, 1270, 1286, 'acier_poli'); A.boite(-95, 95, -59, 59, 1378, 1398, 'laiton_mat'); A.rivets([(u, -59, 1388) for u in (-72, -36, 0, 36, 72)], -UY, 4, 'acier'); A.boite(-44, 44, -40, 40, 1442, 1470, 'bronze'); anime(A.fin(), I4, (x, y, zb), UZ, 'glisse', CADENCE, 70, ph, nom='gros_marteau')
    frappe(x, y, 106, 26, 58, 16); [boite_col((x+s*108, y+u*88, 200), (40, 40, 400)) for s in (-1, 1) for u in (-1, 1)]; boite_col((x, y, 55), (170, 150, 110)); vapeur((x, y-30, ZH-10), (0, -.7, -.5), 1., .1, 1.4, 'vapeur', CADENCE); vapeur((x, y, 1222), (.4, 0, 1), 1.4, .16, 1.6, 'vapeur', CADENCE); ancre('poste', (x, y-190, 0), (0, 1, 0), metier='maitre marteleur')
pilon_arcade(-670, 285, 0.); pilon_cygne(40, 285, .333); gros_marteau(620, 285, .667); compte('pilons')
echappement(pan((T1_, 470, 0), (1, 0, 0)), 0, 640, 1500, 15, 34, graine=2, rythme=CADENCE); K = Lot('Echap_3'); K.tube(coudes([(566, 320, 900), (566, 420, 900), (880, 420, 900), (880, 470, 900)], 18), 12, 'fer_noir', 10, bouts=True); K.fin()

# ---------------- machine à volant, grand train d'engrenages, renvoi conique, arbre
XM, YM, ZM, YE = 300., 1120., 167., 1183.; W0 = -.8
K = Lot('Massif'); K.boite(168, 700, 1054, 1200, -2, 41, 'brique', '-z'); K.boite(164, 704, 1050, 1204, 36, 42, 'pierre'); K.boite(286, 314, 1186, 1212, 41, 155, 'fonte'); mk._palier(K, (XM, 1202, ZM), UY, 6.4, 14); K.cyl((XM, 1150, ZM), (XM, 1216, ZM), 6, 'acier_poli', 10); K.col(168, 700, 1054, 1200, 0, 41); K.fin()
mo = machine_a_volant(I4, XM, 41, 119, YM, tours=W0, vapeur_=False)
A = base3((XM, YE, ZM), UX, -UY); DZ = (18, 170, 36); W = W0; ph = 0.
for i, (n, mt, ep) in enumerate(zip(DZ, ('acier', 'laiton_mat', 'bronze'), (12, 10, 13))):
    mk._roue_dentee(('Pignon_moteur', 'Grande_roue', 'Pignon_arbre')[i], I4, A.translation, -UY, 2., n, ep, mt, W, ph, UX, bras=8)
    if i < 2: A, ph = mc.engrener(A, 2., n, DZ[i+1], PI/2, ph); W = -W*n/DZ[i+1]
CR = V3((XM, YE, ZM+188)); ZA = ZM+188+206; YL = 560.
K = Lot('Support_roue'); K.cyl(CR-UY*14, CR+UY*80, 9, 'acier_poli', 12); mk._palier(K, CR+UY*34, UY, 9, 0)
for s in (-1, 1): K.barreau(CR+V3((s*6, 34, -8)), CR+V3((s*62, 34, -188)), 16, 14, 'fonte', UY); K.boite(XM+s*62-18, XM+s*62+18, YE+20, YE+48, 160, 176, 'fonte'); K.barreau(CR+V3((s*62, 34, -188)), (XM+s*62, YE+34, 40), 16, 14, 'fonte', UY)
K.barreau(CR+V3((-40, 34, -118)), CR+V3((40, 34, -118)), 10, 10, 'fonte'); K.boite(XM-30, XM+30, 1236, 1268, CR.z-26, CR.z+26, 'fonte'); [K.boulon((XM+a*22, 1235, CR.z+b*18), -UY, 3, 'acier') for a in (-1, 1) for b in (-1, 1)]
for y in (1206, 880, 640): K.boite(XM-15, XM+15, y-7, y+7, ZA+10, HE-6, 'fonte'); mk._palier(K, (XM, y, ZA), UY, 4.6, 0); K.boite(XM-26, XM+26, y-12, y+12, HE-18, HE-6, 'fer_noir')
K.barreau((XM-30, 880, HE-10), (T0-12, 880, HE-10), 16, 10, 'fer_noir'); [K.boite(180, T0, y-6, y+6, HE-22, HE-8, 'fer_noir') for y in (640, 1206)]; K.boite(176, 188, 556, 1240, HE-24, HE-8, 'fer_noir'); K.fin()
garde_corps([(120, 1040, 0), (720, 1040, 0)], 100, 150, 'fer_noir'); ancre('interaction', (440, 1036, 90), (0, 1, 0), action='graisser')
def conique(nom, S_, axe, xref, z, tours, ph, mat, parent=None):
    """roue conique à 45°, module 20 mm au grand bout, sommet du cône en S_, axe vers l'extérieur"""
    g_ = PI/z; rp = z*1.; T = base3(S_, xref, axe)@R1(ph, 4, 'Z'); V = []; F = []; m_ = 5
    for k in (1., .68):
        for i in range(z):
            for r_, a in ((rp-2.3, -.74), (rp+1.9, -.27), (rp+1.9, .27), (rp-2.3, .74)): q = r_*k; V.append((q*math.cos((2*i+a)*g_), q*math.sin((2*i+a)*g_), rp*k-(r_-rp)*k*.9))
    n = 4*z; F = [(i, (i+1) % n, n+(i+1) % n, n+i)[::-1] for i in range(n)]+[tuple(range(n)), tuple(range(2*n-1, n-1, -1))]; L = Lot(nom); L.add(mat, V, F, T=T); d = V3(axe); L.rev([(10, 0), (12, 2), (12, 14), (8, 16)], V3(S_)+d*(rp-1), d, mat, 12); return anime(L.fin(), I4, S_, axe, 'tourne', tours, nom=nom)
SX = V3((XM, YL, ZA)); w_ = -W; c1 = math.atan2(*reversed([(-UX).dot(UX), (-UX).dot(UY.cross(UX))])); conique('Conique_menante', SX, UY, UX, 24, w_, c1, 'bronze'); c2 = math.atan2(UY.dot((-UX).cross(UY)), UY.dot(UY)); conique('Conique_menee', SX, -UX, UY, 24, -w_, c2+PI/24, 'laiton_mat')
A = Lot('Arbre_long'); A.cyl(SX+UY*34, (XM, YE+30, ZA), 4.6, 'acier_poli', 10); [A.rev([(9, -8), (9, 8)], (XM, y, ZA), UY, 'fonte', 10) for y in (760, 1000)]; [A.boite(XM-10, XM+10, y-3, y+3, ZA-10, ZA+10, 'laiton') for y in (760, 1000)]; anime(A.fin(), I4, (XM, YL, ZA), UY, 'tourne', w_, nom='arbre_long')
def poulie(L, x, ra, l=13): L.rev([(ra-2.4, -l/2), (ra, -l/2), (ra+.7, 0), (ra, l/2), (ra-2.4, l/2), (ra-2.4, -l/2)], (x, YL, ZA), UX, 'fonte', 20, False); mk._rayons(L, V3((x, YL, ZA)), UX, 4, ra-1.6, 5, 7, 2.6, 'fonte'); L.rev([(8, -8), (8, 8)], (x, YL, ZA), UX, 'fonte', 10)
A = Lot('Arbre_transmission'); A.cyl((-1112, YL, ZA), (1004, YL, ZA), 4.4, 'acier_poli', 10); poulie(A, -955, 15); poulie(A, 960, 30); poulie(A, -330, 34); poulie(A, 210, 26); [A.rev([(11, -10), (11, -1), (8, 0), (11, 1), (11, 10)], (x, YL, ZA), UX, 'fonte', 10) for x in (-760, -180, 470)]
EXC = [(-618, 0.), (90, .333), (724, .667)]; tph = lambda f: 2*PI*f
for x, f in EXC: o = V3((x, YL+5*math.sin(tph(f)), ZA+5*math.cos(tph(f)))); A.rev([(15, -5), (15, 5)], o, UX, 'acier', 16); A.rev([(9, -9), (9, 9)], (x, YL, ZA), UX, 'fonte', 10)
anime(A.fin(), I4, (0, YL, ZA), UX, 'tourne', w_, nom='arbre_transmission')
for x, f in EXC:                                            # barres d'excentrique : elles poussent le tiroir de chaque pilon
    B = Lot('Barre_excentrique'); B.rev([(15.4, -4), (21, -4), (21, 4), (15.4, 4)], (x, YL, ZA), UX, 'bronze', 14, False); yb = 303 if x < 0 else 265 if x < 200 else 372; B.barreau((x, YL-20, ZA), (x, yb-8, ZA), 5, 5, 'acier_poli'); B.boite(x-6, x+6, YL-34, YL-18, ZA-7, ZA+7, 'bronze'); anime(B.fin(), I4, (x, YL, ZA), -UY, 'glisse', w_, 5, f+.0, nom='barre_excentrique')
K = Lot('Renvoi_3'); K.rev([(9, -8), (9, 8)], (724, 372, ZA), UX, 'fonte', 10); K.boite(700, 716, 360, 384, ZA-12, ZA+12, 'fonte'); K.barreau((708, 372, ZA), (708, 366, 700), 6, 6, 'fonte'); K.fin(); B = Lot('Tige_tiroir_3'); B.cyl((724, 364, ZA+4), (712, 300, 775), 2.4, 'acier_poli', 7); anime(B.fin(), I4, (724, 364, ZA), UZ, 'glisse', w_, 4, .4, nom='tige_tiroir_3')
K = Lot('Chaises_pendantes')
for x in (-1096, -870, -540, -240, 130, 340): mk._palier(K, (x, YL, ZA), UX, 4.6, 0); [K.barreau((x, YL+s*8, ZA+4), (x, YL+s*34, HE-12), 9, 6, 'fonte', UX) for s in (-1, 1)]; K.boite(x-12, x+12, YL-46, YL+46, HE-18, HE-6, 'fonte'); K.barreau((x, YL-20, ZA+90), (x, YL+20, ZA+90), 5, 4, 'fonte')
for x in (560, 830, 994): mk._palier(K, (x, YL, ZA), UX, 4.6, 0); [K.barreau((x, YL+s*8, ZA+4), (x, YL+s*18, 672), 9, 6, 'fonte', UX) for s in (-1, 1)]; K.boite(x-12, x+12, YL-28, YL+28, 662, 672, 'fonte')
K.fin(); poutre_treillis((T0-14, 575, 668), (1164, 575, 668), 38, 26); compte('transmission')

# ---------------- foyer à hotte, soufflet, bacs de trempe
XH = -290.; K = Lot('Foyer'); K.boite(XH-185, XH+185, 1040, 1266, -2, 84, 'refractaire', '-z'); K.boite(XH-192, XH+192, 1032, 1268, 82, 94, 'fonte'); K.boite(XH-196, XH+196, 1026, 1034, 78, 98, 'acier'); K.boite(XH-185, XH+185, 1244, 1266, 92, 300, 'refractaire')
for s in (-1, 1): q = XH+s*92; K.prisme([(q-46, 8), (q+46, 8), (q+46, 40)]+[(q+46*math.cos(t), 40+26*math.sin(t)) for t in np.linspace(.3, PI-.3, 5)]+[(q-46, 40)], 1, 'trou', PXZ(0, 1040.6)); K.prisme([(q-40, 9), (q+40, 9), (q+34, 22), (q, 27), (q-30, 20)], 1.4, ('braise', .5), PXZ(0, 1040.2)); K.suit([(q-46, 8), (q-46, 40)]+[(q+46*math.cos(t), 40+26*math.sin(t)) for t in np.linspace(PI-.3, .3, 6)]+[(q+46, 40), (q+46, 8)], [(0, 0), (4, 0), (4, 10), (0, 10)], 'brique', y=1040)
[K.boite(x-3, x+3, 1036, 1041, 0, 82, 'fer_noir') for x in (XH-180, XH, XH+180)]; g = np.random.default_rng(5); nx, ny = 15, 8; V = []; H_ = []
for j in range(ny):
    for i in range(nx): u, v = i/(nx-1), j/(ny-1); V.append((XH-170+340*u, 1050+188*v, 93+34*(math.sin(PI*u)*math.sin(PI*v))**.6*g.uniform(.6, 1.2)))
V = np.array(V); Fb = [(j*nx+i, j*nx+i+1, (j+1)*nx+i+1, (j+1)*nx+i) for j in range(ny-1) for i in range(nx-1)]; ce = [abs((f[0] % nx)-(nx-2)/2)/7+abs(f[0]//nx-3)/7 for f in Fb]
K.add(('braise', .95), V, [f for f, c in zip(Fb, ce) if c < .62]); K.add(('braise', .4), V, [f for f, c in zip(Fb, ce) if .62 <= c < .95]); K.add('charbon', V, [f for f, c in zip(Fb, ce) if c >= .95])
for _ in range(34): a, r, s = g.uniform(0, 6.28), g.uniform(.45, .95), g.uniform(4, 10); c = V3((XH+160*r*math.cos(a), 1144+84*r*math.sin(a), 100+12*(1-r))); K.rev([(s*.5, -s*.5), (s, -s*.1), (s*.7, s*.5)], c, V3((g.normal(), g.normal(), 1)), 'charbon' if g.random() < .7 else ('braise', .5), 5)
for x, w in ((XH-60, 11), (XH+48, 9)): K.boite(x-w/2, x+w/2, 1000, 1130, 118, 118+w, ('braise', .8)); K.cyl((x, 1004, 118+w/2), (x, 930, 114+w/2), 2.6, 'fer_noir', 6)       # deux barres à chauffer
h0 = [(-205, 1000), (205, 1000), (205, 1268), (-205, 1268)]; h1 = [(-46, 1170), (46, 1170), (46, 1262), (-46, 1262)]; lv = [(h0, 236), (h0, 262), (h1, 540), (h1, 640)]; Q = [[V3((XH+a, b, z)) for a, b in P_] for P_, z in lv]
for a, b in zip(Q, Q[1:]):
    for i in range(4): j = (i+1) % 4; K.add('tole', [a[i], a[j], b[j], b[i]], [(0,1,2,3)])
    for i in range(4): K.barreau(a[i], b[i], 7, 7, 'fer_noir', UY, False)
K.add('fer_noir', [q for q in Q[-1]], [(0,1,2,3)])
for i in (0, 1, 3): j = (i+1) % 4; K.barreau(Q[0][i]+UZ*6, Q[0][j]+UZ*6, 12, 14, 'laiton_mat'); K.barreau(Q[2][i], Q[2][j], 9, 9, 'fer_noir')
n_ = (Q[1][1]-Q[1][0]).cross(Q[2][0]-Q[1][0]).normalized()
for u in (-.6, -.2, .2, .6): a = V3((XH+205*u, 1000, 262)); b = V3((XH+46*u, 1170, 540)); K.barreau(a, b, 7, 2, 'fer_noir', n_, False); K.couture(a.lerp(b, .03)+n_*1.6, a.lerp(b, .97)+n_*1.6, 26, 1.7, 'laiton_mat', n_, True)
[K.barreau((XH+s*196, 1010, 94), (XH+s*196, 1010, 240), 9, 9, 'fonte', UY) for s in (-1, 1)]; [K.cyl((XH+s*150, 1040, 262), (XH+s*150, 900, HE-10), 1.3, 'acier', 5) for s in (-1, 1)]; K.boite(XH-46, XH+75, 1172, 1262, 560, 636, 'tole'); K.boite(XH-60, XH-34, 996, 1000, 240, 256, 'laiton'); K.fin(); boite_col((XH, 1150, 47), (384, 236, 94)); boite_col((XH, 1140, 400), (410, 260, 330))
lampe((XH, 1010, 175), 950, FEU, 15, ombre=True, groupe='forge'); lampe((XH, 1150, 170), 420, FEU, 7, groupe='forge'); vapeur((XH, 1140, 128), (0, 0, 1), 2.2, .5, 1.6, 'braises'); vapeur((XH, 1130, 150), (0, .15, 1), 1.6, .8, 1.2, 'fumee'); vapeur((XH, 1060, 120), (0, 0, 1), 1., .9, .5, 'chaleur'); ancre('interaction', (XH+120, 1024, 110), (0, 1, 0), action='charger_foyer'); ancre('poste', (XH+120, 960, 0), (0, 1, 0), metier='chauffeur de forge')
MF = pan((0, 1264, 0)); so = soufflet(MF, -1040, 130, 130, 78, 110, 34, abs(w_)/2, graine=3); courroie(I4, -955, (YL, ZA), 15, (1217, 335), 30, 8); K = Lot('Porte_vent'); K.tube(coudes([(-975, 1258, 86), (-930, 1250, 86), (-930, 1250, 290), (-500, 1250, 290), (-500, 1250, 130), (XH-180, 1250, 130)], 20), 9, 'cuivre', 10, bouts=True); [K.boite(x-3, x+3, 1238, 1266, 276, 280, 'fer_noir') for x in (-880, -720, -560)]; mk._vanne(K, (-500, 1250, 210), UZ, -UY, 8, 16); K.fin()
K = Lot('Trempe'); K.boite(-890, -640, 1136, 1240, -1, 82, 'tole', '-z+z'); [K.boite(*q, 74, 86, 'fer_noir') for q in ((-896, -634, 1130, 1140), (-896, -634, 1234, 1246), (-896, -886, 1130, 1246), (-644, -634, 1130, 1246))]; [K.boite(x-3, x+3, 1131, 1137, 0, 78, 'fer_noir', '-z') for x in (-888, -826, -765, -704, -642)]; K.boite(-891, -639, 1135, 1241, 60, 68, 'bitume', '-z'); K.couture((-880, 1136, 12), (-650, 1136, 12), 24, 1.6, 'fonte')
K.rev([(56, 0), (60, 4), (60, 76), (64, 77), (64, 84), (56, 85), (56, 66)], (-560, 1176, 0), UZ, 'tole_rouillee', 20, False); K.rev([(56.4, 66), (.1, 66)], (-560, 1176, 0), UZ, 'zinc', 20, False); mk._cercles(K, (-560, 1176, 0), UZ, 60, (24, 52), 'laiton_mat', 20, 3, 1.4); K.cyl((-560, 1112, 20), (-560, 1098, 20), 4, 'laiton', 8); K.boite(-566, -554, 1094, 1100, 14, 34, 'laiton')
K.boite(-900, -620, 1254, 1266, 190, 198, 'fer_noir'); [K.boite(x-2, x+2, 1244, 1258, 188, 194, 'laiton_mat') for x in np.linspace(-880, -640, 9)]
for i, x in enumerate(np.linspace(-880, -640, 9)[:-1]):                                                       # tenailles pendues, chacune à son clou : la quatrième manque
    if i == 3: continue
    h_ = 74+14*((i*5) % 3); [K.barreau((x+s*1.5, 1249, 190), (x+s*5, 1249, 190-h_*.72), 2.4, 1.8, 'acier' if i % 3 else 'tole_rouillee', UY) for s in (-1, 1)]; [K.barreau((x+s*5, 1249, 190-h_*.7), (x-s*(3+i % 2*3), 1249, 190-h_), 3, 2.4, 'fer_noir', UY) for s in (-1, 1)]; K.rev([(3, -2), (3, 2)], (x, 1248, 190-h_*.74), UY, 'laiton', 7)
K.fin(); boite_col((-765, 1188, 43), (262, 116, 86)); boite_col((-560, 1176, 42), (126, 126, 84)); affiche(MF, -720, 214, 'rec_pendus', 62, y=.5); vapeur((-765, 1190, 78), (0, -.1, 1), 1.5, .6, .7, 'vapeur'); vapeur((-560, 1176, 72), (0, 0, 1), .9, .4, .6, 'vapeur', .15); ancre('interaction', (-765, 1120, 90), (0, 1, 0), action='tremper'); compte('foyer, trempe')

# ---------------- four à réchauffer et sa porte à contrepoids, meule de l'ajusteur, établi à outils
K = Lot('Four', T1(940, 1264)); K.boite(-140, 140, -240, 4, -2, 214, 'refractaire', '-z'); K.boite(-148, 148, -246, 4, 208, 224, 'fonte'); [K.boite(x-5, x+5, -247, -238, 0, 210, 'fer_noir') for x in (-136, -76, 76, 136)]; [K.boite(-142, 142, -245, -239, z-4, z+4, 'fer_noir') for z in (60, 190)]; [K.boite(*sorted((s*139, s*146)), y-5, y+5, 0, 210, 'fer_noir') for s in (-1, 1) for y in (-200, -100)]
K.boite(-58, 58, -247, -238, 74, 80, 'acier'); K.prisme([(-50, 80), (50, 80), (50, 128)]+[(50*math.cos(t), 128+26*math.sin(t)) for t in np.linspace(.3, PI-.3, 6)]+[(-50, 128)], 1, ('braise', 1.), PXZ(0, -240)); K.suit([(-50, 80), (-50, 128)]+[(50*math.cos(t), 128+26*math.sin(t)) for t in np.linspace(PI-.3, .3, 7)]+[(50, 128), (50, 80)], [(0, 0), (6, 0), (6, 12), (0, 12)], 'fonte', y=-240)
K.boite(-58, 58, -256, -249, 126, 196, 'fonte'); K.boite(-50, 50, -258, -255, 134, 140, 'fer_noir'); [K.boite(*sorted((s*56, s*62)), -258, -246, 76, 300, 'fer_noir') for s in (-1, 1)]; K.boite(-66, 66, -260, -244, 294, 304, 'fer_noir'); K.cyl((0, -253, 196), (0, -253, 312), 1.2, 'acier', 5); K.rev([(13, -3), (13, 3)], (0, -266, 318), UX, 'laiton_mat', 14); K.cyl((-16, -266, 318), (16, -266, 318), 2.4, 'acier', 6); [K.boite(s*13-2, s*13+2, -272, -246, 300, 322, 'fonte') for s in (-1, 1)]; K.cyl((0, -279, 316), (0, -279, 180), 1.2, 'acier', 5); K.rev([(9, 150), (11, 154), (11, 182), (4, 188)], (0, -279, 0), UZ, 'fonte', 10)
K.cyl((60, -80, 220), (60, -80, 720), 17, 'tole', 12); [mk._bride(K, (60, -80, z), UZ, 17) for z in (240, 440, 640)]; [K.boite(-120+i*34, -120+i*34+27, -216+(i % 2)*8, -120, 224, 224+13+(i*7) % 12, 'fer_noir' if i % 3 else 'tole_rouillee') for i in range(4)]; K.fin(); boite_col((940, 1142, 110), (290, 250, 220)); lampe((940, 985, 110), 380, FEU, 9, groupe='forge'); vapeur((940, 1016, 150), (0, -.3, 1), .6, .25, .8, 'chaleur'); ancre('interaction', (900, 1004, 160), (0, 1, 0), action='ouvrir_four'); ancre('poste', (880, 945, 0), (0, 1, 0), metier='chauffeur de four')
K = Lot('Meule', T1(960, 650)); K.boite(-34, 34, -30, 40, -2, 8, 'fonte', '-z'); [K.prisme([(-26, 8), (36, 8), (12, 92), (-12, 92)], 5, 'peinture_verte', PYZ(q, 0), True) for q in (-22, 17)]; [mk._palier(K, (q, 0, 98), UX, 3.4, 0) for q in (-19, 20)]; K.boite(8, 30, -46, -26, 60, 72, 'fonte'); K.boite(6, 32, -52, -30, 70, 74, 'acier_poli'); K.boite(-10, 34, -24, 40, 40, 58, 'tole'); K.fin(); A = Lot('Pierre_meule', T1(960, 650))
A.cyl((-30, 0, 98), (44, 0, 98), 3.2, 'acier_poli', 8); A.rev([(10.6, -6), (12, -5), (12, 5), (10.6, 6)], (0, 0, 98), UX, 'fonte', 14); A.rev([(27, 28), (28, 29.4), (28, 38), (27, 39.4)], (0, 0, 98), UX, 'pierre', 24); A.rev([(11, 26), (11, 41.4)], (0, 0, 98), UX, 'laiton_mat', 12); anime(A.fin(), I4, (960, 650, 98), UX, 'tourne', w_*30/12, nom='meule'); courroie(I4, 960, (YL, ZA), 30, (650, 98), 12, 8); boite_col((965, 652, 65), (80, 74, 130)); vapeur((994, 622, 92), (0, -1, -.25), .5, .03, 3., 'etincelles', .7); ancre('interaction', (994, 590, 100), (0, 1, 0), action='meuler')
MR = pan((1164, 300, 0), (-1, 0, 0)); rayonnage(MR, -130, 170, 200, graine=4); ancre('poste', (906, 420, 0), (-1, 0, 0), metier='ajusteur'); compte('four, atelier')

# ---------------- vapeur : piquage sur l'Artère, séparateur, collecteur, branches
K = Lot('Vapeur'); K.tube([(-1262, 790, 540), (-1125, 790, 540)], 15, 'laine_laitier', 12); [mk._bride(K, (x, 790, 540), UX, 15, 'fonte', 8) for x in (-1258, -1206)]; K.rev([(25, 0), (25, 4), (20, 5)], (G, 790, 540), -UX, 'fonte', 14); mk._vanne(K, (-1230, 790, 540), UX, UZ, 13, 24)
K.rev([(20, 292), (30, 300), (30, 470), (26, 500), (12, 512)], (-1118, 790, 0), UZ, 'peinture_noire', 16); mk._cercles(K, (-1118, 790, 0), UZ, 30, (320, 380, 450), 'laiton', 16, 2, 1.2); [K.boite(G+34, -1118, 790+s*26-4, 790+s*26+4, z-5, z+5, 'fer_noir') for s in (-1, 1) for z in (330, 440)]; K.tube(coudes([(-1140, 790, 540), (-1118, 790, 540), (-1118, 790, 500)], 10), 12, 'laine_laitier', 10); K.cyl((-1118, 790, 294), (-1118, 790, 70), 3.4, 'cuivre', 8); mk._vanne(K, (-1118, 790, 120), UZ, -UY, 3.6, 10); K.tube(coudes([(-1118, 790, 74), (-1118, 790, 40), (-1166, 790, 40)], 10), 3.4, 'cuivre', 8); mk._manometre(K, (-1118, 754, 420), -UY, 11); K.cyl((-1118, 756, 420), (-1118, 764, 420), 2, 'cuivre', 5)
P_ = [(-1090, 790, 480), (-1070, 790, 480), (-1070, 790, 694), (-1070, 470, 694), (800, 470, 694)]; K.tube(coudes(P_, 26), 11, 'laine_laitier', 10, bouts=True); K.cyl((-1096, 790, 480), (-1066, 790, 480), 11, 'cuivre', 10)
[K.rev([(10.6, -2), (12.4, -2), (12.4, 2), (10.6, 2)], (x, 470, 694), UX, 'fer_blanc', 10, False) for x in np.arange(-1000, 800, 100)]; [K.rev([(10.6, -16), (12, -13), (12, 13), (10.6, 16)], (x, 470, 694), UX, 'toile', 10, False) for x in (-430, 330)]; [mk._bride(K, (x, 470, 694), UX, 11) for x in (-880, -300, 210, 500)]; [K.tube([(x, 470+13*math.cos(t), 694+13*math.sin(t)) for t in np.linspace(PI, 2*PI, 6)], 1.4, 'fer_noir', 4) for x in np.arange(-950, 360, 180)]; [K.cyl((x, 470+s*13, 694), (x, 470+s*13, 757), .9, 'fer_noir', 4) for x in np.arange(-950, 360, 180) for s in (-1, 1)]
for x, y in ((-618, 285), (90, 247)): K.tube(coudes([(x, 470, 694), (x, y, 694), (x, y, 676)], 12), 7, 'cuivre', 9); mk._bride(K, (x, 440, 694), UY, 7)
am = mo['admission']; K.tube(coudes([(am.x, am.y, am.z-3), (am.x, am.y, 640), (430, 1000, 640), (430, 470, 640), (430, 470, 694)], 16), 6, 'cuivre', 9); ec = mo['echappement']; K.tube(coudes([(ec.x, ec.y, ec.z-4), (ec.x, ec.y, 716)], 10), 6.5, 'fer_noir', 9); K.fin(); vapeur((-1118, 770, 294), (0, -.4, -1), .4, .05, .6, 'goutte'); vapeur((-430, 460, 684), (0, -.7, -.7), .8, .06, 1.6, 'vapeur', .11); ancre('interaction', (-1112, 760, 124), (0, 1, 0), action='vanne_forge')

# ---------------- palan sur monorail, charge au rouge
K = Lot('Monorail'); K.trajet([(-905, 660, 664), (345, 660, 664)], ar._I(22, 13), 'fer_noir')
for x in (-880, -560, -200, 110, 330): K.boite(x-5, x+5, 556, 904, HE-26, HE-12, 'fer_noir'); K.boite(x-7, x+7, 654, 666, 684, HE-20, 'fer_noir'); K.boite(x-14, x+14, 650, 670, 682, 688, 'fonte')
[K.boite(x-2, x+2, 650, 670, 656, 690, 'peinture_rouge') for x in (-905, 345)]; K.fin(); C = Lot('Chariot_palan'); x, y, zq = -280, 660, 664
for s in (-1, 1): C.boite(x-19, x+19, y+s*9-1, y+s*9+1, zq-18, zq+14, 'fonte'); [C.rev([(4.6, 0), (4.6, 3.4), (5.8, 3.8), (5.8, 5), (2.2, 5.2), (2.2, 9)], (x+u, y+s*1.4, zq+6), (0, s, 0), 'acier_poli', 10) for u in (-11, 11)]
C.boite(x-8, x+8, y-10, y+10, zq-20, zq-14, 'fonte'); C.rev([(13, -8), (16, -6), (16, 6), (13, 8)], (x, y, zq-34), UY, 'peinture_rouge', 14); mk._volant(C, (x+10, y, zq-34), UX, 13, 'laiton_mat', 14)
for u, zf in ((5, 300), (-13, 430)): n = int((zq-50-zf)/9); [C.boite(x+u-(1.9 if i % 2 else .6), x+u+(1.9 if i % 2 else .6), y-(.6 if i % 2 else 1.9), y+(.6 if i % 2 else 1.9), zq-50-(i+1)*9-1.4, zq-50-i*9+.8, 'acier', '-z+z') for i in range(n)]
C.cyl((x+5, y, zq-40), (x+5, y, zq-52), 1.6, 'acier', 5); C.cyl((x-13, y, zq-38), (x-13, y, zq-52), 1.6, 'acier', 5); C.rev([(2, -16), (6, -10), (6, 0), (2, 3)], (x+5, y, 304), UZ, 'fonte', 8)
for s in (-1, 1): C.barreau((x+5, y, 290), (x+5+s*22, y, 266), 4, 3, 'acier', UY); C.barreau((x+5+s*22, y, 267), (x+5+s*12, y, 238), 4, 3, 'acier', UY)
C.cyl((x+5, y-30, 241), (x+5, y+30, 241), 11, ('braise', .45), 8); C.cyl((x+5, y-8, 241), (x+5, y+14, 241), 11.4, ('braise', .9), 8); [C.cyl((x+5, y+a, 241), (x+5, y+b, 241), 11.8, 'fer_noir', 8) for a, b in ((-42, -28), (-18, -13), (21, 25), (28, 38))]; pv = anime(C.fin(), I4, (x, y, zq), UX, 'glisse', 1/46., 560, 0., nom='chariot_palan'); lampe((x+5, y, 222), 70, FEU, 5, parent=pv, groupe='forge'); vapeur((x+5, y, 252), (0, 0, 1), .5, .2, .6, 'chaleur', parent=pv); compte('vapeur, palan')

# ---------------- places des deux Bras de forge et de leur outillage
for i, (x, y) in enumerate(((-770, 880), (30, 880))):
    K = Lot('Socle_bras', T1(x, y)); K.boite(-70, 70, 10, 150, -1, 1.2, 'fonte', '-z'); K.boite(-58, 58, 22, 138, 0, 1.8, 'acier', '-z'); [K.boulon((a, b, 1.2), UZ, 1.6, 'laiton') for a in (-62, 62) for b in (18, 80, 142)]; K.boite(-12, 12, -150, 12, -1, .9, 'fer_noir', '-z'); K.cyl((88, 150, -1), (88, 150, 60), 3.4, 'cuivre', 8); mk._vanne(K, (88, 150, 36), UZ, -UY, 3.6, 9); K.rev([(6, 0), (6, 4)], (88, 150, 60), UZ, 'laiton', 8); K.fin(); ancre('poste', (x, y, 0), (0, -1, 0), metier='bras_de_forge', rang=i); ancre('prise_vapeur', (x+88, y+150, 64), (0, 0, 1))

# ---------------- vus du dedans : les jours hauts ont leurs petits fers, leurs barreaux et leur appui
K = Lot('Chassis_int')
for y, w, z0, z1, x in ((210, 110, 210, 400, 1162), (450, 110, 210, 400, 1162), (720, 120, 230, 530, 1162), (1100, 120, 230, 530, 1162)):
    h = lambda u: z1-44*(2*u/w)**2
    for u in np.linspace(-w/2+3, w/2-3, 5): K.boite(x-2, x+2, y+u-2, y+u+2, z0, h(u), 'fer_noir', '-z')
    for q in np.arange(z0+46, z1-30, 56): K.boite(x-3, x+1, y-w/2, y+w/2, q-2.5, q+2.5, 'fer_noir')
    K.trajet([(x, y+u, h(u)) for u in np.linspace(-w/2, w/2, 7)], [(-4, -4), (4, -4), (4, 4), (-4, 4)], 'brique')
    K.boite(x-12, x+6, y-w/2-8, y+w/2+8, z0-12, z0, 'pierre'); K.boite(x-9, x-1, y-w/2+14, y-w/2+30, z0, z0+22, 'tole_rouillee', '-z')
K.fin()
# ---------------- venelle : ancres de tirant entre les jours, et tous les deux mètres un compteur qu'on relève
K = Lot('Venelle_fers')
for y in (330, 590, 910, 1250):
    for q in (330, 470):
        K.barreau((1203, y-26, q-26), (1203, y+26, q+26), 9, 5, 'fer_noir', UX); K.barreau((1203, y+26, q-26), (1203, y-26, q+26), 9, 5, 'fer_noir', UX); K.rev([(14, 0), (11, 7), (4, 9)], (1203, y, q), UX, 'fonte', 8)
for i, y in enumerate((320, 640, 930)):
    K.boite(1199, 1214, y-24, y+24, 108, 168, 'fonte' if i != 1 else 'peinture_verte'); K.boite(1212, 1216, y-18, y+18, 150, 162, 'laiton'); mk._manometre(K, (1218, y, 132), UX, 10); K.cyl((1205, y, 168), (1205, y, 232), 2.6, 'cuivre', 6)
    K.boite(1197, 1206, y+40, y+86, 120+22*i, 176+22*i, 'tole_rouillee'); K.rivets([(1206, y+a, b+22*i) for a in (44, 82) for b in (124, 172)], UX, 1.6, 'acier', True)
K.fin()

# ---------------- toits : ce que la forge rejette ou garde
compte('socles'); r_ = reservoir((1010, 830, 712), 300, 58, 74, lacet=90, graine=3); bouquet_cheminees((1000, 1184, 716), (300, 235, 360), 17, .3, graine=6, fumee=1); citerne((480, 1190, 711), 62, 120, 60, graine=5); ventilateur((470, 760, 711), 30, 84, (0, 1, 0), 1.); K = Lot('Echap_moteur'); K.cyl((ec.x, ec.y, 700), (ec.x, ec.y, 960), 7, 'tole', 10); K.rev([(16, 950), (15, 954), (.3, 968)], (ec.x, ec.y, 0), UZ, 'zinc', 10); [K.boite(ec.x+a-1, ec.x+a+1, ec.y-1, ec.y+1, 930, 953, 'fer_noir') for a in (-7, 7)]; K.fin(); vapeur((ec.x, ec.y, 952), (0, 0, 1), 1.4, .2, 2., 'vapeur', 1.6)
souche((1090, 1800, 830), 96, 52, 150, 2, graine=8, fumee=1); compte('toits')

# ================================================================ 3. CE QU'ON TOUCHE, CE QUI S'USE
def rideau(M, b, baisse, graine=0, cote=1):
    """rideau de lames relevé derrière sa baie : tambour, flasques, glissières, lames encore pendantes, commande à chaîne sur un jambage. Une lame du bas est tordue"""
    L = Lot('Rideau', M); u0, u1 = b['x']-b['l']/2, b['x']+b['l']/2; zt = b['h']+22; yt = 74; g = np.random.default_rng(graine); L.rev([(23, u0-6), (23.6, b['x']), (23, u1+6)], (0, yt, zt), UX, 'tole', 14); mk._cercles(L, (0, yt, zt), UX, 23.4, np.linspace(u0+40, u1-40, 5), 'fer_noir', 14, 2, 1)
    for s, u in ((-1, u0), (1, u1)): L.boite(*sorted((u+s*6, u+s*10)), 36, 108, zt-34, zt+34, 'fonte'); L.rev([(6, -3), (6, 3)], (u+s*12, yt, zt), UX, 'laiton', 8); L.boite(*sorted((u-s*1, u+s*12)), 37, 41, 0, zt-20, 'fer_noir', '-z'); L.boite(*sorted((u+s*8, u+s*12)), 37, 54, 0, zt-20, 'fer_noir', '-z'); L.boite(*sorted((u-s*1, u+s*12)), 51, 54, 0, zt-20, 'fer_noir', '-z')
    n = int(baisse/13); a = g.uniform(-.012, .012)
    for i in range(n): z = zt-6-(i+1)*13; L.boite(u0+1, u1-1, 44+(i % 2)*.6, 47.4+(i % 2)*.6, z, z+13.6, 'tole_rouillee' if g.random() < .16 else 'tole', T=ar._tourne(b['x'], 45, a*180/PI*(i/n), 'Y', z))
    z = zt-6-n*13; T = ar._tourne(b['x'], 45, a*180/PI, 'Y', z); L.boite(u0+.5, u1-.5, 40.4, 51.6, z-9, z, 'fer_noir', T=T); [L.tube([(b['x']+q-14, 41, z-5), (b['x']+q-14, 34, z-5), (b['x']+q+14, 34, z-5), (b['x']+q+14, 41, z-5)], 1.6, 'laiton', 6) for q in (-90, 90)]
    u = u1+26 if cote > 0 else u0-26; L.rev([(16, -3), (16, 3)], (u, 74, zt), UX, 'laiton_mat', 14); L.cyl((u+(-16 if cote > 0 else 16), 74, zt), (u, 74, zt), 3, 'acier', 6); [L.cyl((u, 74+q, zt), (u, 74+q*.6, 118), .8, 'acier', 4) for q in (-15, 15)]; L.rev([(9, -3), (9, 3)], (u, 74, 116), UX, 'laiton', 12); L.boite(u-9, u+9, 35, 74, 106, 112, 'fonte'); L.fin(); D_ = M.to_3x3(); ancre('interaction', M@V3((u, 88, 120)), D_@V3((0, 1, 0)), action='rideau'); ancre('porte', M@V3((b['x'], 18, 0)), D_@V3((0, 1, 0)), classe='P5', largeur=b['l'], vers='interieur')
rideau(WA, b1, 60, 1, 1); rideau(WA, b2, 105, 2, -1); rideau(WO, bo, 40, 4, -1); 
[fenetre(WO, b, (3, 6), fond=False, graine=31+i, usure=.2) for i, b in enumerate((f1, f2))]
K = Lot('Grille_tour', TA)                                   # troisième baie : grille repliée en accordéon, trop haute pour un rideau
for s in (-1, 1):
    for i in range(6): u = 20+s*(176-i*5.2); K.boite(u-1.2, u+1.2, 40, 47, 6, 420, 'fer_noir'); K.boite(u-2, u+2, 38, 49, 200, 206, 'laiton_mat')
    [K.barreau((20+s*176, 43, z), (20+s*150, 43, z+40), 2.6, 1.6, 'fer_noir', UY) for z in range(20, 380, 60)]; K.boite(*sorted((20+s*144, 20+s*151)), 39, 48, 96, 128, 'laiton')
K.boite(20-184, 20+184, 38, 50, 420, 430, 'fer_noir'); K.boite(20-180, 20+180, 40, 47, -1, 1, 'fer_noir', '-z'); K.fin(); ancre('porte', (640, 18, 0), (0, 1, 0), classe='P5', largeur=300, vers='interieur')

# ---------------- piles de la rue : colonnes de fonte engagées, chasse-roues, compteurs, plaques
def pile(M, x, l, z1=686, r=11, col_=True):
    """pile de brique habillée : pilastre, colonne de fonte engagée portant la frise"""
    pilastre(M, x, 92, z1, l, 13)
    if col_: K = Lot('Colonne_engagee', dec(M, x, -15)); K.boite(-r*1.7, r*1.7, -r*1.4, 18, 0, 96, 'pierre', '-z+y'); K.rev([(r*1.6, 95), (r*1.6, 101), (r*1.2, 106), (r*1.35, 110), (r, 116), (r, 210), (r*1.2, 213), (r*1.2, 219), (r*.94, 223), (r*.82, z1-60), (r*1.05, z1-56), (r*1.05, z1-50), (r*.9, z1-46), (r*1.7, z1-12), (r*1.7, z1+2)], (0, 0, 0), UZ, 'fonte', 12, False); [K.boite(r*.9, r*1.08, -1, 1, 118, 206, 'fonte', '-x', R1(t, 4, 'Z')) for t in np.arange(-5, 1)*PI/5]; K.boite(-r*2, r*2, -r*1.7, 16, z1-2, z1+8, 'fonte'); K.fin()
pile(WA, xa(-300), 62); pile(WA, xa(-1047), 80, col_=False); pile(AV, 400, 70); pilastre(TC, -148, 92, 500, 40, 9)
pilastre(WO, yo(215), 92, 686, 40, 10); [pilastre(WO, yo(y), 92, 686, 44, 14) for y in (790, 1050, 1276)]; K = Lot('Platine_rue'); K.boite(-1096, -1024, -16.5, 2, 286, 336, 'fonte'); K.boite(-1094, -1026, -5, 0, 288, 334, 'fer_noir')
[chasse_roue(p) for p in ((-985, -8, 0), (-352, -8, 0), (-248, -8, 0), (352, -8, 0), (472, -10, 0), (808, -10, 0), (G-6, 252, 0), (G-6, 708, 0))]
compteur(dec(WA, y=-13), xa(-1047), 150, .72, graine=1); affiche(dec(AV, y=-13.5), 400, 236, 'cons_deux_coups', 50, graine=3); affiche(dec(WA, y=-13.5), xa(-1047), 206, 'cons_controle', 58, graine=6); affiche(dec(TC, y=-9), -148, 150, 'cons_crochets', 34, graine=2); boite_livrets(TC, 152, 128)
affiche(dec(AV, y=-25.8), -300, 128, 'prop_veine', 20, cadre=None); affiche(WO, yo(752), 176, 'tarif_journee', 52, graine=4); affiche(WO, yo(752), 120, 'rec_on_demande', 50, graine=7); affiche(WO, yo(840), 470, 'prop_artere', 50, graine=2)
enseigne(TC, 15, 412, 'ens_ajusteur', 120, 1, graine=4); auvent(TC, 15, 400, 262, 52, graine=6); grille_huit('TROIS MARTEAUX', dec(TA, y=Y0+.6, z=738), pas=7.6, r=2, plaque=None, mat='laiton')
for x, y, M in ((-300, -24, AV), (400, -13, AV)): applique(dec(M, y=y), x, 330 if x < 0 else 312, 'gaz', 95, 10, graine=int(x))
applique(WO, yo(760), 330, 'abat', 90, 9, 26, graine=3); applique(WO, yo(1276), 330, 'abat', 80, 9, 26, graine=5); applique(AR, 250, 330, 'abat', 90, 10, 20, graine=8); applique(AR, -240, 345, 'abat', 80, 9, 20, graine=9); applique(AR, -700, 340, 'abat', 80, 9, 20, graine=2); applique(ES, 330, 300, 'abat', 60, 7, 22, graine=4)
K = Lot('Trois_marteaux', T1(T0+20, Y0-4))                  # l'enseigne : trois marteaux forgés sur leur potence, dépareillés, le plus petit refait en laiton
K.fin(); PT = pan((-1000, 0, 0)); K = Lot('Potence_marteaux'); y0 = -13; K.boite(-303, -297, -88, y0+3, 560, 566, 'fer_noir'); K.barreau((-300, y0, 500), (-300, -70, 561), 5, 5, 'fer_noir', UX); K.bosse(-312, -288, 490, 576, 3, 'fonte', 1, y0); K.rev([(4, 0), (5, 2), (.4, 5)], (-300, -87, 563), -UY, 'laiton', 8); K.fin()
for i, (y, h_, m) in enumerate(((-34, 92, 'fer_noir'), (-54, 70, 'acier'), (-76, 54, 'laiton'))): K = Lot('Marteau_enseigne'); K.tube([(-300+4*math.cos(t), y, 561+6*math.sin(t)) for t in np.arange(8)*PI/4], .9, 'acier', 5, True); K.cyl((-300, y, 557), (-300, y, 557-h_), 1.9, 'fer_noir', 7); q = 557-h_; K.boite(-300-h_*.26, -300+h_*.2, y-h_*.075, y+h_*.075, q-h_*.1, q+h_*.1, m); K.boite(-300+h_*.2, -300+h_*.3, y-h_*.06, y+h_*.06, q-h_*.045, q+h_*.045, m); K.boite(-300-h_*.31, -300-h_*.25, y-h_*.09, y+h_*.09, q-h_*.115, q+h_*.115, 'acier'); anime(K.fin(), I4, (-300, y, 561), UY, 'bat', .31+.05*i, .07, .2*i, nom='marteau_enseigne')

# ---------------- eau de pluie, purges, conduites des murs secondaires
descente(WO, yo(1050), 0, 726, graine=2, y=-22); descente(E2, 326, 0, 700, graine=4, y=-21); descente(E1, -284, 0, 494, graine=6); descente(D3['n'][0], -330, 0, 728, graine=7); bouche_purge(WO, yo(1165), 34, rythme=.06); bouche_purge(E2, 60, 40, rythme=.05); bouche_purge(D3['n'][0], 120, 30, rythme=.07)
porte_conduites(E2, 560, 540, vannes=(-120,), purges=(120,), graine=3); gaine(E1, 30, 80, 480, 26, 14, graine=2); rapiecage(E1, -210, 130, 70, 60, graine=3); rapiecage(E2, -140, 130, 80, 60, 'refractaire', graine=6)

# ---------------- salle : lumière de travail, rebuts, lingots en attente, banc des pilonniers
[suspension((x, y, HE-10), 214, 130, 9, 'atelier') for x, y in ((-1010, 560), (-440, 310))]; suspension((760, 640, 691), 173, 120, 8, 'atelier'); suspension((1040, 200, 598), 190, 110, 7, 'atelier'); lampe((XF, 640, 960), 420, FEU, 14, groupe='forge'); lampe((620, 200, 900), 260, (1., .5, .2), 8, groupe='forge'); lampe((-1150, 64, 900), 40, (1., .66, .3), 4, groupe='atelier')
K = Lot('Lingots'); g = np.random.default_rng(12)
for z in range(4):
    for j in range(5-z % 2): u = -1140+20+j*24+(z % 2)*12; K.boite(u-9, u+9, 930-46+g.uniform(-5, 5), 930+46+g.uniform(-5, 5), z*17+(0 if z else -1), z*17+16.6, 'fer_noir' if g.random() < .7 else 'tole_rouillee')
for j in range(7): u = 1120-(j % 2)*9; K.rev([(9, 0), (10, 2), (10, 150+j*9), (9, 152+j*9)], (1080+(j % 3)*22, 912+(j//3)*22+j, -1), V3((.04*(j % 2), .03, 1)), ['acier', 'fer_noir', 'laiton_mat'][j % 3], 8)      # barres debout contre la venelle
K.boite(1066, 1160, 890, 896, 90, 97, 'fer_noir'); K.boite(1062, 1068, 890, 1000, 90, 97, 'fer_noir'); K.boite(1062, 1070, 890, 898, -1, 97, 'fer_noir', '-z'); K.fin(); boite_col((-1070, 930, 33), (130, 104, 66)); boite_col((1112, 940, 80), (100, 110, 160))
for x, y, a, b, gr in ((-670, 210, 80, 34, 1), (-640, 380, 90, 40, 2), (40, 150, 60, 30, 3), (620, 150, 80, 26, 4), (-290, 985, 170, 40, 5), (940, 985, 110, 30, 6), (-1130, 1210, 34, 40, 7)): depot(x-a, x+a, y-b, y+b, .4, 3.2 if y < 900 else 5, 'cendre', gr, n=(5, 4))                    # battitures sous les pilons, cendre au pied des feux
banc_veine(pan((1164, 1160, 0), (-1, 0, 0)), 0, 180, graine=4); affiche(MF, 760, 250, 'cons_tete_chaude', 46, graine=4); affiche(MF, 90, 180, 'cons_capot', 48, graine=5); affiche(pan((1164, 700, 0), (-1, 0, 0)), 20, 170, 'sifflets', 52, graine=8)
K = Lot('Seaux')
for x, y, m in ((-480, 1100, 'tole'), (-440, 1000, 'tole_rouillee'), (815, 990, 'tole'), (-1010, 1200, 'zinc')): K.rev([(12, -.5), (16, 30), (17, 31), (15.4, 30.5), (12, 6)], (x, y, 0), UZ, m, 12); K.tube([(x-16, y, 30), (x-11, y+6, 42), (x, y+8, 46), (x+11, y+6, 42), (x+16, y, 30)], .9, 'acier', 4); K.rev([(13.5, 18), (.1, 24)], (x, y, 0), UZ, 'charbon' if m != 'zinc' else 'bitume', 9, False)
K.fin(); K = Lot('Pelles')                                  # ringards et pelle posés contre la hotte
for i, (x, a) in enumerate(((-492, -.05), (-505, .03), (-520, -.02))): K.cyl((x, 1050, 1), (x+a*180, 1240, 196), 1.8, 'fer_noir' if i else 'acier', 6); K.boite(x-10, x+10, 1040, 1066, 0, 3, 'tole') if i == 0 else None; K.tube([(x+a*180-5, 1240, 196), (x+a*180, 1243, 204), (x+a*180+5, 1240, 196)], 1.4, 'laiton', 5)
K.fin()

# ---------------- toit de la halle : châssis à tabatière, plaques refaites, échelle de couvreur, neige restée à l'ombre du chevalement
TW = T1(XF, 640)@R1(-PI/2, 4, 'Z')@base3((0, -822, HE-6), UX, UX.cross(V3((0, 822, HF-HE+14)).normalized())); K = Lot('Toiture_ouest', TW); g = np.random.default_rng(3)
for u in (-420, -60, 330): K.boite(u-48, u+48, 330, 460, -3, 15, 'fer_noir', '-z'); K.boite(u-43, u+43, 335, 455, 14, 15.6, ('lueur', .3), '-z'); K.boite(u-45, u+45, 333, 457, 15, 17, 'vitre_sale', '-z'); [K.boite(u+q-1.4, u+q+1.4, 332, 458, 15, 19, 'fer_noir', '-z') for q in (-44, -15, 15, 44)]
for u in (150, 176): K.boite(u-2, u+2, 20, 780, 3.4, 8, 'fer_noir', '-z')
[K.boite(150, 176, v-1.6, v+1.6, 5, 8, 'fer_noir', '-z') for v in range(40, 780, 42)]
for u, v, w, h_ in ((-240, 150, 88, 120), (470, 560, 70, 150), (-560, 620, 74, 100)): K.boite(u-w/2, u+w/2, v-h_/2, v+h_/2, 2, 5.4, 'tole_rouillee', '-z', T=R1(.04, 4, 'Z')); K.rivets([(u+s*w*.42, v+q*h_*.42, 5.2) for s in (-1, 1) for q in (-1, -.33, .33, 1)], UZ, 2, 'laiton_mat', True)
K.fin(); depot(780, 860, 620, 740, 713, 14, 'neige', 3); depot(1060, 1180, 640, 720, 713, 9, 'neige', 5)
compte('détails')

# ---------------- mur de fond : pilastres, jours hauts sur la chaufferie, conduites, gabarits et tableau de cadence
for x in (-945, -545, -40, 555, 772): pilastre(MF, x, 0, 690, 46, 12, chapiteau=True, table=False)
K = Lot('Jours_fond', MF); g = np.random.default_rng(31)
for x, w, z0, h_ in ((-745, 250, 430, 170), (-1058, 130, 470, 140), (915, 190, 470, 150)):
    K.boite(x-w/2-8, x+w/2+8, -9, 2, z0-10, z0, 'pierre'); K.boite(x-w/2-8, x+w/2+8, -8, 2, z0+h_, z0+h_+12, 'fer_noir'); [K.boite(x+s*w/2-5, x+s*w/2+5, -6, 2, z0, z0+h_, 'fer_noir') for s in (-1, 1)]
    nc = max(3, int(w/45))
    for i in range(nc):
        u0 = x-w/2+i*w/nc
        for j in range(3):
            z = z0+j*h_/3
            if g.random() < .08: K.boite(u0+1, u0+w/nc-1, -3.5, 1, z+1, z+h_/3-1, 'tole_rouillee'); continue
            K.boite(u0+1, u0+w/nc-1, -2, 1, z+1, z+h_/3-1, ('lueur', float(g.uniform(.08, .3))), '-x+x')
        if i: K.boite(u0-1.6, u0+1.6, -5, 1, z0, z0+h_, 'fer_noir', '-z')
    [K.boite(x-w/2, x+w/2, -4.6, 1, z0+j*h_/3-1.4, z0+j*h_/3+1.4, 'fer_noir', '-x+x') for j in (1, 2)]
for z, r, m, a, b in ((384, 9, 'laine_laitier', -1150, -500), (404, 5, 'cuivre', -1150, -505), (372, 4, 'fer_noir', -80, 150)):
    K.cyl((a, -r-9, z), (b, -r-9, z), r, m, 8)
    for u in np.arange(a+40, b, 150): K.boite(u-3, u+3, -2*r-12, 2, z-r-3, z+r+3, 'fer_noir')
for u in (-870, -610): K.cyl((u, -18, 384), (u, -18, 300), 3, 'cuivre', 6); mk._vanne(K, (u, -18, 340), UZ, -UY, 4, 10)
# tableau de cadence : ardoise émaillée, neuf jetons de laiton (un manque), deux manomètres et le tube acoustique
K.boite(-84, 76, -7, 2, 150, 268, 'fonte'); K.boite(-76, 68, -9, -6, 158, 260, 'encre')
for j in range(3):
    for i in range(4):
        u, z = -60+i*32, 176+j*30; K.cyl((u, -8, z+11), (u, -14, z+11), 1.4, 'acier', 5)
        if (i, j) != (2, 1): K.boite(u-9, u+9, -13, -11, z-8, z+9, 'laiton_mat' if (i+j) % 3 else 'email_blanc')
for u in (-52, 34): mk._manometre(K, (u, -11, 292), -UY, 13); K.cyl((u, -6, 292), (u, -6, 372), 1.8, 'cuivre', 6)
K.tube([(100, -6, 0), (100, -6, 150), (100, -24, 162)], 4.5, 'laiton', 7); K.rev([(5, 0), (10, 9), (8, 10)], (100, -24, 162), V3((0, -1, .4)), 'laiton', 9, False)
# gabarits de forge en fer découpé, chacun pendu à son clou ; la place vide garde sa silhouette de suie
K.boite(-890, -630, -8, 2, 346, 354, 'fer_noir')
for i, x in enumerate((-858, -808, -752, -702, -658)):
    K.cyl((x, -4, 350), (x, -14, 350), 1.5, 'acier', 5)
    if i == 2: K.prisme([(x+18*math.cos(t), 310+24*math.sin(t)) for t in np.linspace(0, 2*PI, 10)[:-1]], 3, 'trou', PXZ(0, 1)); continue
    C = ([(-7, 40), (7, 40), (7, 8), (20, -6), (14, -22), (0, -10), (-14, -22), (-20, -6), (-7, 8)], [(-5, 40), (5, 40), (5, -2), (22, -6), (22, -20), (-5, -20)], None, [(-4, 40), (4, 40), (4, 10), (18, 0), (18, -20), (8, -22), (6, -6), (-6, -6), (-8, -22), (-18, -20), (-18, 0), (-4, 10)], [(-4, 40), (4, 40), (6, -18), (0, -30), (-6, -18)])[i]
    K.prisme([(x+a, 306+b) for a, b in C], 3, 'tole_rouillee' if i % 2 else 'fer_noir', PXZ(0, -11))
K.fin()
# ---------------- mur de la venelle : échelle de la terrasse, conduite de condensat au ras du sol, câble sur porcelaine
echelle(E2, 250, 0, 712, crinoline=True)
K = Lot('Venelle_conduites', pan((D, 300, 0), (1, 0, 0)))
K.cyl((-290, -13, 36), (290, -13, 36), 6, 'cuivre', 8); [K.boite(u-3, u+3, -20, -4, 28, 44, 'fer_noir') for u in (-250, -90, 90, 250)]; mk._vanne(K, (-40, -13, 36), UX, -UY, 6, 12)
K.cyl((-290, -10, 186), (290, -10, 186), 2.2, 'fer_noir', 6); [K.rev([(3.6, -3), (3.6, 3)], (u, -10, 190), UZ, 'email_blanc', 6, False) for u in np.arange(-260, 280, 90)]
K.boite(-60, 30, -9, -5, 110, 152, 'fonte'); K.boite(-50, 20, -11, -9, 118, 144, 'laiton_mat'); K.fin(); vapeur((1214, 262, 30), (1, 0, -.4), .5, .06, .8, 'goutte')
compte('habillage fond et venelle')
for i, (x, y, l_) in enumerate(((-1000, 110, 'b'), (-300, 110, 'a,c'), (400, 110, 'b,d'), (640, 110, 'c'), (-420, 600, 'b,f'), (-420, 960, 'e,g'), (96, 1000, 'f'), (980, 760, 'c'))): ancre('chemin', (x, y, 0), id='abcdefgh'[i], liens=l_)

if os.environ.get('COMPTE'):
    bpy.context.view_layer.update(); W_ = [(o.name, [o.matrix_world@V3(c) for c in o.bound_box]) for o in bpy.context.scene.objects if o.type == 'MESH']
    for k, sg in ((1, 1), (1, -1), (0, 1), (0, -1), (2, -1)): print('xyz'[k], '-+'[sg < 0], sorted({(round(sg*min(sg*c[k] for c in B)), n) for n, B in W_}, key=lambda q: sg*q[0])[:6])
ent = exporter(dict(titre='Forge des Trois-Marteaux', resume='Halle à pilons ouverte sur la rue : trois marteaux à vapeur, foyer à hotte, arbre de transmission et grande roue de 3,4 m', fiche='docs/ville/quartier-des-trois-marteaux.md'), taille=(2400, 1980, 1680))
if os.environ.get('CENTRE'): json.dump([(a+b)/2 for a, b in zip(ent['min'], ent['max'])], open(os.environ['CENTRE'], 'w'))
