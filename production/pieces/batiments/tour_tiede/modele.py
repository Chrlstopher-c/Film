"""La tour tiède : réfrigérant des bains, habité par trente insolvables (VIL-INT-TIEDE).
Eau : 42 degrés des bains (conduite de rue) -> bâche basse -> pompe à balancier (face +X) -> tuyau montant -> gouttière haute -> douze gradins de tôle -> bâche -> 22 degrés aux bains.
Air : persiennes basses (glace) -> gradins -> fût évasé -> cheminée, panache vers l'arrière.
Énergie : Capillaire -> petit cylindre -> volant -> coulisse -> balancier -> piston de pompe. Entretien : les occupants, qui cassent la glace.
Charges : rail aérien -> deux montants jumelés en façade (x = -240) -> massifs au sol.
Repère : façade sur la rue du Puisard à y = 0, +X = côté de l'entrée, +Y vers le fond."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from archi import *; from machines import anime; from export import exporter
demarrer('tour_tiede', 'batiment')
import meca
_texte = texte
def texte(txt, Mx, h, mat='encre', ep=0.):
    """lettres peintes à plat, décollées de la tôle : quatre fois moins de triangles que les lettres extrudées"""
    return _texte(txt, Mx@Matrix.Translation((0, 0, -.1)), h, mat, 0.)
meca.texte = texte
pi = math.pi; co, si = math.cos, math.sin
rng = np.random.default_rng(1142)
G, R_ = 'fer_noir', 'tole_rouillee'

# ================================================================ profil du fût évasé
XC, YC = -20.0, 560.0
ZP = [360, 700, 1050, 1500, 1900, 2150, 2320]
HX = [305, 275, 262, 278, 325, 372, 402]
HY = [425, 398, 388, 395, 428, 458, 482]
hx = lambda z: float(np.interp(z, ZP, HX)); hy = lambda z: float(np.interp(z, ZP, HY))
NIV = 12; Z0, Z1 = 420.0, 2304.0; PAS = (Z1-Z0)/NIV
ZN = [Z0+i*PAS for i in range(NIV+1)]
def FP(face, s, z, d=0.0):
    """point de la face : s de -1 à 1 (gauche à droite vu de dehors), d vers l'extérieur"""
    if face == 'av': return V3((XC+s*hx(z), YC-hy(z)-d, z))
    if face == 'ar': return V3((XC-s*hx(z), YC+hy(z)+d, z))
    if face == 'd': return V3((XC+hx(z)+d, YC+s*hy(z), z))
    return V3((XC-hx(z)-d, YC-s*hy(z), z))
NF = dict(av=V3((0, -1, 0)), ar=V3((0, 1, 0)), d=V3((1, 0, 0)), g=V3((-1, 0, 0)))
def plaque4(L, mat, P, n, ep=2.5):
    """feuille de tôle à quatre coins P (sens direct vu selon n), épaisseur ep"""
    Q = [p-n*ep for p in P]
    L.add(mat, P+Q, [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)])
def quad(face, s0, s1, z0, z1, d=0.0): return [FP(face, s0, z0, d), FP(face, s1, z0, d), FP(face, s1, z1, d), FP(face, s0, z1, d)]

# ================================================================ sols
S = Lot('Sol'); S.boite(-440, 440, 0, 1130, -14, .4, 'pave', '-z', col=True); S.fin()

# ================================================================ 1. le pied : salle tiède, maçonnée, visitable
D = pan((440, 310, 0), (1, 0, 0)); A = pan((200, 60, 0)); B = pan((200, 560, 0), (0, 1, 0))
porte_b = baie_porte(60, 'P3')
jour_d = baie(195, 150, 56, 96, 'cintre')
mur(D, 500, 330, [porte_b, jour_d], mat=('brique', .6), interieur='brique_vernissee', chants='gh')
fenetre(D, jour_d, (2, 3), allumee=1.0, usure=.3, graine=4, fond=False)
porte(D, porte_b, 'battante', 'peinture_verte', matricule='T-12', graine=3, fond=False)
jour_a = baie(-130, 130, 120, 130, 'arc', fleche=24)
soup = baie(20, 28, 80, 46, 'arc', fleche=14, nu=True)
mur(A, 480, 330, [jour_a, soup], mat=('brique', .75), interieur='brique_vernissee', chants='gdh')
verriere(A, jour_a, (30, 36), allumee=1.0, usure=.25, graine=9, fond=False)
soupirail(A, soup, lueur=.6, graine=2)
mur(B, 480, 330, [], mat=('brique', .5), interieur='brique_vernissee', chants='gd')
soubassement(D, 500, 66, 6, 'pierre', baies=[porte_b], onglets='g')
soubassement(A, 480, 66, 6, 'pierre', baies=[soup], onglets='d')
for M_, l_, on in ((D, 500, 'g'), (A, 480, 'd')): bandeau(M_, l_, 300, 'pierre', 'dents', onglets=on)
chaine_angle(A, 480, 66, 300, 'd')
# plafond : tôles sur poutres, à 318
L = Lot('Plafond')
L.boite(-42, 408, 92, 528, 326, 336, 'tole', col=True)
for x in (20, 130, 240, 350):
    L.boite(x-6, x+6, 92, 528, 308, 326, G)
    for y in range(120, 520, 50): L.rivets([(x, y, 307)], (0, 0, -1), 1.6, G, True)
L.fin()
# toit d'appentis du pied, sous la première coursive
pan_zinc(pan((452, 312, 0), (1, 0, 0)), 508, 190, 14, z=334, graine=5, usure=.2, debord=8, col=True)
L = Lot('Toit_av'); plaque4(L, 'zinc', [V3((-44, 52, 336)), V3((262, 52, 336)), V3((262, 150, 372)), V3((-44, 150, 372))], V3((0, -.35, 1)).normalized(), 3)
for x in range(-40, 262, 50): L.barreau((x, 52, 338), (x, 150, 374), 3, 3, 'zinc')
L.fin()
L = Lot('Sabliere'); L.boite(-60, 445, 56, 66, 328, 340, G); L.rivets([(x, 55, 334) for x in range(-48, 440, 28)], (0, -1, 0), 1.6, G, True); L.fin()

# paroi tiède (côté gradins) : tôle rivetée, joints au calcaire, deux hublots sur la pluie
L = Lot('Paroi_tiede')
for k, y in enumerate(range(96, 524, 72)):
    y1 = min(y+70, 524); L.boite(-42, -16, y, y1, 0, 326, ('tole', 'tole', R_, 'tole', 'zinc', 'tole')[k % 6])
    L.rivets([(-15, y+5, z) for z in range(18, 320, 30)], (1, 0, 0), 1.7, G, True)
    L.boite(-17, -12, y1-4, y1+2, 0, 326, G)
L.col(-42, -14, 96, 524, 0, 326)
for y in (168, 384):
    L.rev([(24, -16), (24, -10.5), (20, -9)], (0, y, 205), UX, 'bronze', 14); L.rev([(19, -13), (19, -11.5)], (0, y, 205), UX, 'vitre_sale', 14)
    for k in range(8): L.boulon((-11, y+22*co(k*pi/4), 205+22*si(k*pi/4)), (1, 0, 0), 1.6, 'acier')
# thermomètre de paroi : la colonne rouge dit combien de dormeurs la tôle peut tenir
L.boite(-16, -12, 208, 234, 92, 236, 'laiton_mat'); L.boite(-12, -10.5, 212, 230, 96, 232, 'porcelaine')
L.cyl((-9, 217, 108), (-9, 217, 176), 1.6, 'peinture_rouge', 7); L.rev([(4.5, -4), (4.5, 4)], (-9, 217, 108), UZ, 'peinture_rouge', 9)
L.cyl((-9, 217, 176), (-9, 217, 226), 1.6, 'vitre_sale', 7)
for j in range(13): L.boite(-10.5, -9.8, 221, 229 if j % 4 == 0 else 225, 112+j*9, 113.4+j*9, 'fer_noir')
for y in (168, 384):
    L.barreau((-10, y-20, 205), (-10, y+20, 205), 3, 3, G); L.barreau((-10, y, 185), (-10, y, 225), 3, 3, G)
L.fin()

# l'entrée vue de dedans : cadre de fer riveté, rail du contrepoids et gobelets des dormeurs
L = Lot('Cadre_dedans')
for y in (313, 427): L.boite(400, 405, y-5, y+5, 0, 240, G); L.rivets([(399.5, y, z) for z in range(20, 230, 35)], (-1, 0, 0), 2, 'acier', True)
L.boite(400, 405, 308, 432, 236, 252, G); L.boite(398, 405, 300, 308, 150, 156, 'laiton_mat')
for j, y in enumerate((440, 456)):
    L.boite(401, 405, y-7, y+7, 148, 153, G); L.rev([(4.5, 0), (5.5, 11)], (398, y, 137), UZ, ('fer_blanc', 'laiton_mat')[j], 8, False); L.cyl((402, y, 150), (398, y, 148), .8, 'acier', 5)
L.fin()

# --- mobilier : bancs contre le tiède (douze assises avec ceux de dehors), table, sonnerie des quarts
def banc(nom, a, b, n, k):
    """banc de tôle 46 de profondeur de a à b (sol), n = vers où l'on regarde ; k assises"""
    a, b, n = V3((a[0], a[1], 0)), V3((b[0], b[1], 0)), V3(n); u = (b-a); l = u.length; u.normalize(); L = Lot(nom)
    T = base3(a, u, UZ); s = 1 if (T.to_3x3()@UY).dot(n) > 0 else -1
    L.boite(0, l, min(0, s*44), max(0, s*44), 43, 48, 'tole', T=T)
    L.boite(0, l, min(s*43, s*46), max(s*43, s*46), 46, 50, 'laiton_mat', T=T)
    for x in np.linspace(5, l-5, k+1):
        L.boite(x-2.5, x+2.5, min(s*2, s*40), max(s*2, s*40), 0, 43, G, T=T); L.boite(x-4, x+4, min(0, s*42), max(0, s*42), 0, 3, 'fonte', T=T)
    L.col(0, l, min(0, s*44), max(0, s*44), 0, 48, T)
    for i in range(k):
        x = l*(i+.5)/k; p = T@V3((x, s*24, 48)); ancre('assise', p, n)
        L.boite(x-13, x+13, min(s*4, s*40), max(s*4, s*40), 47.6, 48.8, 'acier_poli', T=T)   # creux polis par les corps
    L.fin()
banc('Banc_tiede', (-12, 130), (-12, 430), (1, 0, 0), 4)
banc('Banc_fond', (60, 524), (250, 524), (0, -1, 0), 3)
banc('Banc_fenetre', (10, 98), (140, 98), (0, 1, 0), 2)
banc('Banc_seuil', (345, 57), (428, 57), (0, -1, 0), 1)
banc('Banc_rue', (200, 57), (330, 57), (0, -1, 0), 2)
# table à casser le charbon, seau, burettes
L = Lot('Table')
L.boite(150, 250, 270, 340, 70, 75, 'zinc', col=True)
for x in (156, 244):
    for y in (276, 334): L.boite(x-3, x+3, y-3, y+3, 0, 70, G)
L.boite(156, 244, 276, 334, 20, 23, 'tole')
L.rev([(13, 0), (16, 30), (16.8, 31), (15.5, 32)], (178, 305, 75), UZ, 'tole', 10, False); L.rev([(15.4, 0), (15.6, 2)], (178, 305, 100), UZ, 'charbon', 7)
for x, y, m in ((215, 292, 'laiton_mat'), (232, 322, 'cuivre'), (206, 326, 'fer_blanc')):
    L.rev([(6, 0), (6.5, 12), (2, 17), (1.4, 24)], (x, y, 75), UZ, m, 9); L.tube([(x, y, 92), (x+9, y, 101), (x+11, y, 99)], .7, m, 5)
