"""Logis de contremaîtres des Presses : 19,2 x 14,4 x 18 m, quatre faces vues (VIL-STRATE-PRE, VIL-ARCHI-FAC).
Cinq corps : maison à pignon (machine de circulation derrière la baie), tour d'escalier au grand manomètre et à la coupole,
aile à terrasses en retraits avec la serre à tuyaux, annexe en sheds sur cour, haute cheminée de brique.
Vapeur : Capillaire sous corniche -> circulateur à volant -> colonnes montantes -> serre -> échappement ; condensats au trottoir."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from archi import *; from machines import *; from export import exporter
demarrer('presses_logis', 'batiment')
FA = Matrix(((1,0,0,0), (0,0,-1,0), (0,1,0,0), (0,0,0,1)))        # plan XY -> façade, Z local vers l'extérieur
G = np.random.default_rng(11)
BK, CL, VN = 'refractaire', 'brique', 'brique_vernissee'            # brique claire, arcs rouges, émail crème

def P(x, y, n=(0, -1, 0), z=0.):
    return pan((x, y, z), n)
AV, AR, DR, GA = (0, -1, 0), (0, 1, 0), (1, 0, 0), (-1, 0, 0)

# ---------------- outils du métier : cadran privé, double vitrage
def mano(Mx, x, y, z, r, val, anim_v=0.):
    """manomètre de logement, léger : boîtier de laiton à dix pans, émail, graduations, aiguille qui tremble"""
    a = lambda v: math.radians(225-270*v/6.)
    L = Lot('Mano', Mx); o = V3((x, y, z)); L.rev([(r*1.1, 0), (r*1.14, r*.42), (r*.96, r*.56), (r*.9, r*.34)], o, (0, -1, 0), 'laiton', 10, False)
    L.rev([(r*.93, 0), (r*.93, r*.3)], o, (0, -1, 0), 'email_blanc', 10)
    for k in range(9):
        q = a(k*.75); c, t = math.cos(q), math.sin(q); L.barreau(o+V3((c*r*.62, -r*.3, t*r*.62)), o+V3((c*r*.84, -r*.3, t*r*.84)), r*.05, r*.03, 'encre_rouge' if k > 6 else 'encre', (0, -1, 0), False)
    L.cyl(o+V3((0, -r*.3, 0)), o+V3((0, -r*.44, 0)), r*.09, 'laiton', 6); L.fin()
    N = Lot('Mano_aiguille', Mx); q = a(val); d = V3((math.cos(q), 0, math.sin(q))); e = V3((-d.z, 0, d.x)); f = o+V3((0, -r*.38, 0))
    N.add('encre', [f-d*r*.22+e*r*.05, f+d*r*.74, f-d*r*.22-e*r*.05], [(0, 1, 2)]); O = N.fin()
    if anim_v: anime(O, Mx, f, (0, -1, 0), 'bat', anim_v, .05, phase=float(G.random()))
def pression(Mx, x, z, val=2.4, tube=True, num=None):
    """cadran de pression privé : platine de fonte, manomètre de laiton sous auvent, tube d'arrivée qui descend au sol"""
    L = Lot('Pression', Mx); L.bosse(x-17, x+17, z-19, z+23, 2.4, 'fonte', 1.); [L.boulon((x+s*13, -2.4, z+q), (0,-1,0), 1.3, 'laiton') for s in (-1, 1) for q in (-15, 19)]
    L.barreau((x-16, -14, z+22), (x+16, -14, z+22), 1.2, 1.2, 'laiton'); L.boite(x-16, x+16, -14, 0, z+22.4, z+23.6, 'cuivre')
    if tube: L.tube([(x, -5, z-18), (x, -5, z-40), (x-2, -6, z-46), (x-2, -6, 6)], 1.7, 'cuivre', 6); L.rev([(3.2, 0), (3.2, 6), (2.2, 8)], (x-2, -6, z-62), UZ, 'laiton', 8); L.boite(x-6, x+2, -8, 1, z-102, z-98, 'fer_noir', '+y')
    L.fin(); mano(Mx, x, -2.4, z, 11, val, 1.7+G.random())
    if tube: ancre('interaction', Mx@V3((x, -8, z)), Mx.to_3x3()@V3((0,-1,0)), action='lire_pression', texte=num or '')
def double(Mx, b, y=3.):
    """contre-châssis de laiton (double vitrage) devant une fenêtre : ventail de verre, charnières, loqueteau"""
    L = Lot('Contrechassis', Mx); b2 = dict(b, l=b['l']+1.2, z=b['z']-.4, h=b['h']+1); K = contour(b2, 0, 6)
    L.suit(K, [(-y-4, -3), (-y, -3), (-y, 1.4), (-y-4, 1.4)], 'laiton_mat', ferme=True); x0, x1 = b2['x']-b2['l']/2, b2['x']+b2['l']/2; top = b2['z']+b2['h']-b2['f']
    L.boite(b2['x']-1.4, b2['x']+1.4, y, y+3, b2['z'], top, 'laiton_mat'); L.boite(x0, x1, y, y+3, top-1.4, top+1.4, 'laiton_mat')
    for s in (x0, x1): [L.cyl((s-6, y+3, q+3.5), (s+6, y+3, q+3.5), 1.3, 'fer_noir', 5) for q in (b2['z']+14, top-22)]
    for s in (x0, x1): [L.cyl((s, y-1, q), (s, y-1, q+7), 1.6, 'bronze', 6) for q in (b2['z']+14, top-22)]
    L.boite(b2['x']+2, b2['x']+9, y-1, y+4.5, b2['z']+b2['h']*.42, b2['z']+b2['h']*.42+2.4, 'laiton')
    L.add('verre', [(a, y+2, c) for a, c in K], [tuple(range(len(K)))]); L.fin()
def paroi(Mx, l, h, z=0., fen=(), portes=(), mat=BK, arcs=CL, gr=0, interieur=None, chants='h', allume=.45, socle=False, extra=(), ep=36., det=1):
    """mur percé, fenêtres (x, z, l, h, genre, double) et portes (x, etat, peinture, matricule)"""
    B = [baie(x, z+q, w, hh, g) for x, q, w, hh, g, *_ in fen]; D = [baie_porte(x, 'P3', 'arc', z, 40, fleche=16) for x, *_ in portes]
    mur(Mx, l, h, B+D+list(extra), mat, ep, interieur, z=z, arcs=arcs, appui='pierre', linteau='fer', chants=chants, detail=det)
    for k, (b, f) in enumerate(zip(B, fen)):
        g = f[4]
        if g == 'rond': oeil_de_boeuf(Mx, b, gr+k, allume, fond=interieur is None)
        else: fenetre(Mx, b, (2 if b['l'] < 100 else 3, 3), graine=gr+k*7, allumee=allume, detail=det, usure=.05, fond=interieur is None)
        if len(f) > 5 and f[5]: double(Mx, b)
    for k, (b, d) in enumerate(zip(D, portes)):
        porte(Mx, b, d[1], d[2], matricule=d[3], graine=gr+k, detail=1 if det else 0, fond=interieur is None and d[1] == 'fermee', allumee=.8)
    if socle: soubassement(Mx, l, 88, 7, 'pierre', [b for b in B+D+list(extra) if b['z'] < z+88], z, 2 if det else 0, col=False)
    return B, D

