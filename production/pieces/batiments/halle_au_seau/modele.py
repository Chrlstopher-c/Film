"""La Halle au Seau : trois nefs inégales (ouest en berceau 13 m, centre à pignon 21 m, est en sheds 11 m), 28,8 x 17,4 m, visitable.
Air : lanterneau à lames et deux ventilateurs Ø 180. Eau : huit colonnes creuses et le réservoir de dégivrage. Prix : cinq plateaux, dix fils d'acier vers le pignon est."""
import sys, os, math; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from archi import *; from machines import *; from export import exporter
demarrer('halle_au_seau', 'batiment')
rng = np.random.default_rng(17)
def P(d): return pan(d[0], d[1])
def mur0(*a, **k): k.setdefault('detail', 0); return mur(*a, **k)
def fen(Mx, b, **k): k = {**dict(petits=(3, 4), fond=False, retrait=14, allumee=0., usure=.16, graine=int(rng.integers(0, 999)), detail=0), **k}; return fenetre(Mx, b, **k)

# ================= 1. SOL =================
S = Lot('Sol')
for i in range(12):
    for j in range(7):
        x0 = -1440+i*240; y0 = j*248.6
        S.boite(x0+.6, x0+239.4, y0+.6, y0+248, -10, float(rng.uniform(.05, .4)), 'pave', '-z')
[S.boite(x, x+239.4, -40, .6, -10, .2, 'pave', '-z') for x in range(-1440, 1440, 240)]; S.col(-1440, 1440, -40, 1740, -20, 0)
S.boite(-1440, 1440, 0, 1740, -12, -8, 'beton', '-z')
for x, y in ((-240, 430), (190, 1330), (760, 700), (-880, 830)):
    S.boite(x-55, x+55, y-55, y+55, -1, .9, 'fer_noir', '-z'); S.boite(x-47, x+47, y-47, y+47, .2, 1.5, 'fonte', '-z')
    for k in (-28, 0, 28): S.boite(x-40, x+40, y+k-3, y+k+3, .8, 2.1, 'acier', '-z')
    S.rivets([(x+a*50, y+b*50, 1) for a in (-1, 1) for b in (-1, 1)], (0, 0, 1), 2.4, 'laiton_mat', True)
S.fin()
# seuil de fonte de la porte et rails du rideau
S = Lot('Seuil'); S.boite(-262, 262, -38, 34, -6, 1.2, 'fonte', '-z'); [S.boite(u, u+5, -36, 30, 1, 1.8, 'acier_poli', '-z') for u in (-230, -110, 10, 130, 225)]; S.couture((-258, -34, 1.2), (258, -34, 1.2), 36, 1.6, 'fer_noir', (0, 0, 1)); S.fin()

# ================= 2. COLONNES ET PILES =================
YCOL = (185, 560, 1090, 1650)
for s, h in ((-1, 962), (1, 882)):
    for i, y in enumerate(YCOL):
        colonne((s*440, y, 0), h, 22.5, 'fonte', 2, 40, col=True, n=8)
        L = Lot('Pied'); x = s*440
        L.rev([(34, 0), (36, 4), (30, 9)], (x, y, 0), UZ, 'fonte', 14); [L.boulon((x+a*31, y+a*31, 6), UZ, 2.2, 'acier') for a in (-1, 1)]
        L.rev([(26, 9), (26.5, 13)], (x, y, 0), UZ, 'tole_rouillee', 14, False)
        # dauphin : la colonne creuse rejette l'eau dans la grille
        L.tube([(x-s*18, y, 62), (x-s*40, y, 44), (x-s*52, y, 14)], 7, 'fonte', 8, bouts=True); L.rev([(9, -2), (9, 3)], (x-s*24, y, 56), V3((-s, 0, -.7)), 'fer_noir', 10)
        L.fin()
        G = Lot('Grille_eau'); G.boite(x-s*68-20, x-s*68+20, y-22, y+22, -.8, 1.2, 'fonte', '-z'); [G.boite(x-s*68-16+8*k, x-s*68-12+8*k, y-18, y+18, .4, 1.8, 'trou', '-z') for k in range(5)]; G.fin()
    # caniveau vers le quai
    G = Lot('Caniveau'); G.boite(s*372-9, s*372+9, -30, 1668, -1, .8, 'fonte', '-z'); [G.boite(s*372-6, s*372+6, q, q+3, .2, 1.3, 'trou', '-z') for q in range(-20, 1660, 70)]; G.fin()
# piles de brique pleine (portent le plancher des Presses)
def pile(x, y, h, nom='Pile'):
    L = Lot(nom); L.boite(x-66, x+66, y-66, y+66, 0, 40, 'pierre', '-z'); L.boite(x-60, x+60, y-60, y+60, 40, h-60, ('brique', .35), '-z')
    L.boite(x-61.5, x+61.5, y-61.5, y+61.5, 40, 215, ('brique', .9), '-z-y+y') if False else None
    for z in range(230, int(h)-90, 210):
        L.boite(x-63, x+63, y-63, y+63, z, z+7, 'fer_noir'); L.rivets([(x+u, y-63, z+3.5) for u in (-52, -18, 18, 52)], (0, -1, 0), 2.2, 'fer_noir', True)
        L.rivets([(x+63, y+u, z+3.5) for u in (-52, -18, 18, 52)], (1, 0, 0), 2.2, 'fer_noir', True)
    for k, e in enumerate((3, 8, 14)): L.boite(x-60-e, x+60+e, y-60-e, y+60+e, h-60+k*14, h-46+k*14, 'brique')
    L.boite(x-72, x+72, y-72, y+72, h-18, h, 'pierre'); L.boite(x-40, x+40, y-40, y+40, h, h+14, 'bronze')
    [L.boulon((x+a*30, y+b*30, h+14), UZ, 3, 'acier') for a in (-1, 1) for b in (-1, 1)]
    L.col(x-60, x+60, y-60, y+60, 0, h); L.fin()
pile(440, 60, 1900); pile(1280, 60, 1180); pile(-360, 1680, 2030)
# craie au troisième pilier : ancien niveau du charbon
C = Lot('Craie'); C.boite(1224, 1336, -.8, .4, 40, 41.6, 'email_blanc'); C.boite(1226, 1330, -.8, .4, 199, 200.6, 'porcelaine'); C.fin()
texte('HIVER 93', base3((1280, 0, 47), (1, 0, 0), (0, -1, 0)), 8, 'email_blanc')

def chaine_legere(a, b, nom='Chainette'):
    L = Lot(nom); a, b = V3(a), V3(b); n = max(2, int((b-a).length/7))
    for i in range(n):
        p, q = a.lerp(b, i/n), a.lerp(b, (i+1.25)/n); L.barreau(p, q, 3 if i % 2 else 1.2, 1.2 if i % 2 else 3, 'acier', UY, bouts=False)
    L.fin()
