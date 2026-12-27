"""Soufflerie de laitier, rue du Gel : fabrique légale de calorifuge, couverture d'une équipe de Souffleurs.
Fiche : docs/ville/interieurs/soufflerie-de-laitier.md. 13,6 x 16 x 19 m, façade sur y = 0, +X au nord.

Corps : tour ouverte du cubilot (gauche), halle au ventre de tôle (centre), magasin à balles à pignon (droite), arrière-halle à sheds, silo.
Cinq réponses : coke, Capillaire et 110 V ; cubilot, jet, train de laiton ; filet, tambour, cardes ; mitre, manches, purge ; le tenancier secoue et vide.
Vapeur : sol -> détendeur -> compteur plombé -> buse sous le ventre. Air : ventre -> cyclone -> manches -> trémie -> silo. Fumée : cubilot -> mitre."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from archi import *; from machines import *; from machines import _roue_dentee; from archi import _tourne; from export import exporter
demarrer('soufflerie_de_laitier', 'batiment')
R3 = math.radians
rng = np.random.default_rng(41)
AV = (0, -1, 0)

# =========================================================== sol
S = Lot('Trottoir')
S.boite(-680, 680, -40, 36, -10, .3, 'pave', '-z', col=True)
S.boite(-680, -336, 36, 420, -10, .2, 'cendre', '-z', col=True)
S.boite(-680, -336, 420, 772, -10, .2, 'pave', '-z', col=True)
S.boite(536, 680, 560, 772, -10, .2, 'pave', '-z', col=True)
S.boite(-336, 536, 36, 772, -10, -2, 'beton', '-z')
S.fin()
sol_carreau(-300, 500, 36, 736, 1., 'plaque_sol', 'fonte', graine=5, usure=.2)

# =========================================================== 1. halle : rez-de-chaussée et mur haut
Fh = pan((0, 0, 0))
vit = baie(-40, 62, 270, 190, 'arc', 34, verre='verre')
mur(Fh, 720, 292, [vit], 'brique', 36, 'brique_vernissee', chants='g')
verriere(Fh, vit, (46, 46), fond=False, allumee=0, graine=7, usure=.10)
soubassement(Fh, 720, 58, 6, 'pierre', [vit], detail=2, onglets='')
mur(Fh, 720, 608, [], 'brique', 36, z=292, col=False, chants='gd')
bandeau(Fh, 720, 866, 'pierre', 'dents')
# pilastres qui portent les consoles du ventre
for x in (-348, 348): pilastre(Fh, x, 0, 292, 46, 14, 'brique', 'pierre', table=False)
# côtés de la halle
Gh = pan((-360, 386, 0), (-1, 0, 0)); wg = [baie(-90, 380, 90, 170, 'cintre'), baie(190, 720, 70, 100, 'arc')]
mur(Gh, 772, 610, [dict(b, z=b['z']) for b in wg], 'brique', 36, z=290, col=False, chants='gd')
for i, b in enumerate(wg): fenetre(Gh, b, (2, 3), graine=20+i, allumee=.6)
Dh = pan((360, 386, 0), (1, 0, 0)); mur(Dh, 772, 610, [], 'brique', 30, z=290, col=False, chants='gd')
rapiecage(Dh, 260, 700, 130, 90, 'tole_rouillee', 3); rapiecage(Gh, -260, 660, 110, 120, 'refractaire', 4)

# =========================================================== 2. murs de la pièce (intérieur) et plafond
for x, d in ((-336, (-1, 0, 0)), (536, (1, 0, 0))):
    mur(pan((x, 386, 0), d), 700, 290, [], 'brique', 36, 'brique_vernissee', arcs=None, chants='')
mur(pan((100, 772, 0), (0, 1, 0)), 872, 290, [], 'brique', 36, 'brique_vernissee', chants='gd')
voutains(-300, 500, 36, 736, 291, 133, 14)

# =========================================================== 3. le ventre : chambre de soufflage
CZ, CH, CW = 555., 255., 350.
def yb(x, z, e=0.):
    X = min(abs(x/CW), 1.); Z = min(abs((z-CZ)/CH), 1.)
    return -(4.+118.*max(0, 1-X**3.2)**.5*max(0, 1-Z**2.6)**.5 + e)
HUB = [(-222, 615), (-12, 652), (196, 668)]; RH = 31.
LX, LZ, LR = 195., 498., 104.   # la grande lunette ouverte sur le tambour collecteur
def dans_lunette(x, z, m=0.): return math.hypot(x-LX, z-LZ) < LR+m
NX, NZ = 70, 52
def xi(i): return -CW + 2*CW*(.5-.5*math.cos(math.pi*i/NX))*.45 + 2*CW*(i/NX)*.55
def zj(j): return CZ-CH + 2*CH*(.5-.5*math.cos(math.pi*j/NZ))*.45 + 2*CH*(j/NZ)*.55
pans = {}
for i in range(NX):
    for j in range(NZ):
        x0, x1, z0, z1 = xi(i), xi(i+1), zj(j), zj(j+1); xm, zm = (x0+x1)/2, (z0+z1)/2
        if any(math.hypot(xm-a, zm-b) < RH+3 for a, b in HUB) or dans_lunette(xm, zm, 4): continue
        col, lig = int((xm+CW)//140), int((zm-CZ+CH)//128)
        m = {(0, 1): 'tole_rouillee', (3, 0): 'tole_rouillee', (4, 2): 'zinc', (1, 3): 'fer_blanc'}.get((col, lig), 'tole')
        pans.setdefault(m, []).append([(x0, yb(x0, z0), z0), (x1, yb(x1, z0), z0), (x1, yb(x1, z1), z1), (x0, yb(x0, z1), z1)])
L = Lot('Ventre')
for m, Q in pans.items():
    V = [p for q in Q for p in q]; L.add(m, V, [(4*i, 4*i+1, 4*i+2, 4*i+3) for i in range(len(Q))])
# couvre-joints et rivets qui suivent la bombe
def joint(pts, m='fer_noir', r=2.6, pas=13.):
    L.tube([(x, yb(x, z, .4), z) for x, z in pts], r, m, 4)
    d = np.r_[0, np.cumsum([math.hypot(b[0]-a[0], b[1]-a[1]) for a, b in zip(pts, pts[1:])])]
    X, Z = [p[0] for p in pts], [p[1] for p in pts]
    for off in (-7, 7):
        P = []
        for t in np.arange(pas/2, d[-1], pas):
            x, z = np.interp(t, d, X), np.interp(t, d, Z); tx = np.interp(t+1, d, X)-x; tz = np.interp(t+1, d, Z)-z; n = math.hypot(tx, tz) or 1
            x, z = x-tz/n*off, z+tx/n*off
            if any(math.hypot(x-a, z-b) < 42 for a, b in HUB) or dans_lunette(x, z, 18) or abs(x) > CW-3 or abs(z-CZ) > CH-3: continue
            P.append((x, yb(x, z, .3), z))
        L.rivets(P, AV, 1.9, 'bronze' if m != 'fer_noir' else 'fer_noir', True)
for x in (-270, -125, 130, 262):
    z = np.linspace(CZ-CH+4, CZ+CH-4, 30)
    seg_ = []
    for q in z:
        if any(math.hypot(x-a, q-b) < 40 for a, b in HUB) or dans_lunette(x, q, 12):
            if len(seg_) > 1: joint(seg_)
            seg_ = []
        else: seg_.append((x, q))
    if len(seg_) > 1: joint(seg_)
for z in (392, 520, 738):
    seg_ = []
    for q in np.linspace(-CW+4, CW-4, 46):
        if any(math.hypot(q-a, z-b) < 40 for a, b in HUB) or dans_lunette(q, z, 12):
            if len(seg_) > 1: joint(seg_)
            seg_ = []
        else: seg_.append((q, z))
    if len(seg_) > 1: joint(seg_)
# cornière du pourtour, boulonnée au mur
P = [(-CW, CZ-CH), (CW, CZ-CH), (CW, CZ+CH), (-CW, CZ+CH)]
L.suit(P, [(-1, -5), (7, -5), (7, 3), (3, 4), (3, 12), (-1, 12)], 'fer_noir', ferme=True)
for (a, b), (c, d) in zip(P, P[1:]+P[:1]):
    for t in np.linspace(.03, .97, max(2, int(math.hypot(c-a, d-b)/34))):
        x, z = a+(c-a)*t, b+(d-b)*t; L.boulon((x+(8 if a == c and x < 0 else -8 if a == c else 0), -5, z+(8 if b == d and z < CZ else -8 if b == d else 0)), AV, 2.6)
L.fin()
# ---- trois cerclages de fonte en saillie de 9 cm : ils tiennent la pression et dessinent la bombe
L = Lot('Cerclages')
for x in (-318, 48, 330):
    Z = np.linspace(CZ-CH+2, CZ+CH-2, 26); V = []
    for z in Z:
        V += [(x-13, yb(x-13, z)+1, z), (x-11, yb(x, z, 9), z), (x+11, yb(x, z, 9), z), (x+13, yb(x+13, z)+1, z)]
    L.add('fer_noir', V, [(4*i+k, 4*i+k+1, 4*i+k+5, 4*i+k+4) for i in range(len(Z)-1) for k in range(3)])
    L.rivets([(x+a, yb(x, z, 9.4), z) for z in np.linspace(CZ-CH+16, CZ+CH-16, 17) for a in (-6, 6)], AV, 3., 'bronze')
    for z in (CZ-CH-3, CZ+CH+3): L.boite(x-18, x+18, -24, 1, z-7, z+7, 'fonte', '+y'); L.boulon((x-9, -25, z), AV, 3.2); L.boulon((x+9, -25, z), AV, 3.2)
L.fin()
# ---- la lunette : cuvelage noir, bride de bronze boulonnée qui suit la tôle
L = Lot('Lunette'); T = np.linspace(0, 2*math.pi, 49)[:-1]; n = len(T)
def anneau(r, e): return [(LX+r*math.cos(t), yb(LX+r*math.cos(t), LZ+r*math.sin(t), e), LZ+r*math.sin(t)) for t in T]
Q = [anneau(LR+19, .5), anneau(LR+16, 8), anneau(LR+2, 8), anneau(LR-3, 1)]
for k, m in enumerate(('bronze', 'bronze', 'laiton')):
    L.add(m, Q[k]+Q[k+1], [(i, (i+1) % n, n+(i+1) % n, n+i) for i in range(n)][::1])
L.add('fer_noir', Q[3]+[(p[0], -3, p[2]) for p in Q[3]], [(i, (i+1) % n, n+(i+1) % n, n+i) for i in range(n)])
L.rivets(anneau(LR+9, 8.4)[::2], AV, 3.2, 'acier')
L.fin()
# ---- consoles sous le ventre : l'effort descend aux pilastres
L = Lot('Consoles')
for x in (-300, -150, 110, 310):
    L.boite(x-7, x+7, -108, 1, 286, 300, 'fonte'); L.boite(x-11, x+11, -110, 1, 300, 303, 'fer_noir')
    arc = [(x, -100*math.cos(t), 196+88*math.sin(t)) for t in np.linspace(.05, math.pi/2, 9)]
    L.tube(arc, 5.5, 'fonte', 6, bouts=True); L.barreau((x, 0, 180), (x, -102, 288), 6, 5, 'fonte')
    L.boite(x-10, x+10, -4, 1, 165, 300, 'fonte', '+y'); L.tube([(x, -46+17*math.cos(t), 252+17*math.sin(t)) for t in np.linspace(0, 2*math.pi, 11)], 2.6, 'fonte', 5, True)
    for z in (174, 232, 292): L.boulon((x-5, -4, z), AV, 2.2); L.boulon((x+5, -4, z), AV, 2.2)
    # étrésillon jusqu'à la tôle
    L.cyl((x, -70, 298), (x, yb(x, 340)+3, 340), 4, 'fer_noir', 6)
L.fin()

# ---- hublots : un cuvelage, un verre, une bride boulonnée
def hublot(k, fond):
    x, z = HUB[k]; y = min(yb(x+a, z+b) for a, b in ((0, 0), (22, 0), (-22, 0), (0, 22), (0, -22)))
    H = Lot('Hublot'); n = 20; T = [2*math.pi*i/n for i in range(n)]
    V = [(x+(RH+6)*math.cos(t), yy, z+(RH+6)*math.sin(t)) for yy in (y+2, -18) for t in T]
    H.add('fer_noir', V, [(i, n+i, n+(i+1) % n, (i+1) % n) for i in range(n)])
    H.add(fond, [(x+(RH+6)*math.cos(t), -19, z+(RH+6)*math.sin(t)) for t in T], [tuple(range(n))])
    H.rev([(25, 0), (27, 9), (33, 13), (41, 10), (43, 2), (42, -16), (36, -30)], (x, y+2, z), AV, 'bronze' if k != 1 else 'fonte', 22, False)
    H.rev([(25.5, 0), (25.5, 2)], (x, y-3, z), AV, 'laiton', 22, False)
    H.rivets([(x+36*math.cos(t), y-10.2, z+36*math.sin(t)) for t in np.arange(10)*math.pi/5+.2], AV, 2.4, 'laiton')
    # charnière, verrou et chiffon gras
    H.boite(x-48, x-38, y-10, y+6, z-9, z+9, 'fer_noir'); H.cyl((x-46, y-11, z-13), (x-46, y-11, z+13), 2.6, 'acier', 7)
    H.barreau((x+30, y-13, z), (x+52, y-13, z-2), 5, 3, 'laiton', AV); H.rev([(3.6, 0), (3, 5)], (x+51, y-12, z-2), AV, 'laiton', 8)
    if k == 2: H.add('toile', [(x+46, y-15, z-2), (x+56, y-15, z-4), (x+60, y-13, z-30), (x+50, y-17, z-38), (x+44, y-14, z-24)], [(0, 4, 3, 2, 1)])
    H.fin()
    V = Lot('Verre_hublot'); V.add('verre', [(x+27*math.cos(t), y-2, z+27*math.sin(t)) for t in T], [tuple(range(n))]); V.fin()
    return V3((x, y, z))
p1 = hublot(0, 'trou'); p2 = hublot(1, ('lueur', .10)); p3 = hublot(2, ('lueur', .03))
x, z = HUB[2]; L = Lot('Nappe_hublot')
for k in range(44):
    a = rng.uniform(-24, 24); c = V3((x+a, -34+rng.uniform(-6, 2), z-14+rng.uniform(-9, 7)-abs(a)*.2)); L.rev([(1, -3), (rng.uniform(2.5, 5), 0), (1, 3)], c, (1, rng.uniform(-.3, .3), rng.uniform(-.3, .3)), 'laine_laitier' if k % 4 else 'email_blanc', 5)
L.tube([(x-30, -34, z-16), (x, -38, z-22), (x+30, -34, z-16)], 6, 'laine_laitier', 6, bouts=True); L.cyl((x-28, -34, z-16), (x-28, -18, z-16), 1.5, 'fer_noir', 5); L.fin()
# hublot 1 : le filet orange, frappé par la buse de bronze
x, z = HUB[0]; L = Lot('Filet')
L.tube([(x-2, -55, z+34), (x-2, -55, z+4), (x+1, -55, z-6)], 4.2, ('braise', .95), 8, bouts=True)
for k in range(16):
    a = rng.uniform(-.55, .45); l = rng.uniform(8, 30); o = V3((x+rng.uniform(-1, 1), -55, z-6))
    L.cyl(o+V3((2, 0, 0)), o+V3((2+l*math.cos(a), 0, l*math.sin(a))), 1.1, ('braise', float(rng.uniform(.35, .9))), 4)
L.rev([(8, 0), (8, 14), (4, 24), (2, 28)], (x-38, -55, z-9), (1, 0, .08), 'bronze', 10); L.cyl((x-38, -55, z-9), (x-38, -20, z-9), 5, 'cuivre', 8)
L.boite(x-26, x+26, -60, -50, z+30, z+36, 'refractaire'); L.fin()
lampe((x, -96, z), 45, (1., .45, .12), 3.5, groupe='atelier')
# hublot 2 : la tempête blanche, des touffes en tourbillon
x, z = HUB[1]; L = Lot('Tempete')
for k in range(9):
    a = k*2*math.pi/9; P = [(x+q*math.cos(a+q*.06), -55+6*math.sin(q*.3+k), z+q*math.sin(a+q*.06)) for q in (0, 8, 15, 21, 25)]
    L.tube(P, .7, 'laine_laitier', 4, bouts=True)
    for q in P[1:]:
        for j in range(5):
            d = V3((rng.uniform(-1, 1), rng.uniform(-1, 1), rng.uniform(-1, 1))).normalized(); L.cyl(q, V3(q)+d*rng.uniform(2.5, 7), float(rng.uniform(1.2, 2.8)), ('lueur', .28) if j == 1 else 'email_blanc' if j % 2 else 'laine_laitier', 4)
L.cyl((x, -60, z), (x, -18, z), 3, 'fer_noir', 8); O = L.fin(); anime(O, Matrix(), (x, -55, z), (0, 1, 0), 'tourne', .9)
lampe((x, -100, z), 30, (.85, .9, 1.), 3., groupe='atelier')
# hublot 3 et tambour collecteur de 3 m, axe vers la rue
DX, DZ, TD = LX, LZ, 1./30
L = Lot('Tambour'); o = (DX, -20, DZ)
L.rev([(150, -10), (150, 0), (146, 0), (146, -10)], o, AV, 'tole', 40, False)
L.rev([(147, -2), (112, 6), (70, 8), (20, 8)], o, AV, 'tole_rouillee', 40, False)
# nappe de fibre qui s'épaissit sur un seul secteur : on voit le tambour tourner
for i in range(70):
    a = rng.uniform(.2, 2.3); q = rng.uniform(34, 100); L.rev([(rng.uniform(7, 15), 0), (3, rng.uniform(3, 7))], (DX+q*math.cos(a), -28, DZ+q*math.sin(a)), AV, 'laine_laitier', 7)
for rr, m in ((100, 'cuivre'), (60, 'laiton')): L.tube([(DX+rr*math.cos(t), -34, DZ+rr*math.sin(t)) for t in np.linspace(0, 2*math.pi, 29)[:-1]], 4, m, 6, True)
for i in range(8):
    a = i*math.pi/4; L.barreau((DX+18*math.cos(a), -31, DZ+18*math.sin(a)), (DX+146*math.cos(a), -31, DZ+148*math.sin(a)), 9, 4, 'fer_noir', AV)
for rr, nn in ((125, 40), (138, 30), (98, 28)):
    for i in range(nn):
        a = i*2*math.pi/nn+rr; L.rev([(5.5, 0), (4, 1)], (DX+rr*math.cos(a), -29, DZ+rr*math.sin(a)), AV, 'laine_laitier' if rng.random() < .3 else 'trou', 6)
L.rev([(24, 0), (20, 16), (8, 20)], o, AV, 'bronze', 14); O = L.fin(); anime(O, Matrix(), o, (0, -1, 0), 'tourne', TD)
lampe((DX-70, -82, DZ+40), 75, (1., .6, .25), 3., groupe='atelier')
lampe((DX+60, -70, DZ-70), 45, (1., .75, .5), 2.5, groupe='atelier')
# ---- le train de laiton : 96 et 16 dents, module 8 mm, entraxe 448 mm (K-M02)
ygear = yb(DX, DZ)-17
_roue_dentee('Roue_96', Matrix(), (DX, ygear, DZ), (0, -1, 0), .8, 96, 6., 'laiton', TD, x=(1, 0, 0), bras=6)
ang = R3(-28); P2 = V3((DX+44.8*math.cos(ang), ygear, DZ+44.8*math.sin(ang)))
ph = ang+math.pi+math.pi/16+ang*96/16
_roue_dentee('Pignon_16', Matrix(), P2, (0, -1, 0), .8, 16, 7., 'bronze', -TD*6, phase=ph, x=(1, 0, 0))
L = Lot('Paliers_tambour')
for a in (math.radians(100), math.radians(215), math.radians(335)):
    e = (DX+(LR+6)*math.cos(a), DZ+(LR+6)*math.sin(a)); b = (e[0], yb(*e)-6, e[1])
    L.barreau((DX, ygear+10, DZ), b, 11, 6, 'fonte', AV); L.boulon((b[0], b[1]-4, b[2]), AV, 4)
L.rev([(12, 0), (12, 6), (8, 8)], (DX, yb(DX, DZ)-1, DZ), AV, 'fonte', 12); L.cyl((DX, -28, DZ), (DX, ygear-13, DZ), 4, 'acier_poli', 10)
L.rev([(9, 0), (9, 5), (5, 8), (2, 9)], (DX, ygear-7, DZ), AV, 'bronze', 12)
L.cyl((P2.x, ygear+2, P2.z), (P2.x, yb(P2.x, P2.z)-1, P2.z), 3, 'acier_poli', 8)
# étrier qui tient les deux paliers, puis moteur de 0,75 kW et son carter à ailettes
L.barreau((DX, ygear+8.5, DZ), (P2.x, ygear+8.5, P2.z), 13, 4, 'fonte', AV)
mx, mz = P2.x+34, P2.z-52; ym = yb(mx, mz)-20
L.rev([(20, -32), (21, -30), (21, 18), (16, 24), (6, 26)], (mx, ym, mz), UX, 'peinture_verte', 14)
for k in range(7): L.rev([(23.5, -1.3), (23.5, 1.3)], (mx-24+k*6.5, ym, mz), UX, 'peinture_verte', 14, False)
L.boite(mx-34, mx+28, ym-20, ym+18, mz-28, mz-22, 'fer_noir'); L.barreau((mx-24, ym+4, mz-28), (mx-24, yb(mx-24, mz-60)+2, mz-60), 6, 6, 'fer_noir'); L.barreau((mx+18, ym+4, mz-28), (mx+18, yb(mx+18, mz-60)+2, mz-60), 6, 6, 'fer_noir')
L.boite(mx-42, mx-32, ym-10, ym+10, mz-10, mz+10, 'fonte'); L.tube(coudes([(mx-38, ym, mz+8), (mx-38, ym-6, P2.z), (P2.x, ym-6, P2.z), (P2.x, ygear-4, P2.z)], 7), 2.6, 'acier', 6)
L.boite(mx-8, mx+10, ym-24, ym-18, mz+14, mz+32, 'laiton_mat')
L.tube(coudes([(mx+8, ym, mz+22), (mx+58, ym, mz+22), (mx+58, yb(mx+58, 778), 778), (mx+58, 2, 830)], 10), 1.8, 'bitume', 5)
L.fin()
grille_huit('096', Matrix.Translation((36, yb(36, 455), 455)), pas=2.2, r=.4)

# ---- coulures vertes, suie et nappes de poussière blanche sur le ventre
def coulure(x, z0, h, w, m):
    L = Lot('Coulure'); P = [(x+rng.uniform(-1.5, 1.5)+(i % 2)*.8, z0-h*i/8, w*(1-i/9)) for i in range(9)]
    V = [(a+s*b/2, yb(a+s*b/2, q, .9), q) for a, q, b in P for s in (-1, 1)]
    L.add(m, V, [(2*i, 2*i+1, 2*i+3, 2*i+2)[::-1] for i in range(8)]); L.fin()
for x, z0, h, w, m in ((-308, 510, 150, 16, 'cendre'), (-120, 388, 70, 22, 'laine_laitier'), (-6, 610, 110, 10, 'laine_laitier'), (210, 390, 80, 14, 'bitume'), (-232, 575, 160, 9, 'bitume'), (130, 735, 120, 8, 'tole_rouillee'), (-80, 733, 90, 12, 'tole_rouillee'), (306, 690, 190, 13, 'tole_rouillee')): coulure(x, z0, h, w, m)

# ---- trappe de visite et grille de soutirage
L = Lot('Trappe'); x, z = -90, 455; y = yb(x, z)-5
L.boite(x-30, x+30, y, y+14, z-42, z+42, 'fonte'); L.bosse(x-24, x+24, z-36, z+36, 3, 'tole_rouillee', 1.2, y)
L.couture((x-27, y-.2, z-38), (x-27, y-.2, z+38), 11, 1.8, 'laiton'); L.couture((x+27, y-.2, z-38), (x+27, y-.2, z+38), 11, 1.8, 'laiton')
for q in (-24, 24): L.cyl((x-36, y-4, z+q-9), (x-36, y-4, z+q+9), 3, 'acier', 7); L.boite(x-36, x-10, y-5, y-3, z+q-3, z+q+3, 'fer_noir')
L.tube([(x+18, y-6, z-12), (x+18, y-13, z-8), (x+18, y-13, z+8), (x+18, y-6, z+12)], 1.8, 'laiton', 6)
L.fin()
plaque_id((-90, yb(-90, 510)-.6, 510), AV, [('CHAMBRE 4 BAR', 4.2), ('OUVRIR JET FERMÉ', 3.2)], 46, 16)

# =========================================================== 4. tour du cubilot
Gt = pan((-680, 210, 0), (-1, 0, 0)); wt = [baie(60, 330, 80, 180, 'cintre'), baie(-100, 120, 60, 80, 'arc')]
mur(Gt, 420, 660, wt, 'brique', 36, 'refractaire', suie=.55, chants='gd')
for i, b in enumerate(wt): fenetre(Gt, b, (2, 3), graine=40+i, allumee=.0, fond=False)
mur(pan((-520, 420, 0), (0, 1, 0)), 320, 660, [], 'brique', 36, 'refractaire', suie=.55, chants='gd')
Ft = pan((-520, 0, 0)); arche = baie(0, 0, 244, 610, 'arc', 74, passe=False, tableau='refractaire')
mur(Ft, 320, 660, [arche], 'brique', 36, col=False, suie=.5, chants='gd')
L = Lot('Piliers', Ft)
for s in (-1, 1):
    L.boite(min(s*122, s*160), max(s*122, s*160), -8, 1, 0, 70, 'pierre', '+y'); L.boite(min(s*124, s*158), max(s*124, s*158), -10, 1, 505, 530, 'pierre', '+y')
    L.col(min(s*122, s*160), max(s*122, s*160), 0, 36, 0, 610)
L.col(-122, 122, 0, 8, 0, 112); L.fin()
bandeau(Ft, 320, 636, 'pierre', 'dents', onglets='g'); bandeau(Gt, 420, 636, 'pierre', 'dents', onglets='d')
chaine_angle(Ft, 320, 0, 636, 'g', 'pierre', 34)
garde_corps([(-640, 8, 0), (-400, 8, 0)], 105, 80, 'fer_noir', 'croix', col=False)
# le cubilot : socle de fonte, viroles rivées, boîte à vent, tuyères, porte de décrassage
CX, CY = -522., 165.
L = Lot('Cubilot')
L.boite(CX-66, CX+66, CY-66, CY+66, 0, 18, 'pierre', '-z', col=True)
for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1)): L.cyl((CX+a*40, CY+b*40, 18), (CX+a*34, CY+b*34, 96), 9, 'fonte', 8)
L.rev([(52, 90), (52, 102), (45, 103)], (CX, CY, 0), UZ, 'fonte', 22)
zs = [102, 180, 262, 345, 430, 512, 590]
for i, (a, b) in enumerate(zip(zs, zs[1:])):
    L.rev([(45+(.9 if i % 2 else 0), a), (45+(.9 if i % 2 else 0), b)], (CX, CY, 0), UZ, ['tole_rouillee', 'tole', 'peinture_noire', 'tole_rouillee', 'tole', 'peinture_noire'][i], 24, False)
    L.rev([(45, b-4), (47.5, b-3), (47.5, b+3), (45, b+4)], (CX, CY, 0), UZ, 'fer_noir', 24, False)
    L.rivets([(CX+48*math.cos(t), CY+48*math.sin(t), b) for t in np.arange(24)*math.pi/12+i*.1], AV, 1.7, 'fer_noir', True)
for t in (-1.9, -.5): L.couture((CX+45.6*math.cos(t), CY+45.6*math.sin(t), 108), (CX+45.6*math.cos(t), CY+45.6*math.sin(t), 586), 9, 1.3, 'fer_noir', (math.cos(t), math.sin(t), 0), True)
L.rev([(45, 590), (54, 600), (54, 612), (44, 622), (40, 700), (46, 712), (46, 724)], (CX, CY, 0), UZ, 'tole', 22)
# boîte à vent et ses tuyères
L.rev([(45, 196), (62, 204), (62, 246), (45, 254)], (CX, CY, 0), UZ, 'fonte', 24, False)
for t in (-2.55, -1.57, -.6):
    d = V3((math.cos(t), math.sin(t), 0)); c = V3((CX, CY, 180)); L.tube(coudes([c+d*60+V3((0, 0, 30)), c+d*68+V3((0, 0, 30)), c+d*68+V3((0, 0, -16)), c+d*44+V3((0, 0, -16))], 9), 7, 'fonte', 8, bouts=True)
    L.rev([(6, 0), (6.5, 4), (4.5, 6)], c+d*73+V3((0, 0, 6)), d, 'laiton', 10); L.rev([(3.6, 0), (3.6, 1)], c+d*78.6+V3((0, 0, 6)), d, ('lueur', .9), 8)
# porte de décrassage entrebâillée et bec vert
L.boite(CX-17, CX+17, CY-50, CY-40, 112, 160, 'fonte'); L.bosse(CX-13, CX+13, 116, 156, 3, 'fer_noir', 1, CY-50); L.boite(CX-10, CX+10, CY-53.6, CY-52, 118, 124, ('braise', .8))
L.cyl((CX+12, CY-55, 138), (CX+26, CY-60, 132), 1.6, 'laiton', 6)
L.fin()
# goulotte : du bec du cubilot au flanc gauche du ventre
G = [V3((CX+38, CY-26, 565)), V3((-428, -20, 548)), V3((-396, -46, 540)), V3((-322, yb(-322, 528)+8, 528))]
L = Lot('Goulotte')
for a, b in zip(G, G[1:]):
    d = (b-a).normalized(); s = d.cross(UZ).normalized()
    L.barreau(a, b, 26, 4, 'fonte')
    for q in (-1, 1): L.barreau(a+s*13*q+UZ*9, b+s*13*q+UZ*9, 4, 18, 'fonte')
    L.cyl(a+UZ*3, b+UZ*3, 6, ('braise', .7), 6)
    for t in (.2, .7): c = a.lerp(b, t); L.barreau(c-s*17+UZ*19, c+s*17+UZ*19, 4, 4, 'fer_noir')
L.cyl((-428, -20, 540), (-398, 8, 470), 3, 'fer_noir', 6)
L.boite(-336, -310, yb(-322, 528)-4, yb(-322, 528)+26, 500, 572, 'fonte'); L.rivets([(x_, yb(-322, 528)-5, z_) for x_ in (-332, -314) for z_ in (506, 566)], AV, 2.6, 'laiton')
L.fin()
for k, (z_, w_) in enumerate(((535, 5), (522, 3))): L = Lot('Bave'); L.cyl((-397-k*9, -46+k*8, z_+20), (-397-k*9, -46+k*8, z_-60+k*14), w_*.5, 'bronze', 5, r2=.4); L.fin()
vapeur((-400, -48, 548), (0, -.4, 1), .6, .08, 1., 'etincelles', 2.2)
lampe((CX+20, CY-95, 170), 420, (1., .42, .10), 8., groupe='forge', ombre=True)
lampe((-392, -52, 570), 90, (1., .5, .15), 4., groupe='forge')
# outils de coulée : lingotière à sable, poche, râteliers, coke
L = Lot('Coulee')
L.boite(-448, -404, 40, 160, 0, 14, 'fer_noir', '-z'); L.boite(-444, -408, 44, 156, 10, 16, 'cendre')
L.rev([(16, 0), (22, 34), (20, 34), (15, 4)], (-590, 62, 0), UZ, 'fonte', 12, False); L.rev([(17, 26), (19, 28)], (-590, 62, 0), UZ, ('braise', .35), 12)
for i, x_ in enumerate((-626, -608, -592)):
    L.cyl((x_, 310+i*7, 2), (x_-6, 380, 190+i*9), 1.8, 'fer_noir', 6); L.boite(x_-9, x_+9, 300+i*7, 312+i*7, 0, 4, 'fer_noir')
L.cyl((-630, 378, 150), (-570, 378, 150), 3, 'fer_noir', 6)
for x_ in (-458, -408): L.boite(x_-3, x_+3, 250, 330, 0, 90, 'tole_rouillee')
L.boite(-460, -406, 250, 254, 0, 90, 'tole'); L.boite(-460, -406, 326, 330, 0, 120, 'tole')
for k in range(46):
    c = (rng.uniform(-452, -414), rng.uniform(258, 322), rng.uniform(62, 96)); s = rng.uniform(5, 9)
    L.rev([(s*.4, -s*.6), (s, 0), (s*.5, s*.7)], c, (rng.uniform(-1, 1), rng.uniform(-1, 1), 1), 'charbon', 5)
L.boite(-458, -408, 254, 326, 0, 68, 'charbon', '-z'); L.col(-460, -406, 250, 330, 0, 90); L.fin()
affiche(Ft, -142, 180, 'cons_huile_tole', 34, y=0)
# plateforme de chargement : plancher, garde-corps, abri du gueulard, treuil et benne
plancher(-680, -360, 36, 420, 662, trou=(CX-46, CX+46, CY-46, CY+46), Mx=None, col=False)
garde_corps([(-364, 410, 662), (-672, 410, 662), (-672, 8, 662), (-364, 8, 662)], 100, 100, col=False)
L = Lot('Abri')
for x_, y_ in ((-662, 24), (-378, 24), (-662, 400), (-378, 400)):
    L.boite(x_-6, x_+6, y_-6, y_+6, 662, 940 if y_ > 100 else 900, 'fer_noir', '-z')
    L.boite(x_-11, x_+11, y_-11, y_+11, 662, 668, 'fonte')
    for z_ in (690, 880): L.rivets([(x_, y_-6, z_+q) for q in (-8, 0, 8)], AV, 1.8, 'bronze')
for a, b in (((-662, 24), (-662, 400)), ((-378, 24), (-378, 400))):
    L.barreau((a[0], a[1], 670), (b[0], b[1], 884), 6, 3, 'fer_noir', UX); L.barreau((a[0], a[1], 884), (b[0], b[1], 670), 6, 3, 'fer_noir', UX)
    L.barreau((a[0], a[1], 892), (b[0], b[1], 934), 10, 10, 'fer_noir')
# toit de tôle percé : un pan qui monte vers l'arrière
def toitp(y0_, y1_, m, z0_, z1_, x0_=-680, x1_=-356):
    L.add(m, [(x0_, y0_, z0_), (x1_, y0_, z0_), (x1_, y1_, z1_), (x0_, y1_, z1_), (x0_, y0_, z0_-5), (x1_, y0_, z0_-5), (x1_, y1_, z1_-5), (x0_, y1_, z1_-5)], [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (2, 6, 7, 3), (1, 5, 6, 2), (3, 7, 4, 0)])
def zr(y_): return 896+(y_+6)*.11
toitp(-6, 112, 'tole_rouillee', zr(-6), zr(112)); toitp(218, 430, 'tole', zr(218), zr(430)); toitp(112, 218, 'zinc', zr(112), zr(218), -680, CX-44); toitp(112, 218, 'tole', zr(112), zr(218), CX+44, -356)
for x_ in np.linspace(-674, -362, 9):
    if abs(x_-CX) > 48: L.cyl((x_, -6, zr(-6)+2), (x_, 430, zr(430)+2), 2.2, 'fer_noir', 5)
L.fin()
L = Lot('Treuil')
for y_ in (60, 116): L.boite(-640, -600, y_-4, y_+4, 659, 728, 'fonte')
L.cyl((-620, 44, 716), (-620, 136, 716), 4, 'acier', 8); L.fin()
L = Lot('Tambour_treuil')
L.rev([(15, -22), (22, -20), (22, -17), (15, -15), (15, 15), (22, 17), (22, 20), (15, 22)], (-620, 88, 716), UY, 'peinture_noire', 16)
for k in range(8): L.rev([(14.5, -1.4), (16.4, 0), (14.5, 1.4)], (-620, 75+k*3.8, 716), UY, 'acier', 16, False)
L.barreau((-620, 134, 716), (-600, 134, 732), 5, 4, 'fer_noir', UY); L.cyl((-600, 134, 732), (-600, 150, 732), 3, 'laiton', 8)
O = L.fin(); anime(O, Matrix(), (-620, 88, 716), (0, 1, 0), 'tourne', .08)
# potence du treuil vers la rue et benne à coke
L = Lot('Potence_treuil')
L.boite(-650, -638, 14, 26, 662, 860, 'fer_noir'); L.barreau((-644, 20, 852), (-644, -52, 852), 8, 12, 'fer_noir'); L.barreau((-644, 20, 786), (-644, -40, 846), 5, 5, 'fer_noir')
L.rev([(13, -3), (10, -1), (10, 1), (13, 3)], (-644, -50, 836), UX, 'bronze', 14); L.cyl((-650, -50, 836), (-638, -50, 836), 2.4, 'acier', 6)
L.tube([(-620, 70, 736), (-644, -40, 848), (-644, -61, 836), (-644, -62, 560)], 1.1, 'acier', 5)
L.tube([(-656, -62, 520), (-644, -62, 560), (-632, -62, 520)], 1.3, 'fer_noir', 5)
for s in (-1, 1): L.add('tole_rouillee', [(-662, -62+s*20, 520), (-626, -62+s*20, 520), (-632, -62+s*15, 478), (-656, -62+s*15, 478)], [(0, 1, 2, 3)[::s]])
for s in (-1, 1): L.add('tole_rouillee', [(-644+s*18, -82, 520), (-644+s*18, -42, 520), (-644+s*12, -47, 478), (-644+s*12, -77, 478)], [(0, 1, 2, 3)[::-s]])
L.boite(-657, -631, -78, -46, 476, 480, 'fer_noir'); L.couture((-660, -83, 517), (-628, -83, 517), 8, 1.4)
for k in range(12): L.rev([(3, -3), (6, 0), (3, 4)], (rng.uniform(-656, -632), rng.uniform(-76, -48), 520), UZ, 'charbon', 5)
L.fin()
# conduit de fumée : viroles à brides, haubans, mitre tournante à 18,9 m
L = Lot('Conduit')
zz = [724, 900, 1080, 1260, 1440, 1620, 1800]
for i, (a, b) in enumerate(zip(zz, zz[1:])):
    r0 = 33-i*1.2; m = ['tole', 'tole_rouillee', 'tole', 'peinture_noire', 'tole_rouillee', 'peinture_noire'][i]
    L.rev([(r0, a), (r0-1.2, b)], (CX, CY, 0), UZ, m, 16, False); L.rev([(r0-.5, b-6), (r0+5, b-5), (r0+5, b+2), (r0-1.5, b+3)], (CX, CY, 0), UZ, 'fer_noir', 16, False)
    L.rivets([(CX+(r0+2)*math.cos(t), CY+(r0+2)*math.sin(t), b-2) for t in np.arange(12)*math.pi/6], AV, 2., 'fer_noir', True)
for p_ in ((-672, 6, 930), (-366, 6, 930), (-520, 620, 910)): L.cyl((CX, CY, 1440), p_, 1.3, 'acier', 4); L.rev([(2.6, -12), (2.6, 12)], V3(p_).lerp(V3((CX, CY, 1440)), .12), V3((CX, CY, 1440))-V3(p_), 'bronze', 6)
L.rev([(27, 1800), (20, 1812), (20, 1830)], (CX, CY, 0), UZ, 'fer_noir', 14, False)
for t in np.arange(4)*math.pi/2+.4: L.cyl((CX+19*math.cos(t), CY+19*math.sin(t), 1820), (CX+30*math.cos(t), CY+30*math.sin(t), 1866), 1.6, 'fer_noir', 5)
# échelle de ramonage
for s in (-1, 1): L.cyl((CX+s*13, CY-35, 930), (CX+s*13, CY-31, 1720), 1.4, 'fer_noir', 5)
for z_ in np.arange(950, 1720, 34): L.cyl((CX-13, CY-34, z_), (CX+13, CY-34, z_), 1.1, 'acier', 4)
L.fin()
L = Lot('Mitre')
L.rev([(56, 1856), (50, 1862), (20, 1886), (5, 1892), (3, 1904)], (CX, CY, 0), UZ, 'tole_rouillee', 16)
L.rev([(48, 1853), (57, 1857)], (CX, CY, 0), UZ, 'zinc', 16, False)
L.add('tole', [(CX+1, CY, 1896), (CX+58, CY, 1888), (CX+62, CY, 1912), (CX+1, CY, 1904)], [(0, 1, 2, 3), (3, 2, 1, 0)])
O = L.fin(); anime(O, Matrix(), (CX, CY, 1880), (0, 0, 1), 'bat', .12, amp=.5)
vapeur((CX, CY, 1852), (0, 0, 1), 2.4, .45, 1.6, 'fumee')
vapeur((CX, CY, 730), (0, 0, 1), .8, .3, .8, 'braises', 1.3)

# =========================================================== 5. magasin à balles : pignon, palan, porte
Fm = pan((520, 0, 0))
pte = baie_porte(-100, 'P3', 'arc'); fr = baie(66, 108, 92, 130, 'arc')
w1 = baie(-78, 392, 82, 150, 'cintre'); w2 = baie(72, 414, 66, 104, 'arc'); ch = baie(30, 600, 128, 190, 'arc'); w3 = baie(-104, 660, 46, 92, 'cintre')
mur(Fm, 320, 292, [pte, fr], 'brique', 36, 'brique_vernissee', chants='d')
mur(Fm, 320, 588, [w1, w2, ch, w3], 'brique', 36, z=292, col=False, chants='d')
porte(Fm, pte, 'ouverte', 'peinture_verte', matricule='4112', graine=3, fond=False)
fenetre(Fm, fr, (3, 4), graine=51, allumee=0, fond=True)
fenetre(Fm, w1, (3, 4), graine=52, allumee=.8); fenetre(Fm, w2, (2, 3), graine=53, allumee=0, usure=.5); fenetre(Fm, w3, (2, 3), graine=54, allumee=.4)
# porte de chargement : deux vantaux de fonte, l'un ouvert sur une balle
L = Lot('Chargement', Fm); x0_, x1_ = 30-64, 30+64
L.add('trou', [(a, 32, c) for a, c in contour(ch, 1, 10)], [tuple(range(len(contour(ch, 1, 10))))])
L.boite(x0_+2, 30, 10, 16, 601, 742, 'peinture_rouge')
for z_ in (620, 700, 735): L.boite(x0_, 30, 7, 10, z_-4, z_+4, 'fer_noir'); L.rivets([(q, 6.6, z_) for q in np.linspace(x0_+6, 22, 6)], AV, 1.6, 'bronze')
T_ = _tourne(x1_, 12, 68); L.boite(30, x1_-2, 10, 16, 601, 742, 'peinture_rouge', T=T_)
for z_ in (620, 700): L.boite(34, x1_, 6, 10, z_-4, z_+4, 'fer_noir', T=T_)
L.boite(x0_-6, x1_+6, -28, 2, 590, 600, 'fer_noir'); L.couture((x0_, -28.4, 595), (x1_, -28.4, 595), 16, 1.6)
L.barreau((x0_+8, 0, 548), (x0_+8, -24, 590), 5, 5, 'fer_noir'); L.barreau((x1_-8, 0, 548), (x1_-8, -24, 590), 5, 5, 'fer_noir')
L.fin()
def balle(L, c, r=30., lie=True, m='laine_laitier'):
    c = V3(c); L.rev([(r*.55, -r), (r*.92, -r*.8), (r, -r*.3), (r*.96, r*.35), (r*.86, r*.8), (r*.45, r*1.0)], c, UZ, m, 12)
    if lie:
        for t in np.arange(3)*math.pi/3: L.tube([c+V3((math.cos(t)*math.cos(a)*r*1.02, math.sin(t)*math.cos(a)*r*1.02, math.sin(a)*r*.98)) for a in np.linspace(0, 2*math.pi, 13)[:-1]], .9, 'mailles', 4, True)
        for q in (-.42, .42): L.rev([(r*.985, -1.3), (r*1.015, 0), (r*.985, 1.3)], c+V3((0, 0, q*r)), UZ, 'fer_noir', 12, False)
L = Lot('Balle_chargement', Fm); balle(L, (50, -4, 632), 30); L.fin()
def bale_cube(L, x, y, z, w=66., d=50., h=42., rz=0.):
    T = _tourne(x, y, rz, z=z) if rz else None
    L.boite(x-w/2+2, x+w/2-2, y-d/2, y+d/2, z+1, z+h-1, 'laine_laitier', T=T); L.boite(x-w/2, x+w/2, y-d/2+3, y+d/2-3, z+3, z+h-3, 'laine_laitier', '-y+y', T=T)
    for q in (-.27, .27): L.boite(x+q*w-2, x+q*w+2, y-d/2-.9, y+d/2+.9, z, z+h, 'fer_noir', T=T)
# palan à fléau au-dessus de la porte de chargement
L = Lot('Palan_pignon', Fm)
L.boite(22, 38, -92, 4, 826, 842, 'fer_noir'); L.barreau((30, 0, 770), (30, -66, 826), 7, 7, 'fer_noir')
L.boite(20, 40, -86, -66, 808, 826, 'fonte'); L.rev([(10, -3), (8, 0), (10, 3)], (30, -76, 812), UX, 'bronze', 12)
L.tube([(30, -76, 806), (30, -76, 700)], 1.1, 'acier', 5); L.tube([(30, -72+7*math.cos(t)-4, 690+7*math.sin(t)) for t in np.linspace(.5, 5.5, 8)], 1.6, 'fer_noir', 5)
L.bosse(16, 44, 826, 856, 3, 'fonte', 1, 0); L.fin()
soubassement(Fm, 320, 58, 6, 'pierre', [pte, fr], detail=2, onglets='d')
bandeau(Fm, 320, 300, 'pierre', 'larmier', onglets='d'); bandeau(Fm, 320, 566, 'pierre', 'plat', [ch], onglets='d')
bandeau(Fm, 320, 862, 'pierre', 'dents', onglets='d')
pilastre(Fm, 138, 58, 862, 40, 12, table=True)
Dm = pan((680, 280, 0), (1, 0, 0)); wm = [baie(-140, 110, 70, 120, 'arc'), baie(40, 400, 84, 150, 'cintre'), baie(170, 140, 60, 90, 'arc'), baie(-120, 660, 70, 110, 'arc')]
mur(Dm, 560, 880, wm, 'brique', 36, chants='gd')
for i, b in enumerate(wm): fenetre(Dm, b, (2, 3), graine=60+i, allumee=.35)
soubassement(Dm, 560, 58, 6, 'pierre', wm, onglets='g'); bandeau(Dm, 560, 300, 'pierre', 'larmier', onglets='g'); bandeau(Dm, 560, 862, 'pierre', 'dents', onglets='g')
pilastre(Dm, -30, 58, 862, 46, 12); rapiecage(Dm, 170, 600, 120, 80, 'tole_rouillee', 8); rapiecage(Dm, -200, 300, 90, 60, 'refractaire', 9)
mur(pan((520, 560, 0), (0, 1, 0)), 320, 880, [], 'brique', 30, chants='gd')
fronton(Fm, 0, 320, 878, 238, 'triangle', oculus=66)
fronton(pan((520, 560, 0), (0, 1, 0)), 0, 320, 878, 238, 'triangle')
for d, x in (((-1, 0, 0), 354), ((1, 0, 0), 686)):
    pan_zinc(pan((x, 282, 878), d), 596, 172, 54, 0, graine=8+d[0], debord=14, faite=True, col=False)
descente(Dm, -262, 0, 860, 6, graine=2)

# =========================================================== 6. toit de la halle : berceau, terrasse, lanterneau
fronton(Fh, 0, 720, 896, 140, 'cintre', oculus=78)
fronton(pan((0, 330, 0), (0, 1, 0)), 0, 720, 896, 140, 'cintre')
Ra = (720**2/4+140**2)/280.; am = math.asin(360/Ra)
L = Lot('Berceau'); T = np.linspace(-am, am, 17); zc = 900+140-Ra
for k, (a, b) in enumerate(zip(T, T[1:])):
    q = [(Ra*math.sin(a), 2, zc+Ra*math.cos(a)), (Ra*math.sin(b), 2, zc+Ra*math.cos(b)), (Ra*math.sin(b), 328, zc+Ra*math.cos(b)), (Ra*math.sin(a), 328, zc+Ra*math.cos(a))]
    L.add(['zinc', 'zinc', 'tole', 'zinc', 'tole_rouillee'][k*3 % 5], q, [(0, 1, 2, 3)])
for a in T: L.cyl((Ra*math.sin(a), 0, zc+Ra*math.cos(a)+1.5), (Ra*math.sin(a), 330, zc+Ra*math.cos(a)+1.5), 2.6, 'zinc', 5)
# lanterneau à lames
L.boite(-120, 120, 70, 260, 1034, 1076, 'fer_noir', '-z')
for z_ in (1042, 1054, 1066): L.boite(-124, 124, 64, 70, z_-2, z_+3, 'zinc')
L.add('zinc', [(-134, 56, 1076), (134, 56, 1076), (134, 165, 1112), (-134, 165, 1112), (134, 274, 1076), (-134, 274, 1076)], [(0, 1, 2, 3), (3, 2, 4, 5), (1, 4, 2), (0, 3, 5)])
L.fin()
terrasse(-360, 360, 366, 772, 900, 50, sauf='av')
ventilateur((-170, 700, 900), 34, 110, (-1, -.4, 0), 1.1)
souche((250, 718, 900), 120, 50, 150, 3, graine=3, fumee=1)

# =========================================================== 7. portique des manches, cyclone, silo
L = Lot('Portique')
for x_ in (-232, 478):
    L.boite(x_-9, x_+9, 591, 609, 900, 1752, 'fer_noir', '-z'); L.boite(x_-20, x_+20, 580, 620, 900, 910, 'fonte', '-z')
    L.couture((x_, 590.6, 930), (x_, 590.6, 1720), 40, 2.2, 'bronze', fin=True)
    for y_ in (460, 740): L.cyl((x_, 600, 1560), (x_, y_, 906), 3.2, 'fer_noir', 6); L.boite(x_-9, x_+9, y_-9, y_+9, 898, 912, 'fonte')
L.barreau((-232, 600, 920), (-160, 600, 1040), 7, 4, 'fer_noir', UY); L.barreau((478, 600, 920), (410, 600, 1040), 7, 4, 'fer_noir', UY)
L.barreau((-232, 600, 1520), (-130, 600, 1720), 7, 4, 'fer_noir', UY); L.barreau((478, 600, 1520), (376, 600, 1720), 7, 4, 'fer_noir', UY)
L.fin()
poutre_treillis((-260, 600, 1752), (510, 600, 1752), 44, 24, detail=1, pas=64)
# piliers intérieurs : la descente de charge sous le portique
for x_ in (-290, 488): colonne((x_, 600, 0), 290, 9, bras=2, l_bras=30, col=True, n=10)
def manche(k, x_, haut, bas, profil, m, ph):
    L = Lot('Manche'); h = haut-bas
    P = [(r*35, bas+h*t) for t, r in profil]
    L.rev(P, (x_, 600, 0), UZ, m, 16, False)
    for t in (.04, .2, .37, .54, .71, .88, .97):
        r = np.interp(t, [p[0] for p in profil], [p[1] for p in profil])*35; L.rev([(r, -3), (r+2.4, 0), (r, 3)], (x_, 600, bas+h*t), UZ, 'fer_noir' if t in (.04, .97) else 'bitume', 16, False)
    L.rev([(38, haut-4), (40, haut+6), (20, haut+16), (6, haut+18)], (x_, 600, 0), UZ, 'tole', 16); L.cyl((x_, 600, haut+16), (x_, 600, 1754), 2, 'acier', 6)
    # reprises à la tresse et blanc au pied
    for i in range(2+k):
        t = rng.uniform(.15, .8); a = rng.uniform(-2.6, -.5); r = np.interp(t, [p[0] for p in profil], [p[1] for p in profil])*35+1.6; z_ = bas+h*t
        q = [(x_+r*math.cos(a+d), 600+r*math.sin(a+d), z_+e) for d, e in ((-.3, -18), (.3, -16), (.32, 20), (-.28, 17))]
        L.add('laine_laitier' if i % 2 else 'mailles', q, [(0, 1, 2, 3)])
    L.rev([(36.5, bas), (38.5, bas+9), (34, bas+34)], (x_, 600, 0), UZ, 'laine_laitier', 16, False)
    O = L.fin(); anime(O, Matrix(), (x_, 600, haut+40), (0, 1, 0), 'bat', .09+.03*k, amp=.018, phase=ph)
    V_ = Lot('Manchette'); V_.rev([(30, 1092), (27, bas+2)], (x_, 600, 0), UZ, 'fonte', 14, False); V_.rev([(34, 1090), (34, 1098)], (x_, 600, 0), UZ, 'fer_noir', 14, False); V_.fin()
manche(0, -122, 1716, 1112, [(0, .86), (.15, 1.04), (.3, .92), (.5, 1.1), (.68, .94), (.85, 1.06), (1, .84)], 'toile', 0)
manche(1, 92, 1716, 1126, [(0, .9), (.12, 1.16), (.3, 1.2), (.45, .96), (.65, .72), (.8, .8), (1, .7)], 'bitume', .33)
manche(2, 320, 1700, 1112, [(0, 1.0), (.2, .76), (.35, .7), (.55, .95), (.75, 1.14), (.9, 1.02), (1, .8)], 'toile', .66)
L = Lot('Tremie')
L.boite(-170, 392, 558, 642, 1030, 1092, 'tole'); L.couture((-164, 557, 1040), (386, 557, 1040), 22, 2.2); L.couture((-164, 557, 1082), (386, 557, 1082), 22, 2.2)
for x_ in (-160, 20, 206, 380):
    for y_ in (566, 634): L.boite(x_-5, x_+5, y_-5, y_+5, 900, 1032, 'fer_noir', '-z')
    L.barreau((x_, 560, 910), (x_, 560, 1028), 3, 3, 'fer_noir')
for x_ in (-70, 150, 290): L.boite(x_-20, x_+20, 552, 558, 1040, 1078, 'fonte'); L.cyl((x_-12, 550, 1059), (x_+12, 550, 1059), 2.2, 'laiton', 6)
# vis d'Archimède sous carter jusqu'au silo
L.cyl((392, 600, 1060), (452, 600, 1060), 18, 'tole_rouillee', 10); L.tube(coudes([(450, 600, 1060), (450, 660, 1060), (470, 970, 1300), (470, 1040, 1400)], 40), 17, 'tole', 8, bouts=True)
for t in (.25, .55, .85): c = V3((450, 660, 1060)).lerp(V3((470, 970, 1300)), t); L.rev([(22, -4), (22, 4)], c, V3((20, 310, 240)), 'fer_noir', 10)
L.fin()
# la corde à secouer les manches, jusqu'à la main sur la terrasse
L = Lot('Corde')
L.tube([(-122, 556, 1196), (92, 556, 1196), (320, 556, 1196), (350, 500, 1150), (356, 470, 1020)], 1.4, 'mailles', 5); L.rev([(2, -16), (5, -12), (5, 12), (2, 16)], (356, 470, 1012), UZ, 'laiton', 8)
for x_ in (-122, 92, 320): L.cyl((x_, 555, 1196), (x_, 584, 1196), 1.2, 'fer_noir', 5)
L.fin()
# cyclone sur sa charpente, dans la cour entre la tour et l'arrière
CY2 = (-522., 640.)
L = Lot('Cyclone'); o = (CY2[0], CY2[1], 0)
L.rev([(16, 640), (20, 660), (74, 900), (78, 904), (78, 912), (72, 914), (72, 1070), (78, 1072), (78, 1080), (30, 1110), (26, 1140)], o, UZ, 'tole', 20)
for z_ in (760, 830, 990): r = np.interp(z_, [660, 900], [20, 74]) if z_ < 900 else 72; L.rev([(r, z_-3), (r+3, z_), (r, z_+3)], o, UZ, 'fer_noir', 20, False)
for t in np.arange(4)*math.pi/2+math.pi/4:
    d = (math.cos(t), math.sin(t)); a = (CY2[0]+d[0]*104, CY2[1]+d[1]*104, 0); b = (CY2[0]+d[0]*76, CY2[1]+d[1]*76, 906)
    L.barreau(a, b, 11, 11, 'fer_noir'); L.boite(a[0]-14, a[0]+14, a[1]-14, a[1]+14, 0, 10, 'fonte', '-z', col=True)
for z_, r in ((330, 94), (650, 84)):
    Q = [(CY2[0]+r*math.cos(t), CY2[1]+r*math.sin(t), z_) for t in np.arange(4)*math.pi/2+math.pi/4]
    for i in range(4): L.barreau(Q[i], Q[(i+1) % 4], 6, 6, 'fer_noir'); L.barreau(Q[i], (Q[(i+1) % 4][0], Q[(i+1) % 4][1], z_+260 if z_ < 400 else 890), 2, 4, 'fer_noir')
# manche de vidange et benne
L.cyl((CY2[0], CY2[1], 642), (CY2[0], CY2[1], 612), 24, 'fonte', 12); L.cyl((CY2[0], CY2[1], 612), (CY2[0]+6, CY2[1], 130), 15, 'toile', 10, r2=19)
L.barreau((CY2[0]-40, CY2[1], 626), (CY2[0]+30, CY2[1], 626), 5, 4, 'laiton')
L.boite(CY2[0]-46, CY2[0]+54, CY2[1]-44, CY2[1]+44, 14, 100, 'tole_rouillee'); L.boite(CY2[0]-40, CY2[0]+48, CY2[1]-38, CY2[1]+38, 100, 118, 'laine_laitier')
for x_ in (-34, 42): L.rev([(14, -46), (14, -40)], (CY2[0]+x_, CY2[1], 14), UY, 'fonte', 10); L.rev([(14, 40), (14, 46)], (CY2[0]+x_, CY2[1], 14), UY, 'fonte', 10)
L.col(CY2[0]-46, CY2[0]+54, CY2[1]-44, CY2[1]+44, 0, 110); L.fin()
def gaine_ronde(P, r, m='tole', coude=60., pas=170.):
    L = Lot('Gaine'); Q = coudes(P, coude); L.tube(Q, r, m, 10, bouts=True)
    for a, b in zip(P, P[1:]):
        a, b = V3(a), V3(b); d = b-a; n = max(1, round(d.length/pas))
        for i in range(n):
            c = a+d*((i+.5)/n); L.rev([(r, -5), (r+5, -4), (r+5, 4), (r, 5)], c, d, 'fer_noir', 12, False); L.rivets([c+V3((0, -r-5, 0))], AV, 2.4, 'bronze')
    L.fin()
gaine_ronde([(-252, 30, 790), (-252, 30, 1180), (-420, 250, 1180), (-445, 640, 1052), (-462, 640, 1052)], 25, 'tole')
gaine_ronde([(-522, 640, 1136), (-522, 640, 1668), (-240, 600, 1668), (-170, 600, 1734), (330, 600, 1734)], 22, 'tole_rouillee')
# silo sur quatre fûts, arrière droit
SX, SY = 470., 1070.
L = Lot('Silo'); o = (SX, SY, 0)
L.rev([(30, 660), (130, 760), (130, 768)], o, UZ, 'tole_rouillee', 24)
for i, (a, b) in enumerate(((768, 900), (900, 1035), (1035, 1170), (1170, 1310))):
    L.rev([(130+(1.2 if i % 2 else 0), a), (130+(1.2 if i % 2 else 0), b)], o, UZ, ['tole', 'zinc', 'tole', 'tole'][i], 24, False); L.rev([(130, b-5), (135, b-3), (135, b+3), (130, b+5)], o, UZ, 'fer_noir', 24, False)
L.rev([(138, 1312), (136, 1320), (30, 1392), (24, 1420), (30, 1424), (4, 1446)], o, UZ, 'zinc', 24)
for t in np.arange(16)*math.pi/8: L.couture((SX+131.5*math.cos(t), SY+131.5*math.sin(t), 775), (SX+131.5*math.cos(t), SY+131.5*math.sin(t), 1300), 44, 2.2, 'fer_noir', (math.cos(t), math.sin(t), 0), True) if math.sin(t) < .3 or math.cos(t) > 0 else None
for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1)): L.boite(SX+a*92-8, SX+a*92+8, SY+b*92-8, SY+b*92+8, 520, 790, 'fer_noir', '-z')
for a, b in (((-1, -1), (1, -1)), ((1, -1), (1, 1)), ((1, 1), (-1, 1)), ((-1, 1), (-1, -1))):
    L.barreau((SX+a[0]*92, SY+a[1]*92, 530), (SX+b[0]*92, SY+b[1]*92, 740), 6, 4, 'fer_noir'); L.barreau((SX+b[0]*92, SY+b[1]*92, 530), (SX+a[0]*92, SY+a[1]*92, 740), 6, 4, 'fer_noir')
L.boite(SX-12, SX+12, SY-12, SY+12, 620, 668, 'fonte'); L.cyl((SX-30, SY-10, 640), (SX+20, SY-10, 640), 3, 'laiton', 6)
# échelle
for s in (-1, 1): L.cyl((SX+s*16, SY-142, 520), (SX+s*16, SY-142, 1316), 1.8, 'fer_noir', 5)
for z_ in np.arange(550, 1310, 34): L.cyl((SX-16, SY-142, z_), (SX+16, SY-142, z_), 1.2, 'acier', 4)
for z_ in (780, 1040, 1280): L.boite(SX-18, SX+18, SY-144, SY-128, z_-2, z_+2, 'fer_noir')
L.fin()

# =========================================================== 8. arrière-halle : sheds, portes, fenêtres
B = pan((0, 1470, 0), (0, 1, 0)); wb = [baie(x, 110, l, h, 'arc') for x, l, h in ((-520, 110, 200), (-360, 110, 200), (-170, 140, 230), (130, 90, 160), (520, 120, 210))]
pb = baie_porte(330, 'P4', 'arc')
mur(B, 1360, 520, wb+[pb], 'brique', 36, chants='')
porte(B, pb, 'fermee', 'peinture_noire', graine=9, detail=1)
for i, b in enumerate(wb): fenetre(B, b, (3, 4), graine=70+i, allumee=.3, detail=0)
for x_ in (-664, -270, 30, 224, 664): pilastre(B, x_, 0, 520, 40, 10, table=False)
bandeau(B, 1360, 478, 'pierre', 'dents')
for x_, d in ((-680, (-1, 0, 0)), (680, (1, 0, 0))):
    Mx = pan((x_, 1126, 0), d); ws = [baie(-180, 130, 90, 170, 'arc'), baie(30, 130, 90, 170, 'arc'), baie(230, 300, 70, 100, 'cintre')]
    mur(Mx, 708, 520, ws, 'brique', 36, chants='gd')
    for i, b in enumerate(ws): fenetre(Mx, b, (2, 3), graine=80+i+int(x_), allumee=.3, detail=0)
    bandeau(Mx, 708, 478, 'pierre', 'dents'); pilastre(Mx, -70, 0, 520, 44, 10, table=False); pilastre(Mx, 340, 0, 520, 44, 10, table=False)
mur(pan((-508, 772, 0), (0, -1, 0)), 344, 520, [baie(20, 120, 90, 150, 'arc', nu=True)], 'brique', 30, chants='gd')
mur(pan((608, 772, 0), (0, -1, 0)), 144, 520, [], 'brique', 30, chants='gd')
mur(pan((100, 772, 0), (0, -1, 0)), 872, 230, [], 'brique', 30, z=290, col=False, chants='')
sheds(-676, 212, 800, 1470, 520, 3, 170, graine=9)
terrasse(216, 680, 772, 1480, 520, 45, sauf='g')
ventilateur((300, 1350, 520), 30, 80, (0, 1, 0), .9)
descente(B, -648, 0, 500, 6, graine=4)

# ---- les flancs : ancres de tirant, conduites d'eau et rustines, jamais un pan nu
def croix(Mx, pts):
    L = Lot('Ancres_tirant', Mx)
    for x_, z_ in pts:
        for a in (.785, -.785): L.barreau((x_-22*math.cos(a), -1.2, z_-22*math.sin(a)), (x_+22*math.cos(a), -1.2, z_+22*math.sin(a)), 7, 3.4, 'fer_noir', UY)
        L.boulon((x_, -4, z_), AV, 4)
    L.fin()
def conduite_flanc(Mx, P, r_, m, pas=120.):
    L = Lot('Flanc', Mx); L.tube(coudes(P, 16), r_, m, 8, bouts=True)
    for a, b in zip(P, P[1:]):
        a, b = V3(a), V3(b); d = b-a
        for t in np.arange(30, d.length-20, pas):
            c = a+d.normalized()*t; L.rev([(r_-.5, -3), (r_+2.5, -2), (r_+2.5, 2), (r_-.5, 3)], c, d, 'fer_noir', 10, False); L.boite(c.x-3, c.x+3, c.y, 1, c.z-3, c.z+3, 'fer_noir', '+y')
    L.fin()
Md = pan((680, 1126, 0), (1, 0, 0)); Mg = pan((-680, 1126, 0), (-1, 0, 0))
for Mx, k in ((Md, 0), (Mg, 1)):
    croix(Mx, [(x_, z_) for x_ in (-280, -90, 130, 300) for z_ in (380,)])
    conduite_flanc(Mx, [(-330, -12, 4), (-330, -12, 330+k*40), (120, -12, 330+k*40), (120, -12, 440), (290, -12, 440), (290, 4, 440)], 9, 'tole_rouillee' if k else 'cuivre')
    rapiecage(Mx, -110, 60+k*30, 120, 90, 'tole_rouillee', 30+k); rapiecage(Mx, 140, 180, 80, 110, 'refractaire', 32+k)
croix(Dm, [(x_, z_) for x_ in (-220, -80, 100, 230) for z_ in (320, 590)])
conduite_flanc(Dm, [(110, -13, 4), (110, -13, 250), (-90, -13, 250), (-90, -13, 560), (-200, -13, 560), (-200, 4, 560)], 8, 'cuivre')
croix(Gt, [(x_, z_) for x_ in (-150, 0, 150) for z_ in (262, 540)])
conduite_flanc(Gt, [(160, -12, 660), (160, -12, 230), (-20, -12, 230), (-20, -12, 4)], 7, 'zinc')
croix(Gh, [(x_, z_) for x_ in (-300, -100, 100, 300) for z_ in (860,)])

# =========================================================== 9. façade à hauteur d'oeil : vapeur, compteur, enseignes
def calorifuge(pts, r=8., pas=34.):
    L = Lot('Calorifuge'); P = coudes(pts, 14); L.tube(P, r, 'toile', 8, bouts=True)
    for a, b in zip(pts, pts[1:]):
        a, b = V3(a), V3(b); d = b-a
        for t in np.arange(20, d.length-14, pas): L.rev([(r-.4, -1.6), (r+.9, 0), (r-.4, 1.6)], a+d.normalized()*t, d, 'laiton_mat', 8, False)
        for t in np.arange(34, d.length-20, 110): c = a+d.normalized()*t; L.boite(c.x-2.5, c.x+2.5, c.y, 1, c.z-2.5, c.z+2.5, 'fer_noir', '+y')
    L.fin()
yp = -16.
calorifuge([(314, yp, 0), (314, yp, 112), (286, yp, 112)], 8.5)
L = Lot('Detendeur')
L.rev([(10, -30), (17, -24), (19, -8), (19, 22), (13, 32), (6, 36), (4, 46)], (262, yp-4, 112), UZ, 'laiton_mat', 14)
L.rev([(21, -3), (21, 3)], (262, yp-4, 112), UZ, 'fonte', 14, False); L.rivets([(262+21.5*math.cos(t), yp-4+21.5*math.sin(t), 112) for t in np.arange(8)*math.pi/4], AV, 2, 'acier', True)
L.cyl((286, yp, 112), (240, yp, 112), 6, 'cuivre', 8); L.cyl((262, yp-4, 158), (262, yp-4, 170), 2, 'acier', 6)
L.tube([(262+13*math.cos(t), yp-4+13*math.sin(t), 170) for t in np.arange(12)*math.pi/6], 2.2, 'peinture_rouge', 5, True); L.cyl((249, yp-4, 170), (275, yp-4, 170), 1.4, 'peinture_rouge', 5); L.cyl((262, yp-17, 170), (262, yp+9, 170), 1.4, 'peinture_rouge', 5)
L.boite(250, 274, -6, 1, 90, 134, 'fer_noir', '+y'); L.fin()
L = Lot('Mano')
L.cyl((240, yp, 112), (240, yp, 138), 2.4, 'laiton', 6); L.rev([(11, -4), (12, 3), (10, 5)], (240, yp-3, 148), AV, 'laiton', 14); L.rev([(10, -1), (10, 0), (.1, 0)], (240, yp-8.2, 148), AV, 'email_blanc', 14, False)
L.barreau((240, yp-8.15, 148), (246, yp-8.15, 153), 1, .5, 'encre', AV); L.barreau((244, yp-8.15, 156), (249, yp-8.15, 151), 1.6, .5, 'encre_rouge', AV); L.fin()
calorifuge([(240, yp, 112), (184, yp, 112), (184, yp, 134), (169, yp, 134)], 6, 26)
compteur(Fh, 160, 138, .62, graine=4)
calorifuge([(151, yp, 182), (151, yp, 278), (-222, yp, 278), (-222, yp, 296)], 7)
L = Lot('Plomb'); L.tube([(170, -2.5, 120), (176, -3, 108), (168, -3, 112)], .5, 'acier', 4, True); L.rev([(3.2, -1.5), (3.2, 1.5)], (176, -3, 106), AV, 'zinc', 8)
L.fin()
# buse de bronze vissée sous le ventre
L = Lot('Buse')
L.rev([(10, 0), (13, 4), (13, 12), (8, 14), (8, 24), (6, 28)], (-222, yp, 290), (0, -.35, 1), 'bronze', 10); L.rivets([(-222+13*math.cos(t), yp-3+13*math.sin(t)*.9, 298) for t in np.arange(6)*math.pi/3], AV, 1.8, 'laiton')
L.fin()
purge(Fh, -240, 278, 50, graine=2, debit=.5)
vapeur((151, yp-12, 244), (0, -1, .4), .45, .06, .8, 'vapeur', .25)
plaque_id((132, -7, 196), AV, [('COMPTEUR PLOMBÉ.', 3.6), ('PLOMB ROMPU : 12 TH.', 3.3)], 52, 15, 'laiton_mat')
# l'enseigne et les consignes
affiche(Fh, -40, 258, 'ens_couvertures', 92, y=-11)
affiche(Fm, -15, 150, 'cons_collier', 36, y=-1)
affiche(Fm, 136, 150, 'tarif_couverture', 38, y=-13)
applique(Fm, -18, 232, 'gaz', puissance=80, portee=8)
applique(Fh, -250, 205, 'gaz', puissance=65, portee=7)
# boîte à bourrelets, décrottoir, chasse-roues, banquette à balles
L = Lot('Seuil')
L.boite(361, 479, -22, 36, -2, 2.4, 'fonte', '-z'); [L.boite(367+i*12, 373+i*12, -20, 2, 2.4, 3.2, 'acier') for i in range(9)]
L.cyl((492, -16, 0), (492, -16, 14), 2, 'fer_noir', 6); L.cyl((520, -16, 0), (520, -16, 14), 2, 'fer_noir', 6); L.boite(490, 522, -17.4, -14.6, 12, 14, 'acier')
L.fin()
for x_ in (-352, 346, 668): chasse_roue((x_, -18, 0))
# débords au sol : poussière blanche au pied, cendres sous la tour, traces de balle traînée
for x0_, x1_, y0_, y1_, m, g in ((-200, -40, -34, -4, 'cendre', 1), (-390, -300, -30, 0, 'charbon', 2), (-650, -560, 14, 60, 'cendre', 3), (380, 470, -36, -12, 'cendre', 4)):
    L = Lot('Depot_sol')
    for k in range(26):
        x_, y_ = rng.uniform(x0_, x1_), rng.uniform(y0_, y1_); s = rng.uniform(2, 8 if m != 'cendre' else 6)
        L.rev([(s, .2), (s*.5, s*.22+.3)], (x_, y_, 0), UZ, 'laine_laitier' if (g in (1, 4)) else m, 6)
    L.fin()
L = Lot('Balle_rue'); bale_cube(L, -300, -20, 0, 70, 38, 40, 7); L.col(-336, -264, -40, 0, 0, 40); L.fin()

# =========================================================== 10. la potence et la balle-signal (haute : collier ouvert)
BX, BY, BH, BB = 366., -92., 800., 34.
L = Lot('Potence_signal')
L.boite(BX-9, BX+9, -6, 1, 830, 960, 'fonte', '+y'); [L.boulon((BX+a*5, -6.5, z_), AV, 2.4) for a in (-1, 1) for z_ in (840, 950)]
L.boite(BX-4, BX+4, BY-14, 0, 884, 894, 'fer_noir'); L.barreau((BX, -2, 950), (BX, BY+20, 894), 5, 5, 'fer_noir'); L.barreau((BX, -2, 836), (BX, -62, 884), 5, 5, 'fer_noir')
L.tube([(BX, -40+22*math.cos(t), 892+22*math.sin(t)) for t in np.linspace(-1.4, 1.9, 9)], 1.8, 'fer_noir', 5)
L.rev([(13, -3.5), (10, -1.5), (10, 1.5), (13, 3.5)], (BX, BY, 876), UY, 'laiton', 16); L.cyl((BX, BY-7, 876), (BX, BY+7, 876), 2.6, 'acier_poli', 8)
for s in (-1, 1): L.boite(BX-2, BX+2, BY+s*6-1.2, BY+s*6+1.2, 874, 886, 'fer_noir')
# le mât-guide : la balle est enfilée dessus, deux bras le tiennent à la façade
L.cyl((BX, BY, 0), (BX, BY, 872), 3.6, 'acier', 10)
for z_ in (322, 596):
    L.barreau((BX, 1, z_), (BX, BY, z_), 5, 5, 'fer_noir'); L.barreau((BX, 1, z_-44), (BX, BY*.6, z_), 3, 3, 'fer_noir')
    L.rev([(7, -5), (7, 5)], (BX, BY, z_), UZ, 'bronze', 10); L.boite(BX-9, BX+9, -5, 1, z_-52, z_+10, 'fonte', '+y'); L.boulon((BX, -6, z_-28), AV, 2.6)
L.tube([(BX, BY-13, 876), (BX+5, BY-9, 118)], .9, 'mailles', 5)
L.rev([(14, 0), (12, 6), (4, 9)], (BX, BY, 0), UZ, 'fonte', 10); L.barreau((BX+10, BY, 112), (BX+28, BY, 112), 3, 4, 'laiton'); 
for k in range(5): L.tube([(BX+6*math.cos(t+k), BY+6*math.sin(t+k), 96+k*3.4) for t in np.linspace(0, 5.6, 8)], 1.1, 'mailles', 4)
L.col(BX-8, BX+8, BY-8, BY+8, 0, 118); L.fin()
L = Lot('Balle_signal'); balle(L, (BX, BY, BH), BB); [L.rev([(6, -7), (10, -3), (10, 3), (6, 7)], (BX, BY, BH+q*BB), UZ, 'laiton', 12) for q in (-1.02, 1.02)]; O = L.fin()
p = pivot('balle', (BX, BY, BH)); attacher(O, p)
ease = lambda t: t*t*(3-2*t)
def pose_monte(t): placer(p, dz=-(BH-34)*(1-ease(t))+(math.sin(math.pi*min(1, max(0, (t-.8)/.2)))*9))
def pose_descend(t): placer(p, dz=-(BH-34)*min(1, ease(t)**1.4))
def pose_repos(t): placer(p, rz=5*math.sin(2*math.pi*t))
cycle('repos', 2., pose_repos)
cycle('monte', 3.2, pose_monte, boucle=False); cycle('descend', 2.2, pose_descend, boucle=False)
ancre('interaction', (BX, BY-14, 112), AV, action='balle')

# =========================================================== 11. intérieur : cardes, balles, établi, cache
# carde : bâti, grand tambour à aiguilles, travailleurs, train de fonte (24 et 16 dents, module 2)
KX, KY = -40., 215.
L = Lot('Carde')
for x_ in (KX-84, KX+84):
    L.boite(x_-4, x_+4, KY-62, KY+62, 0, 12, 'fonte', '-z'); L.boite(x_-4, x_+4, KY-54, KY-42, 12, 78, 'fonte'); L.boite(x_-4, x_+4, KY+42, KY+54, 12, 78, 'fonte')
    L.boite(x_-5, x_+5, KY-60, KY+60, 72, 84, 'peinture_verte'); L.boite(x_-4, x_+4, KY-14, KY+14, 84, 100, 'peinture_verte'); L.rev([(11, -7), (11, 7)], (x_, KY, 102), UX, 'bronze', 12)
    L.rivets([(x_+(5.2 if x_ > KX else -5.2), KY+q, 78) for q in (-50, -20, 20, 50)], (1 if x_ > KX else -1, 0, 0), 2, 'fer_noir')
L.cyl((KX-84, KY-52, 40), (KX+84, KY-52, 40), 3, 'fer_noir', 6); L.cyl((KX-84, KY+52, 40), (KX+84, KY+52, 40), 3, 'fer_noir', 6)
L.cyl((KX-96, KY, 102), (KX+100, KY, 102), 4.5, 'acier_poli', 10)
# table d'alimentation et nappe
L.boite(KX-70, KX+70, KY-98, KY-52, 84, 88, 'zinc'); L.boite(KX-64, KX+64, KY-96, KY-48, 88, 93, 'laine_laitier'); [L.cyl((x_, KY-90, 0), (x_, KY-90, 84), 3, 'fer_noir', 6) for x_ in (KX-66, KX+66)]
L.boite(KX-66, KX+66, KY+56, KY+84, 56, 60, 'tole'); L.boite(KX-60, KX+60, KY+58, KY+82, 60, 72, 'laine_laitier')
L.col(KX-92, KX+92, KY-98, KY+86, 0, 110); L.fin()
def rouleau(x_, y_, z_, r, v, n=18):
    L = Lot('Rouleau'); L.rev([(r*.5, -79), (r*.97, -77), (r*.97, 77), (r*.5, 79)], (x_, y_, z_), UX, 'tole', 16)
    for i in range(n):
        a = i*2*math.pi/n; c = V3((x_, y_+r*math.cos(a), z_+r*math.sin(a)))
        L.barreau(c+V3((-70, 0, 0)), c+V3((70, 0, 0)), 2.2, 2.2, 'acier' if i % 3 else 'laine_laitier', V3((0, math.cos(a), math.sin(a))))
    O = L.fin(); anime(O, Matrix(), (x_, y_, z_), (1, 0, 0), 'tourne', v)
rouleau(KX, KY, 102, 36, .3, 22)
for t, v in ((2.5, -.9), (1.57, -.9), (.62, -.9)): rouleau(KX, KY+47*math.cos(t), 102+47*math.sin(t), 9, v, 8)
L = Lot('Chapiteau')
for x_ in (KX-80, KX+80):
    for t in (2.5, 1.57, .62): L.boite(x_-3, x_+3, KY+47*math.cos(t)-4, KY+47*math.cos(t)+4, 96, 102+47*math.sin(t)+4, 'fonte')
L.fin()
_roue_dentee('Roue_carde', Matrix(), (KX+95, KY, 102), (1, 0, 0), 2., 24, 6., 'fonte', .3, x=(0, 1, 0))
a2 = R3(-55); ph2 = a2+math.pi+math.pi/16+a2*24/16
_roue_dentee('Pignon_carde', Matrix(), (KX+95, KY+40*math.cos(a2), 102+40*math.sin(a2)), (1, 0, 0), 2., 16, 6.6, 'laiton', -.45, phase=ph2, x=(0, 1, 0))
L = Lot('Moteur_carde')
p_ = (KX+95, KY+40*math.cos(a2), 102+40*math.sin(a2))
L.cyl((p_[0]-20, p_[1], p_[2]), (p_[0]+6, p_[1], p_[2]), 3.5, 'acier_poli', 8); L.rev([(17, -22), (18, -18), (18, 14), (10, 18)], (p_[0]-34, p_[1], p_[2]), UX, 'peinture_noire', 14)
L.boite(p_[0]-56, p_[0]-12, p_[1]-18, p_[1]+18, 0, p_[2]-14, 'fonte', '-z'); L.fin()
# balles de laine empilées : le stock étouffe le bruit de la prise
L = Lot('Balles')
for x_, y_, z_, rz in ((440, 690, 0, 3), (440, 690, 43, -5), (440, 690, 86, 2), (368, 694, 0, -4), (368, 694, 43, 7), (452, 620, 0, 88), (452, 620, 43, 94), (290, 698, 0, 2), (462, 320, 0, 91), (462, 320, 43, 84), (460, 392, 0, 93), (10, 700, 0, -3), (12, 700, 43, 5), (84, 696, 0, 8)):
    bale_cube(L, x_, y_, z_, 68, 50, 42, rz)
L.col(256, 496, 668, 736, 0, 128); L.col(424, 486, 582, 668, 0, 86); L.col(432, 496, 286, 428, 0, 86); L.col(-28, 120, 672, 736, 0, 86)
for c in ((170, 694, 31), (190, 640, 31), (-266, 90, 31)): balle(L, c, 30); L.col(c[0]-30, c[0]+30, c[1]-30, c[1]+30, 0, 62)
L.fin()
# établi du tenancier, bascule, chiffons, manivelle de secours du tambour
L = Lot('Etabli')
L.boite(-300, -240, 160, 340, 82, 90, 'acier', col=False); L.boite(-296, -246, 166, 334, 30, 34, 'tole')
for x_ in (-294, -246):
    for y_ in (166, 334): L.boite(x_-3, x_+3, y_-3, y_+3, 0, 82, 'fer_noir', '-z')
L.col(-300, -240, 160, 340, 0, 92)
L.boite(-286, -262, 180, 210, 90, 100, 'fonte'); L.cyl((-274, 195, 100), (-274, 195, 122), 3, 'laiton', 6); L.rev([(14, 0), (13, 2)], (-274, 195, 122), UZ, 'laiton_mat', 14)
for k in range(6): L.cyl((-290+rng.uniform(0, 12), 232+k*14, 91.5), (-256+rng.uniform(0, 8), 238+k*14, 91.5), 1.5, ('fer_noir', 'acier', 'laiton')[k % 3], 6)
L.rev([(9, 0), (8, 16), (5, 20)], (-270, 322, 90), UZ, 'zinc', 10); L.boite(-299, -298, 160, 340, 110, 200, 'tole')
for y_ in (180, 214, 250, 300): L.cyl((-297, y_, 176), (-290, y_, 176), 1.2, 'fer_noir', 5); L.barreau((-291, y_, 176), (-291, y_+6, 128), 4, 2, 'acier', UX)
L.fin()
plaque_id((-298, 270, 200), (1, 0, 0), [('MANCHES : SECOUER', 4), ('À CHAQUE POSTE', 4)], 56, 18)
L = Lot('Compteur_int')
L.boite(496, 500, 300, 420, 100, 210, 'fer_noir'); L.rev([(16, 0), (17, 5), (15, 7)], (496, 340, 170), (-1, 0, 0), 'laiton', 16); L.rev([(14, -1), (14, 0), (.1, 0)], (488.8, 340, 170), (-1, 0, 0), 'email_blanc', 16, False)
L.barreau((488.8, 340, 170), (488.8, 348, 178), 1.4, .6, 'encre', (-1, 0, 0))
for k in range(5): L.boite(490, 496, 372+k*8, 377+k*8, 150, 166, 'porcelaine'); L.boite(488, 492, 373+k*8, 376+k*8, 154+(k % 2)*5, 160+(k % 2)*5, 'fer_noir')
L.cyl((494, 340, 186), (494, 340, 290), 2, 'bitume', 6); L.cyl((494, 392, 172), (494, 392, 290), 2, 'bitume', 6); L.fin()
for x_, y_, pw in ((-60, 150, 95), (330, 420, 85), (60, 520, 60)): suspension((x_, y_, 281), 52, pw, 6.5, 'atelier'); boite('Tige', (x_, y_, 264), (2.4, 2.4, 74), 'fer_noir')
# cloison et mur pivotant sur la crapaudine
Fc = pan((-168, 540, 0))
pm = baie(-2, 0, 122, 222, 'droit', passe=True, nu=True)
mur(Fc, 264, 290, [pm], 'brique_vernissee', 24, 'brique', arcs=None, linteau='fer', chants='')
mur(pan((-48, 650, 0), (1, 0, 0)), 172, 290, [], 'brique_vernissee', 24, 'brique', arcs=None, chants='g')
L = Lot('Mur_pivot')
L.boite(-229, -112, 542, 560, 1.5, 221, 'brique_vernissee')
for k in range(14):
    z_ = 3+k*15.6
    for i in range(5):
        x_ = -229+i*25-(k % 2)*12
        L.boite(max(x_+1, -229), min(x_+24, -112), 540.4, 543, z_+.7, z_+14.6, 'brique_vernissee' if (k*5+i) % 11 else 'refractaire', '+y')
L.boite(-231, -110, 560, 563, 4, 218, 'fer_noir')
for z_ in (30, 110, 190): L.boite(-229, -118, 563, 566, z_-4, z_+4, 'fer_noir')
L.cyl((-226, 551, -2), (-226, 551, 226), 3.6, 'acier_poli', 8)
O = L.fin()
pm_ = pivot('mur', (-226, 551, 0)); attacher(O, pm_)
cycle('mur', 2.6, lambda t: tourner(pm_, z=78*ease(t)), boucle=False)
L = Lot('Arc_sol')
L.tube([(-226+108*math.cos(a), 551+108*math.sin(a), 1.6) for a in np.linspace(0, 1.3, 14)], .8, 'acier_poli', 4)
L.rev([(8, 0), (7, 3)], (-226, 551, 1), UZ, 'bronze', 10); L.fin()
ancre('interaction', (-126, 530, 118), (0, -1, 0), action='mur')
ancre('porte', (-170, 552, 0), (0, -1, 0), classe='P3', largeur=100, hauteur=222, vers='interieur', etat='battante')
# derrière : le puits de 900, la dérivation, la selle, la balance, les traits de craie
PX, PY = -135., 680.
L = Lot('Puits')
L.rev([(58, 0), (58, 26), (54, 30), (46, 30), (45, 0)], (PX, PY, 0), UZ, 'brique', 20, False); L.rev([(59, 25), (60, 31), (45, 32)], (PX, PY, 0), UZ, 'fonte', 20, False)
L.rev([(45.5, 2), (.1, 2)], (PX, PY, 0), UZ, 'trou', 20, False)
for x_ in np.arange(-30, 31, 12): h_ = math.sqrt(45**2-x_**2); L.boite(PX+x_-1.4, PX+x_+1.4, PY-h_, PY-2, 30, 33, 'fer_noir')
for s in (-1, 1): L.cyl((PX+s*14, PY+30, 4), (PX+s*14, PY+40, 92), 2.2, 'fer_noir', 6)
for z_ in (20, 45, 72): L.cyl((PX-14, PY+32+z_*.085, z_), (PX+14, PY+32+z_*.085, z_), 1.5, 'acier', 5)
L.col(PX-46, PX+46, PY-44, PY+56, 0, 60); L.fin()
L = Lot('Derivation')
L.tube(coudes([(-296, 718, 112), (-90, 718, 112), (-90, 718, 2)], 20), 17.5, 'tole', 10, bouts=True)
for x_ in (-270, -120): L.boite(x_-5, x_+5, 700, 736, 88, 96, 'fer_noir')
L.rev([(20, -18), (21, -16), (21, 16), (20, 18)], (PX, 718, 112), UX, 'fonte', 14)
for x_ in (PX-12, PX+12): L.rev([(22.5, -2), (22.5, 2)], (x_, 718, 112), UX, 'acier', 14, False); L.boulon((x_, 695, 112), AV, 2.8)
L.cyl((PX, 700, 112), (PX, 677.5, 112), 4.5, 'bronze', 8); L.tube([(PX+10*math.cos(t), 678, 112+10*math.sin(t)) for t in np.arange(10)*math.pi/5], 1.8, 'laiton', 5, True); L.cyl((PX-10, 678, 112), (PX+10, 678, 112), 1.2, 'laiton', 5)
L.tube([(PX, 694, 112), (PX-30, 690, 96), (PX-34, 670, 40), (PX-12, 650, 34)], 3.2, 'toile', 6)
L.tube([(PX+4, 700, 100), (PX+10, 696, 40), (PX+18, 700, 2)], .8, 'cuivre', 4)
# balance à ressort pendue à un rivet
bx_ = -252.; L.cyl((bx_, 736, 214), (bx_, 724, 214), 1.6, 'fer_noir', 5); L.tube([(bx_, 724, 214), (bx_, 723, 188)], .7, 'acier', 4)
L.rev([(13, -3), (13, 3), (11, 4)], (bx_, 723, 178), AV, 'laiton_mat', 14); L.rev([(11, 0), (.1, 0)], (bx_, 718.6, 178), AV, 'email_blanc', 14, False); L.barreau((bx_, 718.5, 178), (bx_+7, 718.5, 182), .8, .4, 'encre', AV)
for s in (-1, 1): L.tube([(bx_, 722, 164), (bx_+s*20, 722, 138)], .5, 'acier', 4)
L.boite(bx_-22, bx_+22, 708, 734, 134, 138, 'tole')
# poutre aux quarante traits de craie
L.boite(-300, -60, 722, 736, 236, 268, 'fer_noir')
for k in range(8):
    x_ = -290+k*27
    for i in range(4): L.boite(x_+i*4.4, x_+i*4.4+1.1, 721.2, 722, 243+rng.uniform(-.8, .8), 260+rng.uniform(-1, 1), 'email_blanc', '+y')
    L.barreau((x_-2, 721.4, 247), (x_+16, 721.4, 257), 1.1, .6, 'email_blanc', AV)
L.boite(-72, -70.8, 721.2, 722, 244, 253, 'email_blanc', '+y')
L.fin()
lampe((-200, 620, 240), 25, (1., .55, .2), 3.5, groupe='secours')
L = Lot('Veilleuse'); L.cyl((-286, 640, 222), (-286, 640, 228), 1, 'fer_noir', 5); L.cyl((-291, 640, 226), (-281, 640, 226), .5, 'fer_noir', 4); L.rev([(4, 0), (5, 8), (3, 11)], (-286, 640, 224), UZ, 'verre_ambre', 8); L.rev([(1, 2), (2, 6), (.3, 9)], (-286, 640, 224), UZ, 'lampe', 6); L.boite(-302, -283, 636, 644, 220, 225.5, 'fer_noir'); L.fin()
ancre('interaction', (PX, 672, 112), AV, action='injection_cachee')
# le sol de la soufflerie blanchit sous la carde
L = Lot('Flocons')
for k in range(90):
    x_, y_ = rng.uniform(-290, 480), rng.uniform(50, 520); s = rng.uniform(1, 2.6) if abs(x_-KX) > 90 else rng.uniform(2, 4.5)
    L.rev([(s, 1), (s*.4, 1.4+s*.25)], (x_, y_, 0), UZ, 'laine_laitier', 5)
L.fin()
# la presse à balles : deux colonnes, sommier, vis et volant, plateau sur la balle en cours
L = Lot('Presse')
for x_ in (-262, -166):
    L.boite(x_-7, x_+7, 66, 108, 0, 10, 'fonte', '-z'); L.boite(x_-5, x_+5, 80, 94, 10, 226, 'peinture_rouge')
    L.rivets([(x_, 79.6, z_) for z_ in np.arange(24, 224, 20)], AV, 1.8, 'fer_noir')
L.boite(-272, -156, 74, 100, 212, 236, 'fer_noir'); L.boite(-268, -160, 62, 112, 8, 20, 'fonte')
L.cyl((-214, 87, 96), (-214, 87, 270), 6, 'acier_poli', 10)
for z_ in np.arange(100, 210, 7): L.rev([(6, -1.6), (8.4, 0), (6, 1.6)], (-214, 87, z_), UZ, 'acier', 10, False)
L.rev([(14, -8), (14, 8)], (-214, 87, 238), UZ, 'bronze', 12); L.boite(-256, -172, 64, 110, 88, 100, 'fer_noir')
L.boite(-248, -180, 62, 112, 20, 70, 'laine_laitier')
for x_ in (-232, -196): L.boite(x_-2, x_+2, 61, 113, 19, 71, 'fer_noir')
L.col(-272, -156, 62, 112, 0, 236); L.fin()
L = Lot('Volant_presse')
L.tube([(-214+40*math.cos(t), 87+40*math.sin(t), 262) for t in np.linspace(0, 2*math.pi, 25)[:-1]], 3.6, 'peinture_rouge', 6, True)
for i in range(5): a = i*2*math.pi/5; L.cyl((-214, 87, 262), (-214+39*math.cos(a), 87+39*math.sin(a), 262), 2.4, 'fonte', 6)
L.cyl((-184, 113, 262), (-184, 113, 278), 2.4, 'laiton', 8); L.fin()
# le râtelier de coquilles calorifuges : le produit vendu
L = Lot('Ratelier_coquilles')
for y_ in (438, 572):
    L.boite(466, 498, y_-3, y_+3, 0, 232, 'fer_noir', '-z')
for i, z_ in enumerate((14, 62, 118, 174)):
    L.boite(462, 500, 436, 574, z_-3, z_, 'tole')
    y_ = 448.
    while y_ < 552:
        r = float(rng.uniform(10, 19)); c = V3((0, y_+r, z_+r-.5))
        L.rev([(r*.45, 0), (r, 0), (r, 30), (r*.45, 30)], c+V3((466, 0, 0)), UX, ('laine_laitier', 'toile', 'laine_laitier', 'mailles')[(i+int(y_)) % 4], 12, False)
        L.rev([(r+.5, 6), (r+.5, 10)], c+V3((466, 0, 0)), UX, 'laiton_mat' if i % 2 else 'fer_noir', 12, False)
        y_ += 2*r+2
L.col(462, 500, 436, 574, 0, 232); L.fin()
# les couvertures matelassées pendues au mur nord, piqûres en quinconce
L = Lot('Couvertures_pendues')
L.cyl((-282, 356, 252), (-282, 540, 252), 3, 'acier', 8)
for y_ in (362, 534): L.cyl((-302, y_, 252), (-282, y_, 252), 2.4, 'fer_noir', 6)
for y0_, y1_, bas_, x_, m in ((364, 424, 78, -286, 'toile'), (418, 482, 118, -279, 'laine_laitier'), (474, 532, 58, -287, 'toile')):
    n_ = int((248-bas_)//22)
    for i in range(n_):   # boudins piqués : chaque rang de laine gonfle entre deux coutures
        z_ = 248-22*i-11; L.rev([(3, y0_), (9, y0_+1), (11.5, y0_+6), (11.5, y1_-6), (9, y1_-1), (3, y1_)], (x_, 0, z_), UY, m, 10, False)
    for q in (y0_+14, (y0_+y1_)/2, y1_-14):
        L.boite(x_+10.4, x_+12.4, q-2, q+2, 248-22*n_, 250, 'fer_noir'); L.rivets([(x_+12.6, q, 248-22*i-11) for i in range(n_)], UX, 2.2, 'laiton_mat', True)
    for q in (y0_+8, y1_-8): L.tube([(x_+1, q, 244), (-282, q, 255), (x_-3, q, 244)], 1.3, 'fer_noir', 5)
L.fin()
# matelas roulés sur consoles au-dessus des balles, et la conduite de vapeur du mur du fond
L = Lot('Rouleaux_stock')
for x_ in (112, 250, 390, 486):
    L.boite(x_-3, x_+3, 690, 740, 166, 170, 'fer_noir'); L.barreau((x_, 737, 132), (x_, 694, 167), 4, 4, 'fer_noir')
for x0_, x1_, r, m in ((116, 196, 22, 'toile'), (204, 262, 17, 'laine_laitier'), (270, 372, 24, 'laine_laitier'), (384, 478, 20, 'toile')):
    L.rev([(4, x0_), (r*.6, x0_), (r, x0_+3), (r, x1_-3), (r*.6, x1_), (4, x1_)], (0, 712, 169+r), UX, m, 14, False)
    for q in (x0_+14, x1_-14): L.rev([(r+.6, q-2), (r+.6, q+2)], (0, 712, 169+r), UX, 'fer_noir', 14, False)
L.fin()
L = Lot('Vapeur_int'); P = [(496, 728, 8), (496, 728, 244), (120, 728, 244), (120, 728, 292)]; L.tube(coudes(P, 16), 8, 'toile', 8, bouts=True)
for q in np.arange(140, 490, 44): L.rev([(7.6, -1.6), (9, 0), (7.6, 1.6)], (q, 728, 244), UX, 'laiton_mat', 8, False)
for q in (160, 300, 440): L.boite(q-3, q+3, 728, 738, 241, 247, 'fer_noir')
L.rev([(10, -3), (12, 0), (10, 3)], (496, 728, 130), UZ, 'fonte', 12); L.cyl((496, 728, 130), (496, 712, 130), 2, 'acier', 6); L.tube([(496+11*math.cos(t), 711, 130+11*math.sin(t)) for t in np.linspace(0, 2*math.pi, 13)[:-1]], 1.8, 'peinture_rouge', 5, True); L.cyl((485, 711, 130), (507, 711, 130), 1.2, 'peinture_rouge', 5); L.fin()
# postes, assise, chemin
ancre('poste', (KX, 75, 0), (0, 1, 0), metier='cardeur')
ancre('poste', (165, 240, 0), (-1, 0, 0), metier='cardeur')
ancre('poste', (280, 300, 0), (-1, 0, 0), metier='tenancier')
ancre('assise', (290, 650, 62), (0, -1, 0))
for i, (p_, l_) in enumerate((((420, -70, 0), 'b'), ((420, 90, 0), 'a,c'), ((240, 330, 0), 'b,d,e'), ((-200, 400, 0), 'c,f'), ((180, 560, 0), 'c'), ((-170, 500, 0), 'd,g'), ((-245, 600, 0), 'f'))):
    ancre('chemin', p_, (0, 0, 1), UY, id='sl'+'abcdefg'[i], liens=','.join('sl'+q for q in l_.split(',')))
vapeur((-150, -100, 560), (0, -1, 0), .3, .2, .3, 'chaleur')
vapeur((100, 600, 1105), (0, -1, .2), .5, .3, .4, 'vapeur', .35)

exporter(dict(titre='Soufflerie de laitier', resume='Un ventre de tôle qui fond le laitier en laine, trois hublots, trois manches, et une balle qui dit si la prise est ouverte', fiche='docs/ville/interieurs/soufflerie-de-laitier.md'), taille=(1360, 1600, 1900))