L.cyl((160, 300, 77), (210, 280, 79), 1.6, G, 7); L.fin()
# tabliers de rechange au mur tiède, couvertures de mailles roulées, rigole chaude au sol
L = Lot('Patere')
L.boite(-17, -12, 190, 370, 196, 204, G)
for j, y in enumerate((204, 244, 316, 356)):
    L.cyl((-13, y, 200), (-3, y, 201), 1.4, 'acier', 6); w_ = 13 if j % 2 else 17
    plaque4(L, 'bitume' if j % 3 else 'toile', [V3((-5, y-w_, 138+j*4)), V3((-4, y+w_, 142)), V3((-5, y+7, 201)), V3((-5, y-7, 201))], V3((1, 0, 0)), 2)
    L.rev([(5, -1), (5, 2)], (-4.6, y, 168), UX, 'laiton_mat', 9)
for x, y, u in ((-4, 160, UY), (-4, 395, UY), (100, 512, UX), (215, 512, UX)):
    q = V3((x, y, 56)); L.cyl(q-u*22, q+u*22, 8.5, 'mailles', 9)
    for t in (-13, 13): L.rev([(9, -1.6), (9, 1.6)], q+u*t, u, G, 9)
L.boite(30, 62, 110, 505, 0, 1.6, 'trou')
for y in range(114, 505, 15): L.boite(28, 64, y, y+5, .8, 3, G)
for x in (28, 61): L.boite(x, x+3, 110, 505, .8, 3.4, 'fonte')
L.fin()
vapeur((46, 300, 6), (0, 0, 1), .25, .3, .25, 'vapeur', .1)
# la table des dates de Lucien : une tôle et des traits à la pointe
L = Lot('Dates')
L.boite(20, 130, 521, 525, 140, 226, 'peinture_noire')
for x in (24, 126):
    for z in (144, 222): L.boulon((x, 521, z), (0, -1, 0), 2, 'laiton_mat')