def poutre_legere(a, b, h=36, l=16, pas=110):
    L = Lot('Treillis'); a, b = V3(a), V3(b); d = b-a; n = max(1, int(d.length//pas))
    for z in (0, h-6): L.barreau(a+UZ*(z+3), b+UZ*(z+3), l, 6, 'fer_noir', UZ)
    for i in range(n+1):
        q = a.lerp(b, i/n); L.barreau(q+UZ*3, q+UZ*(h-3), 5, 5, 'fer_noir', UY)
        if i < n: L.barreau(a.lerp(b, i/n)+UZ*(3 if i % 2 else h-3), a.lerp(b, (i+1)/n)+UZ*(h-3 if i % 2 else 3), 4, 4, 'fer_noir', UY)
    L.fin()
# ================= 3. MURS =================
AVc = pan((0, 0, 0), (0, -1, 0))
# --- nef centrale, façade : porte puis verrières cintrées
b_porte = baie(0, 0, 480, 400, 'droit', passe=True, nu=True)
mur0(AVc, 880, 450, [b_porte], 'brique', 36, interieur='brique', arcs=None, linteau=None, chants='')
bc = [baie(-283, 530, 215, 780, 'cintre'), baie(0, 530, 270, 880, 'cintre'), baie(283, 530, 215, 780, 'cintre')]
mur0(AVc, 880, 1000, bc, ('brique', .5), 36, interieur='brique', z=450, arcs='refractaire', chants='', col=False)
for i, b in enumerate(bc): verriere(AVc, b, (46, 58), retrait=14, fond=False, graine=40+i, allumee=0, usure=.2, forts=3, detail=0)
boite_col((0, 18, 900), (880, 36, 900))
for u in (-175, 175): pilastre(AVc, u, 450, 1440, 40, 13, 'brique', 'pierre', base=True, chapiteau=True)
for u in (-420, 420): pilastre(AVc, u, 450, 1440, 34, 11, 'brique', 'pierre')
# entrait de façade : poutre treillis et enseigne
poutre_legere((-440, -12, 448), (440, -12, 448), 52, 16)
enseigne(dec(AVc, y=-24), 0, 462, 'rue_halle', 190, 0)
bandeau(AVc, 880, 1446, 'pierre', 'dents')
# --- bas-côté ouest (façade en retrait de 160)
AVo = pan((-940, 160, 0), (0, -1, 0))
bo = [baie(-345, 105, 180, 200, 'arc'), baie(-85, 105, 190, 200, 'arc'), baie(195, 105, 190, 200, 'arc')]
bh = [baie(-330, 450, 190, 390, 'cintre'), baie(-80, 450, 170, 470, 'cintre'), baie(150, 450, 170, 470, 'cintre'), baie(390, 560, 150, 150, 'rond')]
mur0(AVo, 1000, 1000, bo+bh, ('brique', .6), 36, interieur='brique', arcs='refractaire', chants='')
for b in bo: fen(AVo, b, petits=(4, 3), usure=.25); 
for b in bh[:3]: verriere(AVo, b, (44, 56), retrait=14, fond=False, graine=int(rng.integers(0, 99)), allumee=0, usure=.22, forts=3)
oeil_de_boeuf(AVo, bh[3], graine=3, allumee=0, fond=False)
soubassement(AVo, 1000, 62, 8, 'pierre', [], onglets='g')
volets(AVo, bo[0], .55, 'fonte', 2, cote='d'); volets(AVo, bo[2], .15, 'fonte', 4, cote='g')
pilastre(AVo, -478, 0, 990, 44, 18, 'brique', 'pierre'); pilastre(AVo, -215, 0, 990, 44, 14, 'brique', 'pierre'); pilastre(AVo, 65, 0, 990, 44, 14, 'brique', 'pierre')
bandeau(AVo, 1000, 386, 'pierre', 'larmier'); corniche(AVo, 1000, 955, 26, 40, 'brique')
# --- bas-côté est
AVe = pan((940, 160, 0), (0, -1, 0))
be = [baie(-355, 100, 190, 220, 'arc'), baie(-90, 100, 190, 220, 'arc'), baie(230, 70, 120, 250, 'arc')]
beh = [baie(-310, 430, 210, 300, 'droit'), baie(-20, 430, 210, 300, 'droit'), baie(270, 470, 170, 220, 'arc')]
mur0(AVe, 1000, 920, be+beh, ('brique', .45), 36, interieur='brique', arcs='refractaire', chants='d')
for b in be: fen(AVe, b, petits=(3, 3), usure=.22)
for b in beh[:2]: verriere(AVe, b, (50, 60), retrait=14, fond=False, graine=int(rng.integers(0, 99)), allumee=0, forts=2, usure=.3)
fen(AVe, beh[2], petits=(3, 4), usure=.5)
soubassement(AVe, 1000, 62, 8, 'pierre', [], onglets='d')
volets(AVe, be[1], .1, 'fonte', 6); bandeau(AVe, 1000, 372, 'brique', 'dents'); corniche(AVe, 1000, 880, 30, 40, 'brique', onglets='d')
pilastre(AVe, -220, 0, 878, 40, 14, 'brique', 'pierre'); pilastre(AVe, 110, 0, 878, 40, 14, 'brique', 'pierre'); pilastre(AVe, 478, 0, 878, 40, 18, 'brique', 'pierre')
# --- retours de façade entre la nef et les bas-côtés en retrait
mur0(pan((-440, 108, 0), (-1, 0, 0)), 152, 1000, [], ('brique', .65), 36, interieur='brique', chants='')
mur0(pan((440, 144, 0), (1, 0, 0)), 72, 922, [], ('brique', .65), 30, interieur='brique', chants='')
for x, s_, z1 in ((-440, -1, 990), (440, 1, 910)):
    L = Lot('Retour'); [L.boite(*sorted((x, x+s_*6)), 90, 164, z, z+8, 'fer_noir') for z in (230, 560, z1-20)]; L.boite(*sorted((x, x+s_*5)), 80, 180, 0, 34, 'pierre', '-z'); L.fin()
# --- clairevoie de la nef (au-dessus des bas-côtés)
def clairevoie(x, z0, s):
    d = (s, 0, 0); M = pan((x, 870, 0), d); n = 5; w = 1680/n
    B = [baie(-840+w*(i+.5), z0+60, w-70, 1440-z0-90, 'arc') for i in range(n)]
    mur0(M, 1740, 1446-z0, B, ('brique', .55), 30, interieur='brique', z=z0, arcs='refractaire', chants='', col=False)
    for i, b in enumerate(B):
        if i == 2 and s < 0: rapiecage(M, b['x'], b['z']+40, b['l']-10, b['h']-70, 'tole_rouillee', 5); continue
        fen(M, b, petits=(3, 3), retrait=10, usure=.25)
    boite_col((x-s*15, 870, (z0+1446)/2), (30, 1740, 1446-z0))
    poutre_legere((x-s*14, 0, z0-40), (x-s*14, 1740, z0-40), 40, 20)
clairevoie(-440, 1000, -1); clairevoie(440, 922, 1)
# --- ouest (mitoyen de l'entrepôt) : mur aveugle habillé
Mo = pan((-1440, 950, 0), (-1, 0, 0))
mur0(Mo, 1580, 1000, [], ('brique', .5), 30, interieur='brique', chants='')
for u in (-600, 600): pilastre(dec(Mo, y=0), u, 0, 990, 36, -0.5, 'brique', 'pierre', table=False)
# --- est : pignon à tableau des cours
Me = pan((1440, 950, 0), (1, 0, 0))
b_tab = baie(370, 0, 760, 900, 'droit', passe=True, nu=True)
bes = [baie(-600, 150, 150, 230, 'arc'), baie(-330, 150, 150, 230, 'arc'), baie(-540, 520, 170, 260, 'cintre'), baie(-230, 520, 170, 260, 'cintre')]
mur0(Me, 1580, 920, [b_tab]+bes, ('brique', .5), 36, interieur='brique', arcs='refractaire', chants='g', linteau=None)
for b in bes: fen(Me, b, petits=(3, 4))
soubassement(Me, 1580, 62, 8, 'pierre', [b_tab]); corniche(Me, 1580, 880, 24, 40, 'brique')
pilastre(Me, -765, 0, 878, 40, 8, 'brique', 'pierre')
# encadrement de fonte du tableau
L = Lot('Cadre_tableau', Me)
for u in (-22, 762): L.boite(u-12, u+12, -12, 40, 0, 912, 'fonte', '-z'); [L.boulon((u, -12, z), (0, -1, 0), 2.4, 'acier') for z in range(40, 900, 220)]
L.boite(-40, 785, -14, 40, 900, 940, 'fer_noir'); L.couture((-30, -14, 920), (775, -14, 920), 40, 2.2, 'fer_noir')
L.boite(-30, 770, -44, 6, 940, 946, 'zinc'); [L.barreau((u, 2, 905), (u, -40, 938), 4, 4, 'fonte') for u in (-10, 190, 390, 590, 750)]
L.fin()
boite_col((1422, 160+18, 460), (36, 36, 920))
# --- nord : rue des Cornues
def mur_nord(xc, l, h, B, z=0., col=True, chants=''):
    M = pan((xc, 1740, 0), (0, 1, 0)); mur0(M, l, h, B, ('brique', .55), 36, interieur='brique', z=z, arcs='refractaire', chants=chants, col=col); return M
B = [baie(-260, 420, 150, 300, 'arc'), baie(0, 420, 190, 360, 'cintre'), baie(260, 420, 150, 300, 'arc'), baie(-190, 940, 160, 300, 'cintre'), baie(190, 940, 160, 300, 'cintre')]
Mn = mur_nord(0, 880, 1446, B)
for b in B: fen(Mn, b, petits=(3, 4))
Bm = [baie(330, 400, 120, 220, 'arc')]
Mnw = mur_nord(-940, 1000, 1000, Bm, chants='d')
for b in Bm: fen(Mnw, b, petits=(4, 3))
Bm = [baie(-270, 380, 180, 200, 'arc'), baie(90, 380, 180, 200, 'arc')]
Mne = mur_nord(940, 1000, 920, Bm, chants='g')
for b in Bm: fen(Mne, b, petits=(4, 3))
for M, l, n in ((Mn, 880, 2), (Mnw, 1000, 3), (Mne, 1000, 3)):
    soubassement(M, l, 62, 6, 'pierre', [])
    for i in range(n+1): pilastre(M, -l/2+l*i/n+(20 if i == 0 else -20 if i == n else 0), 0, 880, 36, 9, 'brique', 'pierre', table=False)

# ================= 4. PIGNONS VITRÉS =================
def tympan(y, C, z0, nv=9, col_=False):
    """pignon vitré : contour C [(x, z)] au-dessus de z0, meneaux, traverses, deux faces"""
    L = Lot('Tympan')
    xs = [c[0] for c in C]; zs = [c[1] for c in C]; f = tuple(range(len(C)+2))
    Pt = [(x, y, z) for x, z in [(xs[0], z0)]+C+[(xs[-1], z0)]]
    L.add('vitre_sale', Pt, [f]); L.add('vitre_sale', [(x, y+2, z) for x, _, z in Pt], [f[::-1]])
    haut = lambda u: float(np.interp(u, xs, zs))
    for i, u in enumerate(np.linspace(xs[0], xs[-1], nv)):
        for s in (-4, 6): L.boite(u-2.4, u+2.4, y+s-2, y+s+2, z0, haut(u), 'fer_noir', '-z')
    for w in np.arange(z0+80, max(zs)-20, 90):
        q = [u for u in np.linspace(xs[0], xs[-1], 120) if haut(u) > w]
        if q: [L.boite(q[0], q[-1], y+s-1.6, y+s+1.6, w-1.8, w+1.8, 'fer_noir') for s in (-4, 6)]
    for (x0, z0_), (x1, z1) in zip(C, C[1:]): L.barreau((x0, y+1, z0_), (x1, y+1, z1), 14, 16, 'fonte', UY)
    L.barreau((xs[0], y+1, z0+4), (xs[-1], y+1, z0+4), 14, 14, 'fonte', UY)
    L.fin()
TC = [(-440, 1446), (-220, 1652), (0, 1858), (220, 1652), (440, 1446)]
tympan(18, TC, 1446, 11); tympan(1722, TC, 1446, 9)
def arc_pts(xc, demi, fl, z0, k=10):
    R_ = (demi*demi+fl*fl)/(2*fl); a = math.asin(demi/R_); return [(xc+R_*math.sin(t), z0+fl-R_+R_*math.cos(t)) for t in np.linspace(-a, a, k+1)]
AO = arc_pts(-940, 500, 300, 996)
tympan(178, AO, 996, 11); tympan(1722, AO, 996, 9)

# ================= 5. TOITURES =================
def pente_toit(nom, x0, z0, x1, z1, y0, y1, verres=(), pas=62, col=True):
    """versant de zinc à joints debout entre (x0,z0) bas et (x1,z1) haut, le long de Y"""
    L = Lot(nom); n = int(round((y1-y0)/pas)); w = (y1-y0)/n
    for i in range(n):
        a, b = y0+i*w, y0+(i+1)*w; m = 'vitre_sale' if i in verres else ('tole_rouillee' if rng.random() < .07 else 'zinc')
        V = [(x0, a, z0), (x0, b, z0), (x1, b, z1), (x1, a, z1)]; F = (0, 1, 2, 3) if x1 > x0 else (0, 3, 2, 1); L.add(m, V, [F])
        L.add('tole', [(q[0], q[1], q[2]-5) for q in V], [F[::-1]])
        L.barreau((x0, a, z0+2), (x1, a, z1+2), 4, 5, 'zinc', UZ)
    L.barreau((x0, y1, z0+2), (x1, y1, z1+2), 6, 8, 'zinc', UZ)
    for y in (y0, y1): L.barreau((x0, y, z0-6), (x1, y, z1-6), 9, 16, 'fer_noir', UZ)
    L.fin()
    if col: boite_col(((x0+x1)/2, (y0+y1)/2, max(z0, z1)-20), (abs(x1-x0), y1-y0, 24))
ZE = 1452
zr = lambda x: 1452+(440-abs(x))*(400/440)
for s in (-1, 1):
    pente_toit('Versant_c', s*456, ZE-14, s*152, zr(152), -24, 1754, verres=(4, 5, 14, 22), pas=62)
# chéneaux de la nef, corbeaux et descentes vers les colonnes
for s in (-1, 1):
    L = Lot('Cheneau'); x = s*462; L.boite(x-10, x+10, -20, 1750, ZE-30, ZE-27, 'zinc'); [L.boite(x+u*9-1.5, x+u*9+1.5, -20, 1750, ZE-30, ZE-10, 'zinc') for u in (-1, 1)]
    for y in range(0, 1750, 290): L.barreau((s*440, y, ZE-60), (x+s*8, y, ZE-30), 4, 4, 'fer_noir', UZ)
    L.fin(); depot(x-7, x+7, 100, 900, ZE-27, 3, 'cendre', 4+s)
# fermes apparentes de la nef (entrait à 14,46 m : rien sur le kiosque)
for y in (60, 400, 720, 1040, 1360, 1690): ferme((-436, y, 1446), (436, y, 1446), 392, 'fer_noir', 4)
for x in (-150, 150): poutre_i((x, 0, 1692), (x, 1740, 1692), 22, 12, 'fer_noir')
# --- lanterneau à lames
L = Lot('Lanterneau')
ZL0, ZL1 = 1712, 2000
for s in (-1, 1):
    for y in np.linspace(20, 1720, 11): L.boite(s*152-4, s*152+4, y-4, y+4, ZL0, ZL1, 'fonte', '-z')
    L.boite(s*152-6, s*152+6, 0, 1740, ZL0-6, ZL0+10, 'fonte'); L.boite(s*152-6, s*152+6, 0, 1740, ZL1-8, ZL1+4, 'fonte')
    L.add('zinc', [(s*182, -10, ZL1+2), (s*182, 1750, ZL1+2), (0, 1750, ZL1+62), (0, -10, ZL1+62)], [(0, 1, 2, 3) if s > 0 else (3, 2, 1, 0)])
    L.add('tole', [(s*182, -10, ZL1-3), (s*182, 1750, ZL1-3), (0, 1750, ZL1+57), (0, -10, ZL1+57)], [(3, 2, 1, 0) if s > 0 else (0, 1, 2, 3)])
    for y in np.linspace(-10, 1750, 30): L.barreau((s*182, y, ZL1+3), (0, y, ZL1+63), 3, 3, 'zinc', UZ)
L.cyl((0, -18, ZL1+66), (0, 1758, ZL1+66), 6, 'zinc', 8)
for y in (10, 1730):
    for s in (-1, 1):
        L.boite(s*106-46, s*106+46, y-4, y+4, ZL0, ZL1, 'zinc') if False else None
    for x0, x1 in ((-152, -100), (100, 152)): L.boite(x0, x1, y-3, y+3, ZL0, ZL1, 'zinc')
    L.boite(-100, 100, y-3, y+3, ZL0, 1760, 'zinc')
    L.add('zinc', [(-182, y, ZL1), (182, y, ZL1), (0, y, ZL1+62)], [(0, 1, 2) if y < 900 else (2, 1, 0)])
    L.add('zinc', [(-182, y+2, ZL1), (182, y+2, ZL1), (0, y+2, ZL1+62)], [(2, 1, 0) if y < 900 else (0, 1, 2)])
L.fin()
# lames : trois rangs par côté, chacun sur son axe
LAMES = []
ANG0 = 42.
for s in (-1, 1):
    for i, z in enumerate((1764, 1846, 1928)):
        p = pivot('lames', (s*152, 870, z), None, None); LAMES.append((p, s))
        G = Lot('Lames')
        for j in range(11):
            y0 = 24+j*154.4; a = math.radians(ANG0*(1 if not (s > 0 and i == 1 and j == 6) else .4)); u = V3((s*math.cos(a)*s*s, 0, -math.sin(a)))
            c = V3((s*152, 0, z)); d = V3((s*math.sin(a), 0, -math.cos(a)))*66
            V = [c+V3((0, y0, 0)), c+V3((0, y0+148, 0)), c+d+V3((0, y0+148, 0)), c+d+V3((0, y0, 0))]
            m = 'zinc' if (j*3+i) % 7 else 'fer_blanc'
            G.add(m, [tuple(v) for v in V], [(0, 1, 2, 3)]); G.add(m, [tuple(v+V3((-s*.8, 0, -.8))) for v in V], [(3, 2, 1, 0)])
            G.barreau(tuple(V[3]), tuple(V[2]), 4, 3, 'zinc')
        G.cyl((s*152, 22, z), (s*152, 1720, z), 3, 'fer_noir', 6)
        O = G.fin(p)
# tringle et volant à vis sans fin au pied de la pile nord
L = Lot('Tringle'); L.cyl((-286, 1620, 105), (-286, 1620, 1700), 2.4, 'fer_noir', 6)
for z in (420, 1000, 1550): L.boite(-300, -276, 1614, 1624, z-6, z+6, 'bronze'); L.barreau((-300, 1622, z), (-362, 1622, z), 5, 5, 'fer_noir', UZ)
L.barreau((-286, 1620, 1700), (-156, 1620, 1760), 4, 4, 'fer_noir', UY); L.barreau((-156, 1620, 1760), (-156, 870, 1764), 3, 3, 'fer_noir', UZ)
L.boite(-306, -266, 1592, 1640, 80, 124, 'fonte'); L.cyl((-286, 1598, 102), (-286, 1590, 102), 4, 'acier', 8); L.fin()
volant((-286, 1588, 102), (0, -1, 0), 20, 'peinture_rouge', 5, tige=10)
ancre('interaction', (-286, 1540, 102), (0, 1, 0), action='manoeuvrer_lames')
# --- ventilateurs Ø 180 aux bouts du lanterneau
def vent(y, sens, tours):
    c = V3((0, y, 1878))
    L = Lot('Cadre_vent'); n = V3((0, sens, 0))
    for r_, e in ((94, 6), (100, 3)): L.tube([c+V3((r_*math.cos(t), 0, r_*math.sin(t))) for t in np.arange(24)*math.pi/12], e, 'fonte', 6, True)
    for t in np.arange(4)*math.pi/4: L.barreau(c+n*10+V3((-94*math.cos(t), 0, -94*math.sin(t))), c+n*10+V3((94*math.cos(t), 0, 94*math.sin(t))), 1.6, 1.6, 'fer_noir', UY)
    for r_ in (36, 66): L.tube([c+n*10+V3((r_*math.cos(t), 0, r_*math.sin(t))) for t in np.arange(20)*math.pi/10], 1, 'fer_noir', 4, True)
    L.cyl(tuple(c-n*44), tuple(c-n*18), 24, 'fonte', 12); [L.barreau(tuple(c-n*32), tuple(c-n*32+V3((100*math.cos(t), 0, 100*math.sin(t)))), 6, 6, 'fer_noir', UY) for t in (math.pi/2, math.pi*7/6, math.pi*11/6)]
    L.cyl(tuple(c-n*20), tuple(c+n*4), 3, 'acier', 8); L.fin()
    p = pivot('ventilo', c, None, (0, sens, 0))
    G = Lot('Pales')
    for k in range(6):
        t = k*math.pi/3; u = V3((math.cos(t), 0, math.sin(t))); v = V3((-math.sin(t), 0, math.cos(t))); m = 'fer_blanc' if k == 2 else 'tole'
        V = [c+u*18-v*9+n*5, c+u*86-v*30+n*9, c+u*86+v*24-n*8, c+u*18+v*9-n*5]
        G.add(m, [tuple(q) for q in V], [(0, 1, 2, 3)]); G.add(m, [tuple(q-n*1.2) for q in V], [(3, 2, 1, 0)])
        G.barreau(tuple(V[1]), tuple(V[2]), 3, 2, 'fer_noir', UY); G.rivets([tuple(c+u*30+n*1), tuple(c+u*45+n*1)], n, 2, 'fer_noir', True)
    G.rev([(20, -6), (18, 8), (8, 14)], c, n, 'laiton', 12)
    O = G.fin(); p['libre'] = [1, tours, 0., 0.]; attacher(O, p)
vent(12, -1, 4.0); vent(1728, 1, -4.0)
# cheminements de câble 110 V gainé le long d'une ferme
tuyau('Cable_vent', [(0, 40, 1855), (-30, 62, 1780), (-150, 62, 1716), (-430, 62, 1470), (-428, 30, 1200), (-428, 34, 260)], 2.2, 'bitume', lisse=False)
# --- berceau ouest : arcs, zinc, verre
def berceau():
    PT = arc_pts(-940, 492, 296, 1000, 12)
    L = Lot('Berceau')
    Y = np.linspace(180, 1720, 21)
    for (xa, za), (xb, zb) in zip(PT, PT[1:]):
        for i, (a, b) in enumerate(zip(Y, Y[1:])):
            m = 'vitre_sale' if (i % 6 == 3 and abs((xa+xb)/2+940) < 260) else ('tole_rouillee' if rng.random() < .05 else 'zinc')
            V = [(xa, a, za), (xa, b, za), (xb, b, zb), (xb, a, zb)]; L.add(m, V, [(0, 3, 2, 1)]); L.add('tole' if m != 'vitre_sale' else m, [(q[0], q[1], q[2]-4) for q in V], [(0, 1, 2, 3)])
    for y in np.linspace(180, 1720, 14):
        for (xa, za), (xb, zb) in zip(PT, PT[1:]): L.barreau((xa, y, za+3), (xb, y, zb+3), 3.5, 4, 'zinc', UY)
    L.fin()
    L = Lot('Arcs_ouest')
    for y in (190, 420, 690, 960, 1240, 1500, 1712):
        q = [(x, y, z-12) for x, z in PT]
        for a, b in zip(q, q[1:]): L.barreau(a, b, 8, 12, 'fonte', UY)
        L.barreau((-1436, y, 1000), (-444, y, 1000), 6, 6, 'fer_noir')
        for x, z in PT[2:-2:2]: L.barreau((x, y, 1000), (x, y, z-14), 4, 4, 'fer_noir', UY); L.boite(x-7, x+7, y-6, y+6, 996, 1010, 'fer_noir')
    L.fin(); boite_col((-940, 950, 1180), (1000, 1540, 30))
berceau()
# --- sheds est
def mes_sheds(x0, x1, y0, y1, z, n, h):
    p = (y1-y0)/n; inc = p*.18
    for i in range(n):
        y = y0+i*p; L = Lot('Shed')
        L.boite(x0, x1, y-6, y+8, z-1, z+23, 'brique', '-z'); L.boite(x0-2, x1+2, y-9, y+10, z+22, z+26, 'zinc')
        V = [(x0, y, z+22), (x1, y, z+22), (x1, y+inc, z+h), (x0, y+inc, z+h)]
        L.add('vitre_sale', V, [(0, 1, 2, 3)]); L.add('vitre_sale', [(a, b+2, c) for a, b, c in V], [(3, 2, 1, 0)])
        for k, u in enumerate(np.linspace(x0+3, x1-3, 17)): L.barreau((u, y-1, z+22), (u, y+inc-1, z+h), 6 if k % 4 == 0 else 3, 4, 'fer_noir', UY)
        for t in (.5, .98): L.barreau((x0, y+inc*t-1, z+22+(h-22)*t), (x1, y+inc*t-1, z+22+(h-22)*t), 5, 5, 'fer_noir', UY)
        u0 = x0+(x1-x0)*(2+i*5)/16; L.add('tole_rouillee', [(u0, y-2.4, z+24), (u0+60, y-2.4, z+24), (u0+60, y+inc*.48-2.4, z+22+(h-22)*.48), (u0, y+inc*.48-2.4, z+22+(h-22)*.48)], [(0, 1, 2, 3)])
        yb = y+p; zt = z+h
        for k in range(int(math.ceil((x1-x0)/66))):
            a = x0+k*66; b = min(x1, a+66); V = [(a, y+inc, zt), (b, y+inc, zt), (b, yb, z+2), (a, yb, z+2)]
            L.add('tole_rouillee' if (k*7+i*3) % 11 == 0 else 'zinc', V, [(0, 1, 2, 3)[::-1]]); L.add('tole', [(q[0], q[1], q[2]-4) for q in V], [(0, 1, 2, 3)])
            L.barreau((a, y+inc, zt+2), (a, yb, z+4), 4, 5, 'zinc', UZ)
        L.barreau((x0, y+inc, zt+2), (x1, y+inc, zt+2), 10, 8, 'zinc', UZ)
        for x, sg in ((x0, -1), (x1, 1)):
            T = [(x, y, z), (x, yb, z), (x, y+inc, zt)]; L.add('brique', T, [(0, 1, 2) if sg > 0 else (0, 2, 1)]); L.add('brique', [(q[0]-sg*12, q[1], q[2]) for q in T], [(0, 2, 1) if sg > 0 else (0, 1, 2)])
            L.barreau((x-sg*6, y-4, z+22), (x-sg*6, y+inc, zt+3), 18, 8, 'pierre', UY); L.barreau((x-sg*6, y+inc, zt+3), (x-sg*6, yb, z+6), 18, 8, 'pierre', UZ)
        L.fin()
mes_sheds(446, 1438, 160, 1740, 920, 3, 178)
boite_col((940, 950, 1000), (990, 1580, 30))
for y in (420, 1240):
    poutre_legere((444, y, 922), (1436, y, 922), 30, 12)
# chéneaux bas : entre nef et bas-côtés, et rive des sheds
for s, z in ((-1, 1003), (1, 924)):
    L = Lot('Noue'); x = s*446; L.boite(x-8, x+8, 170, 1730, z, z+3, 'zinc'); [L.boite(x+u*8-1.5, x+u*8+1.5, 170, 1730, z, z+14, 'zinc') for u in (-1, 1)]
    for y in YCOL: L.cyl((x, y, z), (x, y, z-50), 7, 'zinc', 8); L.rev([(8, -2), (12, 6), (13, 9)], (x, y, z-4), UZ, 'fonte', 10)
    L.fin()
# descentes de la nef vers les noues
for s, z in ((-1, 1010), (1, 930)):
    for y in (185, 1090, 1650):
        tuyau('Descente_nef', [(s*462, y, ZE-30), (s*470, y, ZE-90), (s*470, y, z+60), (s*446, y, z+12)], 7, 'zinc', lisse=False)

# ================= 6. RÉSERVOIR, CHEMINÉE, PALAN, GOUTTIÈRES =================
reservoir((-940, 1150, 1252), l=330, r=82, h=110, lacet=90, mat='tole', graine=5, detail=0)
# conduite d'eau tiède : réservoir -> noue ouest et traverse vers l'est
tuyau('Eau_tiede', [(-940, 985, 1365), (-940, 930, 1330), (-520, 930, 1330), (-470, 930, 1090), (-470, 190, 1070), (-452, 186, 1010)], 7, 'cuivre', lisse=False)
tuyau('Eau_tiede_est', [(-520, 930, 1330), (-440, 930, 1480), (0, 930, 1475), (440, 930, 1480), (474, 930, 1150), (452, 930, 940)], 6, 'cuivre', lisse=False)
for q in ((-700, 930, 1330), (-470, 700, 1075), (-470, 400, 1072)): bride(q, (1, 0, 0) if q[0] == -700 else (0, 1, 0), 7)
robinet((-600, 930, 1330), (1, 0, 0), (0, 0, 1), 7, 'laiton'); vapeur((-600, 920, 1340), (0, -1, .5), .5, .2, .6)
# retour de condensats du Capillaire : montée depuis la rue des Cornues
tuyau('Capillaire', [(-700, 1750, 20), (-700, 1750, 1040), (-760, 1700, 1180), (-900, 1310, 1300), (-940, 1310, 1352)], 9, 'cuivre', lisse=False)
for z in (120, 480, 840): boite('Collier_cap', (-700, 1744, z), (30, 26, 8), 'fer_noir')
purge(pan((-700, 1740, 0), (0, 1, 0)), -10, 180, 40, 3, .4)
# --- cheminée de brasero (angle sud-ouest)
def cheminee_brique(x, y, h):
    L = Lot('Cheminee'); L.boite(x-52, x+52, y-52, y+52, 0, 60, 'pierre', '-z'); L.boite(x-44, x+44, y-44, y+44, 60, h-70, ('brique', .8), '-z')
    for z in (480, 1020, 1370, 1640, 1860): L.boite(x-47, x+47, y-47, y+47, z, z+9, 'fer_noir'); L.boulon((x, y-47, z+4.5), (0, -1, 0), 4, 'acier')
    for k, e in enumerate((5, 11, 17)): L.boite(x-44-e, x+44+e, y-44-e, y+44+e, h-70+k*13, h-57+k*13, 'refractaire')
    L.boite(x-54, x+54, y-54, y+54, h-31, h-20, 'pierre')
    for u in (-22, 22): L.rev([(17, h-20), (14, h+22), (19, h+26), (19, h+36)], (x+u, y, 0), UZ, 'fonte', 10, False); L.rev([(15, h+20), (.1, h+20)], (x+u, y, 0), UZ, 'trou', 10, False)
    L.col(x-44, x+44, y-44, y+44, 0, h); L.fin()
cheminee_brique(-1388, 540, 2060)
vapeur((-1366, 540, 2105), (0, .15, 1), 1.6, .5, 1.0, 'fumee', 0)
vapeur((-1410, 540, 2105), (0, .1, 1), .6, .35, .8, 'suie')
# mitre à girouette
L = Lot('Girouette'); L.cyl((-1388, 540, 2036), (-1388, 540, 2150), 1.6, 'fer_noir', 6); L.add('tole', [(-1388, 540, 2150), (-1340, 540, 2142), (-1340, 540, 2118), (-1388, 540, 2126)], [(0, 1, 2, 3)]); L.add('tole', [(-1388, 541, 2150), (-1340, 541, 2142), (-1340, 541, 2118), (-1388, 541, 2126)], [(3, 2, 1, 0)]); L.fin()
# hotte et brasero contre le mur ouest, conduit dans la cheminée
L = Lot('Hotte'); L.add('tole', [(-1440+88, 480, 225), (-1440+88, 600, 225), (-1440+60, 576, 300), (-1440+60, 504, 300)], [(0, 1, 2, 3)]); L.add('tole', [(-1440+10, 480, 225), (-1440+88, 480, 225), (-1440+60, 504, 300), (-1440+10, 504, 300)], [(0, 1, 2, 3)]); L.add('tole', [(-1440+88, 600, 225), (-1440+10, 600, 225), (-1440+10, 576, 300), (-1440+60, 576, 300)], [(0, 1, 2, 3)])
L.cyl((-1412, 540, 300), (-1412, 540, 480), 16, 'tole', 10); L.fin()
# --- palan du pignon sud
palan(AVc, -150, 1420, sail=80, charge=240)
L = Lot('Trappe_palan'); L.boite(-212, -90, -8, 6, 1280, 1420, 'peinture_verte'); [L.boite(u-2, u+2, -12, -6, 1284, 1416, 'fer_noir') for u in (-180, -122)]; L.boite(-216, -86, -14, 8, 1272, 1282, 'pierre'); L.rivets([(u, -13, z) for u in (-180, -122) for z in (1300, 1350, 1400)], (0, -1, 0), 2.4, 'laiton_mat', True); L.fin()
# le matricule du donneur de poulie
plaque_id((-150, -36, 1430), (0, -1, 0), [('0372-14', 8)], 50, 14)
# gouttières des rives ouest et est, glaçons, descentes extérieures
gouttiere(pan((-940, 140, 0), (0, -1, 0)), 1000, 992, 14, 'cuivre', graine=3, glacons=True)
descente(AVo, -452, 0, 985, 6.5, 'zinc', graine=2); descente(AVe, 455, 0, 870, 6.5, 'zinc', graine=8)

# ================= 7. PORTE : RIDEAU DE MAILLONS ET CONTREPOIDS =================
L = Lot('Coffre_rideau'); L.boite(-262, 262, -30, 4, 402, 440, 'tole', '+y'); L.boite(-262, 262, -34, -30, 398, 404, 'fer_noir'); L.couture((-255, -31, 410), (255, -31, 410), 28, 1.8, 'fer_noir'); L.couture((-255, -31, 434), (255, -31, 434), 28, 1.8, 'fer_noir')
for s in (-1, 1): L.boite(s*266-6, s*266+6, -36, 4, 396, 446, 'fonte'); L.rev([(10, -4), (10, 4)], (s*270, -16, 420), (s, 0, 0), 'bronze', 10); L.rev([(15, -2), (15, 2)], (s*258, -16, 420), (1, 0, 0), 'acier', 12)
L.cyl((-258, -16, 420), (258, -16, 420), 9, 'acier', 10); L.fin()
# rails de guidage
L = Lot('Guides');
for s in (-1, 1): L.boite(s*246-5, s*246+5, -22, 4, 0, 402, 'fer_noir', '-z'); L.couture((s*246, -22, 30), (s*246, -22, 390), 40, 1.6, 'fer_noir'); L.boite(s*247-10, s*247+10, -30, 6, 0, 46, 'fonte', '-z'); L.col(s*246-8, s*246+8, -24, 4, 0, 400)
L.fin()
RID = []
for k in range(10):
    p = pivot('rideau', (0, -10, 405), None, None); RID.append(p)
    G = Lot('Maille'); y = -12-(k % 3)*2.2
    for z in (403, 425):
        G.cyl((-240, y, z), (240, y, z), 1.3, 'acier', 4, False)
    for j in range(16):
        u = -238+j*31+(15 if k % 2 else 0)
        if u > 236: continue
        for h_ in (0, 22):
            a = u+(15 if h_ else 0)
            if a > 238: continue
            m = 'acier_poli' if (k in (7, 8) and abs(u) < 80) else ('tole_rouillee' if rng.random() < .03 else 'acier')
            G.boite(a-2.6, a-.9, y-1.6, y+1.6, 402+h_, 402+h_+22, m, '-z+z'); G.boite(a+.9, a+2.6, y-1.6, y+1.6, 402+h_, 402+h_+22, m, '-z+z')
    if k == 9:
        G.boite(-240, 240, y-5, y+5, 396, 405, 'fer_noir'); [G.boite(u-6, u+6, y-8, y+3, 392, 400, 'laiton_mat') for u in (-150, 0, 150)]
    G.fin(p)
# contrepoids dans sa gaine à gauche de la porte
L = Lot('Gaine_cp'); L.boite(-330, -322, -34, 4, 0, 470, 'tole', '-z'); L.boite(-270, -262, -34, 4, 0, 470, 'tole', '-z'); L.boite(-330, -262, 0, 4, 0, 470, 'tole_rouillee', '-z'); L.boite(-334, -258, -38, 6, 470, 486, 'fonte')
for z in range(30, 470, 62): L.boite(-330, -262, -37, -34, z, z+4, 'fer_noir'); L.rivets([(-326, -37, z+2), (-266, -37, z+2)], (0, -1, 0), 2, 'fer_noir', True)
L.col(-330, -262, -34, 4, 0, 400); L.rev([(12, -3), (12, 3)], (-296, -30, 452), (0, 1, 0), 'bronze', 14); L.fin()
CP = pivot('contrepoids', (-296, -18, 60), None, None)
G = Lot('Contrepoids')
for k in range(5): G.boite(-320, -272, -28, -8, 40+k*26, 62+k*26, 'fonte' if k != 3 else 'tole_rouillee'); G.boulon((-296, -28, 51+k*26), (0, -1, 0), 2.4, 'acier')
G.boite(-299, -293, -31, -16, 160, 188, 'fer_noir'); G.fin(CP)
# le bas (lame 9) descend jusqu'au seuil, chaque lame s'arrête à sa place
def pose_rideau(t):
    a = lisse01(0, 1, t)
    for k, p in enumerate(RID):
        drop = min(a*396, k*44.)
        placer(p, dz=-drop)
    placer(CP, dz=a*250)
cycle('ferme', 30, pose_rideau, boucle=False)
def pose_lames(t):
    a = lisse01(0, 1, t)*75
    for p, s in LAMES: tourner(p, y=-s*(a-ANG0))
cycle('lames', 12, pose_lames, boucle=False)
def pose_repos(t):
    for i, (p, s) in enumerate(LAMES): tourner(p, y=-s*2.2*math.sin(2*math.pi*(t*1+i*.17))*(1 if i % 3 == 0 else .4))
cycle('repos', 4, pose_repos)
# chaîne du rideau, manivelle, poignée polie
L = Lot('Manivelle'); c = V3((322, -30, 108)); L.boite(300, 344, -22, 2, 86, 130, 'fonte'); L.cyl((322, -22, 108), (322, -34, 108), 3, 'acier', 8)
L.tube([c+V3((17*math.cos(t), -4, 17*math.sin(t))) for t in np.arange(16)*math.pi/8], 2, 'fonte', 6, True)
for t in (.4, 2.0, 3.6, 5.2): L.barreau(tuple(c+V3((0, -4, 0))), tuple(c+V3((16*math.cos(t), -4, 16*math.sin(t)))), 2, 2, 'fonte', UY)
L.cyl((334, -34, 120), (334, -46, 120), 2.6, 'laiton', 8); L.boite(315, 329, -36, -22, 126, 130, 'bronze'); L.fin()
chaine_legere((312, -20, 122), (312, -20, 420))
ancre('interaction', (322, -52, 108), (0, 1, 0), action='treuil_rideau')
chaine_legere((-296, -30, 185), (-296, -30, 455)); chaine_legere((-296, -30, 455), (-266, -20, 440))

# ================= 8. AUVENTS =================
def auvent_bas(x0, x1, nom, piles_x):
    L = Lot(nom); n = int((x1-x0)//46); w = (x1-x0)/n
    for i in range(n):
        a, b = x0+i*w, x0+(i+1)*w; z1 = 372; z0 = 322-(5 if i % 7 == 3 else 0); y0 = -18-(10 if i % 5 == 2 else 0); m = ['zinc', 'zinc', 'tole_rouillee', 'zinc', 'tole', 'zinc'][(i*5+2) % 6]
        for k in range(3):
            u0, u1 = a+w*k/3, a+w*(k+1)/3; e = (0, 3.4, 0)[k]; e2 = (3.4, 0, 0)[k]
            V = [(u0, y0, z0+e), (u1, y0, z0+e2), (u1, 156, z1+e2), (u0, 156, z1+e)]; L.add(m, V, [(0, 1, 2, 3)]); L.add('tole', [(q[0], q[1], q[2]-1.4) for q in V], [(3, 2, 1, 0)])
        L.barreau((a, y0-1, z0-2), (b, y0-1, z0-2), 3, 5, 'fer_noir')
    L.boite(x0, x1, -10, -4, 312, 324, 'fer_noir'); L.boite(x0, x1, 148, 162, 362, 380, 'fonte'); L.couture((x0+4, 148, 371), (x1-4, 148, 371), 44, 1.6, 'fer_noir')
    L.fin()
    for u in piles_x:
        L = Lot('Console_auvent'); L.barreau((u, 160, 252), (u, -8, 316), 6, 10, 'fonte', UX); L.barreau((u, 160, 318), (u, -8, 318), 6, 8, 'fonte', UZ); L.barreau((u, 156, 210), (u, 156, 372), 7, 8, 'fonte', UY)
        L.tube([(u, 150-70*math.sin(t), 255+46*(1-math.cos(t))) for t in np.linspace(0, 1.4, 8)], 2.2, 'fonte', 5); L.fin()
auvent_bas(-1436, -452, 'Auvent_o', (-1400, -1150, -880, -620, -470))
auvent_bas(452, 1420, 'Auvent_e', (480, 750, 1020, 1380))
depot(-1400, -520, 40, 150, 358, 5, 'cendre', 11)

# ================= 9. PLATEAUX DE PESÉE ET FILS DU TABLEAU =================
PL = (-1180, -760, -80, 330, 880)
MARQ = ('BRAISE', 'GRILLE', 'HUILE', 'GRÉSIL', 'PIÈCE')
L = Lot('Lisse_nord'); L.boite(-1436, 1436, 1686, 1700, 732, 746, 'fer_noir')
for u in range(-1360, 1400, 270): L.barreau((u, 1698, 700), (u, 1704, 700), 6, 4, 'fer_noir'); L.barreau((u, 1704, 640), (u, 1688, 734), 5, 5, 'fer_noir')
L.fin()
FILS = []; FLEAUX = []
for i, x in enumerate(PL):
    L = Lot('Plateau'); y0, y1 = 1530, 1660
    L.boite(x-90, x+90, y0, y1, 0, 5, 'fonte', '-z'); L.boite(x-80, x+80, y0+8, y1-8, 5, 8, 'plaque_sol', '-z')
    L.couture((x-86, y0+4, 5), (x+86, y0+4, 5), 20, 1.8, 'fer_noir', (0, 0, 1)); L.couture((x-86, y1-4, 5), (x+86, y1-4, 5), 20, 1.8, 'fer_noir', (0, 0, 1))
    for s in (-1, 1):
        u = x+s*100; L.boite(u-4, u+4, 1668, 1676, 0, 262, 'fer_noir', '-z'); L.boite(u-10, u+10, 1662, 1682, 0, 6, 'fonte', '-z'); L.barreau((u, 1672, 240), (u-s*40, 1672, 260), 4, 4, 'fonte', UY)
        for zz in (38, 100, 162):
            L.boite(*sorted((x+s*12, x+s*98)), 1628, 1670, zz, zz+4, 'tole')
            for j in range(2):
                c = x+s*(32+j*38)
                if rng.random() < .75: L.boite(c-16, c+16, 1632, 1658, zz+4, zz+4+float(rng.uniform(22, 44)), 'tole_rouillee' if rng.random() < .4 else 'fer_blanc'); L.boite(c-8, c+8, 1630, 1632, zz+12, zz+22, 'email_blanc')
    L.boite(x-104, x+104, 1668, 1678, 240, 282, 'fonte')
    L.col(x-90, x+90, y0, y1, 0, 8); L.col(x-104, x+104, 1626, 1680, 0, 200)
    L.fin()
    for k, s in enumerate((-1, 1)):
        u = x+s*46
        F = pivot('fleau', (u, 1640, 225), None, (0, 1, 0))
        G = Lot('Fleau'); G.barreau((u-30, 1640, 225), (u+30, 1640, 225), 3.6, 5, 'laiton', UZ); G.rev([(4, -3), (4, 3)], (u, 1640, 225), (0, 1, 0), 'bronze', 10)
        for q in (-28, 28): G.cyl((u+q, 1640, 224), (u+q, 1640, 192.5), .5, 'acier', 4, False); G.rev([(.1, 0), (9, 0), (12, 3), (12.6, 5)], (u+q, 1640, 192), UZ, 'cuivre', 10, False)
        G.barreau((u, 1640, 225), (u, 1640, 252), 1.6, 1.6, 'acier', UX); O = G.fin()
        attacher(O, F); FLEAUX.append(F)
        L = Lot('Support_fleau'); L.barreau((u, 1648, 225), (u, 1670, 225), 4, 6, 'fer_noir'); L.cyl((u, 1636, 224), (u, 1650, 224), 2, 'acier', 8); L.fin()
        FILS.append((u, i, k))
    E_ = Lot('Ecriteau'); E_.boite(x-48, x+48, 1666, 1668.4, 241, 281, 'email_blanc'); E_.rivets([(x+a, 1666, 261) for a in (-42, 42)], (0, -1, 0), 2, 'fer_noir', True); E_.fin()
    texte(MARQ[i], base3((x, 1666, 261), (1, 0, 0), (0, -1, 0)), 14, 'encre')
# fils d'acier : du fléau à la poulie haute, puis vers le pignon est
W = Lot('Fils'); POU = Lot('Poulies')
for n_, (u, i, k) in enumerate(FILS):
    zf = 700+n_*9.6; yf = 1676-n_*3.6
    W.tube([(u, 1640, 250), (u, yf, zf-6), (u+6, yf, zf)], .55, 'acier', 4)
    W.tube([(u+6, yf, zf), (1378-n_*2.4, yf, zf)], .55, 'acier', 4)
    ye = 1000+n_*66
    W.tube([(1378-n_*2.4, yf, zf), (1378-n_*2.4, ye+6, zf)], .55, 'acier', 4)
    W.tube([(1378-n_*2.4, ye+6, zf), (1378-n_*2.4, ye, zf-7), (1378-n_*2.4, ye, 884)], .55, 'acier', 4) if zf > 890 else W.tube([(1378-n_*2.4, ye+6, zf), (1378-n_*2.4, ye, zf+7), (1378-n_*2.4, ye, 884)], .55, 'acier', 4)
    for q, ax in (((u+6, yf, zf-6), (0, 1, 0)), ((1378-n_*2.4, yf-6, zf), (0, 0, 1)), ((1378-n_*2.4, ye+6, zf+6), (1, 0, 0))): POU.rev([(6, -1.4), (4, 0), (6, 1.4)], q, ax, 'bronze', 10)
    POU.barreau((u+6, yf, zf-6), (u+6, 1694, zf-6), 1.6, 3, 'fer_noir'); POU.barreau((u+6, 1692, zf-6), (u+6, 1692, 736), 3, 2, 'fer_noir', UY)
    POU.barreau((1378-n_*2.4, ye+6, zf+6), (1404, ye+6, zf+6), 1.6, 2.4, 'fer_noir')
# renvois sur le pignon est
POU.boite(1398, 1406, 960, 1720, 890, 900, 'fer_noir'); POU.boite(1398, 1406, 1700, 1712, 700, 900, 'fer_noir'); POU.boite(1398, 1406, 1590, 1600, 686, 800, 'fer_noir')
for y in (990, 1200, 1420, 1640): POU.barreau((1404, y, 860), (1404, y, 900), 8, 6, 'fer_noir', UY); POU.barreau((1404, y, 870), (1442, y, 905), 5, 5, 'fer_noir', UY)
W.fin(); POU.fin()

# ================= 10. CE QU'ON TOUCHE =================
# ================= 9 bis. LA ROMAINE : la grande balance au seau, sur le pignon =================
RZ, RY, SY = 1622., -52., 40.
L = Lot('Chevalet')
for s_ in (-1, 1):
    L.boite(s_*62-9, s_*62+9, -8, 16, 1446, RZ+26, 'fonte'); L.barreau((s_*62, -6, RZ-10), (s_*14, RY+22, RZ), 16, 20, 'fonte', UZ); L.barreau((s_*62, -6, 1470), (s_*14, RY+22, RZ-14), 10, 12, 'fonte', UX)
    L.rivets([(s_*62, -9, z) for z in (1465, 1540, RZ+10)], (0, -1, 0), 3.4, 'acier', True)
L.boite(-76, 76, -10, 10, RZ+16, RZ+34, 'fer_noir'); L.barreau((0, 0, RZ+30), (0, 0, 1744), 14, 10, 'fonte', UY); L.barreau((0, -13, 1742), (0, 18, 1742), 16, 16, 'fonte', UZ); L.cyl((0, 0, RZ), (0, RY-24, RZ), 11, 'acier', 10); L.rev([(22, -5), (16, 6)], (0, RY-24, RZ), (0, -1, 0), 'laiton', 12)
L.fin()
# grand cadran de pesée : émail, graduations de fer, lunette de laiton
L = Lot('Cadran_pesee'); c = V3((0, -13, 1742))
L.rev([(80, -12), (80, 8), (74, 11), (68, 7)], c, (0, -1, 0), 'laiton', 24, False); L.rev([(70, 3), (.1, 3)], c, (0, -1, 0), 'email_blanc', 24, False); L.rev([(79, -12), (.1, -12)], c, (0, -1, 0), 'fer_noir', 24, False)
for k in range(11):
    a = math.radians(225-27*k); u = V3((math.cos(a), 0, math.sin(a))); q = c+V3((0, -4, 0))
    L.barreau(q+u*(50 if k % 5 == 0 else 58), q+u*69, 5 if k % 5 == 0 else 2.6, 3, 'peinture_rouge' if k > 8 else 'encre', (0, 1, 0))
L.barreau(c+V3((0, -6, 0)), c+V3((34, -6, 40)), 5, 3, 'fer_noir', (0, 1, 0)); L.rev([(9, -10), (7, 8)], c, (0, -1, 0), 'bronze', 10); L.fin()
BF = pivot('romaine', (0, RY, RZ), None, None)
G = Lot('Romaine'); XG, XD = -690., 380.
G.barreau((XG, RY, RZ+16), (0, RY, RZ+34), 22, 14, 'fer_noir', UZ); G.barreau((0, RY, RZ+34), (XD, RY, RZ+14), 22, 14, 'fer_noir', UZ)
G.barreau((XG, RY, RZ-12), (0, RY, RZ-30), 22, 14, 'fer_noir', UZ); G.barreau((0, RY, RZ-30), (XD, RY, RZ-12), 22, 14, 'fer_noir', UZ)
Q = [XG, -500, -375, -250, -125, 0, 125, 250, XD]
for i, x in enumerate(Q):
    h_ = 34-18*(x/XG if x < 0 else x/XD)
    G.barreau((x, RY, RZ-h_), (x, RY, RZ+h_), 13, 10, 'fonte', UY)
    if i < len(Q)-1: x1 = Q[i+1]; h1 = 34-18*(x1/XG if x1 < 0 else x1/XD); G.barreau((x, RY, RZ+(h_ if i % 2 else -h_)), (x1, RY, RZ+(-h1 if i % 2 else h1)), 8, 7, 'fonte', UY)
G.boite(XG+30, -40, RY-10, RY-6, RZ-12, RZ+12, 'laiton')
for k in range(22): x = XG+40+k*27.5; G.boite(x-1.6, x+1.6, RY-11.5, RY-10, RZ-(12 if k % 5 == 0 else 4), RZ+12, 'encre')
G.boite(30, XD-20, RY-10, RY-6, RZ-6, RZ+8, 'laiton')
G.boite(-420, -366, RY-20, RY+14, RZ-62, RZ+62, 'laiton'); G.rev([(10, -3), (8, 5)], (-393, RY-22, RZ), (0, -1, 0), 'acier', 10)
G.barreau((0, RY-7, RZ+20), (0, RY-7, RZ+150), 5, 3, 'peinture_rouge', UY); G.rev([(20, -8), (20, 8)], (0, RY, RZ), (0, 1, 0), 'bronze', 14)
for x in (XG, XD): G.cyl((x, RY-16, RZ), (x, RY+16, RZ), 8, 'bronze', 10)
# contrepoids du bras court : galettes de fonte sur tige
G.cyl((XD, RY, RZ), (XD, RY, RZ-318), 4.5, 'acier', 8)
for k in range(8): z = RZ-130-k*26; G.rev([(4, 0), (36-k % 2*3, 2), (36-k % 2*3, 22), (4, 24)], (XD, RY, z), UZ, 'fonte' if k != 2 else 'tole_rouillee', 14, False)
G.cyl((XG, RY, RZ), (XG, SY+14, RZ), 7, 'bronze', 10)
G.fin(BF)
SP = pivot('seau_geant', (XG, SY, RZ), BF, None)
G = Lot('Seau_geant'); cz = 1170.
G.rev([(90, 0), (96, 5), (122, 214), (130, 216), (130, 232), (114, 232)], (XG, SY, cz), UZ, 'peinture_rouge', 20, False); G.rev([(117, 234), (86, 14), (.1, 14)], (XG, SY, cz), UZ, 'tole_rouillee', 20, False); G.rev([(.1, 1), (90, 0)], (XG, SY, cz), UZ, 'fer_noir', 20, False)
for h_ in (30, 120, 196): r_ = 93+h_*.135; G.rev([(r_, h_), (r_+6, h_+3), (r_+8, h_+17), (r_+3, h_+20)], (XG, SY, cz), UZ, 'fer_noir', 20, False)
G.rivets([(XG+128*math.sin(t), SY-128*math.cos(t), cz+224) for t in np.arange(-6, 7)*.24], (0, -1, 0), 3.6, 'laiton_mat', True)
G.rev([(117, 205), (80, 246), (30, 278), (.1, 284)], (XG, SY, cz), UZ, 'charbon', 10, False)
for s_ in (-1, 1): G.rev([(17, -6), (12, 6)], (XG+s_*126, SY, cz+222), (s_, 0, 0), 'bronze', 10)
G.tube([(XG+128*math.cos(t), SY, cz+222+128*math.sin(t)) for t in np.linspace(0, math.pi, 14)], 7, 'acier', 6)
G.tube([(XG+11*math.cos(t), SY, cz+361+11*math.sin(t)) for t in np.arange(8)*math.pi/4], 3.6, 'acier', 5, True)
n_ = 6
for k in range(n_): z = cz+368+(RZ-8-cz-368)*(k+.5)/n_; G.barreau((XG, SY, z-9), (XG, SY, z+9), 14 if k % 2 else 4, 4 if k % 2 else 14, 'acier', UY, bouts=False)
G.fin(SP)
# vérin à vapeur du rappel et sa conduite : arrivée par le bas, purge à l'air libre
L = Lot('Verin_romaine'); L.cyl((230, RY, 1452), (230, RY, 1548), 17, 'cuivre', 12); [L.rev([(21, 0), (21, 8)], (230, RY, z), UZ, 'fer_noir', 12) for z in (1448, 1540)]
L.barreau((230, -6, 1462), (230, RY+12, 1462), 14, 12, 'fonte', UZ); L.barreau((230, -6, 1530), (230, RY+12, 1530), 8, 8, 'fonte', UZ); L.boite(212, 248, -12, 6, 1446, 1540, 'fonte'); L.fin()
G = Lot('Tige_romaine'); G.cyl((230, RY, 1500), (230, RY, RZ-4), 5, 'acier_poli', 8); G.rev([(10, -10), (10, 10)], (230, RY, RZ-18), (0, 1, 0), 'bronze', 10); G.fin(BF)
tuyau('Vapeur_romaine', [(230, RY, 1456), (262, RY+10, 1430), (262, -22, 1400), (262, -22, 452), (262, 6, 436)], 7, 'cuivre', lisse=False)
for z in (640, 1000, 1330): boite('Collier_rom', (262, -12, z), (22, 26, 8), 'fer_noir')
robinet((262, -30, 560), (0, 0, 1), (0, -1, 0), 7, 'laiton')
vapeur((250, RY-16, 1556), (.2, -1, .4), .4, .2, .5)

# ================= 9 ter. SOUTE À CHARBON : noria et deux trémies sur le mur ouest =================
MW = pan((-1410, 950, 0), (1, 0, 0))
noria(MW, 0, 0, 800, sail=58, pas=130, l=70, detail=0)
def tremie(y):
    L = Lot('Tremie'); x0 = -1412
    H = [(x0, y-130, 600), (x0+165, y-130, 600), (x0+165, y+130, 600), (x0, y+130, 600)]; B_ = [(x0, y-32, 300), (x0+74, y-32, 300), (x0+74, y+32, 300), (x0, y+32, 300)]; M_ = [(a[0], a[1], 500) for a in H]
    for i in range(4):
        j = (i+1) % 4
        L.add('tole', [H[i], H[j], M_[j], M_[i]], [(3, 2, 1, 0)]); L.add('tole_rouillee', [M_[i], M_[j], B_[j], B_[i]], [(3, 2, 1, 0)])
        L.barreau(H[i], H[j], 8, 10, 'fer_noir', UZ); L.barreau(M_[i], M_[j], 5, 6, 'fer_noir', UZ); L.barreau(M_[i], B_[i], 5, 5, 'fer_noir', UX); L.barreau(H[i], M_[i], 6, 6, 'fer_noir', UX)
    L.add('charbon', [(x0, y-130, 590), (x0+166, y-130, 590), (x0+166, y+130, 590), (x0, y+130, 590), (x0+70, y, 636)], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)])
    L.rivets([(x0+166, y+u, 592) for u in range(-112, 113, 32)], (1, 0, 0), 2.8, 'laiton_mat', True)
    for u in (-118, 118): L.boite(x0+142, x0+156, y+u-7, y+u+7, 0, 500, 'fonte', '-z'); L.boite(x0+134, x0+164, y+u-15, y+u+15, 0, 7, 'fer_noir', '-z'); L.barreau((x0+2, y+u, 440), (x0+148, y+u, 498), 6, 8, 'fonte', UZ); L.col(x0+142, x0+156, y+u-7, y+u+7, 0, 500)
    L.boite(x0+2, x0+88, y-40, y+40, 268, 302, 'fonte'); L.boite(x0+70, x0+119, y-4, y+4, 280, 288, 'acier'); L.rev([(15, -3), (15, 3)], (x0+118, y, 284), (1, 0, 0), 'peinture_rouge', 10)
    L.barreau((x0+50, y, 270), (x0+112, y, 178), 34, 4, 'tole', UZ)
    for u in (-18, 18): L.barreau((x0+50, y+u, 280), (x0+112, y+u, 188), 3, 14, 'tole_rouillee', UZ)
    L.boite(x0+158, x0+168.4, y-47, y+47, 541, 579, 'fer_noir'); L.fin()
for y in (740, 1160):
    tremie(y)
    s_ = 1 if y > 950 else -1
    L = Lot('Goulotte'); a_, b_ = (-1352, 950+s_*30, 724), (-1352, y-s_*90, 604)
    L.barreau(a_, b_, 36, 4, 'tole', UZ); [L.barreau((a_[0]+u, a_[1], a_[2]+9), (b_[0]+u, b_[1], b_[2]+9), 3, 18, 'tole_rouillee', UZ) for u in (-18, 18)]; L.barreau((-1410, y-s_*90, 640), (-1370, y-s_*90, 610), 5, 5, 'fer_noir', UZ); L.fin()
plaque_id((-1244.4, 740, 560), (1, 0, 0), [('BRAISE', 14), ('AU SEAU RAS', 8)], 90, 36)
plaque_id((-1244.4, 1160, 560), (1, 0, 0), [('GRÉSIL', 14), ('AU SEAU RAS', 8)], 90, 36)

# rue des Cornues : le bureau des pesées en encorbellement, et de quoi toucher à hauteur d'oeil
L = Lot('Livraison', Mnw)
for u in (-296, 36): L.boite(u-11, u+11, -14, 2, 0, 640, 'fonte', '+y-z'); L.rivets([(u, -14, z) for z in range(40, 640, 100)], (0, -1, 0), 3, 'acier', True)
L.boite(-312, 52, -16, 2, 330, 356, 'fer_noir', '+y'); L.boite(-285, 25, -8, 2, 90, 330, 'tole_rouillee', '+y')
for z in range(120, 330, 52): L.boite(-285, 25, -10.5, -8, z, z+7, 'fer_noir', '+y')
L.boite(-285, 25, -17, 2, 62, 90, 'zinc', '+y')
# l'emblème : un seau de laiton, anse et cerclages, au-dessus de la trappe
L.prisme([(-62, 0), (62, 0), (92, 150), (-92, 150)], 7, 'peinture_rouge', base3((-130, -4, 420), (1, 0, 0), (0, -1, 0)), True)
for z, w in ((428, 68), (480, 80), (552, 92)): L.boite(-130-w, -130+w, -12, -7, z, z+11, 'laiton_mat')
L.tube([(-130-86*math.cos(t), -9, 566+70*math.sin(t)) for t in np.linspace(0, math.pi, 12)], 4.5, 'laiton_mat', 6)
L.fin()
boite_livrets(Mn, 160, 125, 5); purge(Mn, -350, 240, 40, 2, .4); affiche(Mne, -340, 165, 'cons_huile_tole', 56)

def pose_pesee(t):
    pose_repos(t)
    for i, F in enumerate(FLEAUX): tourner(F, z=3.5*math.sin(2*math.pi*(t+i*.13)))
    a = 2.8*math.sin(2*math.pi*t); tourner(BF, y=a); tourner(SP, y=-a)
cycle('repos', 4, pose_pesee)
def seau(x, y, z, m='tole'):
    L = Lot('Seau'); L.rev([(10, 0), (13, 26), (13.8, 27), (12.4, 27)], (x, y, z), UZ, m, 8, False); L.rev([(9.6, 1.4), (.1, 1.4)], (x, y, z), UZ, m, 8, False)
    for h_ in (6, 22): L.rev([(10+h_*.12+1, h_), (10+h_*.12+1.2, h_+2.4)], (x, y, z), UZ, 'fer_noir', 10, False)
    L.tube([(x+13.4*math.cos(t), y, z+24+14*math.sin(t)) for t in np.linspace(0, math.pi, 8)], .7, 'acier', 5); L.fin()
def rang_seaux(M, x, l, n, z=182):
    L = Lot('Rang', M); L.boite(x-l/2, x+l/2, -9, 1.5, z, z+6, 'fer_noir'); L.fin()
    for i in range(n):
        u = x-l/2+l*(i+.5)/n; q = M@V3((u, -18, z-46-float(rng.uniform(0, 3))))
        L = Lot('Croc', M); L.tube([(u, -6, z), (u, -14, z-4), (u, -18, z-10), (u, -22, z-4)], 1.2, 'acier', 5); L.barreau((u, -18, z-10), (u, -18, z-22), 1, 1, 'acier'); L.fin()
        if i != 3: seau(q.x, q.y, q.z, 'tole_rouillee' if i % 3 == 0 else 'tole')
# façade ouest
rang_seaux(pan((-1410, 950, 0), (1, 0, 0)), 300, 120, 3, 200)
banc_veine(AVo, -215, 190)
compteur(AVo, 65, 165, .5, 'vapeur', graine=4); affiche(AVo, 310, 168, 'tarif_seau', 62); affiche(AVo, 430, 165, 'cons_seau_porte', 52)
boite_livrets(AVo, -468, 125)
purge(AVo, 430, 265, 40, 2, .5); porte_conduites(AVo, 990, 330, vannes=(-220,), purges=(), gaz=False, graine=3, x=0, detail=0, pas=190)
applique(AVo, -215, 290, 'gaz'); applique(AVo, 66, 296, 'abat')
soupirail(AVo, baie(-345, 8, 100, 40, 'arc'), lueur=.4, graine=2) if False else None
# façade est
banc_veine(AVe, -220+10, 150, veine=False, graine=7)
rang_seaux(AVe, -222, 150, 4, 196)
affiche(AVe, 30, 158, 'cons_flexible', 56); compteur(AVe, 108, 150, .3, 'courant', graine=8); fusibles(AVe, 420, 110, (3, 2), 5)
boite_livrets(AVe, 360, 125, 3)
porte_conduites(AVe, 970, 330, lyres=(-200,), vannes=(250,), gaz=False, graine=6, detail=0, pas=190)
applique(AVe, -222, 296, 'gaz'); applique(AVe, 355, 296, 'abat')
bouche_purge(AVe, -470, 22, 'mur', 1.0, .1)
# nef centrale : entre porte et piles
affiche(AVc, -385, 160, 'cons_seau_porte', 56); affiche(AVc, 320, 205, 'tarif_seau', 46)
applique(AVc, -385, 285, 'abat'); applique(AVc, 365, 280, 'abat')
compteur(AVc, 368, 168, .7, 'courant', graine=2)
rapiecage(AVo, -340, 385, 80, 46, 'tole_rouillee', 3); rapiecage(AVe, 300, 380, 70, 60, 'brique', 4)
rapiecage(AVc, -400, 350, 58, 70, 'tole', 1); rapiecage(Me, -700, 430, 70, 90, 'tole_rouillee', 2)
# pile 440 : plaque, cercle de rouille, affiche de cours
affiche(pan((440, 0, 0), (0, -1, 0)), 0, 180, 'cons_huile_tole', 62, y=0)
plaque_id((440, -.6, 300), (0, -1, 0), [('MASSIF 2', 10), ('CHARGE 24 T', 7)], 76, 32)
# chasse-roues
for x in (-312, 312, 520, -500): chasse_roue((x, -26, 0)) if x in (-312, 520) else None
# pignon est : panneaux, descente, soupape
affiche(Me, -690, 160, 'tarif_couverture', 58); compteur(Me, -450, 165, .2, 'vapeur', graine=12)
descente(Me, -450, 0, 880, 6, 'zinc', graine=5); bouche_purge(Me, -250, 22, 'mur', .8, .07)
# nord : rue des Cornues
compteur(Mn, -260, 150, .5, 'courant', graine=14); affiche(Mn, 80, 160, 'cons_seau_porte', 52); applique(Mn, -80, 270, 'abat', sail=8)
rang_seaux(Mnw, -100, 130, 3, 180)
rapiecage(Mne, -100, 160, 110, 90, 'tole_rouillee', 6); affiche(Mne, 270, 165, 'tarif_couverture', 56)

# enseigne peinte sur le pignon et face nord : gouttières, descentes, conduite calorifugée
descente(Mn, -415, 0, 1420, 7, 'zinc', y=-9, graine=31); descente(Mn, 415, 0, 1420, 7, 'fonte', y=-9, graine=32)
descente(Mnw, -470, 0, 990, 7, 'zinc', graine=33); descente(Mne, 470, 0, 910, 7, 'zinc', graine=34)
gouttiere(Mnw, 1000, 996, 4, 'cuivre', graine=7, glacons=True)
gaine(Mn, 300, 0, 1200, 44, 18, 'tole', graine=3)
gaine(Mnw, 250, 120, 1000, 60, 18, 'tole_rouillee', graine=5)
tuyau('Ceinture_nord', [(-1400, 1754, 330), (-1400, 1754, 352), (1400, 1754, 352), (1400, 1746, 330)], 9, 'cuivre', lisse=False)
for x in range(-1300, 1400, 270): boite('Collier_n', (x, 1746, 352), (8, 36, 26), 'fer_noir')
for x, h in ((-1100, 560), (-520, 560), (640, 520), (1180, 520)): oeil = x; rapiecage(Mnw if x < -440 else Mne, (940+x) if x < 0 else (940-x), h-220, 90, 60, 'tole', x % 7)

# ================= 11. INTÉRIEUR : mobilier, lampes, eau, marques =================
# places d'étal numérotées au sol
for n_, (x, y) in enumerate(((-1100, 1155), (-680, 1155), (-260, 1155), (580, 1155), (-1100, 485), (-680, 485), (580, 485), (1000, 485))):
    L = Lot('Place'); [L.boite(x-u*140-2.5, x-u*140+2.5, y-10, y+10, 0, .9, 'laiton_mat', '-z') for u in (-1, 1)]; L.boite(x-30, x+30, y-9, y+9, 0, .9, 'fonte', '-z'); L.fin()
    T_ = Lot('Coche'); [T_.boite(x-24+k*6, x-21+k*6, y-6, y+6, .5, 1.6, 'laiton', '-z') for k in range(n_+1)]; T_.fin()
# bain-marie et seaux contre les murs, réserves
def bac(x, y):
    L = Lot('Bain'); L.boite(x-45, x+45, y-28, y+28, 0, 14, 'fonte', '-z'); L.rev([(30, 14), (34, 55), (36, 58), (33, 58)], (x, y, 0), UZ, 'cuivre', 14, False); L.rev([(34, 52), (.1, 52)], (x, y, 0), UZ, 'encre', 14, False)
    L.cyl((x+38, y, 24), (x+38, y, 80), 3, 'cuivre', 8); L.col(x-45, x+45, y-28, y+28, 0, 60); L.fin()
    vapeur((x, y, 66), (0, 0, 1), .35, .2, .35); robinet((x+38, y, 68), (0, 0, 1), (0, -1, 0), 3, 'laiton')
bac(-1385, 250); bac(1340, 250)
for x, y in ((-1290, 1160), (-1300, 740)): seau(x, y, 0, 'tole')
for x, y in ((1230, 1590), (1270, 1630)): seau(x, y, 0, 'tole_rouillee')
def bidon(x, y, m):
    L = Lot('Bidon'); L.rev([(26, 0), (28, 4), (28, 76), (24, 82), (7, 84), (7, 92), (.1, 92)], (x, y, 0), UZ, m, 12); [L.rev([(29, z), (29, z+4)], (x, y, 0), UZ, 'fer_noir', 12) for z in (18, 58)]; L.col(x-26, x+26, y-26, y+26, 0, 85); L.fin()
bidon(1385, 760, 'peinture_verte'); bidon(1385, 830, 'tole'); bidon(1330, 795, 'tole_rouillee'); bidon(-1390, 1380, 'tole')
rayonnage(pan((-1440, 1540, 0), (-1, 0, 0)) @ Matrix.Rotation(math.pi, 4, 'Z'), 0, 150, 190, 4, 40, True, 3)
L = Lot('Charbon'); 
for _ in range(22): x, y = float(rng.normal(-1340, 34)), float(rng.normal(960, 30)); r = float(rng.uniform(6, 13)); L.rev([(r, 0), (r*.7, r*.9), (r*.15, r*1.2)], (max(-1420, min(-1290, x)), y, max(0, 22-abs(x+1340)*.3)*rng.random()), V3((rng.normal(0, .3), rng.normal(0, .3), 1)), 'charbon', 5)
L.boite(-1436, -1290, 896, 900, 0, 56, 'tole_rouillee', '-z'); L.boite(-1436, -1290, 1022, 1026, 0, 44, 'tole_rouillee', '-z'); L.col(-1436, -1290, 896, 1026, 0, 40); L.fin()
# lampes : lanternes d'étal pendues aux arcs, poutres et fermes
for x, y, z, cl in ((-1100, 1240, 998, 'o'), (-680, 420, 998, 'o'), (580, 420, 923, 'e'), (1000, 1240, 923, 'e')):
    suspension((x, y, z), z-330, 130, 9, 'atelier', 'peinture_verte', False)
for x, y in ((-270, 1040), (270, 720)): suspension((x, y, 1446), 1070, 140, 10, 'atelier', 'peinture_noire', False)
for x in (-418, 418): lanterne((x, 355 if x < 0 else 815, 470), 40, 90, 9)
L = Lot('Potences_lanterne'); [L.barreau((x+s*0, y, 470), (x-s*22, y, 470), 4, 4, 'fer_noir') for x, y, s in ((-418, 355, -1), (418, 815, 1))]; L.fin()
# ferrures de la potence : lanternes accrochées aux colonnes
L = Lot('Bras_lanterne'); [L.barreau((s*440, y, 470), (s*418, y, 470), 4, 5, 'fer_noir', UZ) for s, y in ((-1, 355), (1, 815))]; L.fin()
poutre_i((-440, 355, 468), (-440, 560, 468), 10, 8, 'fer_noir'); poutre_i((440, 560, 468), (440, 815, 468), 10, 8, 'fer_noir')

# parements intérieurs : soubassement émaillé, lisse, pilastres, conduite, crochets, registres de pesée
def lambris(Mx, x0, x1, y_int, h=118):
    L = Lot('Lambris', Mx); L.boite(x0, x1, y_int-1, y_int+3, 0, h, 'brique_vernissee', '+y-z'); L.boite(x0, x1, y_int-3, y_int+3, h, h+7, 'email_bleu', '+y'); L.boite(x0, x1, y_int-2.4, y_int+3, 0, 16, 'fonte', '+y-z'); L.fin()
NI = pan((0, 1704, 0), (0, 1, 0)); NI = Matrix.Translation((0, 1704, 0))
for a, b in ((-1410, -430), (-418, 1400)): lambris(NI, a, b, 0)
L = Lot('Interieur_nord', NI)
for x in (-970, -560, -250, 140, 620, 1110):
    L.boite(x-22, x+22, -9, 4, 120, 700, 'brique', '+y'); L.boite(x-27, x+27, -12, 4, 690, 708, 'pierre', '+y'); L.boite(x-26, x+26, -11, 4, 118, 130, 'pierre', '+y')
L.tube([(-1406, -14, 372), (1396, -14, 372)], 6, 'cuivre', 8)
for x in range(-1300, 1400, 300): L.boite(x-3, x+3, -18, 2, 362, 382, 'fer_noir', '+y')
for x in (-970, 140, 620):
    L.boite(x-32, x+32, -16, -8, 172, 178, 'fer_noir')
    for k in (-20, 0, 20): L.tube([(x+k, -12, 174), (x+k, -20, 166), (x+k, -24, 172)], 1, 'acier', 4)
    L.boite(x-24, x+24, -11, -8, 214, 258, 'fer_blanc'); [L.boite(x-18, x+18, -11.6, -11, 222+9*j, 224+9*j, 'encre') for j in range(4)]
L.fin()
for x in (-990, 600): seau(x, 1683, 146, 'tole')
# parement intérieur sud (bas-côtés) et ouest
for M, a, b in ((Matrix.Translation((0, 196, 0)) @ Matrix.Rotation(math.pi, 4, 'Z'), -1400, -470), (Matrix.Translation((0, 196, 0)) @ Matrix.Rotation(math.pi, 4, 'Z'), 470, 1400)): lambris(M, a, b, 0)
lambris(Matrix.Translation((-1410, 950, 0)) @ Matrix.Rotation(math.pi/2, 4, 'Z'), -740, 740, 0)
affiche(pan((-1410, 950, 0), (1, 0, 0)), -520, 170, 'tarif_seau', 62); affiche(pan((-1410, 950, 0), (1, 0, 0)), 560, 165, 'cons_huile_tole', 58)
# registre aux places : ardoise de la halle sur la pile nord
L = Lot('Ardoise'); L.boite(-414, -306, 1614, 1621, 120, 200, 'fonte'); L.boite(-408, -312, 1612, 1614, 126, 194, 'peinture_noire'); [L.boite(-400, -320-12*(j % 3), 1611, 1612, 182-12*j, 184-12*j, 'email_blanc') for j in range(5)]; L.fin()

# ================= 12. ANCRES =================
ancre('porte', (0, 0, 0), (0, -1, 0), classe='P5', largeur=470, hauteur=395, vers='interieur', etat='ouverte')
for i in range(6): ancre('file', (-70+(i % 2)*30, -60-i*80, 0), (0, 1, 0), rang=i)
N = [('a', (0, -120, 0), 'b'), ('b', (0, 260, 0), 'a,c,d'), ('c', (-320, 720, 0), 'b,e,g'), ('d', (320, 720, 0), 'b,f,g'), ('e', (-700, 820, 0), 'c,h'), ('f', (580, 820, 0), 'd,i'), ('g', (0, 1150, 0), 'c,d,j'), ('h', (-1120, 820, 0), 'e'), ('i', (1000, 860, 0), 'f,k'), ('j', (0, 1430, 0), 'g'), ('k', (1180, 1300, 0), 'i')]
for i, p, l in N: ancre('chemin', p, id=i, liens=l)
for x, y, z in ((-700, 160, 296), (250, -34, 420), (-1100, 1200, 960), (820, 1240, 890), (-440, 1090, 500), (440, 1090, 500), (0, 1040, 1440)): ancre('accroche', (x, y, z), (0, -1, 0), sorte='lanterne')
ancre('interaction', (0, 560, 0), (0, 1, 0), action='marche')
ancre('interaction', (1150, 1320, 110), (1, 0, 0), action='marche')
ancre('interaction', (-1100, 1120, 100), (0, 1, 0), action='marche')
ancre('interaction', (700, 540, 100), (0, -1, 0), action='marche')
# usure : cendre et neige sur les rives, suie au pied des murs
depot(-440, -300, -34, -8, 0, 4, 'cendre', 20); depot(330, 520, 120, 156, 0, 6, 'neige', 21); depot(-1430, -1300, 80, 150, 0, 8, 'neige', 22); depot(-90, 120, -34, -18, 0, 2, 'cendre', 23)
vapeur((440, 930, 1480), (0, -.3, 1), .25, .15, .4)
exporter(dict(titre='La Halle au Seau', resume='Trois nefs de fonte et de verre sur le quai : berceau, pignon à lanterneau et sheds ; cinq pesées tirent le tableau des cours', fiche='docs/ville/interieurs/halle-au-seau.md'), taille=(2880, 1740, 2100), tolerer=('Fils', 'Poulies', 'Croc_acier', 'Seau_tole', 'Compteur_email_blanc', 'Compteur_laiton', 'Fusibles_tole'))
