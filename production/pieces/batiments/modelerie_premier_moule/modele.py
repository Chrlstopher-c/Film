"""Modelerie du Premier Moule (VIL-INT-MODEL). Ferme la rue des Cornues : façade vers l'est.
Corps : halle centrale à pignon (les deux demi-coquilles, les trois regards), aile basse en retrait à gauche (la fosse),
baie ouverte à droite (la romaine à châssis), cheminée d'étuve de 23 m, silo à sable et goulotte vibrante.
Énergie : houille -> étuve -> air chaud -> regards et évents ; 110 V -> vibrateur ; bras -> palans, romaine, volet."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from archi import *; from machines import *; from export import exporter
demarrer('modelerie_premier_moule', 'batiment')
rng = np.random.default_rng(23)
ga = lambda y: base3((0, y, 0), V3((1, 0, 0)), V3((0, -1, 0)))   # contour (x, z), épaisseur vers la rue depuis y

ZS = 12.                      # sol intérieur (seuil de 12 cm)
AV = pan((0, 0, 0))           # façade de la halle
AG = pan((-520, 170, 0))      # façade de l'aile gauche, en retrait de 1,7 m
GC = pan((-400, 85, 0), (-1, 0, 0))      # joue de la halle sur le retrait
CG = pan((-400, 800, 0), (-1, 0, 0))     # flanc gauche de la halle (au-dessus de l'aile)
CD = pan((400, 800, 0), (1, 0, 0))       # flanc droit
ARR = pan((0, 1590, 0), (0, 1, 0))

# ------------------------------------------------------------ sol et socle
sol = Lot('Sols')
for x0, x1, y0, y1 in ((-364, 270, 36, 1030), (-630, -600, 180, 1030), (-600, -364, 180, 576), (-600, -364, 824, 1030), (-400, -364, 36, 180), (-91, 91, 0, 36)):
    sol.boite(x0, x1, y0, y1, ZS-10, ZS, 'carreau_ciment', '-z', col=True)
# sable de moulage tassé autour de la fosse, traînées
for x0, x1, y0, y1, h in ((-622, -360, 500, 574, 2.2), (-362, -300, 560, 860, 1.6), (-604, -368, 826, 900, 1.8), (-300, -230, 650, 760, .8)):
    depot(x0, x1, y0, y1, ZS, h, 'cendre', int(x0) % 7)
sol.fin()

# ------------------------------------------------------------ halle centrale : murs
porte_b = baie_porte(0, 'P4', 'droit', ZS)
fente = baie(0, 470, 74, 420, 'cintre')
R7 = [(-100, 1070), (100, 1070), (0, 1243)]
regards = [baie(x, z-35, 70, 70, 'rond') for x, z in R7]
hautes = [baie(-285, 975, 62, 240, 'cintre'), baie(285, 1000, 76, 190, 'arc')]
mur(AV, 800, 1340, [porte_b, fente]+regards+hautes, 'brique', 36, interieur='brique_vernissee', suie=.35)
fenetre(AV, fente, (2, 9), allumee=.9, graine=4, fond=False, usure=.1)
fenetre(AV, hautes[0], (2, 6), allumee=.3, graine=8, usure=.3)
fenetre_muree(AV, hautes[1], graine=3)
fronton(AV, 0, 800, 1340, 240, 'triangle', 'brique', 'pierre', 0, 34)
soubassement(AV, 800, 100, 7, 'pierre', [porte_b], onglets='gd', detail=1)
for x in (-400+22, 400-22):
    pilastre(AV, x, 100, 1320, 44, 14)
bandeau(AV, 800, 940, 'pierre', 'dents', baies=hautes)
bandeau(AV, 800, 1334, 'pierre', 'larmier', onglets='gd')

# joues et flancs
mur(GC, 170, 760, [baie(0, 130, 66, 170, 'arc'), baie(10, 500, 56, 130, 'cintre')], 'brique', 34, interieur='brique_vernissee', suie=.4)
for b, g in ((baie(0, 130, 66, 170, 'arc'), 2), (baie(10, 500, 56, 130, 'cintre'), 5)):
    fenetre(GC, b, (2, 4), allumee=.6, graine=g, fond=False)
fg = [baie(x, 930, 90, 230, 'cintre') for x in (-520, -240, 40, 320, 570)]
mur(CG, 1580, 580, fg, 'brique', 34, z=760, suie=.45)
for i, b in enumerate(fg):
    (fenetre_muree if i == 3 else fenetre)(CG, b, graine=i)
fd = [baie(x, 980, 100, 220, 'arc') for x in (-430, -90, 260, 560)]
mur(CD, 1580, 1340, fd, 'brique', 34, suie=.45)
for i, b in enumerate(fd):
    fenetre(CD, b, (3, 4), graine=11+i)
for M_, l_, z_ in ((CG, 1580, 1334), (CD, 1580, 1334)):
    corniche(M_, l_, z_-40, 14, 46, 'brique', dessus='zinc', detail=0)
# arrière
fa = [baie(x, z, 110, 200, 'arc') for x in (-200, 200) for z in (140, 560, 960)]
mur(ARR, 800, 1340, fa, 'brique', 34, suie=.55)
for i, b in enumerate(fa):
    fenetre(ARR, b, (3, 4), graine=30+i, allumee=.3)
fronton(ARR, 0, 800, 1340, 240, 'triangle', 'brique', 'pierre', 70, 34)
descente(ARR, -370, 30, 1320, 6, graine=2)

# toit de la halle : deux pans de zinc, faîtage selon Y
for s in (-1, 1):
    Mt = pan((s*400, 812, 1340), (s, 0, 0))
    pan_zinc(Mt, 1560, 400, math.degrees(math.atan(240/400)), graine=3+s, debord=16, pas=105, usure=.12, faite=(s > 0))
# rampants du pignon avant et arrière
L = Lot('Rampants')
for y in (-4, 1594):
    for s in (-1, 1):
        L.barreau((s*418, y, 1340), (0, y, 1591), 22, 14, 'fer_noir', V3((0, 1, 0)))
        for k in range(1, 7):
            L.boulon((s*418*(1-k/7), y-8 if y < 0 else y+8, 1340+251*k/7), (0, -1 if y < 0 else 1, 0), 2.6, 'laiton_mat')
# tirants à croix du pignon
for a, b in (((-370, -6, 1352), (-160, -6, 1440)), ((-160, -6, 1352), (-330, -6, 1383)), ((370, -6, 1352), (160, -6, 1440)), ((160, -6, 1352), (330, -6, 1383))):
    L.cyl(a, b, 2.2, 'fer_noir', 6)
    for q in (a, b): L.rev([(8, -3), (8, 3)], q, -UY, 'fonte', 8)
L.cyl((-150, -5, 1365), (150, -5, 1365), 3, 'fer_noir', 6)
L.rev([(5, -18), (5, 18)], (0, -5, 1365), UX, 'laiton_mat', 8)
L.rev([(17, 0), (17, 8), (10, 12)], (0, -2, 1440), -UY, 'fonte', 14)
L.rev([(9, 0), (9, 6)], (0, -12, 1440), -UY, 'laiton', 10)
L.fin()

# ------------------------------------------------------------ les trois regards
for i, ((x, z), b) in enumerate(zip(R7, regards)):
    L = Lot('Regard%d' % i)
    o = (x, -4, z)
    L.rev([(35, -6), (48, -6), (51, -1), (50, 6), (44, 9), (38, 9), (34, 5), (34, -30)], o, -UY, 'fonte', 28, False)
    L.rev([(56, -3), (63, -3), (63, 3), (56, 4)], o, -UY, 'laiton_mat', 22, False)
    for k in range(10):
        t = 2*math.pi*k/10+.2
        q = V3((x+43*math.cos(t), -13.5, z+43*math.sin(t)))
        L.boite(q.x-3, q.x+3, q.y-1.4, q.y+1.4, q.z-3, q.z+3, 'acier')
    L.rev([(36.5, -.4), (36.5, .4), (.2, .6)], (x, 12, z), -UY, 'verre_ambre' if i != 1 else 'vitre_sale', 24, False)
    L.rev([(36, -.5), (.2, .5)], (x, 24, z), -UY, ('lueur', 1.0 if i != 1 else .7), 24, False)
    L.barreau((x-34, 8, z), (x+34, 8, z), 2.4, 2.4, 'fer_noir')
    L.barreau((x, 8, z-34), (x, 8, z+34), 2.4, 2.4, 'fer_noir', UY)
    if i == 1:   # un verre remplacé par du mica, vissé de travers
        L.boite(x-2, x+30, 5, 7, z-28, z-2, 'fer_blanc')
    # buée gelée en couronne, plus épaisse en bas
    for k in range(13):
        t = -math.pi/2+rng.normal(0, 1.1)
        rr = 52+rng.uniform(-3, 6)
        p = V3((x+rr*math.cos(t), -5, z+rr*math.sin(t)))
        h = rng.uniform(4, 9) if math.sin(t) < -.5 else rng.uniform(1.5, 4)
        L.rev([(rng.uniform(1.6, 3.2), 0), (1.2, h), (.1, h*1.8)], p, V3((0, -.25, -1)), 'porcelaine', 5)
    L.fin()
    lampe((x, -30, z), 45 if i != 1 else 30, (1.0, .55, .2), 9, groupe='atelier')
# volet à chaîne du regard bas (gauche), dans la chambre : visible par le verre quand il descend
L = Lot('Volet'); L.rev([(37, -1.2), (37, 1.2)], (-100, 36.5, 1148), -UY, 'tole', 20); L.boite(-106, -94, 33, 37, 1180, 1190, 'fer_noir'); volet_o = L.fin()
pv = pivot('volet', V3((-100, 36.5, 1148))); attacher(volet_o, pv)
L = Lot('Chaine_volet'); L.tube([(-100, 38, 1188), (-100, 38, 1300), (-176, 38, 1300), (-176, -6, 1290), (-176, -6, 945)], 1.0, 'acier', 4); L.rev([(9, -2), (9, 2)], (-176, -8, 1290), -UY, 'fonte', 12); L.rev([(4, 0), (6, 8), (3, 16)], (-176, -6, 945), -UZ, 'laiton', 8); L.fin()
def _volet(t):
    d = lisse01(.15, .35, t)-lisse01(.65, .85, t); placer(pv, dz=-78*d)
cycle('travail', 8.0, _volet)

# ------------------------------------------------------------ les deux demi-coquilles
def sd_cercle(u, w, cu, cw, r): return np.hypot(u-cu, w-cw)-r
def sd_capsule(u, w, a, b, r):
    a = np.array(a, float); b = np.array(b, float); d = b-a
    t = np.clip(((u-a[0])*d[0]+(w-a[1])*d[1])/(d@d), 0, 1)
    return np.hypot(u-a[0]-t*d[0], w-a[1]-t*d[1])-r
def sd_boite(u, w, cu, cw, hu, hw, r):
    qx = np.abs(u-cu)-hu+r; qy = np.abs(w-cw)-hw+r
    return np.hypot(np.maximum(qx, 0), np.maximum(qy, 0))+np.minimum(np.maximum(qx, qy), 0)-r
def empreinte(u, w):
    """demi-empreinte : u > 0 vers le joint central. Noyau de boîte à vilebrequin, tête, attaque de coulée, évents"""
    d = sd_boite(u, w, 45, 440, 90, 125, 55)
    d = np.minimum(d, sd_cercle(u, w, 60, 650, 62))
    d = np.minimum(d, sd_capsule(u, w, (60, 560), (60, 650), 34))
    d = np.maximum(d, -sd_cercle(u, w, 62, 440, 38))              # noyau central : bossage
    d = np.minimum(d, sd_capsule(u, w, (60, 700), (100, 800), 13))  # descente de coulée
    d = np.minimum(d, sd_cercle(u, w, 108, 822, 34))              # godet
    d = np.minimum(d, sd_capsule(u, w, (-35, 550), (-85, 700), 6))
    d = np.minimum(d, sd_capsule(u, w, (-85, 700), (-85, 868), 6))  # évent haut
    d = np.minimum(d, sd_capsule(u, w, (-38, 330), (-90, 250), 6))
    d = np.minimum(d, sd_capsule(u, w, (-90, 250), (-90, 150), 6))
    d = np.minimum(d, sd_cercle(u, w, 30, 185, 72))               # portée de noyau
    d = np.maximum(d, -sd_cercle(u, w, 30, 185, 40))
    d = np.minimum(d, sd_capsule(u, w, (50, 250), (50, 320), 15))
    return d
def coquille(cx, s):
    """s = +1 coquille gauche (joint central à droite), -1 coquille droite"""
    def grille(nu, nw, dy, dos=False):
        U = np.linspace(-150, 150, nu+1); W = np.linspace(0, 900, nw+1); UU, WW = np.meshgrid(U, W)
        # coins hauts chanfreinés (oreilles de levage)
        cut = np.maximum(0, np.abs(UU)-(150-np.maximum(0, WW-850)*.9))
        UU = UU-np.sign(UU)*cut
        for niveau in (0., -22.):
            for _ in range(2):
                q = empreinte(UU*s, WW)-niveau; gu = (empreinte((UU+.5)*s, WW)-empreinte((UU-.5)*s, WW)); gw = empreinte(UU*s, WW+.5)-empreinte(UU*s, WW-.5)
                pres = (np.abs(q) < 3.7)*(np.abs(UU) < 146)*(WW > 4)*(WW < 896)
                UU = UU-q*gu*pres; WW = WW-q*gw*pres
        d = empreinte(UU*s, WW)
        prof = 24*np.clip(-d/22, 0, 1)**.6
        bord = np.minimum(150-np.abs(UU), np.minimum(WW, 900-WW))
        prof += np.where(bord > 22, 7*np.clip((bord-22)/5, 0, 1), 0)*(d > 6)   # la portée de joint dépasse, le champ est en retrait
        V = np.stack([cx+UU, -110+prof+dy, WW], -1).reshape(-1, 3)
        F = []; mats = []
        D = empreinte(UU*s, WW).ravel(); U1 = UU.ravel(); W1 = WW.ravel()
        sur = (np.abs(D) < .8) | (np.abs(D+22) < .8)
        for j in range(nw):
            for i in range(nu):
                a = j*(nu+1)+i; q = [a, a+1, a+nu+2, a+nu+1]
                if not dos and sur[q[0]] and sur[q[2]]: morceaux = [[q[0], q[1], q[2]], [q[0], q[2], q[3]]]
                elif not dos and sur[q[1]] and sur[q[3]]: morceaux = [[q[0], q[1], q[3]], [q[1], q[2], q[3]]]
                else: morceaux = [q]
                for f in morceaux:
                    um = float(U1[f].mean()); wm = float(W1[f].mean())
                    dm = float(empreinte(np.float64(um*s), np.float64(wm))); bm = min(150-abs(um), wm, 900-wm)
                    if dos: m = 'fonte'
                    elif dm < -.3: m = 'fer_noir'
                    elif bm < 20: m = 'acier'
                    elif wm < 55+22*math.sin(um*.07+cx)+10*math.sin(um*.19): m = 'tole_rouillee'
                    else: m = 'fonte'
                    F.append(f[::-1] if dos else f); mats.append(m)
        return V, F, mats, (nu, nw)
    L = Lot('Coquille%d' % (s > 0))
    V, F, mats, (nu, nw) = grille(32, 90, 0)
    for m in set(mats):
        idx = [f for f, k in zip(F, mats) if k == m]; used = sorted({i for f in idx for i in f}); re = {v: k for k, v in enumerate(used)}
        L.add(m, V[used], [tuple(re[i] for i in f) for f in idx])
    Vd, Fd, _, _ = grille(8, 24, 14, True)
    L.add('fonte', Vd, Fd)
    # chant : tour complet de la coquille
    ring = [i for i in range(nu+1)]+[(j*(nu+1)+nu) for j in range(1, nw+1)]+[nw*(nu+1)+i for i in range(nu-1, -1, -1)]+[j*(nu+1) for j in range(nw-1, 0, -1)]
    P = V[ring]; n = len(ring); Q = P.copy(); Q[:, 1] = -90
    L.add('acier', np.vstack([P, Q]), [(i, (i+1) % n, n+(i+1) % n, n+i)[::-1] for i in range(n)])
    # nervures du dos, poinçons d'épure, boulons de joint, goujons et douilles
    for w in (150, 380, 620, 790): L.boite(cx-146, cx+146, -90, -84, w-5, w+5, 'fonte')
    for u in (-134, 134):
        for w in np.linspace(34, 866, 9):
            if abs(u) > 150-max(0, w-850)*.9-10: continue
            L.rev([(8.5, 0), (8.5, 4), (6, 5)], (cx+u, -108.5, w), -UY, 'fer_noir', 10)
            L.boite(cx+u-4.2, cx+u+4.2, -119, -113, w-4.2, w+4.2, 'acier' if rng.random() < .8 else 'tole_rouillee')
    for w in (95, 430, 760):
        u = -s*108
        if s > 0:
            L.rev([(13, 0), (12, 4), (8, 6), (8, 22), (6, 28), (.5, 30)], (cx+u, -102, w), -UY, 'acier_poli', 12)
        else:
            L.rev([(17, 0), (16, 9), (11, 10), (9.5, 2)], (cx+u, -101, w), -UY, 'acier', 14, False)
            L.rev([(9.6, 0), (.2, .5)], (cx+u, -103.5, w), -UY, 'trou', 14, False)
    # évents bouchés au brai
    for u, w in ((-s*85, 868), (-s*90, 150)):
        L.rev([(11, 0), (9, 6), (4, 9), (.3, 10)], (cx+u, -90, w), -UY, 'bitume', 9)
    # oreilles de levage
    for u in (-92, 92):
        L.tube([(cx+u+14*math.cos(t), -98, 900+13*math.sin(t)) for t in np.linspace(0, math.pi, 8)], 3.4, 'fer_noir', 6)
    # pieds : sabots de fonte scellés, coins
    for u in (-105, 105):
        L.boite(cx+u-34, cx+u+34, -122, -78, 0, 16, 'fonte', '-z'); L.boite(cx+u-22, cx+u+22, -126, -110, 14, 30, 'fonte')
        L.boulon((cx+u, -126.2, 22), (0, -1, 0), 3, 'acier')
    L.col(cx-150, cx+150, -110, -84, 0, 900)
    L.fin()
coquille(-230, 1); coquille(230, -1)

# derrière les coquilles, les consoles : on ne s'y glisse pas
L = Lot('Col_consoles')
for cx in (-230, 230): L.col(cx-148, cx+148, -84, 0, 0, 200)
L.fin()

# traces d'épure au poinçon : axes, arcs de retrait, cotes
L = Lot('Epures')
def trait(a, b): L.barreau(a, b, 1.1, .9, 'acier_poli', V3((0, 1, 0)))
for cx, s in ((-230, 1), (230, -1)):
    y = -103.5
    trait((cx-s*125, y, 440), (cx-s*62, y, 440)); trait((cx-s*125, y, 650), (cx-s*55, y, 650))
    trait((cx-s*112, y, 425), (cx-s*112, y, 665))
    for k in range(13): trait((cx-s*112, y, 440+k*17.5), (cx-s*(103 if k % 4 else 96), y, 440+k*17.5))
    L.tube([(cx-s*105+34*math.cos(t), y, 320+34*math.sin(t)) for t in np.linspace(.2, 3.6, 12)], .6, 'acier_poli', 4)
    plaque_id((cx+s*(-102), -104, 70), (0, -1, 0), [('CP 0417', 5.5), ('DEMI-' + ('A' if s > 0 else 'B'), 5)], 44, 20)
L.fin()

# six consoles par coquille et deux tirants à l'ossature
L = Lot('Consoles_coquilles')
for cx, s in ((-230, 1), (230, -1)):
    for u in (-130, 130):
        for z in (90, 450, 820):
            x = cx+u
            L.boite(x-4, x+4, -90, 0, z, z+9, 'fer_noir')
            L.barreau((x, -86, z+4), (x, -3, z-58), 5, 5, 'fer_noir', UX)
            L.boite(x-10, x+10, -5, 2, z-72, z+16, 'fonte', '+y')
            for dz in (-62, 8): L.boulon((x, -5.4, z+dz), (0, -1, 0), 3, 'acier')
    # tirants d'acier vers l'ossature, avec lanterne de réglage
    a = V3((cx-s*120, -92, 880)); b = V3((cx-s*150, -4, 1000))
    L.cyl(a, b, 3, 'acier', 8); m = (a+b)/2; d = (b-a).normalized()
    L.rev([(5.5, -14), (7, -10), (5, 0), (7, 10), (5.5, 14)], m, d, 'laiton_mat', 8)
    L.boite(b.x-13, b.x+13, -5, 2, b.z-13, b.z+13, 'fonte', '+y'); L.boulon((b.x, -5.5, b.z), (0, -1, 0), 4, 'acier')
# entretoises au-dessus de la fente
for z in (610, 862):
    L.cyl((-82, -97, z), (82, -97, z), 4, 'acier', 8)
    L.rev([(7, -16), (9, -10), (6.5, 0), (9, 10), (7, 16)], (0, -97, z), UX, 'laiton_mat', 8)
    for s in (-1, 1): L.rev([(9, -3), (9, 3)], (s*81, -97, z), UX, 'fonte', 10)
L.fin()

# ------------------------------------------------------------ la porte P4 dans la fente
pf = ZS
L = Lot('Porte')
for s in (-1, 1):
    L.boite(min(s*80, s*89), max(s*80, s*89), -5, 40, pf, pf+329, 'fer_noir', '-z', col=True)
L.boite(-89, 89, -6, 40, pf+320, pf+331, 'fer_noir')
for k in range(9): L.boulon((-80+k*20, -6, pf+325.5), (0, -1, 0), 2, 'laiton_mat')
L.fin()
for s in (-1, 1):
    L = Lot('Vantail')
    # dessiné fermé puis ouvert vers l'intérieur à 96 degrés autour du gond
    T = Matrix.Translation((s*80, 30, 0))@Matrix.Rotation(math.radians(-s*96), 4, 'Z')@Matrix.Translation((-s*80, -30, 0))
    x0, x1 = sorted((s*80, s*1.0))
    L.boite(x0, x1, 27, 33, pf+2, pf+318, 'peinture_verte', T=T)
    for z in (pf+20, pf+108, pf+205, pf+296): L.boite(x0+2, x1-2, 24, 27, z-7, z+7, 'fer_noir', T=T)
    for z in (pf+64, pf+156, pf+250): L.boite(x0+10, x1-10, 25.4, 27, z-30, z+30, 'peinture_verte', T=T)
    for z in (pf+20, pf+108, pf+205, pf+296):
        for u in np.linspace(x0+8, x1-8, 3): L.boulon(T@V3((u, 24.2, z)), T.to_3x3()@V3((0, -1, 0)), 1.3, 'acier')
    for z in (pf+40, pf+280): L.cyl(T@V3((s*80, 30, z-12)), T@V3((s*80, 30, z+12)), 4, 'fonte', 8)
    if s < 0:
        L.tube([T@V3((-14+9*math.sin(t), 25.5, pf+112+13*math.cos(t))) for t in np.arange(10)*math.pi/5], 1.6, 'laiton', 6, True)
        L.boite(-44, -22, 23.5, 27, pf+96, pf+130, 'laiton_mat', T=T)
    L.fin()
ancre('porte', (0, 0, ZS), (0, -1, 0), classe='P4', largeur=160, hauteur=320, vers='interieur', etat='ouverte')
ancre('poignee', (-72, 80, pf+112), (1, 0, 0))
# seuil de fonte de 12 cm, striures polies par les pieds, rampe d'accès
L = Lot('Seuil'); L.boite(-92, 92, -24, 34, 0, ZS, 'fonte', '-z', col=True)
for k in range(5): L.boite(-84, 84, -20+k*10, -17+k*10, ZS-.4, ZS+.5, 'acier_poli' if k in (1, 2) else 'fer_noir')
L.pente((0, -52, 0), (0, -24, ZS), 180); L.boite(-92, 92, -46, -22, 0, 5, 'pierre', '-z'); L.fin()
# lanterne au-dessus de la porte, plaque de la compagnie, boîte à livrets
# enseigne coulée, boulonnée sur les portées des deux coquilles, à la face : lisible depuis la rue
L = Lot('Enseigne_porte')
L.boite(-92, 92, -122, -108, 356, 452, 'fer_noir'); L.boite(-84, 84, -124, -121, 364, 444, 'email_blanc')
for u in (-88, 88):
    for z in (364, 444): L.boulon((u, -122.3, z), (0, -1, 0), 3.2, 'laiton')
L.tube([(0, -116, 450), (0, -118, 486), (0, -146, 498), (0, -160, 484)], 2.6, 'fer_noir', 6)
L.rev([(4, 0), (7, 3), (21, 15), (19, 15), (5, 6)], (0, -160, 488), -UZ, 'peinture_verte', 12, False)
L.rev([(3, 0), (5, 6), (.3, 10)], (0, -160, 488), -UZ, 'lampe', 8)
L.fin()
texte('MODELERIE', base3((0, -124.3, 416), UX, -UY), 30, 'encre', .15)
texte('TRACÉ DES PLAQUES', base3((0, -124.3, 382), UX, -UY), 15, 'encre', .15)
lampe((0, -166, 470), 40, (1.0, .66, .3), 6, groupe='atelier')

# dissymétrie : un noyau resté dans la demi-A, une fêlure agrafée sur la demi-B
L = Lot('Noyau_oublie')
L.rev([(.5, 0), (20, 2), (20, 34), (31, 38), (31, 112), (17, 118), (17, 150), (31, 156), (31, 208), (19, 212), (19, 238), (.5, 240)], (-185, -96, 325), UZ, 'cendre', 14)
for z in (398, 512):
    L.boite(-224, -146, -130, -125, z-6, z+6, 'fer_noir')
    for x in (-221, -149): L.boite(x-4, x+4, -128, -84, z-5, z+5, 'fer_noir'); L.boulon((x, -130.2, z), (0, -1, 0), 4, 'laiton')
L.fin()
L = Lot('Agrafes_fêlure')
fel = [(381, 250), (352, 286), (362, 322), (330, 352), (336, 392), (305, 420)]
for (x0, z0), (x1, z1) in zip(fel, fel[1:]): L.barreau((x0, -103.6, z0), (x1, -103.6, z1), 2.2, 1.4, 'bitume', V3((0, 1, 0)))
for (x0, z0), (x1, z1) in zip(fel, fel[1:]):
    m = V3(((x0+x1)/2, -104.6, (z0+z1)/2)); d = V3((x1-x0, 0, z1-z0)).normalized(); t = V3((-d.z, 0, d.x))
    L.barreau(m-t*17, m+t*17, 6, 4, 'bronze', V3((0, 1, 0)))
    for k in (-1, 1): L.boulon(m+t*k*14+V3((0, -2, 0)), (0, -1, 0), 2.8, 'acier')
L.fin()

# ------------------------------------------------------------ aile gauche (la fosse dessous)
mur_g = [baie(-60, 110, 96, 190, 'arc'), baie(72, 130, 46, 120, 'cintre'), baie(-52, 430, 110, 210, 'cintre'), baie(74, 470, 50, 50, 'rond')]
mur(AG, 240, 760, mur_g, 'brique', 36, interieur='brique_vernissee', suie=.4)
fenetre(AG, mur_g[0], (3, 6), allumee=.9, fond=False, graine=2)
fenetre(AG, mur_g[1], (2, 4), allumee=.2, graine=6, usure=.4)
verriere(AG, mur_g[2], (32, 42), allumee=.7, graine=3)
oeil_de_boeuf(AG, mur_g[3], 4, .6)
soubassement(AG, 240, 90, 6, 'pierre')
bandeau(AG, 240, 370, 'pierre', 'larmier')
pilastre(AG, -106, 90, 740, 34, 13)
# flanc et fond de l'aile
AF = pan((-640, 885, 0), (-1, 0, 0))
mur(AF, 1430, 760, [], 'brique', 30, interieur='brique_vernissee', suie=.5, col=True)
mur(pan((-520, 1590, 0), (0, 1, 0)), 240, 760, [baie(0, 200, 90, 180, 'arc')], 'brique', 30, suie=.5)
terrasse(-640, -396, 170, 1590, 760, 46, sauf='d')
corniche(AG, 240, 712, 20, 48, 'brique', dessus='zinc', detail=1)
gouttiere(AG, 240, 706, 22, graine=4)
descente(AG, -108, 25, 700, 5.5, graine=5)

# les trois évents de l'étuve : sortent du mur, montent, coiffés ; la buée de sable s'en échappe
L = Lot('Events')
for i, (x, y, z0, z1) in enumerate(((-470, 232, 806, 990), (-545, 300, 806, 1090), (-612, 224, 806, 930))):
    L.cyl((x, y, 762), (x, y, z1), 12.5, 'tole' if i != 1 else 'zinc', 14)
    for z in (778, (z0+z1)/2+10, z1-8): L.rev([(16, -3), (16, 3)], (x, y, z), UZ, 'fer_noir', 14)
    L.rev([(12, 0), (22, 8), (25, 10), (3, 22), (.3, 24)], (x, y, z1+10), UZ, 'tole_rouillee', 14)
    for k in range(3): t = 2.1*k; L.cyl((x+11*math.cos(t), y+11*math.sin(t), z1-4), (x+18*math.cos(t), y+18*math.sin(t), z1+17), 1.1, 'fer_noir', 5)
    vapeur((x, y-4, z1+8), (0, -.3, .9), .7, .14, .7, 'vapeur', .18+.07*i)
# conduits de buée : de l'étuve (arrière) au pied des évents, sur la terrasse
for x, y in ((-470, 232), (-545, 300), (-612, 224)):
    L.tube(coudes([(x, 1020, 790), (x, y+60, 790), (x, y, 790), (x, y, 830)], 22), 10, 'tole', 10)
    for q in np.arange(y+120, 1000, 190): L.boite(x-14, x+14, q-4, q+4, 762, 782, 'fonte', '-z'); L.rev([(12, -3), (12, 3)], (x, q, 790), UY, 'fer_noir', 10)
L.fin()

# trappe à houille et tas au pied de l'aile
L = Lot('Trappe_houille')
L.boite(-642, -596, 138, 172, 0, 72, 'fonte', '-z'); L.prisme([(-642, 72), (-596, 72), (-600, 96), (-638, 96)], 30, 'tole', ga(170))
L.boite(-636, -602, 132, 138, 24, 62, 'fer_noir'); L.cyl((-636, 130, 62), (-602, 130, 62), 2.2, 'laiton', 8); L.col(-642, -596, 138, 172, 0, 90)
for k in range(28):
    x = rng.uniform(-592, -530); y = rng.uniform(118, 168); r = rng.uniform(3, 7.5)*(1-abs(x+560)/60)
    if r > 1.5: L.rev([(r*.6, -r*.6), (r, 0), (r*.4, r*.7)], (x, y, r*.5+max(0, 10-abs(x+560)/3)*(y > 135)), (rng.normal(0, .5), rng.normal(0, .5), 1), 'charbon', 6)
L.fin()
L = Lot('Planche_compteur'); L.boite(-524, -476, 160, 171, 112, 232, 'fonte'); L.fin()
compteur(AG, 20, 140, .55, 'courant', graine=3)
fusibles(AG, 20, 200, (2, 2), 5)
train_mural(dec(AG, y=-2), 20, 345, (18, 36, 14, 28), (8., -10., 14.), .3, 2.0)
porte_conduites(AG, 232, 318, purges=(40,), gaz=False, graine=3, pas=110)
boite_livrets(AV, -392, 125, 2) if False else None
applique(AG, 36, 262, 'gaz', 80, 8)
affiche(AG, 14, 150, 'cons_braise_seuil', 34)

# ------------------------------------------------------------ baie latérale : la romaine à châssis
XR = 525.
mur(pan((XR, 640, 0)), 250, 860, [baie(0, 120, 120, 300, 'arc'), baie(0, 660, 130, 150, 'arc')], 'brique', 34, suie=.55)
for b, g in ((baie(0, 120, 120, 300, 'arc'), 21), (baie(0, 660, 130, 150, 'arc'), 22)):
    fenetre(pan((XR, 640, 0)), b, (3, 5), graine=g, allumee=.8)
mur(pan((642, 1115, 0), (1, 0, 0)), 950, 700, [], 'brique', 26, suie=.5)
mur(pan((XR, 1590, 0), (0, 1, 0)), 250, 700, [], 'brique', 26, suie=.5)
for k in range(3):   # toiture en dents de scie de l'arrière droit
    y0 = 662+k*308
    L = Lot('Shed%d' % k)
    L.prisme([(y0, 690), (y0+310, 690), (y0, 860)], 250, 'brique', base3((400, 0, 0), V3((0, 1, 0)), V3((1, 0, 0))))
    L.barreau((404, y0-2, 712), (646, y0-2, 712), 8, 8, 'fer_noir', UY)
    L.boite(414, 636, y0-3, y0+1, 716, 846, 'vitre_sale')
    for u in np.linspace(414, 636, 6): L.boite(u-3, u+3, y0-6, y0+1, 712, 852, 'fer_noir')
    for z in (782, 846): L.boite(412, 638, y0-6, y0+1, z-3, z+3, 'fer_noir')
    L.barreau((525, y0, 866), (525, y0+310, 694), 256, 6, 'zinc', UZ) if False else L.add('zinc', [(396, y0-10, 870), (654, y0-10, 870), (654, y0+310, 696), (396, y0+310, 696)], [(3, 2, 1, 0)])
    for u in np.linspace(400, 650, 6): L.barreau((u, y0-10, 872), (u, y0+310, 698), 3, 4, 'zinc', UZ)
    L.cyl((394, y0-10, 871), (656, y0-10, 871), 5, 'cuivre', 8)
    L.fin()
for y_ in (860, 1180, 1500): pilastre(pan((642, y_, 0), (1, 0, 0)), 0, 0, 690, 40, 8, detail=0) if False else pilastre(pan((642, y_, 0), (1, 0, 0)), 0, 0, 690, 40, 8)
L = Lot('Mur_bas_av'); L.boite(402, 648, 640, 662, 700, 866, 'brique', '-z'); L.fin()
L = Lot('Baie_dalle')
L.boite(398, 648, -2, 642, 0, 5, 'plaque_sol', '-z', col=True)
L.fin()
# ossature : quatre colonnes de fonte, sommiers rivetés, plancher haut
for x in (416, 634):
    for y in (6, 330):
        colonne((x, y, 0), 596, 11 if y < 100 else 9, 'fonte', 0, col=True, n=8)
    poutre_i((x, -40, 596), (x, 640, 596), 28, 14, 'fer_noir', 45)
for y in (-28, 330, 626):
    poutre_i((404, y, 624), (646, y, 624), 24, 12, 'fer_noir', 0)
L = Lot('Contrefiches')
for x, s in ((416, 1), (634, -1)):
    L.barreau((x, 6, 500), (x+s*96, 6, 598), 7, 5, 'fer_noir', UY)
    L.barreau((x, 6, 500), (x, 100, 598), 7, 5, 'fer_noir', UX)
    L.rev([(26, -2.5), (26, 2.5)], (x+s*30, 6, 566), -UY, 'fonte', 14, False)
L.fin()
# chambre des poulies en encorbellement au-dessus de la baie
AH = pan((XR, -36, 0))
hb = [baie(-52, 700, 70, 110, 'cintre'), baie(56, 690, 62, 62, 'rond')]
mur_tole(AH, 244, 232, hb, 648, 80, 'tole', 24, usure=.35, graine=5)
fenetre(AH, hb[0], (2, 3), graine=9, allumee=.8, fond=False)
oeil_de_boeuf(AH, hb[1], 2, .7, fond=False)
L = Lot('Fonds_chambre'); L.boite(XR-94, XR-10, -14, -12, 696, 816, ('lueur', .45)); L.boite(XR+18, XR+94, -14, -12, 684, 758, 'trou'); L.fin()
for x, d in ((XR-122, -1), (XR+122, 1)):
    mur_tole(pan((x, 302, 0), (d, 0, 0)), 676, 232, [], 648, 110, 'tole', 16, usure=.4, graine=7+d, detail=0)
L = Lot('Chambre_fond'); L.boite(403, 647, -36, 642, 642, 650, 'fer_noir'); L.fin()
for k, (z0, z1) in enumerate(((880, 1000),)):
    pan_zinc(pan((XR, -52, z0)), 260, 330, 20, graine=8, debord=6)
    pan_zinc(pan((XR, 608, z0), (0, 1, 0)), 260, 330, 20, graine=9, debord=6, faite=False)
for s in (-1, 1):
    L = Lot('Joue_toit'); xx = XR+s*122; L.prisme([(-36, 878), (642, 878), (296, 1000)], 4, 'tole', base3((xx-2, 0, 0), V3((0, 1, 0)), V3((1, 0, 0)))); L.fin()
L = Lot('Pignon_chambre'); L.prisme([(403, 878), (647, 878), (525, 920)], 3, 'tole_rouillee', ga(-33)); L.fin()
enseigne_potence(AH, -60, 690, 'cons_braise_seuil', 40, 50) if False else None

# poids étalons et tableau des tares contre la joue de la halle
L = Lot('Etalons')
L.boite(401, 428, 60, 470, 40, 46, 'fonte'); L.boite(401, 428, 60, 470, 110, 115, 'fonte')
for y in (70, 260, 460): L.boite(401, 408, y-4, y+4, 0, 130, 'fer_noir'); L.boite(401, 428, y-4, y+4, 0, 8, 'fonte')
for k, y in enumerate((95, 140, 190, 250, 320, 395)):
    rr = 9+k*2.2
    for z0 in (115, 46):
        if z0 == 46 and k % 2: continue
        L.rev([(rr*.9, 0), (rr, 3), (rr, rr*1.5), (rr*.7, rr*1.8), (rr*.25, rr*1.85)], (414, y, z0), UZ, 'fonte' if k % 3 else 'tole_rouillee', 12)
        L.tube([(414, y-4, z0+rr*1.8), (414, y-4, z0+rr*1.8+7), (414, y+4, z0+rr*1.8+7), (414, y+4, z0+rr*1.8)], 1.3, 'acier', 4)
L.boite(400, 404, 150, 330, 170, 300, 'fonte'); L.boite(403.5, 405, 158, 322, 178, 292, 'email_blanc')
for k in range(7):
    z = 278-k*15
    L.boite(405, 405.4, 168, 168+rng.uniform(50, 90), z-2, z+2, 'encre'); L.boite(405, 405.4, 280, 310, z-2, z+2, 'encre' if k != 3 else 'encre_rouge')
L.col(400, 430, 60, 470, 0, 135)
L.fin()
applique(pan((400, 240, 0), (1, 0, 0)), 0, 350, 'abat', 70, 7)
applique(pan((XR, 640, 0)), -84, 330, 'col', 90, 8)

# -- la romaine : potence, couteau, fléau de 6 m, contrepoids sur galets, étrier et châssis
ZF = 448.; YK = 515.; YE = YK+45.; YB = YK-540.
L = Lot('Potence_romaine')
for x in (XR-70, XR+70):
    L.boite(x-10, x+10, YK-16, YK+16, 5, ZF-30, 'fonte', '-z'); L.boite(x-24, x+24, YK-34, YK+34, 4, 12, 'fonte', '-z')
    L.barreau((x, YK+110, 8), (x, YK+14, 300), 12, 12, 'fonte', UX)
    for z in (40, 140, 240, 340): L.boulon((x, YK-16.5, z), (0, -1, 0), 3.4, 'acier')
    L.col(x-12, x+12, YK-18, YK+18, 0, ZF)
L.boite(XR-82, XR+82, YK-18, YK+18, ZF-42, ZF-18, 'fer_noir')
for x in (XR-22, XR+22):
    L.prisme([(x-9, ZF-18), (x+9, ZF-18), (x+4, ZF-3), (x-4, ZF-3)], 30, 'fonte', ga(YK+15))
# butée et guide à l'avant
L.boite(XR-40, XR-30, YB+22, YB+38, 0, ZF+60, 'fonte', '-z'); L.boite(XR+30, XR+40, YB+22, YB+38, 0, ZF+60, 'fonte', '-z')
L.boite(XR-44, XR+44, YB+20, YB+40, ZF-40, ZF-24, 'bronze'); L.boite(XR-44, XR+44, YB+20, YB+40, ZF+60, ZF+72, 'fonte')
L.col(XR-42, XR-28, YB+20, YB+40, 0, ZF); L.col(XR+28, XR+42, YB+20, YB+40, 0, ZF)
L.fin()
L = Lot('Fleau')
for s in (-13, 13):
    L.boite(XR+s-3, XR+s+3, YB, YE+22, ZF-4, ZF+30, 'peinture_rouge')
    for z_ in (ZF-5, ZF+31): L.boite(XR+s-4.4, XR+s+4.4, YB, YE+22, z_-2, z_+2, 'acier_poli')
    for y in np.arange(YB+18, YE+10, 24): L.rivets([(XR+s*1.24, y, ZF+2), (XR+s*1.24, y, ZF+24)], (np.sign(s), 0, 0), 2.0, 'fer_noir', True)
for y in np.arange(YB+8, YE, 66): L.boite(XR-10, XR+10, y, y+8, ZF+2, ZF+22, 'acier')
L.boite(XR-20, XR+20, YK-5, YK+5, ZF-6, ZF+4, 'acier_poli')
# graduations de laiton, effacées entre 4 et 6 t
for k in range(0, 73, 2):
    y = YK-38-k*6.8
    if y < YB+30: break
    if 26 <= k <= 39 and rng.random() < .75: continue
    h = 16 if k % 10 == 0 else (11 if k % 5 == 0 else 7)
    for s in (-1, 1): L.boite(XR+s*16.2-.5, XR+s*16.2+.5, y-.8, y+.8, ZF+28-h, ZF+28, 'laiton')
for k, y in enumerate(np.arange(YK-38, YB+30, -136)):
    texte(str(2*k), base3((XR-17, y, ZF+6), V3((0, -1, 0)), V3((-1, 0, 0))), 9, 'email_blanc')
# étrier
L.cyl((XR-24, YE, ZF+12), (XR+24, YE, ZF+12), 6, 'acier_poli', 10)
for s in (-1, 1): L.barreau((XR+s*21, YE, ZF+12), (XR+s*52, YE, ZF-150), 6, 6, 'fer_noir', UY)
L.fin()
L = Lot('Chassis')
zc0, zc1 = 46., 132.
for y in (YE-78, YE+70): L.boite(XR-95, XR+95, y, y+8, zc0, zc1, 'fonte')
for x in (XR-95, XR+87): L.boite(x, x+8, YE-78, YE+78, zc0, zc1, 'fonte')
L.boite(XR-88, XR+88, YE-71, YE+71, zc0+4, zc1-12, 'cendre')
for u, v in ((-50, -30), (40, 22)): L.rev([(14, 0), (10, 10), (.5, 12)], (XR+u, YE+v, zc1-12), UZ, 'fer_noir', 10)
for x in (XR-92, XR+92):
    for y in (YE-74, YE+74): L.rev([(5, -10), (5, 36), (2, 40)], (x, y, zc1-24), UZ, 'acier', 8)
for s in (-1, 1):
    L.cyl((XR+s*95, YE, 100), (XR+s*110, YE, 100), 7, 'acier', 8)
    L.tube([(XR+s*104, YE, 100), (XR+s*76, YE, 230), (XR+s*52, YE, ZF-150)], 2.4, 'acier', 6)
L.col(XR-97, XR+97, YE-80, YE+80, 0, zc1); L.fin()
L = Lot('Contrepoids')
yc = YB+130
L.rev([(36, -30), (54, -26), (58, -12), (58, 12), (54, 26), (36, 30)], (XR, yc, ZF-52), UY, 'fonte', 22)
for q in (-18, 0, 18): L.rev([(59.5, -2.5), (59.5, 2.5)], (XR, yc+q, ZF-52), UY, 'fer_noir' if q else 'laiton_mat', 22, False)
for s in (-1, 1):
    L.boite(XR+s*20-3, XR+s*20+3, yc-24, yc+24, ZF-10, ZF+46, 'fer_noir')
    for q in (-15, 15):
        L.rev([(10, -3), (10, 3)], (XR+s*14, yc+q, ZF+40), UX, 'bronze', 14); L.rev([(3, -9), (3, 9)], (XR+s*18, yc+q, ZF+40), UX, 'acier_poli', 8)
plaque_objs = []
L.boite(XR-24, XR+24, yc-33, yc-30, ZF-72, ZF-40, 'laiton')
cp = L.fin()
T_ = [o for o in cp]
texte_o = None
anime(cp, Matrix(), (XR, yc, ZF), (0, 1, 0), 'glisse', .045, 75, nom='contrepoids')
# chaîne du contrepoids et sa manivelle de commande
L = Lot('Chaine_romaine')
chaine([(XR+9, YB+26, ZF+47), (XR+9, YK-30, ZF+47), (XR+9, YK-30, ZF+34), (XR+9, YB+26, ZF+34)], 44, 3.6)
L.rev([(9, -3), (9, 3)], (XR+9, YB+26, ZF+40), UX, 'fonte', 12); L.rev([(9, -3), (9, 3)], (XR+9, YK-30, ZF+40), UX, 'fonte', 12)
L.fin()
train_mural(pan((XR+96, 330, 0), (-1, 0, 0)), 0, 300, (20, 34, 16), (25., -20.), .18, 2.0, grille=False) if False else None
train_mural(pan((644, 300, 0), (-1, 0, 0)), 0, 250, (14, 40, 20), (60., 15.), .2, 2.0, grille=False)
vis_ = None
chaine([(634, 300, 270), (634, 300, 430), (XR+20, 505, 470)], 42, 4, ferme=False)
cadran(repere(V3((XR-70, YK-16.5, 300)), -UY), 17, 11, 9, 4.2, 22, animer=(6, .3))
panneau('cons_braise_seuil', (XR-70, YK-19, 250), (0, -1, 0), 30) if False else None
L = Lot('Cadre_cadran'); L.rev([(20, -3), (21, 1), (18, 3)], (XR-70, YK-15.5, 300), -UY, 'laiton', 18, False); L.fin()
plaque_id((XR+70, YK-17, 230), (0, -1, 0), [('ROMAINE', 6), ('10 800 KG', 7), ('TARÉE À VIDE', 4)], 34, 30)
ancre('interaction', (XR-30, -30, 110), (0, -1, 0), action='peser')
ancre('poste', (XR-72, -48, 5), (1, 0, 0), metier='peseur')
suspension((XR, 200, 644), 74, 90, 8, 'atelier')
# grand cadran de pesée, pendu au sommier : la tare se lit depuis le milieu de la rue
L = Lot('Boitier_pesee')
L.rev([(58, -12), (62, -4), (62, 6), (54, 10), (50, 6)], (XR, -48, 528), -UY, 'laiton_mat', 28, False)
L.rev([(60, -12), (.5, -13)], (XR, -48, 528), -UY, 'fonte', 28)
for x in (XR-34, XR+34): L.boite(x-4, x+4, -46, -36, 570, 626, 'fer_noir'); L.boulon((x, -46.2, 612), (0, -1, 0), 3, 'acier')
L.cyl((XR, -38, 470), (XR, -38, 370), 1.3, 'acier', 5); L.tube([(XR, -38, 370), (XR, -38, 356), (XR+8, -38, 348), (XR+14, -38, 356)], 2.6, 'fer_noir', 6)
L.boite(XR-4, XR+4, -44, -34, 466, 474, 'fonte')
L.fin()
cadran(repere(V3((XR, -48, 528)), -UY), 50, 12, 9, 6.4, 24, animer=(8, .25))

# ------------------------------------------------------------ toit : cheminée, lanterneau, silo, goulotte, mitre, palan
haute_cheminee((-275, 1180, 1300), 955, 68, 46, 120, 14, True, 4)
L = Lot('Solin_cheminee'); L.boite(-365, -185, 1090, 1270, 1392, 1416, 'zinc'); L.fin()
vapeur((-275, 1180, 2300), (0, 0, 1), 1.4, .7, 1.1, 'fumee')
# lanterneau de faîtage à lames
L = Lot('Lanterneau')
for s in (-1, 1):
    L.boite(min(s*62, s*70), max(s*62, s*70), 190, 780, 1530, 1655, 'fer_noir')
    for z in (1578, 1598, 1618): L.boite(min(s*69, s*80), max(s*69, s*80), 196, 774, z, z+5, 'zinc', T=None)
    for y in np.arange(190, 781, 98): L.boite(s*76-4, s*76+4, y-4, y+4, 1540, 1655, 'fonte')
for y in (190, 772): L.boite(-70, 70, y, y+8, 1520, 1650, 'tole')
L.prisme([(-92, 1650), (92, 1650), (0, 1712)], 620, 'zinc', ga(795))
for y in (178, 795): L.rev([(3, 0), (5, 12), (2, 20), (1, 55), (.2, 58)], (0, y, 1706), UZ, 'cuivre', 8)
L.boite(-55, 55, 196, 772, 1545, 1549, ('lueur', .35))
L.fin()
# mitre tournante
L = Lot('Conduit_mitre'); L.cyl((215, 520, 1420), (215, 520, 1665), 21, 'tole', 14)
for z in (1470, 1560, 1660): L.rev([(25, -4), (25, 4)], (215, 520, z), UZ, 'fer_noir', 14)
for t in (.4, 2.5, 4.6): L.cyl((215, 520, 1640), (215+95*math.cos(t), 520+95*math.sin(t), 1460), 1, 'acier', 4)
L.fin()
L = Lot('Mitre'); L.tube(coudes([(215, 520, 1650), (215, 520, 1706), (215, 464, 1706)], 22), 25, 'tole_rouillee', 14, bouts=False)
L.rev([(25, 0), (34, 14), (31, 16)], (215, 466, 1706), -UY, 'tole', 16, False); L.rev([(24.5, 0), (.3, .5)], (215, 468, 1706), -UY, 'trou', 16, False)
L.boite(213, 217, 541, 640, 1690, 1736, 'cuivre'); mo = L.fin(); anime(mo, Matrix(), (215, 520, 1700), (0, 0, 1), 'bat', .07, 1.1, nom='mitre')
vapeur((215, 450, 1706), (0, -1, .3), .4, .2, .8, 'fumee')
# silo à sable sur l'aile gauche
SX, SY = -522., 640.
H = 330.   # surélévation du silo : il doit se lire au-dessus du toit
L = Lot('Silo')
for dx in (-78, 78):
    for dy in (-78, 78):
        L.barreau((SX+dx, SY+dy, 760), (SX+dx*.93, SY+dy*.93, 1150+H), 9, 9, 'fer_noir', UX)
        L.boite(SX+dx-13, SX+dx+13, SY+dy-13, SY+dy+13, 762, 768, 'fonte')
for dy in (-76, 76):
    [(L.cyl((SX-77, SY+dy, z), (SX+74, SY+dy, z+230), 2, 'fer_noir', 5), L.cyl((SX+77, SY+dy, z), (SX-74, SY+dy, z+230), 2, 'fer_noir', 5)) for z in (790, 1050)]
    for z in (1036, 1280): L.barreau((SX-75, SY+dy, z), (SX+75, SY+dy, z), 6, 6, 'fer_noir', UY)
L.rev([(16, 935), (24, 950), (102, 1100), (108, 1105), (104, 1112), (104, 1420), (109, 1426), (100, 1434), (34, 1478), (30, 1492), (.3, 1496)], (SX, SY, H), UZ, 'tole', 22)
for z in (1112+H, 1215+H, 1320+H, 1420+H): L.rev([(106.5, z-4), (106.5, z+4)], (SX, SY, 0), UZ, 'fer_noir', 22, False)
for k in range(14):
    t = 2*math.pi*k/14
    L.rivets([(SX+105*math.cos(t), SY+105*math.sin(t), z) for z in (1140+H, 1185+H, 1250+H, 1290+H, 1355+H, 1390+H)], (math.cos(t), math.sin(t), 0), 2.2, 'fer_noir', True)
L.boite(SX-40, SX+10, SY-108, SY-102, 1170+H, 1270+H, 'tole_rouillee')
L.boite(SX+30, SX+38, SY-100, SY-95, 1140+H, 1400+H, 'laiton_mat'); L.boite(SX+32, SX+36, SY-102, SY-99, 1150+H, 1310+H, 'verre_ambre')
# tuyau de remplissage depuis le faîtage de l'aile
L.tube(coudes([(SX+20, SY+20, 1490+H), (SX+20, SY+20, 1540+H), (SX+20, SY+260, 1540+H), (SX+20, SY+260, 764)], 30), 11, 'zinc', 10)
L.cyl((SX, SY, 880+H), (SX, SY, 935+H), 15, 'fonte', 10)
L.boite(SX-26, SX+26, SY-5, SY+5, 908+H, 918+H, 'laiton')
L.fin()
echelle(pan((SX, SY-106, 0)), -62, 762, 1420+H, 38, 8, crinoline=False)
# goulotte vibrante : du bas du silo à la trémie de la halle, moteur à balourd 110 V
L = Lot('Goulotte')
a = V3((SX+10, SY-10, 905+H)); b = V3((-404, 330, 960)); d = b-a; M_ = base3(a, d.normalized(), UZ); l_ = d.length
L.boite(0, l_, -23, 23, -15, -11, 'tole', T=M_)
for s in (-1, 1): L.boite(0, l_, s*23-2, s*23+2, -15, 12, 'tole', T=M_); L.boite(0, l_, s*25-2.6, s*25+2.6, 11, 16, 'fer_noir', T=M_)
for u in np.linspace(20, l_-20, 6): L.boite(u-3, u+3, -26, 26, -19, -15, 'fer_noir', T=M_)
L.boite(4, l_-4, -19, 19, -11, -6, 'cendre', T=M_)
L.cyl(M_@V3((l_*.45, -18, -32)), M_@V3((l_*.45, 18, -32)), 14, 'peinture_verte', 12)
for s in (-1, 1): L.rev([(9, -3), (9, 3)], M_@V3((l_*.45, s*19.5, -32)), M_.to_3x3()@UY, 'laiton', 10)
L.boite(l_*.45-14, l_*.45+14, -14, 14, -20, -14, 'fonte', T=M_)
go = L.fin(); anime(go, Matrix(), a, d.normalized(), 'glisse', 7.0, 1.3, nom='goulotte')
L = Lot('Supports_goulotte')
for u in (.3, .8):
    q = a.lerp(b, u)
    for s in (-1, 1): L.cyl((q.x+s*24, q.y, 762), (q.x+s*24, q.y, q.z-40), 3, 'fer_noir', 6); L.tube([(q.x+s*24, q.y, q.z-40), (q.x+s*27, q.y, q.z-32), (q.x+s*22, q.y, q.z-25), (q.x+s*26, q.y, q.z-18)], 2.2, 'acier', 5)
L.boite(-412, -396, 296, 364, 908, 1000, 'fonte'); L.boite(-414, -408, 304, 356, 918, 990, 'fer_noir')
L.tube([(a.lerp(b, .45).x, a.lerp(b, .45).y, a.lerp(b, .45).z-46), (-500, 520, 772), (-500, 180, 772), (-417, 168, 772)], 1.6, 'bitume', 5)
L.fin()
vapeur((-412, 330, 990), (-1, 0, .2), .3, .2, .4, 'suie', .5)
# palan à sable : mât et flèche sur la chambre de la baie, crochet devant la façade
L = Lot('Palan_toit')
L.boite(596, 616, 120, 140, 930, 1470, 'fer_noir')
L.barreau((606, 130, 1450), (474, -106, 1310), 12, 18, 'fer_noir')
L.barreau((606, 130, 1440), (516, -32, 1440), 8, 8, 'fer_noir')
L.cyl((606, 130, 1470), (606, 250, 990), 2, 'acier', 5); L.cyl((606, 130, 1470), (510, 260, 960), 2, 'acier', 5)
L.rev([(14, -4), (10, 0), (14, 4)], (486, -86, 1434), V3((.87, -.49, 0)), 'laiton_mat', 14)
L.cyl((606, 108, 1010), (606, 92, 1010), 26, 'fonte', 14); L.cyl((606, 92, 1010), (606, 86, 1010), 5, 'acier', 8)
L.cyl((604, 100, 1036), (488, -86, 1448), .9, 'acier', 4)
L.fin()
L = Lot('Crochet_palan')
L.cyl((477, -97, 1450), (477, -100, 720), 1.0, 'acier', 4)
L.boite(466, 488, -108, -92, 696, 724, 'fonte'); L.tube([(477, -100, 696), (477, -100, 678), (486, -100, 668), (494, -100, 678), (492, -100, 688)], 3, 'acier', 6)
L.rev([(10, 0), (22, -14), (24, -36), (16, -48), (.5, -50)], (486, -100, 670), UZ, 'toile', 10)
ch_ = L.fin(); anime(ch_, Matrix(), (477, -100, 1434), (0, 1, 0), 'bat', .025, .23, nom='crochet')
ventilateur((520, 650, 866), 30, 90, (0, -1, 0), 1.3)
citerne((-520, 1350, 760), 68, 130, 70, graine=5)
souche((-180, 1500, 1360), 100, 54, 190, 3, graine=4, fumee=1)

# ------------------------------------------------------------ portique de faîte : le modèle de roue en deux demi-parties sèche au vent
ZP, ZH = 1800., 2035.
L = Lot('Portique_faite')
for x in (-225, 225):
    z0 = 1340+251*(1-225/418)-8
    L.boite(x-11, x+11, -4, 22, z0, ZH, 'fer_noir'); L.boite(x-24, x+24, -10, 28, z0-6, z0+14, 'fonte')
    for z in (z0+4, ZH-40): L.boulon((x, -10.5 if z < z0+20 else -4.5, z), (0, -1, 0), 4.5, 'laiton_mat')
    L.cyl((x, 14, ZH-20), (x*.3, 330, 1575), 3.6, 'acier', 6); L.boite(x*.3-9, x*.3+9, 322, 338, 1530, 1582, 'fonte')
    L.barreau((x, 9, ZH-70), (x-math.copysign(62, x), 9, ZH-6), 8, 8, 'fer_noir', UY)
L.boite(-245, 245, -6, 24, ZH-8, ZH+18, 'fer_noir')
for k in range(11): L.boulon((-200+k*40, -6.5, ZH+5), (0, -1, 0), 3, 'laiton_mat')
for x in (-215, -55, 55): L.rev([(20, -4), (14, 0), (20, 4)], (x, -12, ZH+24), -UY, 'fonte', 16); L.boite(x-4, x+4, -14, -2, ZH+12, ZH+28, 'fer_noir')
L.fin()
L = Lot('Modele_roue')
for s in (-1, 1):
    cx = s*13.
    ang = np.linspace(-math.pi/2, math.pi/2, 9)
    def P(r, t, s=s, cx=cx): return (cx+s*r*math.cos(t), ZP+r*math.sin(t))
    for a, b in zip(ang, ang[1:]):
        m, h = (a+b)/2, (b-a)/2
        for r0, r1, y, ep in ((128, 160, 34, 40), (26, 52, 38, 48)):
            q = [P(r0, a), P(r1, a), P(r1, b), P(r0, b)]
            L.prisme(q if s > 0 else q[::-1], ep, 'peinture_rouge', ga(y))
        q = [P(157, m-h*.62), P(188, m-h*.34), P(188, m+h*.34), P(157, m+h*.62)]
        L.prisme(q if s > 0 else q[::-1], 40, 'peinture_rouge', ga(34))
    for t in (-1.15, 0., 1.15):
        a, b = P(46, t), P(134, t)
        L.barreau((a[0], 14, a[1]), (b[0], 14, b[1]), 24, 26, 'peinture_rouge', UY)
    # plan de joint poli, goujons et douilles
    L.boite(min(cx, cx+s*7), max(cx, cx+s*7), -8, 36, ZP-160, ZP+160, 'acier_poli')
    for t in (-1.2, -.4, .4, 1.2):
        q = P(144, t); L.rev([(8, 0), (8, 4), (4, 7)], (q[0], -6, q[1]), -UY, 'laiton', 10)
    q = P(150, math.pi/2-.42)
    L.cyl((q[0], 14, q[1]), (s*55, 6, ZH+4), 2.2, 'acier', 6); L.rev([(8, -3), (8, 3)], (q[0], 14, q[1]), -UY, 'fer_noir', 10)
for z in (ZP+100, ZP-100): L.cyl((-18, 12, z), (18, 12, z), 6, 'laiton', 10)
mr = L.fin(); anime(mr, Matrix(), (0, 8, ZH+10), (0, 1, 0), 'bat', .018, .17, nom='modele_roue')
# câble de levage : du tambour du treuil à la poulie d'angle, puis à la traverse
L = Lot('Cable_levage')
L.boite(-412, -396, -14, 8, 1340, 1366, 'fonte'); L.rev([(19, -4), (13, 0), (19, 4)], (-412, -14, 1378), -UY, 'laiton_mat', 16)
L.boite(-408, -404, -14, -10, 1360, 1382, 'fer_noir')
L.cyl((-525, 216, 884), (-428, -14, 1384), 2.4, 'acier', 6); L.cyl((-414, -14, 1397), (-228, -12, ZH+42), 2.4, 'acier', 6)
L.cyl((-228, -12, ZH+42), (55, -12, ZH+44), 2.4, 'acier', 6)
L.fin()

# treuil à vapeur sur la terrasse de l'aile : grande roue menée par un pignon de moteur rotatif
TX, TZ = -525., 852.
A = base3((TX, 188, TZ), UX, -UY)
roue('Treuil_grande', 2., 64, 8, A, 'laiton', .12, trou=6, bras=5)
B, ph = engrener(A, 2., 64, 16, math.pi/2)
roue('Treuil_pignon', 2., 16, 10, B@Matrix.Rotation(ph, 4, 'Z'), 'acier', -.12*4, trou=5)
L = Lot('Treuil_bati')
L.cyl((TX, 172, TZ), (TX, 250, TZ), 7, 'acier_poli', 10); L.cyl((TX, 200, TZ), (TX, 236, TZ), 30, 'fonte', 16)
for z in (TZ, ): 
    for y in (208, 246):
        for k in (-1, 1): L.barreau((TX+k*62, y, 762), (TX+k*8, y, z), 10, 12, 'fonte', UY)
        L.boite(TX-14, TX+14, y-7, y+7, z-14, z+14, 'fonte')
L.boite(TX-78, TX+78, 196, 262, 758, 772, 'fonte')
zc = TZ+80
L.cyl((TX, 172, zc), (TX, 230, zc), 6, 'acier_poli', 10)
L.cyl((TX, 208, zc), (TX, 270, zc), 26, 'peinture_verte', 18)
for y in (210, 268): L.cyl((TX, y-3, zc), (TX, y+3, zc), 31, 'laiton_mat', 18)
L.boite(TX-22, TX+22, 246, 268, 770, zc-24, 'fonte')
L.fin()
# vapeur : de la canalisation sous la rue, vanne à hauteur de main, montée, moteur, échappement
L = Lot('Vapeur_treuil')
L.tube(coudes([(-408, 146, 0), (-408, 146, 806), (-408, 286, 806), (TX, 286, 806), (TX, 286, zc), (TX, 262, zc)], 24), 9, 'cuivre', 10)
for z in (14, 260, 520, 690): L.rev([(14, -4), (14, 4)], (-408, 146, z), UZ, 'fer_noir', 12); L.boite(-408, -398, 140, 152, z-3, z+3, 'fer_noir')
L.rev([(12, -10), (16, -4), (16, 10), (10, 16)], (-408, 146, 118), UZ, 'bronze', 14)
L.cyl((-408, 146, 122), (-408, 112, 122), 4, 'acier_poli', 8)
L.cyl((-408, 146, 210), (-430, 134, 210), 3, 'laiton', 8)
L.tube(coudes([(TX-30, 244, zc), (-612, 244, zc), (-612, 244, 1190)], 22), 11, 'tole', 10)
for z in (1030, 1150): L.rev([(15, -3), (15, 3)], (-612, 244, z), UZ, 'fer_noir', 12)
L.rev([(11, 0), (20, 6), (22, 9), (3, 24), (.3, 26)], (-612, 244, 1198), UZ, 'tole_rouillee', 14)
for k in (0, 1, 2): L.cyl((-612+10*math.cos(2.1*k), 244+10*math.sin(2.1*k), 1184), (-612+16*math.cos(2.1*k), 244+16*math.sin(2.1*k), 1204), 1.4, 'fer_noir', 5)
L.col(-420, -396, 104, 158, 0, 200)
L.fin()
volant((-408, 108, 122), (0, -1, 0), 18, 'peinture_rouge')
cadran(repere(V3((-430, 138, 210)), -UY), 10, 10, 8, 5.5, 14, animer=(3, .6))
vapeur((-612, 244, 1205), (0, -.2, 1), .8, .3, .8, 'vapeur', .3)
vapeur((-408, 130, 20), (0, -1, .15), .3, .1, .4, 'vapeur', .15)
ancre('interaction', (-408, 70, 120), (0, -1, 0), action='ouvrir la vapeur du treuil')

# ------------------------------------------------------------ intérieur : parois, plafond, étuve
ID = pan((270, 533, 0), (-1, 0, 0))     # paroi droite (nord)
mur(ID, 994, 470, [], 'brique_vernissee', 24, z=0, suie=.2)
IF = pan((-180, 1030, 0))               # paroi du fond
mur(IF, 900, 470, [], 'brique_vernissee', 30, suie=.35)
for M_, l_ in ((ID, 994), (IF, 900)):
    bandeau(M_, l_, 140, 'email_bleu', 'plat')
L = Lot('Ossature_int')
L.boite(-403, -36+4, 36, 180, 0, 0, 'brique') if False else None
# colonnes qui portent le flanc de la halle au-dessus de l'aile
L.fin()
for y in (190, 620, 1000):
    colonne((-400, y, ZS), 424, 10, 'fonte', 0, col=True, n=8)
poutre_i((-400, 36, 436), (-400, 1030, 436), 30, 16, 'fer_noir', 40)
voutains(-630, -400, 170, 1030, 462, 115, 12, 'brique', 'fer_noir', 20)
voutains(-400, 270, 36, 1030, 462, 111.6, 12, 'brique', 'fer_noir', 20)

# étuve à noyaux : chambre de brique voûtée, porte de fonte ouverte à demi, chariot sur rails
EX, EY = -80., 850.
L = Lot('Etuve')
for x0, x1 in ((EX-170, EX-135), (EX+135, EX+170)): L.boite(x0, x1, EY, 1030, ZS, 232, 'refractaire', '-z', col=True)
L.boite(EX-135, EX+135, 1012, 1030, ZS, 232, 'refractaire', '-z', col=True)
arc_ = [(EX+170*math.cos(t), 232+62*math.sin(t)) for t in np.linspace(0, math.pi, 13)]
L.prisme([(EX-170, 228)]+[(EX+170, 228)]+arc_[1:-1], 180, 'refractaire', ga(1030))
for k in range(17):
    t = math.pi*k/16; u, v = math.cos(t), math.sin(t)
    L.barreau((EX+142*u, EY-4, 224+40*v), (EX+172*u, EY-4, 228+66*v), 20, 9, 'refractaire' if k % 3 else 'brique', -UY)
L.boite(EX-135, EX+135, EY, EY+10, 210, 232, 'fonte')
L.boite(EX-132, EX+132, 1006, 1013, ZS+6, 206, ('lueur', .6))
for k in range(9): L.boite(EX-130+k*32.5, EX-122+k*32.5, 1000, 1005, ZS+4, 60, ('braise', .8))
# suie de la voûte et fissure au mortier clair
L.barreau((EX+40, EY-7, 260), (EX+62, EY-7, 294), 3.4, 1, 'porcelaine', -UY); L.barreau((EX+62, EY-7, 290), (EX+55, EY-7, 310), 2.6, 1, 'porcelaine', -UY)
# porte de fonte relevée à contrepoids
L.boite(EX-136, EX+136, EY-16, EY-8, 200, 300, 'fonte')
for u in (-110, -55, 0, 55, 110): L.boite(EX+u-4, EX+u+4, EY-19, EY-16, 204, 296, 'fer_noir')
for u in (-148, 148): L.boite(EX+u-5, EX+u+5, EY-18, EY-4, ZS, 380, 'fer_noir', '-z'); L.rev([(16, -3), (16, 3)], (EX+u, EY-22, 370), -UY, 'fonte', 14); L.cyl((EX+u, EY-24, 368), (EX+u+(18 if u > 0 else -18), EY-24, 240), 1.2, 'acier', 5)
for u in (-166, 166): L.boite(EX+u-9, EX+u+9, EY-30, EY-14, 150, 244, 'fonte'); 
L.rev([(12, -3), (12, 3)], (EX+157, EY-4, 120), -UY, 'laiton', 12)
# rails et chariot
for u in (-60, 60): L.boite(EX+u-4, EX+u+4, 700, 1005, ZS, ZS+5, 'acier_poli')
cy = 790.
for u in (-60, 60):
    for v in (-42, 42): L.rev([(13, -4), (13, 4)], (EX+u, cy+v, ZS+18), UX, 'fonte', 12)
for z in (ZS+30, ZS+80, ZS+130):
    L.boite(EX-78, EX+78, cy-52, cy+52, z, z+5, 'tole')
    for k in range(5):
        q = (EX-58+29*k+rng.uniform(-4, 4), cy+rng.uniform(-20, 20), z+5)
        L.rev([(11, 0), (11, 5), (6, 8), (6, 22+rng.uniform(-6, 8)), (9, 26), (.5, 28)], q, UZ, 'cendre' if rng.random() < .5 else 'laine_laitier', 9)
for u in (-76, 76):
    for v in (-50, 50): L.cyl((EX+u, cy+v, ZS+18), (EX+u, cy+v, ZS+160), 2.4, 'fer_noir', 6)
L.cyl((EX-76, cy-58, ZS+112), (EX+76, cy-58, ZS+112), 2.4, 'laiton_mat', 8)
for u in (-76, 76): L.cyl((EX+u, cy-50, ZS+112), (EX+u, cy-58, ZS+112), 2, 'fer_noir', 6)
L.col(EX-80, EX+80, cy-60, cy+56, ZS, ZS+165)
# hotte et carneau d'air chaud : de l'étuve à la chambre des regards
L.tube(coudes([(EX+20, 950, 290), (EX+20, 950, 405), (EX+20, 140, 405), (0, 70, 405), (0, 30, 405)], 40), 24, 'tole', 12)
for y in (860, 690, 520, 350, 200):
    L.rev([(28, -4), (28, 4)], (EX+20, y, 405), UY, 'fer_noir', 14); L.cyl((EX+20, y, 430), (EX+20, y, 455), 2, 'fer_noir', 5)
L.fin()
cadran(repere(V3((EX-152, EY-.5, 205)), -UY), 12, 260, 220, 190, 26, animer=(4, .4))
plaque_id((EX+152, EY-19, 180), (0, -1, 0), [('ÉTUVE À NOYAUX', 3.4), ('220 °C', 6)], 30, 18)
volant((EX+150, EY-4, 150), (0, -1, 0), 14, 'peinture_rouge')
lampe((EX, 930, 90), 160, (1.0, .42, .1), 6, groupe='forge')
vapeur((EX, EY+10, 225), (0, -1, .6), .35, .15, .35, 'chaleur')
ancre('poste', (EX-30, 660, ZS), (0, 1, 0), metier='etuveur')
# cendrier à vider et pelle
L = Lot('Cendrier'); L.boite(110, 175, 960, 1028, ZS, ZS+46, 'tole_rouillee', '+z', col=True); L.boite(111, 174, 961, 1027, ZS, ZS+34, 'cendre'); L.cyl((185, 1020, ZS), (231, 1026, ZS+130), 2.2, 'acier', 6); L.boite(171, 199, 1010, 1022, ZS, ZS+32, 'fer_noir'); L.fin()

# ------------------------------------------------------------ la fosse
FX, FY = -482., 700.
L = Lot('Fosse')
x0, x1, y0, y1 = FX-120, FX+120, FY-120, FY+120
zb = -328.
for k in range(14):
    z = zb+k*24.4
    for (a0, a1, b0, b1) in ((x0-14, x0, y0-14, y1+14), (x1, x1+14, y0-14, y1+14), (x0, x1, y0-14, y0), (x0, x1, y1, y1+14)):
        L.boite(a0, a1, b0, b1, z, z+22.8, 'brique' if k % 5 else 'refractaire', col=(k == 0))
for (a0, a1, b0, b1) in ((x0-14, x0, y0-14, y1+14), (x1, x1+14, y0-14, y1+14), (x0, x1, y0-14, y0), (x0, x1, y1, y1+14)):
    L.col(a0, a1, b0, b1, zb, 0)
L.boite(x0-14, x1+14, y0-14, y1+14, zb-12, zb, 'cendre', col=True)
# sable tassé en marches
for i, (w, h) in enumerate(((90, 66), (62, 40), (36, 18))):
    L.boite(x0, x0+w, y1-w*1.1, y1, zb, zb+h, 'cendre', '-z')
# bouche de la conduite de cave
o = V3((FX+40, y1-1, zb+52))
L.rev([(45, -4), (58, -4), (60, 6), (52, 10), (45, 8)], o, -UY, 'fonte', 22, False)
L.cyl(o+V3((0, 1.5, 0)), o+V3((0, -1.5, 0)), 46.5, 'trou', 22)
for k in range(10): t = 2*math.pi*k/10; L.boite(o.x+52*math.cos(t)-4, o.x+52*math.cos(t)+4, o.y-13, o.y-8, o.z+52*math.sin(t)-4, o.z+52*math.sin(t)+4, 'acier')
# margelle de fonte
for (a0, a1, b0, b1) in ((x0-12, x0+2, y0-12, y1+12), (x1-2, x1+12, y0-12, y1+12), (x0, x1, y0-12, y0+2), (x0, x1, y1-2, y1+12)):
    L.boite(a0, a1, b0, b1, ZS-6, ZS+4, 'fonte')
L.fin()
echelle(pan((x1-2, FY-98, 0), (-1, 0, 0)), 0, zb, ZS+2, 44, 14, crinoline=False)
garde_corps([(x1+10, FY-60, ZS), (x1+10, y1+16, ZS), (x0-10, y1+16, ZS), (x0-10, y0-16, ZS), (x1+10, y0-16, ZS)], 100, 100, genre='tube')
ancre('interaction', (x1+34, FY-98, ZS+90), (1, 0, 0), action='descendre')
# chaîne en travers de la trappe d'échelle : on ne tombe pas dans la fosse, on descend
L = Lot('Chaine_trappe')
L.tube([(x1+10, FY-136, ZS+92), (x1+10, FY-110, ZS+80), (x1+10, FY-84, ZS+80), (x1+10, FY-60, ZS+92)], 1.3, 'laiton', 5)
L.boite(x1+7, x1+13, FY-139, FY-133, ZS, ZS+96, 'fer_noir'); L.col(x1+7, x1+13, FY-136, FY-60, ZS, ZS+100); L.fin()
# poutre et palan à chaîne de la fosse
poutre_i((-630, FY, 396), (-364, FY, 396), 26, 13, 'fer_noir', 40)
L = Lot('Palan_fosse')
L.boite(FX-18, FX+18, FY-14, FY+14, 372, 396, 'fonte'); L.cyl((FX, FY-18, 350), (FX, FY+18, 350), 22, 'peinture_verte', 14); L.cyl((FX, FY-24, 350), (FX, FY-18, 350), 14, 'fonte', 12)
L.fin()
chaine([(FX-16, FY-22, 350), (FX-22, FY-22, 130), (FX-12, FY-22, 112), (FX-4, FY-22, 130), (FX+2, FY-22, 350)], 36, 3.6)
L = Lot('Plaque_levee')
L.cyl((FX, FY, 329), (FX, FY, 215), 1.4, 'acier', 5)
for u in (-52, 52): L.cyl((FX, FY, 215), (FX+u, FY, 150), 1.2, 'acier', 5)
L.boite(FX-62, FX+62, FY-44, FY+44, 140, 150, 'laiton_mat')
for u, v, r in ((-30, 0, 18), (18, -14, 13), (26, 20, 9)): L.rev([(r, 0), (r*.8, 6), (.5, 8)], (FX+u, FY+v, 141), -UZ, 'laiton', 12)
pl = L.fin(); anime(pl, Matrix(), (FX, FY, 345), (0, 1, 0), 'bat', .02, .2, nom='plaque_fosse')
suspension((FX+90, 620, 464), 112, 100, 8, 'atelier')

# ------------------------------------------------------------ établis à tracer
def etabli(x, y, l, p, n_lampe=True):
    L = Lot('Etabli')
    for u in (-l/2+10, l/2-10):
        for v in (-p/2+8, p/2-8): L.boite(x+u-5, x+u+5, y+v-5, y+v+5, ZS, ZS+84, 'fonte', '-z'); L.boite(x+u-8, x+u+8, y+v-8, y+v+8, ZS, ZS+4, 'fonte', '-z')
        L.barreau((x+u, y-p/2+8, ZS+20), (x+u, y+p/2-8, ZS+20), 5, 5, 'fer_noir', UZ)
    L.barreau((x-l/2+10, y, ZS+20), (x+l/2-10, y, ZS+20), 5, 5, 'fer_noir')
    L.boite(x-l/2, x+l/2, y-p/2, y+p/2, ZS+84, ZS+92, 'fonte'); L.boite(x-l/2+4, x+l/2-4, y-p/2+4, y+p/2-4, ZS+92, ZS+93.4, 'acier_poli')
    L.cyl((x-l/2, y-p/2-4, ZS+88), (x+l/2, y-p/2-4, ZS+88), 1.8, 'laiton', 8)
    for k in range(3): u = -l/2+30+k*(l-60)/2; L.boite(x+u-22, x+u+22, y-p/2+2, y-p/2+6, ZS+62, ZS+82, 'tole'); L.cyl((x+u-8, y-p/2, ZS+72), (x+u+8, y-p/2, ZS+72), 1.2, 'laiton', 6)
    zt = ZS+93.6
    for k in range(7): L.barreau((x-l/2+20+k*9, y-p/2+10, zt), (x+rng.uniform(-l/3, l/3), y+rng.uniform(-p/3, p/3), zt), .5, .3, 'encre')
    L.tube([(x+l*.18+16*math.cos(t), y+16*math.sin(t), zt) for t in np.linspace(0, 5, 14)], .3, 'encre', 4)
    # plaque-modèle de laiton en cours
    L.boite(x-l*.36, x-l*.08, y-6, y+26, zt, zt+3, 'laiton_mat')
    for u, v, r in ((-.3, 8, 7), (-.2, 14, 5), (-.14, 2, 4)): L.rev([(r, 0), (r*.7, 3), (.3, 4)], (x+l*u, y+v, zt+3), UZ, 'laiton', 12)
    # compas, équerre, pointe à tracer
    c = V3((x+l*.24, y-4, zt+1))
    for t in (.35, -.35): L.cyl(c+V3((0, 16, 0)), c+V3((22*math.sin(t), -14, 0)), .9, 'acier_poli', 5)
    L.rev([(2.6, -1.4), (2.6, 1.4)], c+V3((0, 17, 0)), UZ, 'laiton', 8)
    L.boite(x+l*.34, x+l*.34+4, y-20, y+18, zt, zt+1, 'acier'); L.boite(x+l*.34-18, x+l*.34, y+14, y+18, zt, zt+1, 'acier')
    for k in range(4): L.cyl((x+rng.uniform(-l/3, l/3), y+p/2-12, zt+1), (x+rng.uniform(-l/3, l/3), y+p/2-24, zt+1), .7, 'acier' if k % 2 else 'fer_noir', 5)
    L.col(x-l/2, x+l/2, y-p/2-5, y+p/2, ZS, ZS+93); L.fin()
    if n_lampe:
        suspension((x, y, 464), 262, 75, 6, 'atelier')
etabli(-150, 290, 180, 90)
etabli(120, 500, 190, 90)
ancre('interaction', (-150, 225, ZS+95), (0, -1, 0), action='mesurer')
ancre('poste', (-150, 215, ZS), (0, 1, 0), metier='modeleur')
ancre('poste', (-2, 500, ZS), (1, 0, 0), metier='modeleur')
# les deux règles de retrait, côte à côte, sur l'établi du fond
L = Lot('Regles')
for i, (m, lon) in enumerate((('laiton', 100.), ('fer_blanc', 98.8))):
    y = 476+i*11; L.boite(70, 70+lon, y, y+6, ZS+93.6, ZS+94.6, m)
    for k in range(34): L.boite(72+k*lon/34.5, 72.4+k*lon/34.5, y, y+(3.6 if k % 5 == 0 else 2), ZS+94.6, ZS+94.8, 'encre')
L.rev([(1.7, 0), (.2, .3)], (164, 479, ZS+94.8), UZ, 'encre_rouge', 8)
L.fin()
# rayonnages de plaques et de noyaux, gabarits pendus
rayonnage(ID, -330, 150, 230, 5, 40, graine=2)
rayonnage(ID, 340, 190, 230, 5, 40, graine=7)
L = Lot('Gabarits')
L.boite(265, 270, 330, 640, 208, 213, 'laiton_mat')
for k, (y, r) in enumerate(((350, 26), (408, 18), (458, 30), (525, 14), (570, 22), (620, 17))):
    L.cyl((266, y, 210), (260, y, 210), 1.4, 'acier', 6)
    n = (3, 4, 16, 6, 16, 5)[k]
    L.tube([(262, y+r*math.cos(t), 208-r+r*math.sin(t)) for t in np.arange(n)*2*math.pi/n+1.57], 1.6, 'acier' if k % 2 else 'bronze', 5, True)
    L.barreau((262, y-r*.8, 208-r), (262, y+r*.8, 208-r), 2.4, 1, 'acier', UX)
L.fin()
L = Lot('Tableau_epure'); L.boite(262, 270, 660, 800, 120, 300, 'fonte'); L.boite(261, 262.4, 668, 792, 128, 292, 'peinture_noire')
for k in range(7): L.barreau((261.2, rng.uniform(676, 730), rng.uniform(140, 280)), (261.2, rng.uniform(720, 786), rng.uniform(140, 280)), .7, .5, 'porcelaine', UX)
L.tube([(261.2, 730+30*math.cos(t), 210+30*math.sin(t)) for t in np.linspace(0, 6.28, 24)], .4, 'porcelaine', 4)
L.fin()
# douze assises : trois bancs de fonte et deux tabourets
def banc(x, y, sens, lon=170.):
    """banc plat de fonte, trois places. sens : direction du regard"""
    D = V3(sens); u = V3((-D.y, D.x, 0)); M_ = base3((x, y, ZS), u, UZ); L = Lot('Banc_fideles')
    for k in (-1, 1):
        L.boite(k*(lon/2-14)-3, k*(lon/2-14)+3, -16, 16, 0, 44, 'fonte', T=M_); L.boite(k*(lon/2-14)-8, k*(lon/2-14)+8, -19, 19, 0, 3, 'fonte', T=M_)
    for k in range(3): L.boite(-lon/2, lon/2, -18+k*13, -8+k*13, 44, 49, 'fonte', T=M_)
    for k in (-1, 0, 1): L.boite(k*lon/3-15, k*lon/3+15, -12, 12, 49, 49.6, 'acier_poli', T=M_)
    L.col(-lon/2, lon/2, -19, 19, 0, 49, T=M_); L.fin()
    for k in (-1, 0, 1): ancre('assise', V3((x, y, ZS+49.6))+u*(k*lon/3), D, dossier=False)
banc(-505, 232, (0, 1, 0))
banc(-322, 505, (1, 0, 0), 180)
banc(235, 700, (-1, 0, 0))
banc(-500, 955, (0, -1, 0))
# (le modeleur de nuit : cyprien_surcote se tient à (-180, 450))
# usure d'atelier : traînées de sable de la fosse aux établis, plaques rapportées au sol, coulures de suie
L = Lot('Usure_sol')
for k in range(150):
    t = rng.random(); a = V3((-362, 640, 0)).lerp(V3((-60, 560, 0)), t) if k % 3 else V3((0, 60, 0)).lerp(V3((-80, 780, 0)), t)
    x, y = a.x+rng.normal(0, 26), a.y+rng.normal(0, 26); rr = rng.uniform(1.5, 6)
    L.add('cendre', [(x+rr*math.cos(q), y+rr*.6*math.sin(q), ZS+.25+rng.random()*.1) for q in np.arange(5)*2*math.pi/5+rng.random()*6], [(0, 1, 2, 3, 4)])
for x, y, w, h in ((-20, 150, 70, 46), (170, 850, 80, 60), (-430, 380, 56, 72)):
    L.boite(x-w/2, x+w/2, y-h/2, y+h/2, ZS, ZS+.6, 'plaque_sol')
    L.rivets([(x+u*(w/2-4), y+v*(h/2-4), ZS+.8) for u in (-1, 0, 1) for v in (-1, 1)], (0, 0, 1), 1.6, 'fer_noir', True)
L.fin()

# hampe et poche de tôle : armoire du culte contre le fond
L = Lot('Armoire')
L.boite(-622, -566, 250, 380, ZS, ZS+190, 'tole', '-z', col=True); L.boite(-566, -563, 256, 313, ZS+8, ZS+182, 'peinture_verte'); L.boite(-566, -563, 317, 374, ZS+8, ZS+182, 'peinture_verte')
for y, z in ((306, ZS+100), (324, ZS+100)): L.cyl((-563, y, z), (-558, y, z), 2.4, 'laiton', 8)
for k, (y, z) in enumerate(((315, ZS+168), (300, ZS+142), (330, ZS+142))): L.rev([(7, 0), (7, 1.4), (.2, 2)], (-563, y, z), UX, 'laiton', 16)
L.fin()
# fontaine à huile et goulot pour le modeleur
L = Lot('Cruche'); L.rev([(9, 0), (16, 8), (16, 34), (7, 44), (6, 50), (8, 52)], (-20, 300, ZS+93), UZ, 'cuivre', 14); L.fin() if False else None
L = Lot('Poche_saisie'); L.boite(170, 196, 525, 545, ZS+93.4, ZS+99, 'tole'); L.cyl((172, 526, ZS+99.4), (194, 544, ZS+99.4), .8, 'acier', 5); L.fin()
affiche(ID, -130, 215, 'cons_braise_seuil', 40)
fusibles(dec(IF, y=3), -350, 150, (3, 2), 2)
lampe((-500, 300, 300), 60, (1.0, .66, .3), 7, groupe='atelier')

# ------------------------------------------------------------ devant : hauteur d'oeil
bouche_purge(AG, -70, 26, debit=1.0, rythme=.12)
chasse_roue((-404, -18, 0)); chasse_roue((405, -30, 0))
compteur(AV, -396, 190, .3) if False else None
rapiecage(AG, 80, 330, 56, 40, graine=4)
rapiecage(CD, -620, 1120, 110, 80, graine=2)
exporter(dict(titre='Modelerie du Premier Moule', resume="Deux demi-coquilles de fonte de 9 m devant la porte, trois regards allumés par l'étuve, une romaine de 6 m ; fosse vers la cave", fiche='docs/ville/interieurs/modelerie-du-premier-moule.md', metier='modeleurs'), au_sol=False, taille=(1311, 1747, 2665), tolerer=('Texte', 'Graduation'))