def ratelier(Mx, x, l=200.):
    """râtelier de rechanges : tubes, volant de vanne, joints, couronne de tresse, tous pendus à des crochets de laiton"""
    L = Lot('Ratelier', dec(Mx, x)); [L.boite(-l/2, l/2, -5, 1, q, q+7, 'fonte') for q in (60, 170)]
    for i, u in enumerate(np.linspace(-l/2+16, -l/2+86, 5)): L.cyl((u, -12, 14+9*(i % 3)), (u, -12, 196-13*(i % 2)), (3.4, 2.2, 4.4)[i % 3], ('cuivre', 'fonte', 'cuivre')[i % 3], 7); [L.boite(u-2, u+2, -16, 0, q+2, q+4.5, 'laiton') for q in (60, 170)]
    for u, q, r in ((l/2-76, 135, 22), (l/2-30, 118, 16), (l/2-46, 70, 11)): L.tube([(u+r*math.cos(t), -11, q+r*math.sin(t)) for t in np.linspace(0, 2*math.pi, 11)[:-1]], 1.8, 'peinture_rouge' if r > 18 else 'fer_noir', 5, True); L.cyl((u-r, -11, q), (u+r, -11, q), 1.2, 'fer_noir', 5); L.cyl((u, -11, q), (u, -1, q), 2.2, 'laiton', 6)
    L.tube([(l/2-20+13*math.cos(t), -8-t*.3, 160+15*math.sin(t)) for t in np.linspace(0, 4*math.pi, 17)], 2, 'laine_laitier', 4); L.cyl((l/2-20, -10, 175), (l/2-20, 0, 175), 2, 'laiton', 5); L.fin()
# =================== 1. MAISON À PIGNON (ouest) : x -940..-260, y 0..880, égout 1040
X0, X1, YB = -940., -260., 880.
M1 = P((X0+X1)/2, 0); W1 = X1-X0
baie_m = baie(-105, 92, 320, 250, 'arc', 48, verre='verre')
paroi(M1, W1, 1040, fen=[(-195, 468, 62, 188, 'cintre'), (170, 476, 112, 190, 'arc', True), (-150, 812, 84, 150, 'cintre', True), (0, 812, 84, 170, 'cintre', True), (150, 812, 84, 150, 'cintre', True)],
      portes=[(225, 'fermee', 'peinture_verte', '4112')], mat='brique', arcs='pierre', gr=3, socle=True, extra=[baie_m], allume=.55)
verriere(M1, baie_m, (58, 64), graine=2, fond=False, usure=.04, allumee=0)
loge(M1, -105, 93, 370, 300, 250, 32, puissance=190)
machine_a_volant(M1, -160, 93, r=88, y=36+95, course=40, tours=.4, cote=1, axe_z=112, detail=1)
bandeau(M1, W1, 390, 'pierre', 'larmier'); bandeau(M1, W1, 740, 'pierre', 'dents', onglets='g')
bow_fonte(M1, -60, 452, 190, 250, 66, 1, 5, allumee=.7, dome=True, detail=1)
for x in (-W1/2+26, 80, W1/2-26): pilastre(M1, x, 0 if x != 80 else 400, 1036, 40, 12, CL, 'pierre', base=x != 80, table=False)
corniche(M1, W1, 970, 30, 70, 'brique', 'g', 100, CL)
pression(M1, 135, 148, 3.1, num='4112'); boite_livrets(M1, 302, 118, graine=1); applique(M1, 225, 282, 'abat', 90, 8, 40, groupe='logis'); affiche(M1, 135, 204, 'numero_4', 22, None)
# balcons à fers forgés
coursive(M1, 210, 440, 68, x=170, pas=200, gc='barreaux'); coursive(M1, 500, 784, 52, x=0, pas=166, gc='tube')
# côté venelle
M1g = P(X0, YB/2, GA)
paroi(M1g, YB, 1040, fen=[(-250, 120, 110, 190, 'arc'), (60, 140, 70, 160, 'cintre'), (260, 180, 80, 80, 'rond'), (-240, 480, 120, 200, 'arc'), (40, 500, 64, 190, 'cintre'), (160, 500, 64, 190, 'cintre'), (-90, 820, 90, 150, 'cintre'), (250, 820, 130, 160, 'arc')], gr=17, socle=True, det=0)
bandeau(M1g, YB, 390, 'pierre', 'larmier'); bandeau(M1g, YB, 740, 'pierre', 'dents'); corniche(M1g, YB, 970, 26, 70, 'brique', 'g', 110, CL, detail=0)
for x in (-YB/2+22, -80, YB/2-22): pilastre(M1g, x, 0, 1036, 40, 11, CL, 'pierre', table=False)
coursive(M1g, 250, 430, 40, x=-240, pas=250, gc='barreaux'); descente(M1g, -YB/2+60, 0, 1030, 5.5, graine=2)
compteur(M1g, -140, 140, .55, graine=4); compteur(M1g, -105, 140, .3, genre='courant', graine=5); rapiecage(M1g, 310, 40, 110, 80, 'tole_rouillee', 4); rapiecage(M1g, -10, 620, 80, 60, CL, 7)
ratelier(M1g, 165, 130); affiche(M1g, -75, 205, 'cons_purge_voisin', 44)
# arrière et mitoyen haut
M1a = P((X0+X1)/2, YB, AR)
paroi(M1a, W1, 1040, fen=[(-190, 500, 110, 180, 'arc'), (30, 500, 64, 180, 'cintre'), (190, 500, 90, 90, 'rond'), (-170, 820, 80, 150, 'cintre'), (30, 820, 80, 150, 'cintre')], gr=31, allume=.35, det=0)
corniche(M1a, W1, 970, 26, 70, 'brique', 'd', 120, CL, detail=0)
M1d = P(X1, (470+YB)/2, DR); mur(M1d, YB-470, 420, [baie(0, 700, 90, 180, 'cintre')], BK, 36, z=620, arcs=CL, linteau='fer'); fenetre(M1d, baie(0, 700, 90, 180, 'cintre'), (3, 4), graine=41, allumee=.5)
halle(P((X0+X1)/2, 0), 0, 678, YB, 1040, fleche=300, genre='pignon', murs='', vitre=True, debord=44, allumee=.8, graine=4, detail=1)

# =================== 2. TOUR D'ESCALIER : x -260..160, y -26..470, fût 1420, galerie, coupole
TX, TY0, TY1, TW = -50., -26., 470., 420.
Tav = P(TX, TY0); TD = TY1-TY0; Tg = P(TX-TW/2, (TY0+TY1)/2, GA); Td = P(TX+TW/2, (TY0+TY1)/2, DR); Tar = P(TX, TY1, AR)
porte_tour = baie_porte(-55, 'P3', 'arc', 0, 44, fleche=16)
F_TOUR = [(-92, 450, 54, 190, 'cintre', True), (92, 450, 54, 190, 'cintre'), (-118, 750, 46, 150, 'cintre'), (118, 750, 46, 150, 'cintre')]
BB = [baie(x, q, w, h, g) for x, q, w, h, g, *_ in F_TOUR]
mur(Tav, TW, 1100, [porte_tour]+BB, BK, 36, VN, arcs=CL, linteau='fer', chants='gd', detail=1)
for k, (b, f) in enumerate(zip(BB, F_TOUR)): fenetre(Tav, b, (2, 3), graine=50+k, allumee=.6, fond=True); len(f) > 5 and f[5] and double(Tav, b)
porte(Tav, porte_tour, 'ouverte', 'peinture_rouge', matricule='4117', graine=9, detail=2, fond=False, gonds=1)
soubassement(Tav, TW, 100, 9, 'pierre', [porte_tour], 0, 2, 'gd')
# murs de la tour vus de l'intérieur du hall et au-dessus des toits
for Mx, w, fen_, gr in ((Tg, TD, [(0, 1140, 80, 190, 'cintre')], 60), (Td, TD, [(-90, 780, 60, 170, 'cintre'), (80, 1140, 80, 190, 'cintre')], 61), (Tar, TW, [(0, 800, 90, 180, 'cintre'), (0, 1140, 60, 160, 'cintre')], 62)):
    Bt = [baie(x, q, a, b, g) for x, q, a, b, g in fen_]; mur(Mx, w-72 if Mx is not Tar else w, 1100, Bt, BK, 36, VN, arcs=CL, linteau='fer', chants='gd', detail=1); [fenetre(Mx, b, (2, 3), graine=gr+k, allumee=.55) for k, b in enumerate(Bt)]