for j, z in enumerate((204, 182, 160)):
    for i in range((14, 11, 6)[j]):
        x = 30+i*6.4+(i//5)*3; L.barreau((x, 520.8, z-7), (x+(5 if i % 5 == 4 else .8), 520.8, z+7), 2.4, 1.2, 'email_blanc', haut=(0, 1, 0))
L.fin()

# casiers à tabliers et plaques à clous au fond
rayonnage(pan((404, 481, 0), (-1, 0, 0)), 0, 82, 200, 4, 34, graine=6)
# sonnerie des quarts : on la remonte, elle fait tourner d'un quart toutes les dix minutes
SQ = pan((306, 524, 0), (0, -1, 0))
L = Lot('Sonnerie', SQ)
L.boite(-42, 42, -8, 0, 108, 212, 'fonte'); L.boite(-36, 36, -10, -8, 114, 206, 'tole')
L.rev([(15, -3), (13, 6), (5, 11), (.5, 12)], (0, -13, 228), UZ, 'laiton', 14); L.cyl((0, -13, 212), (0, -13, 230), 2, G, 6); L.cyl((0, -3, 212), (0, -13, 214), 2.4, G, 6)
L.barreau((17, -14, 196), (13, -14, 226), 2.2, 2.2, 'acier'); L.rev([(4, -3), (4, 3)], (13, -14, 228), UY, 'fonte', 8)
for x, z in ((-36, 116), (36, 116), (-36, 204), (36, 204)): L.boulon((x, -10, z), (0, -1, 0), 2, 'laiton')
L.fin()
roue('Quart_pignon', .8, 16, 1.6, SQ@repere((-9, -12.5, 150), (0, -1, 0)), 'laiton', trou=2)
M2, _ = engrener(SQ@repere((-9, -12.5, 150), (0, -1, 0)), .8, 16, 40, 0.0)
roue('Quart_roue', .8, 40, 1.6, M2, 'laiton_mat', trou=2.5)
L = Lot('Manivelle', SQ)
L.cyl((-9, -8, 150), (-9, -20, 150), 2, 'acier', 8); L.barreau((-9, -20, 150), (-22, -20, 132), 4, 3, G, haut=UY); L.cyl((-22, -18, 132), (-22, -30, 132), 2.4, 'laiton', 8)
p2 = SQ.inverted()@M2.translation; L.cyl((p2.x, -8, p2.z), (p2.x, -16, p2.z), 2.2, 'acier', 8); L.fin()
plaque_id((306, 523.95, 94), (0, -1, 0), [('UN QUART TOUTES LES DIX MINUTES', 3.1), ('REMONTEZ OU GELEZ', 4.2)], 76, 20)
ancre('interaction', (290, 490, 140), (0, -1, 0), action='remonter')
suspension((170, 290, 327), 86, 150, 7, 'logis', 'peinture_verte')
lampe((40, 440, 240), 60, (1.0, .55, .2), 5, groupe='logis')
lampe_ampoule((403.8, 140, 240), (-1, 0, 0), 2.2, puissance=45, portee=4.5)
ancre('poste', (178, 370, 0), (0, -1, 0), metier='casseur de charbon')
for i, (p, l_) in enumerate((((370, 370, 0), 'b,c'), ((200, 390, 0), 'a,d'), ((500, 370, 0), 'a'), ((100, 240, 0), 'b'))): ancre('chemin', p, id='abcd'[i], liens=l_)

# ================================================================ 2. la bâche basse et les persiennes prises de givre
def bache(x0, x1, y0, y1, z1, faces_):
    L = Lot('Bache')
    for x in (x0, x1-12): L.boite(x, x+12, y0, y1, 0, z1, 'tole', col=True)
    for y in (y0, y1-12): L.boite(x0+12, x1-12, y, y+12, 0, z1, 'tole', col=True)
    L.boite(x0+12, x1-12, y0+12, y1-12, z1-26, z1-24, 'vitre_sale')
    L.boite(x0+12, x1-12, y0+12, y1-12, 1, 6, 'bitume')
    for z in (14, z1-10):
        L.boite(x0-3, x0+.6, y0, y1, z-4, z+4, G); L.boite(x0, x1, y0-3, y0+.6, z-4, z+4, G)
        L.rivets([(x0-3.5, y, z) for y in range(int(y0)+10, int(y1), 34)], (-1, 0, 0), 2, G, True)
        L.rivets([(x, y0-3.5, z) for x in range(int(x0)+10, int(x1), 34)], (0, -1, 0), 2, G, True)
    L.boite(x0-4, x0+13, y0-4, y1, z1-3, z1+3, 'zinc'); L.boite(x0+13, x1, y0-4, y0+13, z1-3, z1+3, 'zinc')
    L.fin()
bache(-432, -44, 122, 1060, 112, ())

def glacon(L, p, h, r): L.rev([(r, 0), (r*.45, -h*.5), (.2, -h)][::-1], (p[0], p[1], p[2]), UZ, 'porcelaine', 4, False)
def persiennes(Mx, l, z0, z1, n, graine):
    """cadres rivés et lames de 20 tordues au gel, barbes blanches ; Mx : -Y dehors"""
    g = np.random.default_rng(graine); L = Lot('Persiennes', Mx); W = l/n
    for i in range(n):
        a, b = -l/2+i*W, -l/2+(i+1)*W
        for x in (a+2, b-2): L.boite(x-3.5, x+3.5, -5, 5, z0, z1, G)
        for z in (z0+3, z1-3, (z0+z1)/2): L.boite(a, b, -6, 4, z-3.5, z+3.5, G)
        for k, z in enumerate(np.arange(z0+17, z1-12, 23.0)):
            if g.random() < .07: continue
            tord = g.uniform(-4, 4) if g.random() < .6 else g.uniform(-14, 14)
            mat = ('tole', 'tole', 'tole', R_, 'zinc', 'peinture_creme', 'peinture_bleue')[int(g.integers(7))] if g.random() < .5 else 'tole'
            xm = (a+b)/2+g.uniform(-8, 8)
            for x0_, x1_, t0, t1 in ((a+5, xm, 0, tord), (xm, b-5, tord, g.uniform(-3, 3))):
                P = [V3((x0_, -13, z-9+t0)), V3((x1_, -13, z-9+t1)), V3((x1_, 1, z+5+t1)), V3((x0_, 1, z+5+t0))]
                plaque4(L, mat, P, V3((0, -.7, .7)).normalized(), 2)
            if k % 2 == 0:
                L.boite(a+6, b-6, -14.5, -10, z-10.5+tord/2, z-7+tord/2, 'porcelaine')
                for x in np.arange(a+12, b-10, 18):
                    if g.random() < .55: glacon(L, (x+g.uniform(-3, 3), -12.5, z-9+tord/2), g.uniform(4, 17), g.uniform(1, 2.4))
        for x in (a+2, b-2): L.rivets([(x, -5.6, z) for z in np.arange(z0+12, z1-8, 40)], (0, -1, 0), 1.6, G, True)
    L.col(-l/2, l/2, -8, 6, z0, z1); L.fin()
persiennes(pan((-192, 136, 0)), 262, 118, 418, 2, 5)
persiennes(pan((-316, 580, 0), (-1, 0, 0)), 860, 118, 418, 6, 8)
L = Lot('Linteau_air')
L.boite(-330, -44, 126, 148, 416, 436, G); L.boite(-332, -310, 126, 1012, 416, 436, G)
L.rivets([(x, 125, 426) for x in range(-320, -50, 24)], (0, -1, 0), 1.8, G, True); L.rivets([(-333, y, 426) for y in range(140, 1000, 36)], (-1, 0, 0), 1.8, G, True)
for x, y in ((-320, 138), (-192, 138), (-52, 138), (-320, 1002), (-320, 570)):
    L.boite(x-9, x+9, y-9, y+9, 0, 420, 'fonte'); L.boite(x-14, x+14, y-14, y+14, 0, 16, 'fonte'); L.boite(x-13, x+13, y-13, y+13, 396, 416, 'fonte')
L.col(-330, -310, 130, 150, 0, 420); L.fin()

# la barre qui casse la glace, au bout de sa chaîne, pointe au sud (le détail qui raconte)
L = Lot('Barre_a_glace', Matrix.Translation((-125, 0, 0)))
L.cyl((-258, 98, 114), (-150, 104, 119), 2.2, 'acier', 8); L.cyl((-150, 104, 119), (-132, 105, 120), 2.2, 'acier_poli', 8, r2=.3)
L.cyl((-258, 98, 114), (-228, 99.6, 115.4), 3.4, 'toile', 9)
for x in np.arange(-255, -228, 5.0): L.rev([(3.8, 0), (3.8, 1.6)], (x, 98+(x+258)*.055, 114+(x+258)*.047), UX, 'mailles', 9)
for i in range(7): L.rev([(3.2, -.5), (3.2, .5)], (-262+i*1.5, 99+i*3.6, 112+i*.2), V3((1, 0, 0)) if i % 2 else V3((.4, 0, 1)), G, 8)
for x in (-240, -168): L.boite(x-2, x+2, 96, 124, 108, 113, G)
L.fin()
ancre('interaction', (-366, 82, 112), (0, 1, 0), action='glace')
plaque_id((-192, 121.6, 96), (0, -1, 0), [('CASSEZ LA GLACE AVANT L\'AUBE', 4.6), ('OU PAYEZ LE LOYER EN THERMES', 3.4)], 130, 22)

# ================================================================ 3. le fût : ossature en croix, ceintures, tôles
L = Lot('Ossature')
for i, (z0, z1) in enumerate(zip(ZN, ZN[1:])):
    for sx, sy in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
        P = lambda z: (XC+sx*(hx(z)+3), YC+sy*(hy(z)+3), z)
        L.barreau(P(z0-2), P(z1+2), 17, 17, G, haut=UY)
        L.boite(P(z0)[0]-12, P(z0)[0]+12, P(z0)[1]-12, P(z0)[1]+12, z0-9, z0+9, G)
for i, z in enumerate(ZN):
    for f in ('av', 'ar', 'd', 'g'):
        n = NF[f]; L.barreau(FP(f, -1, z, 6), FP(f, 1, z, 6), 6, 10, G)
        L.rivets([FP(f, s, z, 10) for s in np.linspace(-.94, .94, 8)], n, 2.4, G, True)
for f in ('av', 'ar', 'd', 'g'):
    for s in (-.36, .36):
        for z0, z1 in zip(ZN, ZN[1:]): L.barreau(FP(f, s, z0, 3), FP(f, s, z1, 3), 7, 6, G, haut=NF[f])
L.fin()
# la croix de fer intérieure qui porte les plateaux, et ses contreventements
L = Lot('Croix')
for i, (z0, z1) in enumerate(zip(ZN, ZN[1:])):
    L.barreau((XC, YC, z0), (XC, YC, z1), 16, 16, G, haut=UY)
    for sx, sy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        q = lambda z: (XC+sx*(hx(z)-6), YC+sy*(hy(z)-6), z)
        L.barreau((XC, YC, z0), q(z0), 9, 12, G)
        if i % 2 == 0 or sx == -1: L.barreau(q(z0), (XC, YC, z1) if i % 2 else (XC, YC, z1-10), 7, 3, G, haut=UY if sx else UX)
L.fin()

# --- la peau : une case par face, par gradin et par tiers. '.' tôle, 'o' arrachée, 'p' rapiécée, 'e' émail de récupération, 'l' lames d'air
PEAU = dict(
    av=['l.l', 'll.', '.o.', '..p', 'e..', '.o.', '..e', 'p..', '.o.', 'o..', '.p.', 'lll'],
    g=['ll.', '.o.', '.oo', 'eo.', '.o.', '.op', 'po.', '.oo', '.oe', '.o.', 'p..', 'lll'],
    d=['...', '...', '...', '...', '.p.', 'o.e', '..o', 'p..', '.oe', '..p', 'e..', 'lll'],
    ar=['l.p', '...', 'e..', '.o.', '..p', 'p..', '.e.', 'o.p', '...', '.po', 'e..', 'lll'])
n_emaux = [0]
S = Lot('Peau'); C = Lot('Cannelures'); V = Lot('Volets_air')
for f, rows in PEAU.items():
    n = NF[f]
    for i, row in enumerate(rows):
        z0, z1 = ZN[i]+4, ZN[i+1]-4
        for k, c in enumerate(row):
            s0, s1 = (-.985, -.37) if k == 0 else (-.35, .35) if k == 1 else (.37, .985)
            r = rng.random(); mat = 'zinc' if r < .16 else R_ if r < .3 else 'tole'
            if c in '.p':
                plaque4(S, mat, quad(f, s0, s1, z0, z1, 0), n)
                for t in np.linspace(s0, s1, 5)[1:-1]:
                    C.barreau(FP(f, t, z0+2, .6), FP(f, t, z1-2, .6), 3.2, 2.6, mat, haut=n, bouts=False)
                if rng.random() < .3: C.rivets([FP(f, t, z0+7, 1) for t in np.linspace(s0+.05, s1-.05, 6)], n, 1.7, G, True)
                if c == 'p':
                    a, b = s0+(s1-s0)*rng.uniform(.08, .3), s0+(s1-s0)*rng.uniform(.6, .92); za, zb = z0+PAS*rng.uniform(.06, .25), z0+PAS*rng.uniform(.55, .85)
                    Q = [FP(f, a, za, 5), FP(f, b, za+rng.uniform(-9, 9), 5), FP(f, b, zb, 5), FP(f, a, zb+rng.uniform(-9, 9), 5)]
                    plaque4(S, R_ if mat != R_ else 'zinc', Q, n)
                    C.rivets([Q[j].lerp(Q[(j+1) % 4], t)+n*.6 for j in range(4) for t in (.08, .5)], n, 2.4, 'acier', True)
            elif c == 'e':
                # plaque d'émail démontée d'une rue, reclouée de travers à la place d'une tôle
                plaque4(S, mat, quad(f, s0, s1, z0, z1, 0), n)
                m2 = ('peinture_bleue', 'peinture_rouge', 'peinture_creme', 'email_blanc', 'peinture_verte')[int(rng.integers(5))]
                j = [rng.uniform(-9, 9) for _ in range(4)]; d0, d1 = s0+(s1-s0)*rng.uniform(.04, .2), s1-(s1-s0)*rng.uniform(.04, .25)
                Q = [FP(f, d0, z0+14+j[0], 3), FP(f, d1, z0+8+j[1], 3), FP(f, d1, z1-18+j[2], 3), FP(f, d0, z1-30+j[3], 3)]
                plaque4(S, m2, Q, n, 3.5)
                u_ = (Q[1]-Q[0]).normalized(); h_ = (Q[3]-Q[0]); c_ = (Q[0]+Q[2])/2
                encre = 'encre' if m2 in ('email_blanc', 'peinture_creme') else 'email_blanc'
                mot = ('ARBON', 'UILE', 'VAPEU', 'CHAUD', 'BURET', 'SEAU 1,5')[n_emaux[0] % 6]; n_emaux[0] += 1
                texte(mot, base3(c_+n*.2, u_, n), min(46, (Q[1]-Q[0]).length/len(mot)*1.5), encre, .5)
                C.barreau(Q[0].lerp(Q[3], .2)+n*.3, Q[1].lerp(Q[2], .22)+n*.3, 7, 1.2, encre, haut=n)
                C.rivets([q.lerp(c_, .1)+n*.8 for q in Q], n, 3, G, True)
            elif c == 'l':
                for z in np.arange(z0+6, z1-14, 24.0):
                    P = [FP(f, s0, z, 17), FP(f, s1, z+rng.uniform(-3, 3), 17), FP(f, s1, z+15, -3), FP(f, s0, z+15, -3)]
                    plaque4(V, 'tole' if rng.random() < .75 else R_, P, (n+UZ).normalized(), 2)
                    if rng.random() < .35:
                        for t in np.linspace(s0+.06, s1-.06, 5):
                            if rng.random() < .6: glacon(V, FP(f, t, z, 16), rng.uniform(5, 20), rng.uniform(1.2, 2.6))
            else:
                # tôle arrachée : un lambeau pend, les bords restent cloués
                C.barreau(FP(f, s0, z0, 2), FP(f, s1, z0, 2), 5, 4, R_, haut=n)
                plaque4(S, R_, [FP(f, s0, z1-30, 1), FP(f, s0+(s1-s0)*.55, z1-22, 9), FP(f, s0+(s1-s0)*.3, z1-4, 1), FP(f, s0, z1, 1)], n, 2)
                if rng.random() < .5:
                    plaque4(S, mat, [FP(f, s1-(s1-s0)*.25, z0+8, 1), FP(f, s1, z0+4, 1), FP(f, s1, z0+PAS*.6, 1), FP(f, s1-(s1-s0)*.1, z0+PAS*.45, 14)], n, 2)
S.fin(); C.fin(); V.fin()

# --- douze gradins percés, en quinconce, leurs barbes de calcaire et la pluie
T = Lot('Gradins'); E = Lot('Eau'); K = Lot('Calcaire')
def tray(i): z = 450+i*PAS; return XC-85+(30 if i % 2 else -30), YC+(105 if i % 2 else -105), z
for i in range(NIV):
    x, y, z = tray(i); hxp, hyp = 105, 150
    T.boite(x-hxp, x+hxp, y-hyp, y+hyp, z, z+4, 'zinc' if i % 4 else 'tole')
    for a, b, c, d in ((-hxp, -hxp+4, -hyp, hyp), (hxp-4, hxp, -hyp, hyp), (-hxp, hxp, -hyp, -hyp+4), (-hxp, hxp, hyp-4, hyp)):
        T.boite(x+a, x+b, y+c, y+d, z, z+16, 'tole' if i % 3 else R_)
    for dy in (-90, 90): T.boite(XC-(hx(z)-8), XC+20, y+dy-4, y+dy+4, z-10, z, G)
    for dx in (-hxp+2, hxp-2):
        for dy in (-hyp+2, hyp-2): T.boulon((x+dx, y+dy, z+16), UZ, 3.4, G)
    E.boite(x-hxp+4, x+hxp-4, y-hyp+4, y+hyp-4, z+7, z+8, 'vitre_sale')
    for yy in np.arange(y-hyp+10, y+hyp-6, 34.0):
        if rng.random() < .75: glacon(K, (x-hxp-1, yy, z+4), rng.uniform(8, 36), rng.uniform(1.6, 4))
    for xx in np.arange(x-hxp+10, x+hxp-6, 36.0):
        if rng.random() < .6: glacon(K, (xx, y-hyp-1, z+4), rng.uniform(6, 24), rng.uniform(1.4, 3.4))
    if i:
        for _ in range(11):
            xx, yy = x+rng.uniform(-95, 60), YC+rng.uniform(-35, 35); E.cyl((xx, yy, z-PAS+10), (xx, yy, z-2), rng.uniform(.5, 1.1), 'vitre_sale', 4, False)
T.fin(); E.fin(); K.fin()
for i in (1, 5, 9): x, y, z = tray(i); vapeur((x-60, y, z-20), (0, 0, -1), .8, .08, 2.2, 'goutte')
vapeur((-250, 420, 110), (-.2, 0, 1), .5, .35, .35, 'vapeur', .15)

# ================================================================ 4. la couronne : gouttière haute, lanterneau, cheminée évasée
ZC = 2318.0
def anneau(z, d): return [(XC-hx(z)-d, YC-hy(z)-d, z), (XC+hx(z)+d, YC-hy(z)-d, z), (XC+hx(z)+d, YC+hy(z)+d, z), (XC-hx(z)-d, YC+hy(z)+d, z)]
L = Lot('Gouttiere_haute')
ring = anneau(ZC, 8); ring = [V3(p) for p in ring]
for a, b in zip(ring, ring[1:]+ring[:1]):
    u = (b-a).normalized(); n = V3((u.y, -u.x, 0))
    L.barreau(a-u*9, b+u*9, 24, 5, 'cuivre')
    for d in (-10, 10): L.barreau(a+n*d-u*abs(d), b+n*d+u*abs(d), 4, 18, 'cuivre')
    for t in np.linspace(.05, .95, 9):
        p = a.lerp(b, t); L.barreau(p-n*22-UZ*26, p+n*9-UZ*3, 5, 4, G, haut=n)
        if rng.random() < .55: glacon(L, (p.x+n.x*9, p.y+n.y*9, ZC-2), rng.uniform(10, 48), rng.uniform(2, 4.5))
L.boite(XC+hx(ZC)+10, XC+hx(ZC)+34, YC+hy(ZC)-24, YC+hy(ZC)+24, ZC-2, ZC+30, 'cuivre')   # boîte d'arrivée du tuyau montant
L.fin()
L = Lot('Toit')
x0, x1, y0, y1 = XC-hx(ZC), XC+hx(ZC), YC-hy(ZC), YC+hy(ZC); xm = XC+60
for a, za, b, zb in ((x0, ZC+8, xm-90, ZC+86), (x1, ZC+8, xm+90, ZC+86)):
    for j, y in enumerate(np.arange(y0+120, y1-1, 105.0)):
        yb = min(y+103, y1); s = 1 if a < b else -1
        P = [V3((a, y, za)), V3((b, y, zb)), V3((b, yb, zb)), V3((a, yb, za))]
        if s > 0: P = P[::-1]
        plaque4(L, R_ if (j*3+(s > 0)) % 7 == 2 else 'zinc', P, V3((-s*.6, 0, .8)).normalized(), 3)
        L.barreau((a, y, za+3), (b, y, zb+3), 5, 5, 'zinc')
# lanterneau d'air à lames au faîte, pignons
for x in (xm-90, xm+90):
    for y in np.arange(y0+124, y1, 104.0): L.boite(x-4, x+4, y-4, y+4, ZC+82, ZC+134, G)
    for z in (ZC+90, ZC+106, ZC+122):
        P = [V3((x+math.copysign(9, x-xm), y0+120, z-5)), V3((x+math.copysign(9, x-xm), y1, z-5)), V3((x-math.copysign(3, x-xm), y1, z+7)), V3((x-math.copysign(3, x-xm), y0+120, z+7))]
        plaque4(L, 'tole', P if x > xm else P[::-1], V3((math.copysign(.7, x-xm), 0, .7)), 2)
L.boite(xm-104, xm+104, y0+110, y1+6, ZC+132, ZC+142, 'zinc')
for y in (y0+120, y1-3):
    n = -1 if y < YC else 1
    P = [V3((x0, y, ZC+8)), V3((x1, y, ZC+8)), V3((xm+90, y, ZC+132)), V3((xm-90, y, ZC+132))]
    plaque4(L, 'tole', P if n < 0 else P[::-1], V3((0, n, 0)), 3)
    for x in np.linspace(x0+60, x1-60, 9): L.barreau((x, y+n*2, ZC+8), (x, y+n*2, ZC+8+124*min(1, (x-x0)/(xm-90-x0), (x1-x)/(x1-xm-90))), 6, 4, G, haut=(0, 1, 0))
L.boite(x0, x1, y0-2, y0+122, ZC-2, ZC+8, 'plaque_sol')   # terrasse de manoeuvre devant le pignon
L.fin()
# cheminée évasée, coiffée d'un capot qui rejette le panache vers l'arrière
CX, CY = 170.0, 800.0
tour('Cheminee', [(132, 0), (132, 16), (116, 22), (102, 90), (100, 140), (112, 196), (140, 246), (174, 286), (184, 292), (184, 304), (170, 306)], repere((CX, CY, ZC+20), UZ), 'tole', 12)
tour('Cheminee_gueule', [(168, 304), (108, 196), (96, 120), (0.5, 118)], repere((CX, CY, ZC+20), UZ), 'trou', 12)
L = Lot('Cheminee_ferrures')
for z, r in ((ZC+38, 134), (ZC+112, 106), (ZC+162, 107), (ZC+306, 180)):
    L.rev([(r, -6), (r+6, -5), (r+6, 5), (r, 6)], (CX, CY, z), UZ, G, 12, False)
    L.rivets([(CX+(r+6)*co(a), CY+(r+6)*si(a), z) for a in np.arange(12)*pi/6+.26], (0, -1, 0), 2, G, True)
for a in (0.3, 2.4, 4.3):
    L.cyl((CX+112*co(a), CY+112*si(a), ZC+215), (CX+262*co(a), CY+240*si(a), ZC+14), 1.5, 'acier', 5, False)
# capot
for k in range(7):
    a0, a1 = pi*(.0+k/7), pi*(.0+(k+1)/7)
    P = [V3((CX+178*co(a0), CY-178*si(a0), ZC+326)), V3((CX+178*co(a1), CY-178*si(a1), ZC+326)), V3((CX+110*co(a1), CY+20-95*si(a1), ZC+360)), V3((CX+110*co(a0), CY+20-95*si(a0), ZC+360))]
    plaque4(L, R_ if k == 2 else 'zinc', P, V3((co((a0+a1)/2)*.4, -si((a0+a1)/2)*.4, .85)).normalized(), 3)
for x in (-150, 150): L.barreau((CX+x, CY-60, ZC+322), (CX+x, CY-60, ZC+334), 6, 6, G, haut=UY)
L.fin()
for dx, dy, deb in ((-70, 30, 2.2), (60, 50, 2.6), (0, 110, 1.6)):
    vapeur((CX+dx, CY+dy, ZC+318), (0, .75, .65), deb, 1.1, 1.3, 'vapeur')

# ================================================================ 5. les montants jumelés et le chevêtre du rail aérien
XM = (-292.0, -188.0); YM = 34.0
def montant(x):
    L = Lot('Montant'); a = 15.0
    for u in (-1, 1):
        for v in (-1, 1): L.boite(x+u*a-3.5, x+u*a+3.5, YM+v*a-3.5, YM+v*a+3.5, 46, 2440, G)
    H = np.linspace(58, 2430, 22)
    for i, (z0, z1) in enumerate(zip(H, H[1:])):
        for (p, q, n) in (((-a, -a), (a, -a), (0, -1, 0)), ((a, -a), (a, a), (1, 0, 0)), ((-a, a), (-a, -a), (-1, 0, 0))):
            if i % 2: p, q = q, p
            L.barreau((x+p[0]+n[0]*3, YM+p[1]+n[1]*3, z0), (x+q[0]+n[0]*3, YM+q[1]+n[1]*3, z1), 5, 1.6, R_ if i % 9 == 4 else G, haut=n)
    for z in (58, 420, 850, 1340, 1840, 2320):
        L.boite(x-a-6, x+a+6, YM-a-6, YM+a+6, z-5, z+5, G)
        L.rivets([(x+u, YM-a-6.5, z) for u in (-14, -5, 5, 14)], (0, -1, 0), 2.2, G, True)
    L.boite(x-30, x+30, YM-30, YM+30, 0, 34, ('brique', .75), col=True); L.boite(x-33, x+33, YM-33, YM+33, 33, 46, 'pierre', col=True)
    for u in (-1, 1):
        for v in (-1, 1): L.boulon((x+u*25, YM+v*25, 46), UZ, 4.2, R_)
    L.col(x-20, x+20, YM-20, YM+20, 46, 420); L.fin()
for x in XM: montant(x)
L = Lot('Liaisons_montants')
for i, z in enumerate((420, 850, 1340, 1840, 2320)):
    L.boite(XM[0]+15, XM[1]-15, YM-20, YM-12, z-6, z+6, G)
    for x in XM:                                          # butons jusqu'à l'ossature du fût
        y1 = YC-hy(z)+4; L.barreau((x, YM+14, z), (x, y1, z), 10, 10, G)
        L.boite(x-14, x+14, y1-5, y1+2, z-18, z+18, G); L.rivets([(x+u, y1-5.5, z+w) for u in (-9, 9) for w in (-12, 12)], (0, -1, 0), 2.2, 'acier', True)
    if z > 420:
        zp = (420, 850, 1340, 1840)[i-1]
        L.barreau((XM[0]+15, YM-17, zp+6), (XM[1]-15, YM-17, z-6), 7, 2.5, G, haut=UY)
        L.barreau((XM[1]-15, YM-13, zp+6), (XM[0]+15, YM-13, z-6), 7, 2.5, G, haut=UY)
L.fin()
ZD = 2521.0
L = Lot('Chevetre')
for y in (-118, 0, 118):                                  # poutres sous les massifs du pylône (y = +-118 et 0)
    L.boite(-440, -40, y-12, y+12, ZD-30, ZD-8, G)
for x in (-412, -68):
    L.boite(x-14, x+14, -139, 210, ZD-48, ZD-27, G)
    for y in (-118, 0, 118): L.rivets([(x+u, y-12, ZD-20) for u in (-9, 9)], (0, -1, 0), 2.4, 'acier', True)
for y in (8, 62):
    L.boite(-440, -40, y-6, y+6, ZD-48, ZD-32, G); L.boite(-440, -40, y-6, y+6, ZD-138, ZD-122, G)
    X_ = np.linspace(-432, -48, 9)
    for i, (a, b) in enumerate(zip(X_, X_[1:])):
        L.barreau((a, y, ZD-130 if i % 2 else ZD-40), (b, y, ZD-40 if i % 2 else ZD-130), 8, 4, G, haut=UY)
        L.boite(a-4, a+4, y-4, y+4, ZD-130, ZD-40, G)
    L.boite(-52, -44, y-4, y+4, ZD-130, ZD-40, G)
    L.rivets([(x, y-6.5, z) for x in range(-430, -44, 22) for z in (ZD-40, ZD-130)], (0, -1, 0), 2, G, True)
for x, xm_ in ((-432, XM[0]), (-48, XM[1])):               # jambes de force vers les montants
    L.barreau((xm_, YM, 2060), (x, YM, ZD-134), 16, 12, G, haut=UY)
    L.boite(x-12, x+12, YM-14, YM+14, ZD-140, ZD-126, G); L.boite(xm_-22, xm_+22, YM-20, YM+20, 2040, 2082, G)
    L.rivets([(xm_+u, YM-21, 2062+w) for u in (-14, 0, 14) for w in (-12, 12)], (0, -1, 0), 2.4, G, True)
for x in (-412, -68):
    L.barreau((x, YC-hy(2200)+2, 2180), (x, -128, ZD-50), 12, 12, G)       # console avant
    L.barreau((x, 26, ZD-42), (x, -140, ZD-42), 12, 10, G)
for x in (XM[0], XM[1]): L.boite(x-18, x+18, YM-18, YM+40, 2420, ZD-136, G)
L.fin()
L = Lot('Tablier_rail')
for k, x in enumerate(np.arange(-440, -40, 100.0)):
    L.boite(x, x+99, -140, 215, ZD-10, ZD, 'plaque_sol' if k != 2 else R_)
    L.rivets([(x+u, y, ZD) for u in (8, 90) for y in (-130, -40, 60, 200)], (0, 0, 1), 2.4, G, True)
L.col(-440, -40, -140, 215, ZD-20, ZD); L.fin()
garde_corps([(-440, -92, ZD), (-440, -30, ZD)], 100)
garde_corps([(-440, 36, ZD), (-440, 213, ZD), (-42, 213, ZD)], 100)
plaque_id((-240, -123.97, ZD-105), (0, -1, 0), [('PILE DU RAIL', 8), ('NE RIEN PENDRE AU CHEVÊTRE', 4.2)], 118, 30)
L = Lot('Support_pile'); L.boite(-302, -178, -124, -118, ZD-124, ZD-86, 'tole'); L.boite(-246, -234, -122, 10, ZD-132, ZD-120, G); L.fin()

# --- ce qui sort du fût : la remise aux barres en encorbellement, le trop-plein et sa barbe de glace
def cabane():
    x0, x1, z0, z1 = 40.0, 232.0, 1330.0, 1540.0; yf = YC-hy(z0)-74; yb = YC-hy(z0)+14
    L = Lot('Remise')
    L.boite(x0, x1, yf, yb, z0, z0+7, 'plaque_sol')
    for x in (x0+2, x1-2): L.boite(x-3, x+3, yf, yf+6, z0, z1-24, G); L.barreau((x, yf+4, z0+2), (x, yb-8, z0-88), 8, 8, G, haut=UX); L.boite(x-6, x+6, yb-20, yb-6, z0-100, z0-70, G)
    L.boite(x0, x1-76, yf+1, yf+5, z0+6, z1-30, R_); L.boite(x1-76, x1, yf+1, yf+5, z0+6, z0+80, 'tole'); L.boite(x1-76, x1, yf+1, yf+5, z0+150, z1-24, 'tole')
    L.boite(x1-72, x1-6, yf+3, yf+6, z0+80, z0+150, ('lueur', 1.6))
    for x in (x1-72, x1-50, x1-28, x1-6): L.boite(x-1.5, x+1.5, yf, yf+4, z0+80, z0+150, G)
    for x in (x0, x1-4): L.boite(x, x+4, yf+3, yb, z0+6, z1-30, 'tole')
    for x in np.arange(x0+14, x1-84, 17.0): L.barreau((x, yf, z0+10), (x, yf, z1-34), 3, 2.4, R_, haut=(0, 1, 0), bouts=False)
    L.rivets([(x, yf+.5, z) for x in np.linspace(x0+8, x1-8, 8) for z in (z0+14, z1-36)], (0, -1, 0), 2, G, True)
    plaque4(L, 'zinc', [V3((x0-10, yf-14, z1-30)), V3((x1+10, yf-14, z1-22)), V3((x1+10, yb, z1+8)), V3((x0-10, yb, z1))], V3((0, -.45, 1)).normalized(), 3)
    for x in np.arange(x0+6, x1, 21.0):
        if rng.random() < .7: glacon(L, (x, yf-12, z1-31), float(rng.uniform(10, 40)), float(rng.uniform(1.6, 3.6)))
    for x in (60.0, 74.0, 92.0): L.cyl((x, yf-5, z0-34), (x, yf-5, z0+96), 2, 'acier', 6); L.boite(x-3, x+3, yf-7, yf+2, z0+60, z0+66, G)
    L.fin()
    vapeur((x0+40, yf-4, z1-10), (0, -1, .3), .35, .25, .5, 'vapeur', .12)
cabane()
L = Lot('Trop_plein')
zt_ = 1760.0; xw = XC-hx(zt_)
L.cyl((xw+30, 330, zt_+10), (-436, 330, zt_-6), 9, 'fonte', 10); L.rev([(13, -3), (13, 3)], (xw-4, 330, zt_+1), UX, G, 10); L.rev([(12, -3), (12, 3)], (-428, 330, zt_-5), UX, 'laiton_mat', 10)
L.barreau((xw, 330, zt_-70), (-404, 330, zt_-10), 7, 7, G, haut=UY)
for j in range(46):
    x = float(rng.uniform(-438, -380)) if j % 3 else float(rng.uniform(-430, xw-4)); y = 330+float(rng.uniform(-16, 16))
    glacon(L, (x, y, zt_-10-(j % 3)*2), float(rng.uniform(20, 70))*(2.6 if x < -415 else 1), float(rng.uniform(2.5, 7)))
for j in range(30):
    y = float(rng.uniform(270, 400)); glacon(L, (xw-6, y, zt_-60-float(rng.uniform(0, 40))), float(rng.uniform(20, 90)), float(rng.uniform(3, 8)))
L.boite(xw-8, xw+4, 265, 405, zt_-70, zt_-56, 'porcelaine')
L.fin()
vapeur((-436, 330, zt_-8), (-.3, 0, -1), .7, .06, 1.2, 'goutte')

# ================================================================ 6. les trente niches et leurs coursives (face +X)
RANGS = (428.0, 708.0, 988.0); NY = [186+i*84 for i in range(10)]
MOTS = ('UILE', 'CHAUFF', 'ARBON', 'GODE', '2 TH', 'VAP', 'ROBIN', 'GRAIS', 'BURE', 'PLOMB', 'AYEZ', 'SEAU', 'BOUL', 'ÈDE')
COUL = ('email_bleu', 'peinture_rouge', 'peinture_creme', 'email_blanc', 'peinture_verte', 'peinture_bleue', R_)
N_ = Lot('Niches'); Vt = Lot('Volets'); Tb = Lot('Tabliers'); Po = Lot('Potences'); Cr = Lot('Coursives')
k = 0
for r, z in enumerate(RANGS):
    Cr.boite(258, 420, 136, 1032, z-9, z-3, 'plaque_sol', col=True)
    Cr.boite(414, 422, 136, 1032, z-18, z-2, G)
    for y in np.arange(144, 1040, 126.0):
        xw = XC+hx(z-70); Cr.barreau((xw-4, y, z-13), (418, y, z-13), 7, 9, G); Cr.barreau((xw-2, y, z-78), (398, y, z-18), 6, 6, G, haut=UY)
        Cr.boite(xw-3, xw+6, y-9, y+9, z-90, z-6, G); Cr.boulon((xw+6, y, z-74), UX, 3, G)
    garde_corps([(416, 140, z-3), (416, 960, z-3)], 96, 164, genre='tube')
    for i, y in enumerate(NY):
        hn = 206+float(rng.uniform(-8, 8)); m = ('brique', 'tole', 'tole', R_, 'brique')[int(rng.integers(5))]
        ep = 5
        N_.boite(264, 345, y-41, y-41+ep, z-3, z+hn, m if m != 'brique' else ('brique', .65))
        if i == 9: N_.boite(264, 340, y+37, y+42, z-3, z+hn, 'tole')
        dz = float(rng.uniform(4, 16))
        plaque4(N_, 'zinc' if rng.random() < .6 else R_, [V3((262, y-43, z+hn+dz+8)), V3((362, y-43, z+hn-4)), V3((362, y+43, z+hn-4)), V3((262, y+43, z+hn+dz+8))][::-1], V3((.2, 0, 1)).normalized(), 3)
        N_.boite(270, 274, y-35, y+35, z+2, z+hn-6, 'trou')
        N_.boite(274, 280, y-25, y+25, z+100, z+160, 'tole')                      # dos poli contre le tiède
        N_.boite(274, 278, y-14, y+14, z+108, z+150, 'acier_poli')
        N_.boite(274, 318, y-30, y+30, z+60, z+64, 'tole')
        N_.boite(336, 342, y-37, y+37, z+hn-14, z+hn-6, G)
        N_.rivets([(342.5, y+u, z+hn-10) for u in (-30, 0, 30)], (1, 0, 0), 1.6, G, True)
        # volet taillé dans une réclame : battant sur son gond, rabat levé sur béquille, ou panneau de fortune
        sorte = (i*3+r*2+(i//4)) % 5
        veille = (i+r*3) % 7 == 2
        if veille:
            # volet démonté : une veilleuse, un rideau de mailles à demi tiré
            sorte = -1
            N_.boite(280, 282, y-33, y+33, z+66, z+hn-20, ('lueur', .8))
            N_.cyl((330, y-37, z+hn-24), (330, y+37, z+hn-24), 1.3, G, 6)
            for q in range(4): plaque4(N_, 'mailles', [V3((330+(q % 2)*5, y-36+q*9, z+40)), V3((330+((q+1) % 2)*5, y-27+q*9, z+40)), V3((330+((q+1) % 2)*5, y-27+q*9, z+hn-24)), V3((330+(q % 2)*5, y-36+q*9, z+hn-24))], V3((1, 0, 0)), 1)
        mat = COUL[int(rng.integers(len(COUL)))]
        encre = 'encre' if mat in ('email_blanc', 'peinture_creme') else 'email_blanc'
        hb, ht = z+float(rng.uniform(4, 22)), z+hn-float(rng.uniform(16, 52))
        if sorte < 0: pass
        elif sorte in (0, 1, 3):
            ang = float(rng.choice([0, 8, 24, 52, 96, 140, 162]))
            hinge = V3((343, y-36.5, z+4)); a = math.radians(ang); u = V3((si(a), co(a), 0)); nn = V3((co(a), -si(a), 0)); w = 70.0
            def Q(t, zz, d=0.0): return V3((hinge.x, hinge.y, zz))+u*t+nn*d
            plaque4(Vt, mat, [Q(0, hb), Q(w, hb+float(rng.uniform(-4, 6))), Q(w, ht+float(rng.uniform(-16, 8))), Q(0, ht)], nn, 2.5)
            for zz in (hb+14, ht-24): Vt.barreau(Q(-3, zz, 2), Q(24, zz, 2), 4, 2, G, haut=nn)
            Vt.barreau(Q(8, hb+30, .2), Q(w-22, hb+30, .2), 7, 1, encre, haut=nn)
            T_ = base3(Q(w/2, (hb+ht)/2+10, .15), u, nn); l_ = 62.0
        else:
            ang = float(rng.choice([20, 55, 80])) if sorte == 2 else 0.0
            a = math.radians(ang); zh = z+(150 if sorte == 2 else 118); long_ = 74.0 if sorte == 2 else 100.0
            u = V3((si(a), 0, -co(a))); nn = V3((co(a), 0, si(a)))
            def Q(t, yy, d=0.0): return V3((344, yy, zh))+u*t+nn*d
            plaque4(Vt, mat, [Q(long_, y-35), Q(long_, y+35), Q(0, y+35+float(rng.uniform(-4, 2))), Q(0, y-35)], nn, 2.5)
            Vt.cyl((342, y-41, zh+1), (342, y+41, zh+1), 2, G, 6)
            if sorte == 2: Vt.cyl((340, y+28, zh-60), Q(long_-8, y+28, -1), 1.2, 'acier', 5)
            else:
                Vt.barreau(Q(46, y-38, 1.2), Q(52, y+38, 1.2), 7, 2.4, R_, haut=nn)   # feuillard cloué en travers
            T_ = base3(Q(long_*.34, y, .15), UY, nn); l_ = 62.0
        if sorte >= 0 and rng.random() < .6:
            mot = MOTS[k % len(MOTS)]
            texte(mot, T_, min(19, l_/max(3, len(mot))*1.5), encre, .5)
            k += 1
        # tablier pendu à sa potence : la niche est prise
        if (i*7+r*5) % 10 < 5:
            yy = y+float(rng.uniform(-18, 18)); zz = z+hn-10
            Po.cyl((338, yy, zz), (372, yy, zz), 1.6, G, 6); Po.cyl((370, yy-12, zz), (370, yy+12, zz), 1.4, G, 6); Po.barreau((340, yy, zz-24), (362, yy, zz-1), 2, 2, G)
            h_ = float(rng.uniform(38, 52)); dy = float(rng.uniform(-3, 3))
            plaque4(Tb, 'bitume' if (i+r) % 3 else 'toile', [V3((371, yy-13, zz-h_)), V3((372, yy+15, zz-h_+dy)), V3((370.5, yy+10, zz+.5)), V3((370.5, yy-10, zz+.5))], V3((1, 0, 0)), 1.5)
            Tb.rev([(5, -1), (5, 2)], (371.6, yy, zz-24), UX, 'laiton_mat', 9); Tb.rev([(3.6, 1.6), (3.6, 2.4)], (371.6, yy, zz-24), UX, 'email_blanc', 9)
    N_.col(264, 342, 145, 981, z-3, z+212)
# auvents de tôle tirés au-dessus de la coursive et tuyaux de poêle : la rangée cesse d'être une étagère
L = Lot('Auvents')
for j, (r, i, d) in enumerate(((0, 1, 118), (0, 7, 92), (1, 4, 132), (2, 2, 100), (2, 8, 124))):
    y, z = NY[i], RANGS[r]+212
    P = [V3((338, y-52, z+8)), V3((338+d, y-46, z-24-j*3)), V3((338+d, y+50, z-14)), V3((338, y+44, z+8))]
    plaque4(L, ('tole_rouillee', 'zinc', 'peinture_rouge', 'tole', 'peinture_bleue')[j], P, V3((.3, 0, 1)).normalized(), 2.5)
    for yy in (y-40, y+40):
        L.cyl((340, yy, z-60), (336+d, yy, z-22-j*2), 1.6, G, 5)
for x_, y, z, hh in ((436, 232, 428, 250), (444, 690, 708, 236), (434, 520, 988, 300)):
    L.tube([(330, y, z+150), (x_-10, y, z+162), (x_, y, z+178), (x_, y, z+hh)], 6.5, 'fonte', 8)
    L.rev([(13, 0), (1, 12)], (x_, y, z+hh+5), UZ, 'tole', 9); L.cyl((x_, y, z+hh-1), (x_, y, z+hh+6), 2, G, 5)
    L.barreau((414, y, z+92), (x_, y, z+188), 3, 3, G)
    vapeur((x_, y, z+hh+12), (.3, 0, 1), .25, .15, .7, 'vapeur', .2)
L.fin()

# fermeture des bouts de coursive, échelles d'un rang à l'autre
for z in RANGS: garde_corps([(346, 1030, z-3), (416, 1030, z-3)], 96)
N_.fin(); Vt.fin(); Tb.fin(); Po.fin(); Cr.fin()
def echelle_libre(L, a, b, larg, lat, pas=28.0):
    a, b, lat = V3(a), V3(b), V3(lat).normalized(); d = b-a
    for s in (-1, 1): L.barreau(a+lat*s*larg/2, b+lat*s*larg/2, 5, 5, G, haut=lat)
    for t in np.arange(pas/2, d.length, pas):
        p = a+d.normalized()*t; L.cyl(p-lat*larg/2, p+lat*larg/2, 1.4, 'acier', 5, False)
L = Lot('Echelles')
echelle_libre(L, (424, 1052, 0), (412, 1012, 520), 40, (-1, .3, 0))
echelle_libre(L, (398, 970, 428), (388, 990, 800), 36, (0, 1, 0))
echelle_libre(L, (398, 1012, 708), (388, 990, 1090), 36, (0, 1, 0))
L.col(398, 440, 1030, 1070, 0, 250); L.fin()
for y, z in ((180, 648.0), (600, 928.0), (940, 1208.0)):
    lampe_ampoule((350, y, z-12), (.5, 0, -1), 2.0, puissance=26, portee=3.5)
    L = Lot('Bras_lampe'); L.cyl((336, y, z-4), (352, y, z-13.5), 1.4, G, 6); L.fin()

# ================================================================ 7. la pompe à balancier, dans son redent de la face +X
L = Lot('Redent')
L.boite(226, 262, 556, 906, 0, 372, ('brique', .45), col=True)
for z in (130, 250, 366): L.boite(260, 266, 556, 906, z-5, z+5, G); L.rivets([(266.5, y, z) for y in range(570, 900, 34)], (1, 0, 0), 2, G, True)
L.fin()
XP, YA, ZA = 350.0, 726.0, 262.0; VIT = 1/3; RM = 18.0; DEMI = 130.0; AMP = math.asin(RM/DEMI)
L = Lot('Socle_pompe')
L.boite(262, 436, 560, 930, 0, 34, ('brique', .6), col=True); L.boite(266, 432, 566, 924, 33, 40, 'pierre')
# chevalet du balancier
for s in (-1, 1):
    x = XP+s*30
    L.barreau((x, YA-62, 40), (x, YA-7, ZA), 13, 9, 'fonte', haut=UX); L.barreau((x, YA+62, 40), (x, YA+7, ZA), 13, 9, 'fonte', haut=UX)
    L.boite(x-6, x+6, YA-44, YA+44, 126, 136, 'fonte'); L.boite(x-7, x+7, YA-18, YA+18, ZA-12, ZA+12, 'fonte')
    L.rev([(10, -5), (10, 5)], (x+s*3, YA, ZA), UX, 'bronze', 10); L.rev([(3, 0), (3, 7), (6, 9), (5, 14)], (x, YA, ZA+12), UZ, 'laiton', 7)
    for y in (YA-62, YA+62): L.boite(x-10, x+10, y-14, y+14, 39, 47, 'fonte'); L.boulon((x, y-9, 47), UZ, 3.2, 'acier'); L.boulon((x, y+9, 47), UZ, 3.2, 'acier')
# corps de pompe de bronze, presse-étoupe qui pleure
yp = YA-DEMI
L.rev([(22, 0), (22, 6), (11, 9), (11, 92), (20, 95), (20, 103), (6, 106), (6, 116)], (XP, yp, 40), UZ, 'bronze', 16)
for z in (55, 90, 128): L.rev([(13, -3), (13, 3)], (XP, yp, z), UZ, 'laiton_mat', 16)
for a in range(6): L.boulon((XP+16*co(a*pi/3), yp+16*si(a*pi/3), 143), UZ, 2.6, 'acier')
glacon(L, (XP+9, yp-4, 152), 26, 4); glacon(L, (XP+4, yp+9, 154), 16, 3)
# paliers du volant et cylindre à vapeur couché
yv = YA+DEMI
for x in (XP-26, XP+30):
    L.boite(x-7, x+7, yv-20, yv+20, 40, 98, 'fonte'); L.rev([(10, -8), (10, 8)], (x, yv, 110), UX, 'bronze', 10); L.rev([(2.6, 0), (2.6, 6), (5, 8), (4, 12)], (x, yv, 120), UZ, 'laiton', 7)
L.fin()
# balancier ajouré à têtes d'arc
def P_(y, z): return (y-YA, z-ZA)
bal = pivot('balancier', (XP, YA, ZA), None, UX)
L = Lot('Balancier')
for s in (-1, 1):
    x = XP+s*13
    for z0_, z1_ in ((16, 4), (-16, -4)):
        for t in (-1, 1): L.barreau((x, YA, ZA+z0_*1.3), (x, YA+t*DEMI, ZA+z1_), 8, 6, 'fonte', haut=UX)
    for t in (-1, 1):
        for d in (38, 78):
            L.barreau((x, YA+t*d, ZA-20*(1-d/DEMI)-4), (x, YA+t*d, ZA+20*(1-d/DEMI)+4), 5, 5, 'fonte', haut=UX)
        L.barreau((x, YA+t*DEMI, ZA-12), (x, YA+t*DEMI, ZA+12), 12, 7, 'fonte', haut=UX)
    L.boite(x-4, x+4, YA-12, YA+12, ZA-26, ZA+26, 'fonte')
L.cyl((XP-40, YA, ZA), (XP+40, YA, ZA), 6, 'acier_poli', 10)
for t in (-1, 1): L.cyl((XP-20, YA+t*DEMI, ZA), (XP+20, YA+t*DEMI, ZA), 4, 'acier', 8); L.rev([(6, -2), (6, 2)], (XP+19, YA+t*DEMI, ZA), UX, 'laiton', 8); L.rev([(6, -2), (6, 2)], (XP-19, YA+t*DEMI, ZA), UX, 'laiton', 8)
anime(L.fin(), Matrix(), (XP, YA, ZA), (1, 0, 0), 'bat', VIT, AMP, nom='balancier')
# tige de pompe (opposée) et biellette à coulisse (côté volant)
L = Lot('Tige_pompe')
L.cyl((XP, yp, 120), (XP, yp, ZA-6), 3.2, 'acier_poli', 8); L.boite(XP-8, XP+8, yp-7, yp+7, ZA-12, ZA+4, 'bronze')
anime(L.fin(), Matrix(), (XP, yp, 180), (0, 0, 1), 'glisse', VIT, RM, .5, nom='tige_pompe')
L = Lot('Biellette')
L.cyl((XP, yv, 122), (XP, yv, ZA-6), 4, 'acier', 8); L.boite(XP-8, XP+8, yv-7, yv+7, ZA-12, ZA+4, 'bronze')
for z in (101, 119): L.boite(XP-6, XP+6, yv-30, yv+30, z-3, z+3, 'acier')
for y in (yv-30, yv+30): L.boite(XP-6, XP+6, y-3, y+3, 98, 122, 'acier')
anime(L.fin(), Matrix(), (XP, yv, 180), (0, 0, 1), 'glisse', VIT, RM, 0., nom='biellette')
# volant de 1,2 m, manivelle
L = Lot('Volant')
xv = XP-48
L.rev([(52, -9), (59, -9), (60, -6), (60, 6), (59, 9), (52, 9), (52, -9)], (xv, yv, 110), UX, 'fonte', 28, False)
L.rev([(55, 9.2), (58, 9.2), (58, 10)], (xv, yv, 110), UX, 'acier_poli', 28, False)
for a in range(6):
    t = a*pi/3+.3; L.barreau((xv, yv+8*co(t), 110+8*si(t)), (xv, yv+54*co(t), 110+54*si(t)), 9, 6, 'peinture_rouge', haut=UX)
L.rev([(14, -12), (14, 12)], (xv, yv, 110), UX, 'fonte', 12)
L.cyl((xv-10, yv, 110), (XP+36, yv, 110), 5, 'acier', 10)
L.boite(XP-14, XP-8, yv-7, yv+RM+8, 101, 119, 'acier'); L.cyl((XP-12, yv+RM, 110), (XP+9, yv+RM, 110), 4, 'acier_poli', 8); L.rev([(6.5, 0), (5, 3)], (XP+8, yv+RM, 110), UX, 'laiton', 8)
L.boulon((XP+36, yv, 110), UX, 5, 'laiton')
anime(L.fin(), Matrix(), (xv, yv, 110), (1, 0, 0), 'tourne', VIT, nom='volant')
L = Lot('Cylindre_vapeur')
ycyl = YA+10
L.rev([(16, 0), (17, 3), (13, 6), (13, 62), (17, 65), (16, 68)], (XP+30, ycyl, 110), UY, 'tole', 14)
for y in (ycyl+14, ycyl+34, ycyl+54): L.rev([(14.2, -2), (14.2, 2)], (XP+30, y, 110), UY, 'laiton_mat', 14)
L.boite(XP+18, XP+42, ycyl+8, ycyl+60, 40, 96, 'fonte')
L.boite(XP+24, XP+36, yv-44, yv-40, 98, 122, 'acier'); L.fin()
L = Lot('Piston_vapeur'); L.cyl((XP+30, ycyl+55, 110), (XP+30, yv-4, 110), 3, 'acier_poli', 8); L.boite(XP+22, XP+38, yv-8, yv+4, 103, 117, 'bronze')
anime(L.fin(), Matrix(), (XP+30, yv-10, 110), (0, 1, 0), 'glisse', VIT, RM, .25, nom='piston_vapeur')
L = Lot('Coulisse_piston'); L.cyl((XP+8, yv+RM, 110), (XP+32, yv+RM, 110), 2.5, 'acier', 8); L.boite(XP+27, XP+33, yv-4, yv+RM+4, 104, 116, 'acier')
anime(L.fin(), Matrix(), (XP+30, yv, 110), (0, 1, 0), 'glisse', VIT, RM, .25, nom='renvoi')
# tuyauteries : Capillaire -> cylindre, échappement, aspiration, refoulement jusqu'à la gouttière
conduite([(XP+30, 940, 40), (XP+30, 940, 180), (XP+30, ycyl+20, 180), (XP+30, ycyl+20, 122)], 3.2, 'cuivre', coude=9)
robinet((XP+30, 940, 120), (0, 0, 1), (1, 0, 0), 3.4)
cadran(repere((XP+44, 848, 196), (1, 0, 0)), 9, 8, 6, 4, animer=(.12, VIT*2)); conduite([(XP+30, 848, 180), (XP+40, 848, 196), (XP+49, 848, 196)], 1.2, 'laiton')
conduite([(XP+38, ycyl+8, 100), (428, ycyl+8, 100), (428, ycyl+8, 40), (428, 934, 40)], 4.5, 'fonte', coude=10)
vapeur((428, 930, 44), (.3, 1, .5), .5, .12, 1.0, 'vapeur', .33)
vapeur((XP+8, yp, 150), (0, 0, -1), .5, .05, .6, 'goutte')
conduite([(XP, yp-18, 56), (XP, 566, 56), (268, 566, 56), (268, 556, 56)], 6, 'fonte', coude=12)
mont = [(XP, yp+16, 66), (296, yp+16, 66), (290, 584, 140), (290, 1000, 190), (XC+hx(360)+20, 1012, 330)]
mont += [(XC+hx(z)+20, 1012, z) for z in (700, 1050, 1350, 1600, 1900, 2150, 2280)]
mont += [(XC+hx(2320)+24, 1020, 2318)]
tuyau('Tuyau_montant', coudes(mont, 14), 7.5, 'fonte', lisse=False, n=10)
L = Lot('Colliers_montant')
for z in np.arange(470, 2240, 157.0):
    x = XC+hx(z)+20; L.rev([(9.5, -5), (9.5, 5)], (x, 1012, z), UZ, 'laiton_mat' if int(z) % 3 == 0 else G, 10); L.barreau((x-22, 1012, z), (x, 1012, z), 8, 5, G); L.boulon((x, 1003.2, z), (0, -1, 0), 2.4, 'acier')
for z in (640, 1270, 1900): x = XC+hx(z)+20; L.rev([(12, -4), (12, 4)], (x, 1012, z), UZ, 'fonte', 10);
L.fin()
lampe_ampoule((276, 790, 330), (.6, 0, -1), 2.4, puissance=70, portee=6)
L = Lot('Bras_pompe'); L.cyl((262, 790, 340), (276, 790, 330.6), 1.6, G, 6); L.fin()
plaque_id((262.03, 660, 215), (1, 0, 0), [('POMPE DES BAINS', 5.5), ('20 COUPS PAR MINUTE', 3.6), ('CLAPET COLLÉ, TOUR PERDUE', 3.0)], 92, 36)
ancre('poste', (415, 960, 0), (-.6, -1, 0), metier='graisseur de pompe')

# --- le fond : local de ramonage, plus bas, sous son toit de tôle
L = Lot('Local')
L.boite(-44, 436, 930, 1108, 0, 236, ('brique', .5), col=True)
L.boite(60, 180, 1107, 1114, 6, 150, G); L.boite(68, 172, 1112, 1117, 14, 142, 'tole'); L.rivets([(x, 1117.5, z) for x in (76, 164) for z in (24, 78, 132)], (0, 1, 0), 2.6, G, True)
L.barreau((130, 1119, 78), (158, 1119, 78), 4, 4, 'laiton', haut=UY)
for x in (-40, 240, 432): L.boite(x-12, x+12, 1106, 1116, 0, 236, ('brique', .8))
for x in np.arange(-44, 436, 80.0):
    plaque4(L, R_ if int(x) % 3 == 0 else 'tole', [V3((x, 1118, 234)), V3((x+80, 1118, 234)), V3((x+80, 928, 292)), V3((x, 928, 292))][::-1], V3((0, .26, 1)).normalized(), 3)
    L.barreau((x, 1118, 238), (x, 930, 296), 5, 4, G)
L.fin()
echelle(pan((300, 1108, 0), (0, 1, 0)), 0, 0, 300, crinoline=False)
L = Lot('Echelle_fut')
zz = [290, 700, 1050, 1500, 1900, 2150, 2330]
for a, b in zip(zz, zz[1:]):
    pa, pb = (300 if a < 300 else 150, YC+hy(a)+30, a), (150, YC+hy(b)+30, b)
    pa = (150, pa[1], a); echelle_libre(L, pa, pb, 42, (1, 0, 0))
    L.barreau((129, YC+hy(a)+4, a+30), (129, YC+hy(a)+32, a+30), 4, 4, G); L.barreau((171, YC+hy(a)+4, a+30), (171, YC+hy(a)+32, a+30), 4, 4, G)
for z in np.arange(560, 2300, 90.0):
    y = YC+hy(z)+30
    L.tube([(150+34*co(t), y+34*si(t), z) for t in np.linspace(0, pi, 7)], 1.8, G, 4)
L.fin()

# ================================================================ 7 bis. la roue-compteur en façade : chaque tour d'eau est facturé
WX, WY, WZ, WR = 40.0, 108.0, 930.0, 138.0
L = Lot('Roue_compteur')
for y in (WY-24, WY+24):
    L.rev([(WR-13, -4), (WR, -4), (WR, 4), (WR-13, 4), (WR-13, -4)], (WX, y, WZ), UY, 'fonte', 28, False)
    for a in range(8):
        t = a*pi/4+.2; L.barreau((WX+12*co(t), y, WZ+12*si(t)), (WX+(WR-10)*co(t), y, WZ+(WR-10)*si(t)), 10, 6, 'peinture_rouge', haut=UY)
    L.rev([(19, -7), (19, 7)], (WX, y, WZ), UY, 'bronze', 12)
L.rev([(WR-11, -30), (WR-2, -30), (WR-2, -28), (WR-11, -28), (WR-11, -30)], (WX, WY, WZ), UY, 'peinture_creme', 28, False)   # jante de devant peinte : on compte les tours de la rue
for a in range(16):
    t = a*pi/8
    def Qr(r, da, y): return V3((WX+r*co(t+da), y, WZ+r*si(t+da)))
    P = [Qr(WR-34, 0, WY-24), Qr(WR-4, .2, WY-24), Qr(WR-4, .2, WY+24), Qr(WR-34, 0, WY+24)]
    nn = (P[1]-P[0]).cross(P[3]-P[0]).normalized(); plaque4(L, 'zinc' if a % 5 else 'tole_rouillee', P, nn, 3)
L.cyl((WX, WY-46, WZ), (WX, WY+62, WZ), 7, 'acier_poli', 10)
anime(L.fin(), Matrix(), (WX, WY, WZ), (0, 1, 0), 'tourne', .09, nom='roue_compteur')
yf = lambda z: YC-hy(z)
L = Lot('Chassis_roue')
for y in (WY-40, WY+52):
    L.boite(WX-176, WX+176, y-5, y+5, WZ-9, WZ+9, G)
    L.rivets([(WX+u, y-5.5, WZ) for u in (-164, -130, -96, 96, 130, 164)], (0, -1, 0), 3, 'acier', True)
for x in (WX-170, WX+170):
    L.barreau((x, WY-40, WZ), (x, yf(WZ)+4, WZ), 13, 13, G)
    L.barreau((x, WY-36, WZ-8), (x, yf(WZ-150)+4, WZ-170), 10, 10, G)
    L.boite(x-16, x+16, yf(WZ)-6, yf(WZ)+2, WZ-22, WZ+22, G); L.boite(x-12, x+12, yf(WZ-170)-6, yf(WZ-170)+2, WZ-186, WZ-154, G)
# boîte à tambours en bout d'arbre, son cadran et l'ordre du tarif
L.boite(WX-30, WX+30, WY-66, WY-44, WZ-27, WZ+27, 'fonte')
for x in (-23, 23):
    for z in (-20, 20): L.boulon((WX+x, WY-66, WZ+z), (0, -1, 0), 3, 'laiton')
# auge d'arrivée depuis les gradins, nappe d'eau, bac de reprise
ya = yf(WZ+165)+8
L.boite(WX-70, WX-26, WY-18, ya, WZ+154, WZ+159, 'cuivre')
for x in (WX-70, WX-30): L.boite(x, x+4, WY-18, ya, WZ+158, WZ+176, 'cuivre')
L.barreau((WX-48, yf(WZ+100)+2, WZ+96), (WX-48, WY+4, WZ+155), 8, 8, G, haut=UX)
for x in np.linspace(WX-62, WX-32, 4): L.cyl((x, WY-19, WZ+156), (x+4, WY-22, WZ+112), 1.6, 'vitre_sale', 5, False)
L.boite(WX-160, WX+150, WY-34, yf(WZ-170)+2, WZ-176, WZ-170, 'tole')
L.boite(WX-160, WX+150, WY-38, WY-34, WZ-176, WZ-152, 'zinc')
for x in (WX-160, WX+146): L.boite(x, x+4, WY-34, yf(WZ-170)+2, WZ-170, WZ-152, 'zinc')
for x in np.arange(WX-148, WX+140, 17.0):
    if rng.random() < .8: glacon(L, (x, WY-36, WZ-174), float(rng.uniform(12, 62)), float(rng.uniform(2.2, 5.5)))
L.fin()
cadran(repere((WX, WY-65.6, WZ), (0, -1, 0)), 17, 100, 70, 63, animer=(.01, .5))
plaque_id((WX+108, WY-45.2, WZ), (0, -1, 0), [('CHAQUE TOUR', 9), ('EST FACTURÉ', 9)], 82, 30)
conduite([(WX-154, WY, WZ-173), (-150, WY, WZ-173), (-150, 116, WZ-200), (-150, 116, 150), (-150, 134, 104)], 6.5, 'zinc', coude=12)
L = Lot('Colliers_retour')
for z in (300, 520, 680):
    L.rev([(8.5, -4), (8.5, 4)], (-150, 116, z), UZ, G, 9); L.barreau((-150, 116, z), (-150, max(132, yf(z)+3) if z > 420 else 134, z), 4, 4, G)
L.fin()
vapeur((WX-20, WY-30, WZ-140), (0, -.2, -1), .7, .08, 1.3, 'goutte')
lampe_ampoule((WX-170, WY-52, WZ-14), (.6, .2, -1), 2.6, puissance=60, portee=5)
L = Lot('Bras_roue'); L.cyl((WX-170, WY-42, WZ-5), (WX-170, WY-53, WZ-13), 1.6, G, 6); L.fin()

# --- la réserve de coupure : une cuve sur consoles, toit conique, en charge sur le tuyau montant
TX, TY, TR = XC+hx(1760)+62, 420.0, 100.0
L = Lot('Reserve')
L.rev([(14, 1222), (26, 1232), (TR, 1330), (TR, 1762), (TR+8, 1766), (TR+8, 1780), (.5, 1782)], (TX, TY, 0), UZ, 'tole', 16, False)
L.rev([(TR+18, 1778), (TR+16, 1786), (30, 1878), (12, 1884), (10, 1904), (.5, 1914)], (TX, TY, 0), UZ, 'zinc', 16, False)
for z, m in ((1332, G), (1444, G), (1556, R_), (1668, G), (1752, G)):
    L.rev([(TR, -6), (TR+4, -5), (TR+4, 5), (TR, 6)], (TX, TY, z), UZ, m, 16, False)
    L.rivets([(TX+(TR+4)*co(a), TY+(TR+4)*si(a), z) for a in np.linspace(-2.2, 2.2, 13)], (1, 0, 0), 2.6, 'acier', True)
for a in (-1.25, -.4, .5, 1.3): L.barreau((TX+(TR+1)*co(a), TY+(TR+1)*si(a), 1334), (TX+(TR+1)*co(a), TY+(TR+1)*si(a), 1750), 5, 4, R_, haut=(co(a), si(a), 0))
for y in (TY-82, TY+82):
    L.boite(XC+hx(1330)-6, TX+52, y-7, y+7, 1312, 1330, G)
    L.barreau((XC+hx(1140)+2, y, 1140), (TX+44, y, 1314), 13, 13, G, haut=UY)
    L.barreau((XC+hx(1760)-6, y, 1745), (TX-TR*.62, y, 1745), 10, 10, G)
    L.boite(XC+hx(1140)-6, XC+hx(1140)+8, y-14, y+14, 1118, 1162, G)
# niveau : un tube de verre et son flotteur, que la rue peut lire
L.cyl((TX+TR+10, TY-30, 1370), (TX+TR+10, TY-30, 1720), 4.5, 'vitre_sale', 8)
L.cyl((TX+TR+10, TY-30, 1370), (TX+TR+10, TY-30, 1505), 3, 'peinture_rouge', 6)
for z in (1370, 1720): L.boite(TX+TR-12, TX+TR+15, TY-37, TY-23, z-8, z+8, 'laiton')
L.boite(TX+TR+2, TX+TR+5, TY+4, TY+62, 1500, 1590, 'email_blanc')
texte('EAU DE', base3((TX+TR+5.6, TY+33, 1564), UY, UX), 17, 'encre'); texte('COUPURE', base3((TX+TR+5.6, TY+33, 1530), UY, UX), 13, 'encre')
for k_ in range(7): glacon(L, (TX+16*co(k_), TY+16*si(k_), 1234), float(rng.uniform(30, 90)), float(rng.uniform(2.5, 6)))
L.fin()
conduite([(XC+hx(1700)+20, 1012, 1700), (XC+hx(1700)+62, 1000, 1700), (XC+hx(1700)+62, TY+TR+40, 1700), (TX, TY+TR-4, 1700)], 7, 'fonte', coude=16)
L = Lot('Colliers_reserve')
for y in (640, 840):
    L.rev([(9.5, -4), (9.5, 4)], (XC+hx(1700)+62, y, 1700), UY, G, 9); L.barreau((XC+hx(1700)-2, y, 1700), (XC+hx(1700)+56, y, 1700), 6, 6, G)
L.fin()

# ================================================================ 8. treuil, mât de lampe, ce qui pend
L = Lot('Treuil')
zt = ZC+8; yt = 130.0
for x in (232, 318):
    L.boite(x-5, x+5, yt-34, yt+34, zt, zt+10, G); L.barreau((x, yt-28, zt+8), (x, yt, zt+66), 8, 7, G, haut=UX); L.barreau((x, yt+28, zt+8), (x, yt, zt+66), 8, 7, G, haut=UX)
    L.rev([(9, -6), (9, 6)], (x, yt, zt+66), UX, 'bronze', 10)
L.cyl((224, yt, zt+66), (340, yt, zt+66), 4, 'acier', 8)
L.cyl((240, yt, zt+66), (310, yt, zt+66), 17, 'fonte', 14)
L.rev([(19, 0), (19, 46)], (252, yt, zt+66), UX, 'mailles', 14)
# flèche jusqu'au bord et poulie
L.barreau((280, yt, zt+8), (424, yt, zt+112), 10, 9, G, haut=UY); L.barreau((350, yt, zt+2), (382, yt, zt+80), 8, 6, G, haut=UY)
L.rev([(16, -4), (13, -2), (13, 2), (16, 4)], (426, yt, zt+106), UY, 'fonte', 14); L.rev([(4, -8), (4, 8)], (426, yt, zt+106), UY, 'laiton', 8)
L.cyl((275, yt, zt+85), (424, yt, zt+122), 1.6, 'acier', 5, False); L.cyl((434, yt, zt+106), (434, yt, 1600), 1.6, 'acier', 5, False)
L.fin()
T1 = repere((330, yt, zt+66), (1, 0, 0))
roue('Treuil_roue', 2, 30, 5, T1, 'laiton_mat', trou=4)
T2, _ = engrener(T1, 2, 30, 12, math.radians(200))
roue('Treuil_pignon', 2, 12, 5.5, T2, 'acier', trou=2)
L = Lot('Treuil_manivelle'); p = T2.translation
L.cyl((308, p.y, p.z), (346, p.y, p.z), 2, 'acier', 8); L.barreau((344, p.y, p.z), (344, p.y-22, p.z-12), 5, 4, G, haut=UX); L.cyl((343, p.y-22, p.z-12), (360, p.y-22, p.z-12), 2.4, 'laiton', 8)
L.barreau((318, p.y, p.z), (318, yt, zt+40), 6, 4, G, haut=UX); L.fin()
# la charge qui monte : une plaque de persienne neuve, saisie à l'élingue
L = Lot('Charge')
L.rev([(3, 0), (5, -8), (2, -16)][::-1], (434, yt, 1600), UZ, 'fonte', 7)
for s in (-1, 1): L.cyl((434, yt, 1584), (426, yt+s*34, 1540), 1.2, 'acier', 5, False)
L.boite(422, 430, yt-44, yt+44, 1500, 1540, 'tole'); L.boite(421, 431, yt-40, yt+40, 1516, 1522, G); L.fin()
# mât de lampe
L = Lot('Mat')
L.cyl((355, 100, ZC-4), (355, 100, ZC+282), 5, G, 8, r2=3); L.boite(341, 369, 86, 114, ZC-4, ZC+8, G)
L.cyl((355, 100, ZC+270), (402, 100, ZC+276), 2.2, G, 6); L.cyl((355, 100, ZC+225), (388, 100, ZC+272), 1.6, G, 6)
for a in (.6, 3.6): L.cyl((355, 100, ZC+170), (355+70*co(a), 100+60*si(a)+30, ZC+8), 1, 'acier', 5, False)
L.rev([(5, 0), (6, 4), (.4, 14)], (355, 100, ZC+282), UZ, 'laiton', 8)
L.fin()
lanterne((402, 100, ZC+274), 14, 140, 14)

# ================================================================ 9. à hauteur d'yeux : conduites des bains, compteurs, plaques, usure
for x, m, lig in ((-110, 'laine_laitier', ('42 DEGRÉS', 'DES BAINS')), (-68, 'cuivre', ('22 DEGRÉS', 'AUX BAINS'))):
    conduite([(x, 30, -4), (x, 30, 205), (x, 30, 215), (x, 120, 215), (x, 150, 215)], 11 if m == 'laine_laitier' else 8, m, coude=24)
    L = Lot('Frettes')
    for z in (26, 80, 134, 188): L.rev([(12.4 if m == 'laine_laitier' else 9.4, -2), (12.4 if m == 'laine_laitier' else 9.4, 2)], (x, 30, z), UZ, G if z != 80 else 'laiton_mat', 10)
    L.boite(x-20, x+20, 12, 48, 0, 8, 'pierre', col=True); L.col(x-11, x+11, 19, 41, 8, 200); L.fin()
    plaque_id((x, 19.0 if m == 'laine_laitier' else 22.0, 105), (0, -1, 0), [(lig[0], 3.6), (lig[1], 3)], 30, 15)
    L = Lot('Patte_plaque'); L.boite(x-3, x+3, 18.9 if m == 'laine_laitier' else 21.9, 25, 102, 108, G); L.fin()
robinet((-68, 30, 150), (0, 0, 1), (0, -1, 0), 8.5)
cadran(repere((-110, 17.5, 162), (0, -1, 0)), 11, 60, 45, 42, animer=(.02, .7))
L = Lot('Piquage'); L.cyl((-110, 30, 162), (-110, 12, 162), 2.4, 'laiton', 8); L.fin()
vapeur((-68, 20, 150), (0, -1, .4), .4, .08, .8, 'vapeur', .2)
compteur(A, 180, 130, .65, genre='courant', graine=3)
L = Lot('Scellement'); L.cyl((380, 61, 134), (380, 49, 134), 3, 'fonte', 8); L.fin()
affiche(D, -190, 150, 'tarif_seau', 46)
affiche(A, -30, 150, 'graf_tient', 34, cadre=None)
plaque_id((440.03, 37+340, 262), (1, 0, 0), [('TOUR TIÈDE', 7), ('PROPRIÉTÉ DE LA COMPAGNIE', 3)], 96, 26)
plaque_id((110, 56.97, 282), (0, -1, 0), [('LANTERNE ROUGE :', 6), ('RESTEZ OÙ VOUS ÊTES.', 5.4)], 118, 30)
L = Lot('Support_plaques'); L.boite(48, 172, 57, 61, 264, 300, 'tole'); L.fin()
applique(D, 130, 268, 'hublot', 60, graine=2)
applique(A, -215, 270, 'gaz', 70, 7, graine=5)
boite_livrets(D, -215, 118)
ancre('interaction', (446, 220, 146), (1, 0, 0), action='regle')
# gouttière du règlement : un fer plat où poser goupilles et clou de rechange
L = Lot('Sous_regle'); L.boite(440, 447, 186, 256, 122, 126, G); L.boite(440, 446, 184, 258, 160, 166, 'zinc'); L.fin()
# --- la face de l'entrée : ce qu'on y touche, de la porte au coin
compteur(D, -212, 150, .4, genre='vapeur', graine=7)
L = Lot('Scellement_d'); L.cyl((439, 98, 154), (452, 98, 154), 3, 'fonte', 8); L.fin()
# conduite de retour tiède à hauteur de dos, calorifugée, et son robinet à boire l'huile
conduite([(438, 62, 98), (452, 62, 98), (452, 96, 98), (452, 176, 98)], 5.5, 'laine_laitier', coude=8)
L = Lot('Tiede_ferrures')
for y in (80, 130, 172): L.rev([(6.8, -2), (6.8, 2)], (452, y, 98), UY, G, 10); L.barreau((438, y, 98), (450, y, 98), 4, 4, G)
L.col(440, 459, 62, 180, 88, 108)
L.fin()
robinet((452, 118, 98), (0, 1, 0), (1, 0, 0), 4.2)
# crochets numérotés : la burette de chaque dormeur
L = Lot('Crochets')
L.boite(439, 444, 262, 302, 168, 178, G)
for i, y in enumerate((268, 282, 296)):
    L.tube([(442, y, 172), (449, y, 170), (450, y, 165), (447, y, 163)], .8, 'acier_poli', 5)
    if i != 1:
        m = ('laiton_mat', 'fer_blanc')[i//2]
        L.rev([(5, 0), (5.6, 12), (2, 16), (1.6, 20)], (447, y, 143), UZ, m, 9); L.tube([(447, y, 162), (447, y, 166)], .7, m, 5)
L.fin()
# marteau, clavettes et rustines pendus au mur du redent : la réparation de fortune
L = Lot('Outils')
L.boite(261, 265, 862, 902, 188, 194, G); L.boite(261, 265, 582, 640, 188, 194, G)
for y, l_ in ((868, 56), (884, 44), (897, 62)):
    L.cyl((266, y, 191), (266, y, 191-l_), 1.6, 'acier', 7); L.boite(263, 270, y-7, y+7, 189-l_-6, 191-l_, 'fonte' if y != 884 else 'acier_poli')
for y in (590, 612, 632):
    L.tube([(263, y, 192), (268, y, 188), (268, y, 180)], .7, G, 4); L.rev([(8, 0), (8, 1.4)], (261.4, y, 171), UX, R_ if y == 612 else 'tole', 9)
L.fin()
# potence du tablier « il reste une niche » (façade, à 3,1 m) : platine sur le mur
L = Lot('Platine_potence'); L.boite(328, 352, 58, 61, 298, 334, 'tole'); L.boulon((332, 58, 302), (0, -1, 0), 2.6, 'acier'); L.boulon((348, 58, 330), (0, -1, 0), 2.6, R_); L.fin()
ancre('accroche', (340, 0, 310), (0, -1, 0), sorte='tablier')
ancre('file', (505, 370, 0), (-1, 0, 0), rang=0); ancre('file', (505, 450, 0), (0, -1, 0), rang=1)
# rapiéçages et coulures, seau retourné, tas de glace cassée au pied des persiennes
rapiecage(A, -212, 110, 50, 70, R_, 2); rapiecage(A, 185, 210, 54, 40, 'tole', 8); rapiecage(D, -30, 200, 60, 46, 'brique', 4)
descente(A, 228, 0, 330, 5.5, 'zinc', graine=3)
purge(A, -195, 215, 45, 4, .3)
conduite([(-44, 48, 218), (20, 48, 232), (228, 48, 232)], 3.4, 'cuivre', coude=8)
L = Lot('Colliers_eau')
for x in (-40, 70, 190): L.barreau((x, 48, 222 if x < 0 else 232), (x, 61, 222 if x < 0 else 232), 4, 4, G); L.rev([(5, -2), (5, 2)], (x, 48, 219 if x < 0 else 232), UX, G, 8)
L.fin()
L = Lot('Glace')
for _ in range(36):
    x = float(rng.uniform(-420, -135)); y = float(rng.uniform(70, 118)); s = float(rng.uniform(2.5, 8))
    if -325 < x < -259 or -222 < x < -155: continue
    L.rev([(s, 0), (s*.7, s*.6), (.3, s*.9)], (x, y, -.3), V3((float(rng.uniform(-.4, .4)), float(rng.uniform(-.4, .4)), 1)), 'porcelaine', 5, False)
L.fin()
depot(-430, -330, 66, 120, .2, 7, 'neige', 3); depot(190, 420, 1112, 1128, .2, 5, 'cendre', 2)

exporter(dict(titre='La tour tiède', resume='Réfrigérant des bains, douze gradins de pluie, trente niches d\'insolvables et la pile du rail aérien', fiche='docs/ville/interieurs/tour-tiede.md'), taille=(880, 1280, 2680), tolerer=('Graduation', 'Filament', 'Ampoule', 'Applique_verre_ambre', 'Applique_lampe', 'Texte'))   # Texte : lettres peintes à plat à 0,5 mm de la tôle, que le contrôle (recoupement de triangles) ne voit pas toucher
