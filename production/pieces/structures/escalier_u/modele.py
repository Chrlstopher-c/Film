"""Escalier de secours en U, un niveau de 3,6 m, empilable contre une façade (VIL-ARCHI-STRU-08, 01, 04, 07).
Repère : dos en y = 0 (la façade), tout le reste vers -Y. Palier mural à z = 0 (celui du module du dessous) et à z = 360, palier de poste à z = 180 au bout (y -450 à -720).
Effort : volées -> limons -> sommiers -> quatre poteaux-descentes (au sol) et, côté mur, deux consoles à tirant.
Condensats : les poteaux les descendent, purge au pied. Vapeur : colonne contre le mur avec lyre et purgeur. Charge : le palier du bout pèse sur un arbre qui tire l'aiguille.
Passages : un train d'engrenages compte les marches payées. Le module se raccorde à lui-même : poteaux et conduites de z = 0 à 360, brides à chaque joint."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from archi import *; from machines import *; from machines import anime; from export import exporter
demarrer('escalier_u', 'structure'); rg = np.random.default_rng(417)

XA, LG, XP = 75., 124., 137.                     # axe des volées, largeur, axe des poteaux
Y1, Y2, Y3 = -150., -450., -720.                 # fin du palier mural, début et fin du palier de poste
ZM, HN = 180., 360.
YF, YP = -460., -710.                            # poteaux avant et du bout
F0 = pan((0, 0, 0))                              # façade : X le long, sortie vers -Y

def rail(pts, pas=130., lisses=(58.,), nom='Rail'):
    """garde-corps léger : montants carrés, lisse de fer, main courante de laiton (collision par tronçon)"""
    L = Lot(nom); P = [V3(p) for p in pts]
    for i, (a, b) in enumerate(zip(P, P[1:])):
        d = b-a; n = max(1, round(math.hypot(d.x, d.y)/pas))
        for k in range(n+1 if i == len(P)-2 else n):
            q = a.lerp(b, k/n); L.cyl(q-UZ*1.5, q+UZ*108, 1.8, 'fer_noir', 4, False)
        L.cyl(a+UZ*108, b+UZ*108, 2.3, 'laiton_mat', 6)
        for h in lisses: L.cyl(a+UZ*h, b+UZ*h, 1.2, 'fer_noir', 4, False)
        T = base3(a, d, UZ); ln = d.length; L.barreau(a+UZ*5, b+UZ*5, .6, 9, 'fer_noir', bouts=False); L.col(-2, 2, 0, ln, 0, 108) if False else None
        boite_col((ln/2, 0, 55), (ln, 4, 110), T)
    L.fin()

# ================= volées (marches 18 x 30, dix par volée)
escalier(dec(F0, -XA, Y1, 0)@Matrix.Rotation(math.pi, 4, 'Z'), LG, 10, (18., 30.), gc='')     # monte vers -Y, à gauche
escalier(dec(F0, XA, Y2, ZM), LG, 10, (18., 30.), gc='')                                      # revient vers le mur, à droite

for x, y0, y1, z0 in ((-XA, Y1, Y2, 0), (XA, Y2, Y1, ZM)):
    s_ = 1 if y1 > y0 else -1
    for u in (-63.5, 63.5): rail([(x+u, y0+s_*6, z0+18), (x+u, y1-s_*2, z0+ZM)])

# nez usés : le milieu et le bord droit du montant brillent, une marche descellée a été reprise
U = Lot('Nez_uses')
for i in range(10):
    z = (i+1)*18; yA = Y1-i*30; yB = Y2+i*30
    for y_, x0, z_, s in ((yA+1.6, -XA-2, z, -1), (yB-1.6, XA+2, ZM+z, 1)):
        w = 22+rg.uniform(-6, 10); U.boite(x0-w, x0+w*.6, y_-1.4, y_+1.4, z_-.3, z_+.55, 'acier_poli', '-z')
        U.boite(x0+s*26, x0+s*52, y_-1.2, y_+1.2, z_-.3, z_+.4, 'acier_poli', '-z') if i % 3 == 1 else None
U.fin()
P = Lot('Marche_reprise'); y = Y1-5*30-15; P.boite(-XA-50, -XA+8, y-12, y+12, 6*18-.4, 6*18+.9, 'tole_rouillee'); P.rivets([(-XA-50+u, y+v, 6*18+.9) for u in (4, 54) for v in (-8, 8)], (0, 0, 1), 1.4, 'laiton'); P.fin()

# ================= paliers
plancher(-139, 139, Y3, Y2, ZM, pas=(92, 135), graine=3)
plancher(-139, 139, Y1, -2, HN, pas=(92, 148), graine=7)
P = Lot('Rapiecage'); P.boite(34, 104, -648, -588, ZM-.6, ZM+1.1, 'tole_rouillee'); P.rivets([(u, v, ZM+1.1) for u in (39, 57, 80, 99) for v in (-643, -593)], (0, 0, 1), 1.3, 'bronze'); P.fin()
depot(-134, -96, Y3+4, Y3+40, ZM+.2, 2.5, 'cendre', 4); depot(96, 134, -30, -3, HN+.2, 2.5, 'cendre', 9)

# garde-corps des paliers
rail([(-138.5, -4, HN), (-138.5, Y1+4, HN)]); rail([(138.5, -4, HN), (138.5, Y1+4, HN)])
rail([(-11.5, Y1-.5, HN), (11.5, Y1-.5, HN)])
rail([(-138.5, Y2-6, ZM), (-138.5, Y3+3, ZM), (138.5, Y3+3, ZM), (138.5, Y2-6, ZM)], pas=140, lisses=(36., 72.))
rail([(-11.5, Y2-3, ZM), (11.5, Y2-3, ZM)])

# ================= ossature : quatre poteaux-descentes, sommiers, consoles, croix
for x in (-XP, XP):
    for y, c in ((YF, 14), (YP, 16)):                               # caisson riveté creux : âme et deux ailes
        Pt = Lot('Poteau'); a = c/2; Pt.boite(x-a, x+a, y-a, y+a, 0, HN, 'fer_noir', '-z+z', col=True)
        for u in (-1, 1): Pt.boite(x+u*a*.62, x+u*(a+1), y-a-.9, y-a+.4, 4, HN-4, 'fer_noir')
        Pt.fin()
for y in (YF, YP): poutre_i((-XP, y, 162), (XP, y, 162), 14, 8)
for x in (-XP, XP): poutre_i((x, YP, 162.3), (x, YF, 162.3), 13.6, 7)
poutre_i((-XP, Y1+4, 344), (XP, Y1+4, 344), 13, 8)
console(F0, -XP, 357, 150); console(F0, XP, 357, 150)
C = Lot('Croix')
for x in (-XP-6, XP+6):                                             # contreventement des joues, sous le palier
    for a, b in (((YF, 24), (YP, 156)), ((YP, 24), (YF, 156))):
        C.cyl((x, a[0], a[1]), (x, b[0], b[1]), 1.3, 'fer_noir', 5, False)
    C.boite(x-1.8, x+1.8, (YF+YP)/2-6, (YF+YP)/2+6, 84, 96, 'fonte')
    for y in (YF, YP): [C.boite(x-1.5, x+1.5, y-9, y+9, z-7, z+7, 'fer_noir') for z in (24, 156)]
for x in (-XP, XP): C.cyl((x*1.045, YF, 352), (x*1.045, YP-6, 352), 1.6, 'fer_noir', 4, False)   # tirants de tête, repris par le niveau du dessus
C.cyl((-XP-6, YP-6, 352), (XP+6, YP-6, 352), 1.6, 'fer_noir', 4, False)
C.cyl((-XP, YP-9, 156), (XP, YP-9, 24), 1.2, 'fer_noir', 5, False)  # une seule diagonale en façade, retendue par un tendeur
C.rev([(2.6, -10), (3.4, -7), (3.4, 7), (2.6, 10)], (0, YP-9, 90), V3((2*XP, 0, -132)).normalized(), 'laiton', 8)
C.fin()
R_ = Lot('Rivets_poteaux')
for x in (-XP, XP):
    R_.rivets([(x+u, YP-8.6, z) for u in (-5.5, 5.5) for z in np.arange(40, HN-20, 46)], (0, -1, 0), 1.2, 'fer_noir', True)
    R_.boite(x-6, x+6, YP-9.2, YP-8, 58, 76, 'laiton_mat') if x < 0 else None
R_.fin()
# brides de joint entre niveaux, huit boulons à tête carrée
B = Lot('Brides')
for x in (-XP, XP):
    for y, c in ((YF, 14), (YP, 16)):
        for z0 in (0, HN-3):
            B.boite(x-c*.9, x+c*.9, y-c*.9, y+c*.9, z0, z0+3, 'fonte')
            [B.boite(x+u*c*.68-1.6, x+u*c*.68+1.6, y+v*c*.68-1.6, y+v*c*.68+1.6, z0-1 if z0 else z0+2.5, z0+.5 if z0 else z0+4, 'acier') for u, v in ((-1, -1), (1, 1))]
B.fin()

# ================= colonne de vapeur contre le mur, lyre de dilatation, purgeur
XV, YV = -144., -9.
T = Lot('Colonne_vapeur'); pts = [(XV, YV, 0), (XV, YV, 196), (XV, -40, 196), (XV, -40, 250), (XV, YV, 250), (XV, YV, HN)]
T.tube(coudes(pts, 11), 5.2, 'cuivre', 6, bouts=False)
T.cyl((XV, YV, 70), (XV, YV, 164), 7.6, 'tole', 10)                       # calorifuge à hauteur de main
for z in (72, 100, 134, 162): T.rev([(8.2, -1.5), (8.2, 1.5)], (XV, YV, z), UZ, 'laiton_mat', 10)
for z in (30, 186, 300, 346):
    T.rev([(6.2, -2), (6.6, 0), (6.2, 2)], (XV, YV, z), UZ, 'fer_noir', 10); T.boite(XV-2, XV+2, YV, 0, z-2.5, z+2.5, 'fer_noir'); T.boite(XV-7, XV+7, -1.6, 0, z-7, z+7, 'fonte')
for z in (0, HN-3): T.rev([(5, 0), (9, 0), (9, 3), (5, 3)], (XV, YV, z), UZ, 'fonte', 10, False)
T.cyl((XV, YV, 46), (XV, -26, 46), 2.4, 'cuivre', 7); T.rev([(2, -15), (6, -12), (6.5, 8), (3, 12)], (XV, -26, 36), UZ, 'laiton', 10); T.cyl((XV, -26, 21), (XV, -26, 6), 1.5, 'cuivre', 6); T.cyl((XV, -26, 6), (XV+5, -31, 4), 1.5, 'cuivre', 6)
T.boite(XV-4, XV+4, -.6, 0, 2, 24, 'pierre')                                # coulure de calcaire
T.fin(); volant((XV, -26, 52), (0, 0, 1), 6, bras=3, tige=6)
vapeur((XV+6, -32, 4), (.6, -.7, -.2), debit=.35, taille=.08, vitesse=.7, rythme=.3)
vapeur((XV, -26, 2), (0, 0, -1), debit=.4, taille=.03, vitesse=.6, genre='goutte', rythme=.5)

# purge des poteaux : coude, robinet, eau qui tombe
D = Lot('Purges')
for x, y in ((-XP, YP), (XP, YP)):
    D.cyl((x, y-8, 44), (x, y-17, 44), 2.6, 'fonte', 8); D.cyl((x, y-17, 46), (x, y-17, 14), 2.6, 'fonte', 8); D.rev([(2.6, -3), (4, -1), (4, 1), (2.6, 3)], (x, y-17, 30), UZ, 'laiton', 8); D.boite(x-6, x+6, y-18.2, y-15.8, 29, 31, 'laiton')
D.fin(); vapeur((XP, YP-17, 13), (0, 0, -1), debit=.5, taille=.03, vitesse=.5, genre='goutte', rythme=.4)
vapeur((-XP, YF, 8), (-.8, -.3, .2), debit=.2, taille=.06, vitesse=.5, rythme=.15)

# ================= peson : le palier du bout pèse (STRU-07)
A = Lot('Arbre_peson'); A.cyl((-XP, -585, 157), (XP+8, -585, 157), 2.4, 'acier_poli', 8)
for x in (-XP, XP):
    A.boite(x-6, x+6, -591, -579, 151, 163, 'bronze')
for x in (-90, 90): A.boite(x-3, x+3, -640, -585, 153, 158, 'acier'); A.cyl((x, -636, 158), (x, -636, 178), 1.1, 'acier', 6)
A.boite(XP+6, XP+10, -590, -580, 138, 160, 'acier'); A.cyl((XP+8, -585, 141), (XP+8, YP-14, 141), 1.3, 'acier', 6)
for y in (-650,): A.boite(XP+5, XP+11, y-2, y+2, 136, 146, 'bronze'); A.boite(XP-1, XP+6, y-2, y+2, 139, 143, 'fer_noir')
A.cyl((XP+8, YP-14, 141), (XP, YP-14, 141), 1.3, 'acier', 6); A.fin()
Q = repere((XP, YP-7.4, 141), (0, -1, 0)); C = Lot('Cadran_peson', Q)
C.rev([(15, 0), (16.2, 3), (16.2, 6), (13.8, 7), (13.4, 4.2)], (0, 0, 0), UZ, 'laiton', 14, False); C.rev([(13.6, 4), (13.6, 4.4)], (0, 0, 0), UZ, 'email_blanc', 14)
for k in range(17):                                                  # 0 à 800 kg, rouge au-delà de 600
    t = math.radians(225-270*k/16); r0 = 8.4 if k % 4 == 0 else 10.4; w = .4
    C.add('encre_rouge' if k > 12 else 'encre', [(q*math.cos(t)-e*w*math.sin(t), q*math.sin(t)+e*w*math.cos(t), 4.42) for q, e in ((r0, 1), (r0, -1), (13.8, -1), (13.8, 1))], [(0, 1, 2, 3)])
C.rev([(1.6, 4.3), (1.4, 5.6), (.3, 6)], (0, 0, 0), UZ, 'laiton', 6); C.fin()
t = math.radians(225-270*120/800); C = Lot('Aiguille', Q); C.add('encre', [(x*math.cos(t)-y*math.sin(t), x*math.sin(t)+y*math.cos(t), 5.) for x, y in ((-3.5, -.7), (10.8, 0), (-3.5, .7))], [(0, 1, 2)]); anime(C.fin(), Q, (0, 0, 0), (0, 0, 1), 'bat', .4, .05, nom='aiguille_peson')

# ================= compteur de passages : la marche payée tire un cliquet, le train compte
R_ = train_mural(pan((-XP, YP-8, 0)), 7, 126, dents=(14, 36, 14), angles=(-55., -5.), tours=.12, m=.4, grille=True, marge=6., detail=0)
K = Lot('Tringle_compte'); K.cyl((-XP-8, -600, 158), (-XP-8, YP-14, 158), 1.1, 'acier', 6); K.cyl((-XP-8, YP-14, 158), (-XP-4, YP-14, 134), 1.1, 'acier', 6); K.boite(-XP-10, -XP-5, -604, -596, 154, 163, 'bronze'); K.boite(-XP-10, -XP-5, -603, -597, 160, 178, 'fer_noir'); K.fin()

# ================= palier de poste : banc, borne d'appoint, trop-plein
S = Lot('Banc'); S.boite(24, 118, -712, -682, ZM+43, ZM+47, 'fer_noir'); [S.boite(24+j*19, 39+j*19, -712, -682, ZM+46.6, ZM+48.4, 'laiton_mat' if j == 2 else 'tole_rouillee' if j == 4 else 'tole') for j in range(5)]
for x in (30, 70, 112): S.boite(x-2, x+2, -710, -684, ZM-.6, ZM+43, 'fer_noir'); S.cyl((x, -684, ZM+22), (x, -712, ZM+43), 1.2, 'fer_noir', 5, False)
S.fin(); boite_col((71, -697, ZM+24), (94, 30, 48)); ancre('assise', (71, -695, ZM+48), (0, 1, 0))
# borne d'appoint sur le poteau du bout, câble sur porcelaine
N = Lot('Borne'); N.boite(-XP+7, -XP+30, -718, -701, ZM+84, ZM+118, 'peinture_verte'); N.boite(-XP+11, -XP+27, -701.3, -699.6, ZM+88, ZM+114, 'laiton_mat'); N.cyl((-XP+19, -700, ZM+102), (-XP+19, -696, ZM+102), 3.6, 'laiton', 10); N.boite(-XP+17, -XP+21, -699.6, -696.6, ZM+92, ZM+96, 'porcelaine')
N.tube(coudes([(-XP+19, -712, ZM+118), (-XP+19, -712, ZM+140), (-XP, -701, ZM+150), (-XP, -701, HN)], 5), 1.2, 'fer_noir', 5); N.fin()
N = Lot('Cable_bas'); N.tube(coudes([(-XP, -701, 0), (-XP, -701, 156), (-XP, -701, ZM+150)], 5), 1.2, 'fer_noir', 5); N.fin()
ancre('prise_courant', (-XP+19, -695, ZM+102), (0, 1, 0))
ancre('interaction', (-XP+40, -670, ZM+100), (-.4, -1, 0), action='recharger')

# ================= bardage de fortune côté droit : une joue de tôle contre le vent d'est
J = Lot('Joue_tole')
for j, (a, b, m, dz) in enumerate(((-702, -640, 'tole', 0), (-641, -566, 'peinture_verte', 7), (-567, -498, 'tole_rouillee', -3))):
    J.boite(141+j*.5, 142.4+j*.5, a, b, ZM+14+dz, ZM+104+dz, m); J.rivets([(142.6+j*.5, y_, z_) for y_ in (a+5, b-5) for z_ in (ZM+20+dz, ZM+98+dz)], (1, 0, 0), 1.6, 'bronze')
    J.boite(138.5, 142+j*.5, a+12, a+18, ZM+66+dz, ZM+72+dz, 'fer_noir')
J.fin()

# ================= eau : gouttière de rive du palier et descente vers le poteau
G = Lot('Gouttiere'); G.boite(-134, 136, Y3-9, Y3-1, ZM-13, ZM-10, 'cuivre'); G.boite(-134, 136, Y3-10, Y3-9, ZM-13, ZM-6, 'cuivre'); [G.boite(x-1, x+1, Y3-9, Y3+4, ZM-7, ZM-5, 'fer_noir') for x in (-100, -20, 60, 120)]
G.tube(coudes([(132, Y3-6, ZM-12), (132, Y3-6, 164), (148, -701, 150), (148, -701, 122), (141, -701, 114)], 6), 2.6, 'zinc', 6); G.fin()
vapeur((-100, Y3-8, ZM-14), (0, 0, -1), debit=.3, taille=.02, vitesse=.4, genre='goutte', rythme=.3)

# ================= lampes, plaques
def luminaire(p, bras_):
    L = Lot('Bras_lampe'); L.tube(coudes([bras_, (p[0], bras_[1], bras_[2]), (p[0], p[1], bras_[2]), (p[0], p[1], p[2]+4)], 5), 1.4, 'fer_noir', 6); L.rev([(9, -1), (6, 3), (1.0, 6)], (p[0], p[1], p[2]+6), UZ, 'tole', 10, False); L.fin()
    B = Lot('Ampoule'); B.rev([(2.4, 6), (2.4, 0), (1.2, -.5)], (p[0], p[1], p[2]), UZ, 'laiton', 6); B.rev([(1.3, .5), (3.6, -3), (3.6, -6.5), (.4, -9)], (p[0], p[1], p[2]), UZ, 'lueur', 7); B.fin(); lampe((p[0], p[1], p[2]-7), puissance=45., portee=6.5)
luminaire((XP-14, YP-24, 298), (XP, YP-6, 338))
luminaire((-98, -48, 312), (-XP+1, -1, 345))
affiche(pan((-60, Y3+1.5, 0), (0, 1, 0)), 0, ZM+52, 'cons_je_monte', 46, cadre='fonte', graine=2)
affiche(pan((XP, YF+6.6, 0), (0, 1, 0)), 0, ZM+128, 'cons_plancher', 30, cadre=None, graine=5)
plaque_id((XP+8.2, -704, 222), (1, 0, 0), [('ESC. 4-0412', 3.2), ('PURGEZ AU MATIN', 2.1), ('GEL À VOS FRAIS', 2.1)], 30, 16)
plaque_id((-XP, YF+7.0, 132), (0, 1, 0), [('ESSAYÉ 600 KG', 1.7), ('AN 84', 1.7)], 13, 9)

# ================= accès
for p_, n_ in (((-XA, -300, 90), (0, -1, 0)), ((0, -590, ZM), (1, 0, 0)), ((XA, -300, ZM+90), (0, 1, 0))):
    ancre('chemin', p_, n_, charge_kg=600)
ancre('file', (-XA, -30, 0), (0, -1, 0), rang=0); ancre('file', (XA, -30, HN), (0, -1, 0), rang=1)
ancre('regard', (XP, -735, 141), (0, 1, 0))
ancre('interaction', (-XA, -60, 100), (0, -1, 0), action='monter_escalier')
ancre('interaction', (XA, -60, HN+100), (0, -1, 0), action='descendre_escalier')
if os.environ.get('COMPTE'):
    import collections; c = collections.Counter()
    for o in bpy.context.scene.objects:
        if o.type == 'MESH': c[o.name.split('.')[0]] += sum(len(p.vertices)-2 for p in o.data.polygons)
    print(c.most_common(45))
exporter(dict(titre='Escalier de poste en U', resume='Un niveau d\'escalier de fer empilable : deux volées, un palier de poste, peson et compteur de passages', fiche='docs/ville/architecture/structures-et-passerelles.md'), taille=(300, 720, 0))