haut = [(-112, 1118, 54, 110, 'cintre'), (112, 1118, 54, 110, 'cintre')]
for Mx, w, gr in ((Tav, TW, 70),):
    Bh = [baie(x, q, a, b, g) for x, q, a, b, g in haut]; mur(Mx, w, 320, Bh, VN, 36, z=1100, arcs=CL, linteau='fer', chants='gdh'); [fenetre(Mx, b, (2, 3), graine=gr+k, allumee=.8) for k, b in enumerate(Bh)]
for Mx, w in ((Tg, TD-72), (Td, TD-72), (Tar, TW)):
    mur(Mx, w, 320, [baie(0, 1150, 76, 170, 'cintre')], VN, 36, z=1100, arcs=CL, linteau='fer', chants='gdh'); fenetre(Mx, baie(0, 1150, 76, 170, 'cintre'), (3, 4), graine=int(w), allumee=.6)
for Mx, w in ((Tav, TW), (Tg, TD), (Td, TD), (Tar, TW)):
    bandeau(Mx, w, 370, 'pierre', 'larmier', onglets='gd', baies=[porte_tour] if Mx is Tav else ()); bandeau(Mx, w, 1094, 'pierre', 'dents', onglets='gd'); corniche(Mx, w, 1374, 36, 70, 'brique', 'gd', 90, CL)
for s in (-1, 1): pilastre(Tav, s*(TW/2-20), 0, 1374, 40, 17, CL, 'pierre')
# le grand manomètre : la signature du logis, menée par un train d'horloge visible dessous
L = Lot('Lunette', Tav); [L.rev([(r0, -2), (r1, 8), (r1, 20), (r0-6, 26)], (0, 1, 988), (0, -1, 0), m, 32, False) for r0, r1, m in ((138, 148, 'pierre'), (116, 126, 'laiton'))]
L.boulon((0, -23, 1130), (0,-1,0), 4, 'acier'); [L.boulon((138*math.cos(a), -22, 988+138*math.sin(a)), (0,-1,0), 3.4, 'bronze') for a in np.arange(12)*math.pi/6]
L.tube([(0, -8, 866), (0, -16, 830), (30, -16, 800), (30, -10, 700), (130, -10, 660), (130, -10, 370)], 5, 'cuivre', 8); L.fin()
cadran(Tav@Matrix.Translation((0, 34, 988))@FA, 108, 10, 7.5, 5.6, 40, animer=(.015, .9))
panneau('tarif_alcove', Tav@V3((0, -4, 1112)), (0,-1,0), 70) if False else None
train_mural(Tav, -105, 790, (18, 36, 14, 24), (10., 55., -20.), .12, detail=1)
corps_h = 1420
T = Lot('Galerie'); T.boite(TX-TW/2-34, TX+TW/2+34, TY0-34, TY1+34, 1420, 1438, 'pierre'); T.boite(TX-TW/2-10, TX+TW/2+10, TY0-10, TY1+10, 1436, 1444, 'zinc')
for x in np.linspace(TX-TW/2+20, TX+TW/2-20, 5):
    for yy, s in ((TY0, -1), (TY1, 1)): T.barreau((x, yy, 1370), (x, yy+s*34, 1420), 9, 9, 'fonte', UX)
T.fin()
garde_corps([V3((TX-TW/2-28, TY0-28, 1438)), V3((TX+TW/2+28, TY0-28, 1438)), V3((TX+TW/2+28, TY1+28, 1438)), V3((TX-TW/2-28, TY1+28, 1438))], 100, 190, 'fer_noir', 'croix', ferme=True, col=False)
coupole((TX, (TY0+TY1)/2, 1440), 150, tambour=60, n=10, lanterne_=True, detail=0)

# =================== 3. HALL D'ENTRÉE (accessible) : x -224..124, y 10..434
sol_carreau(TX-TW/2+36, TX+TW/2-36, TY0+36, TY1-36, 1.6, graine=3, col=True)
voutains(TX-TW/2+36, TX+TW/2-36, TY0+36, TY1-36, 352, pas=110, fleche=12)
Hw = P(TX-TW/2+35, (TY0+TY1)/2, DR); He = P(TX+TW/2-35, (TY0+TY1)/2, GA); Hf = P(TX, TY1-35, AV)
# tableau des pressions des logements (huit cadrans, un par contremaître) sur le mur est
L = Lot('Tableau', He); L.bosse(-110, 110, 100, 232, 4, 'fonte', 2); L.boite(-104, 104, -6, -3, 92, 101, 'laiton'); L.fin()
for i in range(4):
    x, z = -36+(i % 2)*72, 196-(i//2)*58; mano(He, x, -3, z, 17, 1.6+G.random()*3.4, 1+G.random()*2)
    plaque_id(He@V3((x, -4.05, z-28)), He.to_3x3()@V3((0,-1,0)), [(str(4111+i), 3.2)], 20, 7)
[conduite([He@V3((x, -2, 226)), He@V3((x, -10, 236)), He@V3((x, -10, 302))], 2.2, 'cuivre') for x in (-36, 36)]
conduite([He@V3((-110, 4, 300)), He@V3((-110, -10, 300)), He@V3((130, -10, 300)), He@V3((130, 4, 300))], 5, 'cuivre', coude=6)
ancre('interaction', He@V3((0, -40, 150)), He.to_3x3()@V3((0,-1,0)), action='tableau_pressions')
panneau('tarif_contestation', He@V3((-150, -4.5, 160)), He.to_3x3()@V3((0,-1,0)), 46)
# escalier barré d'une grille (accès aux étages par clé)
escalier(Matrix.Translation((-189, 76, 1.6)), 62, 12, (19, 27), gc='d', col=False)
boite_col((-189, 74, 110), (68, 12, 220))
L = Lot('Grille_escalier'); [L.cyl((x, 68, 2), (x, 68, 214), 1.6, 'fer_noir', 6) for x in np.arange(-219, -158, 12)]; [L.boite(-222, -158, 66, 70, q, q+5, 'fer_noir') for q in (14, 110, 208)]; L.boite(-172, -161, 62, 67, 98, 120, 'laiton'); L.boite(-159, -153, 64, 72, 0, 222, 'fonte'); L.fin()
ancre('interaction', (-168, 56, 108), (0,-1,0), action='grille_escalier')
banc_veine(Hf, 40, 150); boite_livrets(Hf, -80, 122, graine=8); boite_livrets(Hf, -40, 122, graine=9)
rayonnage(Hf, 140, 70, 190, 4, 32, graine=5)
rateau = Lot('Portemanteau', Hw); rateau.boite(-130, 40, -5, 0, 168, 180, 'fonte'); [rateau.tube([(x, -3, 172), (x, -14, 170), (x, -16, 184)], 1.4, 'laiton', 6) for x in range(-115, 40, 30)]; rateau.fin()
suspension((TX+40, 190, 362), 110, 140, 7, groupe='logis'); applique(Hf, 40, 250, 'abat', 60, 6, 30, groupe='logis')
ancre('poste', (60, 150, 1.6), (-1, 0, 0), metier='concierge')
lampe((TX, -60, 260), 40, portee=5, groupe='rue') if False else None

# devant la tour : seuil, marquise, cadran, plaque
L = Lot('Seuil'); L.boite(TX-55-72, TX-55+72, TY0-42, TY0+6, 0, 4, 'pierre'); L.boite(TX-55-66, TX-55+66, TY0-6, TY0+2, 4, 5.4, 'laiton'); L.fin()
marquise(Tav, -55, 316, 190, 46, graine=2)
pression(Tav, 40, 148, 4.2, num='4117'); applique(Tav, -140, 244, 'gaz', 90, 8, 30, groupe='rue')
grille_huit('4117', dec(Tav, 0, -9, 402), False, 4, .7, 'laiton_mat', 'fer_noir') if False else None
affiche(Tav, 108, 120, 'cons_braise_seuil', 40); affiche(Tav, 108, 186, 'rec_couvercle', 60)
chasse_roue((TX-TW/2-8, TY0-24, 0))

# =================== 4. AILE À TERRASSES (est) : x 160..940, y 0..760 ; étage en retrait, serre
E0, E1 = 160., 940.; WE = E1-E0; M3 = P((E0+E1)/2, 0)
paroi(M3, WE, 720, fen=[(-305, 118, 92, 196, 'arc', True), (20, 118, 116, 196, 'arc', True), (232, 118, 90, 196, 'arc', True), (-305, 462, 92, 180, 'cintre', True), (-190, 462, 46, 180, 'cintre')],
      portes=[(-160, 'fermee', 'peinture_rouge', '4121')], gr=83, socle=True, allume=.5)
encorbellement(M3, 100, 448, 420, 232, 68, 'FOF', mat='tole', toit=False, graine=3, allumee=.6, detail=1)
bandeau(M3, WE, 390, 'pierre', 'larmier'); corniche(M3, WE, 648, 30, 70, 'brique', 'd', 100, CL)
for x in (-WE/2+22, -95, WE/2-22): pilastre(M3, x, 0, 648, 40, 12, CL, 'pierre')
pression(M3, -70, 146, 2.8, num='4121'); boite_livrets(M3, -232, 120, graine=2); applique(M3, -160, 282, 'abat', 90, 8, 40, groupe='logis')
auvent(M3, -160, 318, 156, 56, graine=4); affiche(M3, -70, 204, 'numero_2', 22, None); affiche(M3, 132, 128, 'cons_conduite_nuit', 46)
compteur(M3, 320, 150, .45, graine=7); purge(M3, 355, 320, 60, graine=2)
M3d = P(E1, 380, DR)
paroi(M3d, 760, 720, fen=[(-250, 118, 100, 190, 'arc'), (-20, 130, 64, 170, 'cintre'), (230, 160, 90, 90, 'rond'), (-240, 462, 90, 180, 'cintre'), (-60, 462, 90, 180, 'cintre'), (230, 462, 130, 180, 'arc')], gr=97, socle=True, det=0)
bandeau(M3d, 760, 390, 'pierre', 'larmier'); corniche(M3d, 760, 648, 28, 70, 'brique', 'g', 110, CL, detail=0)
for x in (-358, 100, 358): pilastre(M3d, x, 0, 648, 40, 11, CL, 'pierre', table=False)
coursive(M3d, 280, 440, 42, x=-150, pas=270, gc='tube'); descente(M3d, 340, 0, 712, 5.5, graine=6)
rapiecage(M3d, 120, 30, 90, 66, 'tole_rouillee', 9); compteur(M3d, 90, 160, .5, graine=11); compteur(M3d, 124, 160, .2, 'courant', graine=12); soupirail(M3d, baie(230, 24, 90, 44, 'arc'), graine=3, vapeur_=True) if False else None
affiche(M3d, -135, 140, 'cons_cable_110', 34)
M3a = P((E0+E1)/2, 760, AR)
paroi(M3a, WE, 720, fen=[(-270, 462, 90, 170, 'cintre'), (-100, 462, 90, 170, 'cintre'), (250, 160, 120, 190, 'arc'), (290, 462, 64, 170, 'cintre')], gr=113, allume=.3, det=0)
corniche(M3a, WE, 648, 26, 70, 'brique', 'g', 120, CL, detail=0)
M3g = P(E0, 615, GA); mur(M3g, 290, 100, [], BK, 30, z=620, arcs=None, linteau=None)
# terrasse du premier : bitume, fers forgés, objets
terrasse(E0, E1, 0, 760, 720, acrotere=16, mur_mat=CL, col=True)
garde_corps([V3((E0+40, 6, 720)), V3((E1-8, 6, 720)), V3((E1-8, 752, 720))], 108, 280, 'fer_noir', 'croix', col=True)
# étage en retrait
R0, R1_, RY0, RY1 = 160., 868., 215., 752.
M4 = P((R0+R1_)/2, RY0)
paroi(M4, R1_-R0, 330, z=720, fen=[(-245, 54, 80, 186, 'cintre', True), (-95, 54, 120, 186, 'arc', True), (245, 80, 82, 82, 'rond')], portes=[(105, 'fermee', 'peinture_verte', '4124')], gr=131, mat=VN, chants='gdh', allume=.65)
M4d = P(R1_, (RY0+RY1)/2, DR); paroi(M4d, RY1-RY0, 330, z=720, fen=[(-150, 54, 90, 186, 'cintre'), (110, 54, 110, 186, 'arc')], gr=141, mat=VN, chants='gdh', allume=.5)
M4a = P((R0+R1_)/2, RY1, AR); paroi(M4a, R1_-R0, 330, z=720, fen=[(-200, 60, 90, 170, 'cintre'), (60, 60, 90, 170, 'cintre'), (240, 80, 80, 80, 'rond')], gr=151, mat=VN, chants='gdh', allume=.3, det=0)
M4g = P(R0, 610, GA); mur(M4g, RY1-470, 430, [baie(0, 800, 80, 170, 'cintre')], VN, 30, z=620, arcs=CL, linteau='fer', chants='h'); fenetre(M4g, baie(0, 800, 80, 170, 'cintre', prof=29), (2, 4), graine=5, allumee=.5)
for Mx, w, o in ((M4, R1_-R0, 'd'), (M4d, RY1-RY0, 'gd'), (M4a, R1_-R0, 'g')): corniche(Mx, w, 990, 26, 60, 'brique', o, 100, CL, detail=0 if o != 'd' else 1)
pression(M4, 180, 882, 3.6, tube=False, num='4124'); applique(M4, 105, 992, 'abat', 70, 7, 30, groupe='logis')
terrasse(R0, R1_, RY0, RY1, 1050, acrotere=30, mur_mat=VN, col=False)
garde_corps([V3((R0+8, RY0+8, 1052)), V3((R1_-8, RY0+8, 1052)), V3((R1_-8, RY1-8, 1052))], 92, 270, 'fer_noir', 'tube', col=False)

# =================== 5. SERRE À TUYAUX : x 290..830, y 300..700 sur la terrasse haute
SX0, SX1, SY0, SY1, SZ = 290., 830., 300., 700., 1052.
L = Lot('Serre')
for x0, x1, y0, y1 in ((SX0, SX1, SY0, SY0+14), (SX0, SX1, SY1-14, SY1), (SX0, SX0+14, SY0+14, SY1-14), (SX1-14, SX1, SY0+14, SY1-14)): L.boite(x0, x1, y0, y1, SZ, SZ+46, CL); L.boite(x0-3, x1+3, y0-3, y1+3, SZ+46, SZ+52, 'pierre')
L.boite(SX0+14, SX1-14, SY0+14, SY1-14, SZ, SZ+4, 'carreau_ciment', '-z')
n = 7
for x in np.linspace(SX0+7, SX1-7, n):
    for y in (SY0+7, SY1-7): L.boite(x-3, x+3, y-3, y+3, SZ+50, SZ+172, 'fonte', '-z')
for y in np.linspace(SY0+7, SY1-7, 4)[1:-1]:
    for x in (SX0+7, SX1-7): L.boite(x-3, x+3, y-3, y+3, SZ+50, SZ+172, 'fonte', '-z')
for q in (SZ+105, SZ+170):
    for a, b in (((SX0+7, SY0+7), (SX1-7, SY0+7)), ((SX1-7, SY0+7), (SX1-7, SY1-7)), ((SX1-7, SY1-7), (SX0+7, SY1-7)), ((SX0+7, SY1-7), (SX0+7, SY0+7))):
        L.barreau((a[0], a[1], q), (b[0], b[1], q), 5, 4, 'fonte')
for y in (SY0+7, SY1-7): L.add('verre', [(SX0+7, y, SZ+52), (SX1-7, y, SZ+52), (SX1-7, y, SZ+170), (SX0+7, y, SZ+170)], [(0,1,2,3)])
for x in (SX0+7, SX1-7): L.add('verre', [(x, SY0+7, SZ+52), (x, SY1-7, SZ+52), (x, SY1-7, SZ+170), (x, SY0+7, SZ+170)], [(0,1,2,3)])
L.fin()
verriere_halle(SX0, SX1, SY0, SY1, SZ+170, fleche=120, pas=180, lanterneau=True, allumee=0, graine=6, detail=0)
# la « végétation » : colonnes de tuyaux de rechange, spirales, volants en fleurs, ailettes
L = Lot('Plantes')
for i, (x, y, h, k) in enumerate(((345, 390, 150, 0), (410, 610, 190, 1), (480, 400, 110, 2), (560, 600, 150, 0), (630, 390, 185, 1), (710, 590, 120, 2), (770, 400, 160, 0), (770, 620, 90, 1), (330, 600, 100, 2))):
    L.rev([(19, 0), (16, 26), (22, 34), (18, 34)], (x, y, SZ+4), UZ, 'cuivre' if i % 2 else 'fonte', 10)
    if k == 0:
        pts = [(x+(13+t*.6)*math.cos(t*2.4), y+(13+t*.6)*math.sin(t*2.4), SZ+36+t*(h-36)/(2*math.pi*3)) for t in np.linspace(0, 2*math.pi*3, 34)]; L.tube([(x, y, SZ+30)]+pts, 3.4, 'cuivre', 6); L.cyl((x, y, SZ+30), (x, y, SZ+h+14), 2.4, 'laiton_mat', 6)
    elif k == 1:
        for j, (dx, dy, dz) in enumerate(((0, 0, h), (24, 8, h*.72), (-22, -10, h*.55))):
            L.tube([(x, y, SZ+30), (x+dx*.3, y+dy*.3, SZ+dz*.7), (x+dx, y+dy, SZ+dz)], 2.4, 'laiton_mat', 6)
            L.rev([(3, 0), (15, 4), (15, 7), (4, 10)], (x+dx, y+dy, SZ+dz), V3((dx*.01, -.35, 1)), ('peinture_rouge', 'laiton', 'peinture_creme')[j], 10); L.boulon((x+dx, y+dy-4, SZ+dz+10), (0, -.35, 1), 2.6, 'laiton')
    else:
        L.cyl((x, y, SZ+30), (x, y, SZ+h+30), 6, 'cuivre', 8); [L.rev([(6, -1), (21, 0), (6, 1)], (x, y, SZ+q), UZ, 'tole', 8) for q in range(48, int(h)+24, 18)]
L.tube([(SX0+20, 500, SZ+30), (SX1-20, 500, SZ+30)], 6, 'cuivre', 8); L.tube([(SX0+20, 500, SZ+140), (SX1-20, 500, SZ+140)], 3, 'laiton_mat', 6)
L.fin()
lampe((500, 500, SZ+160), 160, (1., .7, .34), 8, groupe='logis'); lampe((730, 500, SZ+140), 90, (1., .7, .34), 6, groupe='logis')
vapeur((560, 500, SZ+150), (0, 0, 1), .25, .18, .3, rythme=.3); vapeur((830, 300, SZ+200), (0, -.4, 1), .4, .2, .5, rythme=.25)
# la colonne montante qui nourrit la serre
M3f = M3
conduite([M3@V3((300, -14, 320)), M3@V3((300, -14, 700)), M3@V3((300, 6, 740)), V3((860, 40, 750)), V3((860, 206, 760)), V3((860, 206, 1040)), V3((840, 240, 1080)), V3((824, 310, 1082))], 5.5, 'cuivre', coude=14)
for q in (420, 560, 690): collier((860, -14, q), UZ, 6)
robinet((860, -14, 250), UZ, (0,-1,0), 5.5) if False else None

# =================== 6. ANNEXE EN SHEDS (arrière) : x -260..160 y 470..1390 et x 160..780 y 760..1390
Y9 = 1390.
M5a = P(260, Y9, AR); paroi(M5a, 1040, 620, fen=[(-400, 130, 100, 180, 'arc'), (-250, 130, 100, 180, 'arc'), (60, 120, 130, 210, 'arc'), (380, 150, 90, 90, 'rond'), (-380, 420, 64, 130, 'cintre'), (-260, 420, 64, 130, 'cintre'), (60, 420, 64, 130, 'cintre'), (210, 420, 64, 130, 'cintre'), (390, 420, 64, 130, 'cintre')],
        portes=[(250, 'fermee', 'peinture_noire', '4130')], gr=171, socle=True, allume=.35, det=0)
M5d = P(780, (760+Y9)/2, DR); paroi(M5d, Y9-760, 620, fen=[(-160, 130, 110, 180, 'arc'), (-200, 420, 90, 130, 'cintre'), (0, 420, 90, 130, 'cintre')], portes=[(150, 'fermee', 'peinture_verte', '4128')], gr=191, socle=True, det=0)
M5g = P(TX-TW/2, (900+Y9)/2, GA); mur(M5g, Y9-900, 200, [baie(0, 450, 70, 130, 'cintre')], BK, 30, z=420, arcs=CL, linteau='fer'); fenetre(M5g, baie(0, 450, 70, 130, 'cintre', prof=29), (2, 3), graine=7, allumee=.4)
for Mx, w, o in ((M5a, 1040, 'gd'), (M5d, Y9-760, 'd')): corniche(Mx, w, 552, 24, 66, 'brique', o, 100, CL, detail=0)
pression(M5a, 176, 148, 2.1, num='4130'); pression(M5d, 232, 148, 3.3, num='4128'); applique(M5a, 250, 282, 'abat', 80, 7, 36, groupe='rue'); applique(M5d, 150, 282, 'abat', 60, 6, 34, groupe='rue')
terrasse(-260, 160, 470, 760, 620, acrotere=30, mur_mat=CL)
sheds(-260, 780, 760, Y9, 620, n=3, h=165, mur_mat=BK, allumee=.6, graine=5)
# échappement adossé et gaine en cour
echappement(M5a, -130, 0, 1020, r=17, sail=24, soupape=True, rythme=.09, graine=3, detail=0)
condenseur(M5a, 130, 110, 520, 3, 9, 30, 24, graine=4, detail=0)
descente(M5a, -505, 0, 612, 5.5, graine=9); compteur(M5a, -320, 150, .6, graine=14); bouche_purge(M5a, -200, 24, 'mur', .9, .09)
banc_veine(M5a, -190, 130) if False else None

# =================== 7. ANNEXE BASSE OUEST : x -940..-260, y 880..1390, toit-terrasse, citerne
M6g = P(X0, (YB+Y9)/2, GA); paroi(M6g, Y9-YB, 420, fen=[(-140, 130, 80, 170, 'cintre'), (40, 190, 74, 74, 'rond'), (160, 130, 90, 180, 'arc')], gr=211, socle=True, det=0)
M6a = P((X0+X1)/2, Y9, AR); paroi(M6a, W1, 420, fen=[(-200, 130, 110, 180, 'arc'), (20, 130, 90, 180, 'cintre'), (230, 180, 70, 70, 'rond')], portes=[(130, 'fermee', 'peinture_noire', '4132')] if False else (), gr=223, socle=True, det=0)
corniche(M6g, Y9-YB, 350, 24, 66, 'brique', 'd', 90, CL, detail=0); corniche(M6a, W1, 350, 24, 66, 'brique', 'g', 100, CL, detail=0)
mur(P(X1, (880+Y9)/2, DR), Y9-880, 420, [], BK, 30, arcs=None, linteau=None) if False else None
terrasse(X0, X1, YB, Y9, 420, acrotere=36, mur_mat=CL)
reservoir((-560, 1140, 420), 240, 66, 100, 90, graine=5)
haute_cheminee((-850, 1290, 0), h=1760, r0=66, r1=44, socle=190, n=10, graine=2, detail=1)
garde_corps([V3((X0+40, Y9-8, 422)), V3((-280, Y9-8, 422))], 92, 240, 'fer_noir', 'tube', col=False)

# =================== 8. COUR (x 780..940, y 760..1390) : monte-charge, grille
monte_charge(M5d, -200, 0, 560, l=120, prof=96, periode=38, charge='caisses', niveaux=(360,), detail=1)
L = Lot('Grille_cour'); y = Y9-10
for x in np.arange(786, 940, 18): L.cyl((x, y, 0), (x, y, 200+(8 if int(x) % 28 else 0)), 1.7, 'fer_noir', 6)
for q in (24, 176): L.boite(780, 940, y-2, y+2, q, q+5, 'fer_noir')
L.boite(934, 944, y-6, y+6, 0, 226, 'fonte'); L.col(780, 940, y-4, y+4, 0, 210); L.fin()
for x, y_ in ((806, 800), (806, 1040)): tour('Fut_cour', [(30, 0), (33, 30), (30, 66), (33, 88), (28, 90), (0, 90)], repere((x, y_, 0), UZ), 'tole_rouillee', 10); boite_col((x, y_, 45), (60, 60, 90))

# =================== 8 bis. arrière : ce que la cour entretient (tous les deux mètres, quelque chose à toucher)
banc_veine(M5a, -385, 150); applique(M5a, -320, 268, 'abat', 60, 6, 30, groupe='rue')
coursive(M5a, 300, 408, 46, x=205, pas=300, gc='tube')
def tremie(Mx, x):
    """trémie à coke du logement : caisse rivetée, couvercle à charnières, pelle pendue, numéro"""
    L = Lot('Tremie', dec(Mx, x)); L.prisme([(-42, 0), (42, 0), (42, 62), (-42, 62)], 40, 'tole_rouillee', Matrix.Translation((0, -20, 0))@Matrix(((1,0,0,0), (0,0,1,0), (0,1,0,0), (0,0,0,1))), True)
    L.barreau((-45, -22, 88), (45, -22, 88), 44, 4, 'tole', UZ, False) if False else None
    L.add('tole', [(-45, -45, 66), (45, -45, 66), (45, 0, 90), (-45, 0, 90)], [(0, 1, 2, 3)]); [L.add('fer_noir', [(s*42, -40, 62), (s*42, 0, 62), (s*42, 0, 88), (s*42, -40, 66)], [(0, 1, 2, 3)]) for s in (-1, 1)]
    [L.boite(u-3, u+3, -46, -40, 56, 68, 'fer_noir') for u in (-26, 26)]; L.tube([(-12, -47, 68), (-12, -52, 72), (12, -52, 72), (12, -47, 68)], 1.3, 'laiton', 5); [L.boite(u-2, u+2, -41.5, -39.5, 0, 62, 'fer_noir') for u in (-40, 0, 40)]
    L.cyl((58, -4, 130), (58, -6, 40), 1.6, 'acier', 6); L.boite(48, 68, -9, -5, 14, 42, 'fer_noir'); L.cyl((50, -6, 130), (66, -6, 130), 1.8, 'laiton', 6); L.col(-45, 45, -46, 0, 0, 80); L.fin()
tremie(M5a, 390)
def bache(Mx, x):
    """bâche de condensats sous une descente : cuve cerclée, couvercle à demi ouvert, robinet de puisage"""
    L = Lot('Bache', dec(Mx, x)); L.rev([(21, 0), (23, 6), (23, 76), (25, 78), (25, 84), (20, 84), (20, 70)], (0, -24, 0), UZ, 'cuivre', 10, False); L.rev([(20, 72), (.1, 72)], (0, -24, 0), UZ, 'trou', 10)
    [L.rev([(24.2, q-3), (24.2, q+3)], (0, -24, 0), UZ, 'fer_noir', 10, False) for q in (16, 58)]; L.tube([(0, -45, 26), (0, -52, 26), (0, -54, 18)], 2.4, 'laiton', 5); L.cyl((-6, -50, 33), (6, -50, 33), 1.3, 'laiton', 5); L.cyl((0, -50, 26), (0, -50, 33), 1, 'laiton', 5); L.col(-25, 25, -47, 1, 0, 84); L.fin()
    vapeur(Mx@V3((x, -54, 16)), (0, 0, -1), .2, .04, .4, genre='goutte', rythme=.8)
bache(M5a, -468)
ratelier(M6a, 190, 190); applique(M6a, 120, 262, 'gaz', 70, 7, 30, groupe='rue'); banc_veine(M6a, -110, 150)
compteur(M6a, -262, 150, .6, graine=21); affiche(M6a, -285, 215, 'cons_purge_voisin', 44); rapiecage(M6a, 70, 10, 90, 58, 'tole_rouillee', 23)
conduite([M5a@V3((-500, 4, 348)), M5a@V3((-500, -12, 348)), M5a@V3((-205, -12, 348)), M5a@V3((-205, -12, 100)), M5a@V3((-205, 4, 100))], 4.5, 'cuivre', coude=9)
conduite([M6a@V3((-320, 4, 322)), M6a@V3((-320, -11, 322)), M6a@V3((320, -11, 322)), M6a@V3((320, 4, 322))], 4.5, 'cuivre', coude=8); collier(M6a@V3((-150, -11, 322)), (1, 0, 0), 5); collier(M6a@V3((160, -11, 322)), (1, 0, 0), 5)
applique(M6g, 90, 268, 'abat', 60, 6, 30, groupe='logis')

# =================== 9. toits : organes, conduites et fumées
bouquet_cheminees((-430, 760, 1180), (330, 440, 270), 15, graine=3, fumee=2, detail=0)
bouquet_cheminees((470, 1100, 660), (260, 340, 220, 300), 13, graine=5, fumee=1, detail=0)
ventilateur((60, 980, 790), 30, 90); ventilateur((-90, 560, 620), 26, 130, d=(-.3, -1, 0))
souche((760, 250, 1052), 100, 54, 130, 3, graine=4, fumee=1) if False else None
souche((230, 700, 1052), 90, 52, 190, 2, graine=4, fumee=1)
# conduites de façade : le Capillaire court sous le premier, lyre et purge
porte_conduites(P((X0+X1)/2, 0), W1-60, 362, lyres=(40,), vannes=(-250,), purges=(285,), graine=3, gaz=True, detail=0, pas=340)
porte_conduites(M3, WE-60, 362, lyres=(-60,), vannes=(290,), purges=(), graine=4, gaz=False, detail=0, pas=340)
bouche_purge(M1, -300, 22, 'mur', 1.1, .08)
conduite([V3((X1-60, -12, 362)), V3((X1-20, -40, 362)), V3((TX-TW/2+6, -40, 362)), V3((TX+TW/2+8, -40, 362)), V3((E0+60, -12, 362))], 5, 'cuivre', coude=10)

# =================== 10. usure, dépôts, détails de rue
for Mx, x in ((M1, 225), (M3, -160), (Tav, -55)):
    L = Lot('Trace', Mx); L.bosse(x-34, x+34, 100, 165, .5, 'tole_rouillee', .3, -1.2) if False else None
    L.boite(x-48, x+48, -26, -2, 0, 1.6, 'tole', '-z'); L.rivets([(x+a, -14, 1.6) for a in (-40, -20, 0, 20, 40)], (0, 0, 1), 1.2, 'acier'); L.fin()
for x0, x1, y0, y1, z, g in ((-900, -700, -30, 0, 0, 'cendre'), (500, 860, -26, 0, 0, 'cendre'), (-930, -600, 1340, 1390, 420, 'cendre'), (200, 700, 30, 180, 720, 'cendre'), (-250, 0, 500, 740, 620, 'cendre')):
    depot(x0, x1, y0, y1, z, 5, g, int(abs(x0)))
L = Lot('Seaux_limaille')                                                   # tiroirs à limaille posés devant chaque porte, pesés à la collecte
for x, y_ in ((-372, -36), (228, -40), (-86, 1432)) if False else ((-385, -34), (345, -36)):
    L.boite(x-24, x+24, y_-17, y_+17, 0, 24, 'tole_rouillee', '-z'); L.boite(x-26, x+26, y_-19, y_+19, 22, 26, 'fer_noir'); L.boite(x-22, x+22, y_-15, y_+15, 24, 27, 'acier', '-z'); L.cyl((x-10, y_-17.6, 16), (x+10, y_-17.6, 16), 1.5, 'laiton', 6); L.col(x-26, x+26, y_-19, y_+19, 0, 27)
L.fin()
# =================== 11. ce qui dit « on loge ici » : volets, sèche-mailles, courettes, un conduit par logement, ballon d'eau chaude, poutre à hisser
def bloc(L, pts, z0, z1, mat):
    n = len(pts)
    if sum(pts[i][0]*pts[(i+1) % n][1]-pts[(i+1) % n][0]*pts[i][1] for i in range(n)) < 0: pts = pts[::-1]
    V = [(x, y, z0) for x, y in pts]+[(x, y, z1) for x, y in pts]
    L.add(mat, V, [tuple(range(n))[::-1], tuple(range(n, 2*n))]+[(i, (i+1) % n, (i+1) % n+n, i+n) for i in range(n)])
def volet(Mx, x, z, w, h, s, ang, mat):
    "volet de tôle peinte à deux pentures : s=-1 gonds à gauche, +1 à droite ; ang 0 = fermé, 180 = rabattu sur le mur"
    t = math.radians(ang); u = (-s*math.cos(t), -math.sin(t)); n = (-u[1]*s, u[0]*s)
    if n[1] > 0: n = (-n[0], -n[1])
    q = lambda a, e: (x+u[0]*a+n[0]*e, -1+u[1]*a+n[1]*e)
    L = Lot('Volet', Mx); bloc(L, [q(0, 0), q(w, 0), q(w, 2.6), q(0, 2.6)], z, z+h, mat)
    for f in (.16, .84): bloc(L, [q(1, 2.4), q(w-3, 2.4), q(w-3, 3.8), q(1, 3.8)], z+h*f-3, z+h*f+3, 'fer_noir')
    for f in (.16, .84): L.cyl((x, -2, z+h*f-7), (x, -2, z+h*f+7), 2.4, 'laiton', 6)
    L.fin()
def volets(Mx, x, q, w, h, mat, g=None, d=None):
    if g is not None: volet(Mx, x-w/2-2, q+2, w/2, h*.76, -1, g, mat)
    if d is not None: volet(Mx, x+w/2+2, q+2, w/2, h*.76, 1, d, mat)
volets(M1, -195, 468, 62, 188, 'peinture_creme', g=166, d=28)
volets(M1, -150, 812, 84, 150, 'peinture_creme', g=158)
volets(M1, 0, 812, 84, 170, 'peinture_creme', g=168, d=112)
volets(M1, 150, 812, 84, 150, 'peinture_creme', d=152)
volets(M3, -305, 462, 92, 180, 'peinture_verte', g=170, d=155)
volets(M3, -305, 118, 92, 196, 'peinture_verte', d=38)
volets(M3, 20, 118, 116, 196, 'peinture_verte', g=172, d=160)
volets(M3, 232, 118, 90, 196, 'peinture_verte', g=20, d=14)
volets(M4, -245, 774, 80, 186, 'peinture_creme', g=160, d=148)
volets(M3d, -250, 118, 100, 190, 'peinture_verte', g=166, d=46)
volets(M1g, -240, 480, 120, 200, 'peinture_creme', g=150)

def seche(Mx, x, z, l, graine):
    "sèche-mailles : deux potences de laiton, deux tringles, mailles lavées qui pendent"
    r = np.random.default_rng(graine); L = Lot('Seche_mailles', Mx)
    for u in (x-l/2, x+l/2): L.cyl((u, 0, z), (u, -52, z), 1.6, 'fer_noir', 5); L.cyl((u, 0, z-30), (u, -40, z), 1.2, 'fer_noir', 5)
    for y in (-30, -50): L.cyl((x-l/2, y, z), (x+l/2, y, z), 1.1, 'laiton', 5)
    u = x-l/2+6
    while u < x+l/2-26:
        w = float(r.uniform(22, 40)); hh = float(r.uniform(34, 70)); y = -50 if r.random() < .6 else -30; m = ('laine_laitier', 'toile', 'peinture_creme')[int(r.integers(3))]
        bloc(L, [(u, y-1.4), (min(u+w, x+l/2-4), y-1.4), (min(u+w, x+l/2-4), y+1.4), (u, y+1.4)], z-hh, z+1.5, m); u += w+6
    L.fin()
seche(M3, -258, 452, 190, 3); seche(M1g, 205, 812, 170, 9); seche(M4, -170, 766, 190, 12)

def courette(x0, x1, y=-74.):
    "petite courette privée : grille de fer forgé à pointes de laiton, main courante, jardin de tuyaux et de volants"
    L = Lot('Courette'); n = int((x1-x0)/30)
    for k, x in enumerate(np.linspace(x0, x1, n+1)):
        hh = 96 if k % 2 else 86; L.cyl((x, y, 0), (x, y, hh), 1.4, 'fer_noir', 4); L.rev([(2.6, 0), (3.2, 3), (.2, 11)], (x, y, hh), UZ, 'laiton', 5)
    for x in (x0, x1):
        L.boite(x-4, x+4, y-4, y+4, 0, 108, 'fonte', '-z'); L.rev([(5.5, 0), (7, 7), (.2, 15)], (x, y, 108), UZ, 'laiton', 8)
        for q in (18, 78): L.boite(x-1.5, x+1.5, y, 1, q, q+4, 'fer_noir')
    L.boite(x0, x1, y-2, y+2, 16, 20, 'fer_noir'); L.cyl((x0, y, 78), (x1, y, 78), 2.6, 'laiton', 7)
    for i, x in enumerate(np.linspace(x0+38, x1-38, 4)):
        hh = (58, 118, 74, 104)[i]; L.rev([(14, 0), (11, 24), (15, 28), (13, 28)], (x, y+38, 0), UZ, 'cuivre' if i % 2 else 'tole_rouillee', 8); L.cyl((x, y+38, 24), (x, y+38, hh), 3, 'laiton_mat', 6)
        rr = 17-i*2; L.tube([(x+rr*math.cos(t), y+36, hh+rr*math.sin(t)) for t in np.arange(7)*2*math.pi/7], 1.8, ('peinture_rouge', 'laiton', 'peinture_creme', 'peinture_verte')[i], 4, True)
        for a in (0, math.pi/2): L.cyl((x-rr*math.cos(a), y+36, hh-rr*math.sin(a)), (x+rr*math.cos(a), y+36, hh+rr*math.sin(a)), .9, 'fer_noir', 4)
    L.col(x0-4, x1+4, y-4, y+4, 0, 100); L.fin()
courette(-912, -496); courette(486, 920)

def conduit(x, y, z0, z1, r, mat, num):
    "conduit privé d'un logement : tube cerclé, mitre à chapeau, tirant et matricule"
    L = Lot('Conduit_prive'); L.cyl((x, y, z0), (x, y, z1), r, mat, 8)
    for q in np.arange(z0+80, z1-20, 160): L.rev([(r+2.6, -4), (r+2.6, 4)], (x, y, q), UZ, 'fer_noir', 8, False)
    for k in range(3): a = k*2*math.pi/3; L.cyl((x+r*.8*math.cos(a), y+r*.8*math.sin(a), z1), (x+r*1.2*math.cos(a), y+r*1.2*math.sin(a), z1+22), 1.3, 'fer_noir', 4)
    L.rev([(r*2.1, 0), (r*1.9, 5), (.5, 22)], (x, y, z1+22), UZ, 'zinc', 10); L.boite(x-11, x+11, y-r-3, y-r+2.5, z1-70, z1-52, 'laiton'); L.fin()
    vapeur((x, y, z1+20), (0, 0, 1), .16, .12, .5, genre='fumee', rythme=.2)
for x, y, z1, r, mat in ((-884, 110, 1420, 12, 'cuivre'), (-838, 300, 1540, 10, 'fonte'), (-890, 520, 1360, 14, 'tole_rouillee')):
    conduit(x, y, 1050, z1, r, mat, '')
conduit(912, 150, 716, 1530, 17, 'tole', '')
L = Lot('Tirants'); [L.cyl((912, 150, q), (866, 230, q-30), 1.6, 'fer_noir', 5) for q in (1040, )]; L.boite(894, 930, 132, 168, 716, 726, 'fonte'); L.fin()

# ballon d'eau chaude privé sur la terrasse : quatre pieds, fonds bombés, cercles, niveau, échelle, départ vers la serre
BX, BY = 726., 112.
L = Lot('Ballon')
for dx in (-52, 52):
    for dy in (-52, 52): L.boite(BX+dx-5, BX+dx+5, BY+dy-5, BY+dy+5, 718, 900, 'fonte'); L.boite(BX+dx-10, BX+dx+10, BY+dy-10, BY+dy+10, 716, 724, 'fonte')
for dy in (-52, 52): L.cyl((BX-52, BY+dy, 730), (BX+52, BY+dy, 870), 1.8, 'fer_noir', 5); L.cyl((BX+52, BY+dy, 730), (BX-52, BY+dy, 870), 1.8, 'fer_noir', 5)
L.rev([(8, 852), (50, 866), (78, 896), (80, 1108), (76, 1116), (58, 1150), (24, 1172), (10, 1176), (8, 1206), (14, 1210), (.5, 1226)], (BX, BY, 0), UZ, 'cuivre', 12)
for q in (904, 1006, 1100): L.rev([(82.5, -5), (82.5, 5)], (BX, BY, q), UZ, 'fer_noir', 12, False)
L.cyl((BX-30, BY-81.5, 920), (BX-30, BY-81.5, 1086), 3, 'verre_ambre', 6); [L.boite(BX-35, BX-25, BY-85, BY-70, q, q+8, 'laiton') for q in (914, 1084)]
for u in (BX+14, BX+46): L.cyl((u, BY-84, 722), (u, BY-78, 1110), 1.6, 'fer_noir', 5)
for q in np.arange(750, 1110, 32): L.cyl((BX+14, BY-83, q), (BX+46, BY-83, q), 1.1, 'fer_noir', 4)
L.tube([(BX-60, BY+10, 880), (BX-110, BY+10, 860), (BX-110, BY+100, 860), (BX-110, BY+112, 1064), (BX-110, BY+190, 1070)], 6, 'cuivre', 8); L.col(BX-60, BX+60, BY-60, BY+60, 716, 900); L.fin()

# poutre à hisser au pignon : les meubles de fer montent par la façade
HX = M1.translation.x
L = Lot('Poutre_hisser')
L.boite(HX-9, HX+9, -78, 8, 1236, 1258, 'fonte'); L.cyl((HX, -52, 1236), (HX, 2, 1160), 4, 'fer_noir', 6)
for s in (-1, 1): L.tube([(HX+s*7, -56+17*math.cos(t), 1220+17*math.sin(t)) for t in np.arange(12)*math.pi/6], 3, 'laiton', 5, True)
L.cyl((HX-11, -56, 1220), (HX+11, -56, 1220), 3, 'acier', 6); L.cyl((HX, -71, 1220), (HX, -66, 955), 1.1, 'acier', 4)
for dx in (-30, 30): L.cyl((HX, -63, 955), (HX+dx, -63, 920), .9, 'acier', 4)
L.boite(HX-34, HX+34, -76, -46, 850, 920, 'tole_rouillee')
for dx in (-24, 24): L.boite(HX+dx-3, HX+dx+3, -77.5, -44.5, 848, 922, 'fer_noir')
L.boite(HX-18, HX+18, -77.8, -76, 872, 896, 'email_blanc'); L.fin()

exporter(dict(titre='Logis de contremaîtres des Presses', resume='Maison à pignon sur machine de circulation, tour au grand manomètre, aile à terrasses et serre à tuyaux, cheminée de brique', fiche='docs/ville/strates/presses.md', metier='logis'), taille=(1920, 1440, 1800), tolerer=('Graduation', 'Rive_fer_noir'))
