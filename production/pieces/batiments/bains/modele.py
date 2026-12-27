"""Les bains de détartrage des Trois-Marteaux, 12,4 x 19,8 x 14,4 m, rue des Chandeliers (façade -Y), rue du Puisard (+X), rue des Rivets (arrière).
Cinq corps : W chaufferie basse à machine à volant et balancier de pompe ; C halle de la cuve à voûte vitrée et vestibule de 3 m ;
E tour des condenseurs, bâche de cuivre en tête ; cour des adoucisseurs ouverte sur le Puisard ; R séchoirs à sheds et haute cheminée.
Vapeur : Capillaire (angle ouest) -> vanne -> machine à volant -> échappement -> conduite sur la façade -> colonnes de condensation -> bâche basse.
Eau : cour (adoucisseurs, chaux) -> balancier -> bâche de cuivre du toit -> cuve de détartrage de la halle -> égout. Fumée : haute cheminée."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from archi import *; from machines import *; from export import exporter
demarrer('bains', 'batiment')
_mur = mur
def mur(*a, **k): return _mur(*a, **{'pas': 300., 'detail': 0, **k})
_fen = fenetre
def fenetre(*a, **k): return _fen(*a, **{'detail': 0, **k})
V = 'brique_vernissee'
g = np.random.default_rng(417)

def coulure(M, x, z, h, w=9, k=0):
    """traînée de calcaire : filets effilés et croûte à l'endroit de la fuite"""
    L = Lot('Calcaire_%d' % k, M)
    for i in range(6):
        u = x+float(g.uniform(-w, w)); hh = h*float(g.uniform(.25, .85)); e = float(g.uniform(.8, 2.4)); y = -.7-i*.09
        L.add('laine_laitier', [(u-e, y, z), (u+e, y, z), (u+e*.55+float(g.uniform(-2, 2)), y, z-hh*.5), (u+float(g.uniform(-2.5, 2.5)), y, z-hh)], [(0, 3, 2, 1)])
    for i in range(5): u = x+float(g.uniform(-w, w)); e = float(g.uniform(3, 6)); L.boite(u-e, u+e, -2.2-i*.1, .5, z-float(g.uniform(3, 9)), z+float(g.uniform(0, 3)), 'laine_laitier', '+y')
    L.fin()

# =========================================================== C. HALLE DE LA CUVE (x -330..200)
CX, HW = -65., 530.
MC = pan((CX, 0, 0))
bP = baie(0, 0, 216, 318, 'arc', 42, True)
bV = baie(0, 420, 430, 425, 'cintre', verre='verre')
mur(MC, HW, 880, [bP, bV], V, 36, V, arcs='brique', relief=6., detail=1, pas=260., suie=.25)
verriere(MC, bV, (108, 140), fond=False, graine=4, forts=1, detail=0, w=5.5)
soubassement(MC, HW, 62, 8, 'pierre', [bP])
bandeau(MC, HW, 366, 'brique', 'dents', [bP, bV])
bandeau(MC, HW, 872, 'pierre', 'larmier')
for x in (-250, 250): pilastre(MC, x, 62, 860, 34, 13, 'brique', 'pierre', table=True)
for x in (-118, 118): pilastre(MC, x, 62, 345, 20, 10, 'brique', 'pierre', base=True, table=False)
halle(MC, 0, HW, 1300, 880, 235, 'arc', murs='', vitre=True, debord=42, lanterneau=True, allumee=.6, graine=2)
# flancs de la halle
Mg = pan((-330, 668, 0), (-1, 0, 0)); Bg = [baie(u, 650, 76, 130, 'arc') for u in (-460, -120, 230, 470)]
mur(Mg, 1264, 300, Bg, 'brique', 36, z=580, chants='')
for i, b in enumerate(Bg): fenetre(Mg, b, (2, 3), graine=i, allumee=.35)
Md = pan((200, 930, 0), (1, 0, 0)); Bd = [baie(u, 560, 100, 170, 'arc') for u in (-200, 40, 260)]+[baie_porte(-160, 'P2'), baie(150, 170, 120, 130, 'arc')]
mur(Md, 740, 880, Bd, V, 36, chants='', suie=.35)
for i, b in enumerate(Bd):
    if i != 3: fenetre(Md, b, (3, 4), graine=10+i, allumee=.3, usure=.22)
porte(Md, Bd[3], 'fermee', 'peinture_verte', matricule='', graine=2, detail=1, fond=True)
Mt = pan((200, 280, 0), (1, 0, 0)); mur(Mt, 560, 300, [], 'brique', 26, z=580, col=False)   # raccord halle / tour (dans la tour)
# fond de la halle
MH = pan((CX, 1301, 0), (0, 1, 0)); mur(MH, HW+4, 300, [], 'brique', 30, z=580, chants='')

# =========================================================== le vestibule, 3 m de profondeur
sol_carreau(-294, 164, 34, 336, .3, 'carreau_ciment', 'pierre', graine=3, usure=.08)
S = Lot('Seuil'); S.boite(CX-112, CX+112, -16, 36, -6, 1.2, 'pierre', '-z', col=True)
S.boite(CX-78, CX+78, 46, 150, .2, 1.6, 'mailles', '-z')
for u in np.arange(CX-74, CX+76, 12): S.boite(u, u+3, 46, 150, 1.4, 2.6, 'fer_noir', '-z')
S.fin()
cloison(pan((CX, 343, 0), (0, -1, 0)), 462, 380, [baie_porte(0, 'P3')], 14, V, 'email_bleu', 'carreau_ciment')
porte(pan((CX, 343, 0), (0, -1, 0)), baie_porte(0, 'P3'), 'fermee', 'peinture_bleue', matricule='VI-0311', graine=5, detail=1, fond=True)
cloison(pan((-301, 186, 0), (1, 0, 0)), 300, 380, [], 14, V, 'email_bleu', 'carreau_ciment')
cloison(pan((171, 186, 0), (-1, 0, 0)), 300, 380, [], 14, V, 'email_bleu', 'carreau_ciment')
plancher(-300, 170, 36, 350, 385, 'plaque_sol', 3., solives=True, col=True)
# deux vantaux de fonte rabattus contre les murs intérieurs
for s in (-1, 1):
    L = Lot('Vantail_%d' % (s+1)); x = CX+s*106
    L.boite(x-4, x+4, 34, 138, 4, 268, 'peinture_verte', col=True)
    for z in (30, 150, 250): L.boite(x-6, x+6, 34, 138, z-6, z+6, 'fonte')
    for y in (60, 112): L.boite(x-6, x+6, y-2, y+2, 4, 268, 'fonte')
    L.rev([(16, -6), (16, 6), (12, 7)], (x, 86, 195), UX, 'laiton_mat', 14, False); L.rev([(11.5, 3.6), (.2, 6.6)], (x, 86, 195), UX, 'vitre_sale', 12)
    L.cyl((x-s*7, 118, 100), (x-s*7, 118, 126), 2.2, 'laiton', 8); [L.boite(min(x-s*7, x), max(x-s*7, x), 116, 120, z-2, z+2, 'laiton') for z in (103, 123)]
    for z in (24, 140, 255): L.rivets([(x-s*6.4, y, z) for y in np.arange(44, 136, 15)], -UX*s, 1.6, 'laiton_mat')
    L.fin()
# bancs chauffés, crochets
banc_veine(pan((-301, 185, 0), (1, 0, 0)), 0, 130, graine=1)
banc_veine(pan((171, 232, 0), (-1, 0, 0)), 0, 150, graine=2)
def crochets(M, x0, x1, z, k):
    L = Lot('Crochets_%d' % k, M)
    L.boite(x0-6, x1+6, -5, 0, z-5, z+5, 'fer_noir'); L.boite(x0-6, x1+6, -28, -5, z+22, z+25, 'fer_noir')
    for i, u in enumerate(np.linspace(x0, x1, int((x1-x0)/30)+1)):
        L.tube([(u, -4, z), (u, -14, z-1), (u, -17, z-8), (u, -12, z-13)], 1.3, 'laiton', 5)
        L.boite(u-6, u+6, -1.2, .2, z+8, z+17, 'laiton_mat')
        r = (i*7+k) % 6
        if r == 0: L.boite(u-4, u+4, -14.5, -11.5, z-13.5, z-11, 'fer_noir'); L.rev([(3, -12), (11, -20), (13, -40), (10, -56), (2, -60)], (u, -13, z), UZ, 'cuivre', 10, False)          # calotte pendue
        elif r == 2:
            for j in range(10): L.boite(u-(1.4 if j % 2 else .5), u+(1.4 if j % 2 else .5), -14, -11, z-18-j*4.4, z-12-j*4.4, 'mailles')
            L.boite(u-9, u+9, -19, -8, z-80, z-56, 'tole')
        elif r == 4: L.boite(u-10, u+10, -18, -5, z-62, z-12, 'toile'); L.boite(u-11, u+11, -19, -18, z-52, z-47, 'laiton_mat')
    L.fin()
crochets(pan((-301, 215, 0), (1, 0, 0)), -90, 90, 188, 1)
crochets(pan((171, 232, 0), (-1, 0, 0)), -66, 66, 188, 2)
# comptoir, rayonnage de fioles, tenancier
MB = pan((CX, 343, 0), (0, -1, 0))
comptoir(dec(MB, y=-64), -166, 108, 100, 46, 'zinc', 'fonte', graine=3)
rayonnage(dec(MB, y=-2), 160, 108, 225, 5, 30, True, graine=7)
compteur(MB, -176, 232, .7, graine=5)
plaque_id((CX-166, 342.95, 205), (0, -1, 0), [('VIDEZ VOTRE CUVE', 7.5), ('PAYEZ AVANT LE BAIN', 6)], 112, 30, 'email_blanc')
panneau('cons_tete_chaude', (CX+157, 343, 222), (0, -1, 0), 46)
suspension((CX-100, 190, 383), 100, 90, 7.5)
suspension((CX+90, 150, 383), 90, 80, 7.)
ancre('interaction', (CX-166, 250, 105), (0, -1, 0), action='payer_bain')
ancre('porte', (CX, 18, 0), (0, -1, 0), classe='P4', largeur=200, vers='interieur')
L = Lot('Bouche_sol'); L.boite(CX-34, CX+34, 212, 280, .2, 1.2, 'fonte', '-z')          # avaloir de l'eau de bain, traces blanches autour
for u in range(-28, 30, 8): L.boite(CX+u-2, CX+u+2, 218, 274, 1.1, 2., 'fer_noir', '-z')
for i in range(9): u, v = float(g.uniform(-52, 52)), float(g.uniform(-44, 48)); L.boite(CX+u-7, CX+u+9, 246+v-4, 246+v+5, .2, .7, 'porcelaine', '-z')
L.fin()
# tuyau de vidange sous le plafond du vestibule, qui goutte
conduite([(-290, 300, 352), (150, 300, 352), (150, 324, 352), (150, 324, 8)], 7., 'cuivre', coude=12)
conduite([(-40, 300, 352), (-40, 300, 384)], 7., 'cuivre', coude=5)
vapeur((150, 318, 14), (-.3, -1, 0), .25, .15, .4, 'vapeur', .2); vapeur((-250, 300, 340), (0, 0, -1), .2, .05, .4, 'goutte', .4)

# =========================================================== la chambre de cuve (au-dessus du vestibule)
L = Lot('Chambre_cuve'); L.boite(-300, 170, 560, 566, 385, 875, V, '-z'); L.boite(-300, -294, 36, 560, 385, 875, V); L.boite(164, 170, 36, 560, 385, 875, V)
L.boite(-300, 170, 556, 561, 500, 512, 'email_bleu', '+y')
for u in (-268, 140): L.boite(u-8, u+8, 540, 556, 388, 870, 'fonte')
for z in (622, 760): L.boite(-300, 170, 548, 556, z-5, z+5, 'fer_noir'); L.rivets([(u, 547, z) for u in np.arange(-285, 160, 38)], -UY, 2, 'laiton_mat')
L.fin()
CY, R = 268., 168.
C = Lot('Cuve_cuivre')
C.rev([(R*.8, 383), (R, 420), (R, 668), (R+8, 674), (R+10, 690), (R-2, 694), (R-10, 684), (R-10, 650)], (CX, CY, 0), UZ, 'cuivre', 30, False)
for z in (426, 510, 594, 660):
    C.rev([(R-1, z-6), (R+4, z-5), (R+4, z+5), (R-1, z+6)], (CX, CY, 0), UZ, 'laiton_mat' if z in (660, 426) else 'fer_noir', 30, False)
    for t in np.arange(30)*math.tau/30: C.rivets([(CX+(R+4)*math.cos(t), CY+(R+4)*math.sin(t), z)], (math.cos(t), math.sin(t), 0), 2.6, 'bronze', True) if math.sin(t) < .3 else None
for t in (-2.55, -1.95, -1.19, -.59):
    C.cyl((CX+(R+2)*math.cos(t), CY+(R+2)*math.sin(t), 426), (CX+(R+2)*math.cos(t), CY+(R+2)*math.sin(t), 660), 2.6, 'fer_noir', 5)
C.rev([(R-11, 660), (.2, 662)], (CX, CY, 0), UZ, 'verre_ambre', 24)
for t, m in ((-2.1, 'tole_rouillee'), (-.95, 'zinc')):
    C.boite(-34, 34, -R-5.5, -R+4, 450 if t < -1.5 else 530, 492 if t < -1.5 else 576, m, T=Matrix.Translation((CX, CY, 0))@Matrix.Rotation(t+math.pi/2, 4, 'Z'))
C.col(CX-R*.7, CX+R*.7, CY-R*.7, CY+R*.7, 388, 690); C.fin()
# trou d'homme, niveau à verre, vanne de vidange sur la face
T_ = Lot('Trappe_cuve')
T_.rev([(34, 0), (34, 7), (27, 9), (26, 14), (8, 17), (.2, 18)], (CX+70, CY-154, 470), -UY, 'fonte', 16)
for t in np.arange(10)*math.tau/10: T_.boulon((CX+70+29*math.cos(t), CY-163, 470+29*math.sin(t)), -UY, 2.6)
T_.cyl((CX-70, CY-R+2, 450), (CX-70, CY-R+2, 640), 3.4, 'verre', 8); T_.cyl((CX-70, CY-R+2, 448), (CX-70, CY-R+2, 560), 2.0, 'porcelaine', 6)
for z in (446, 645): T_.boite(CX-76, CX-64, CY-R-4, CY-R+14, z-5, z+5, 'laiton')
T_.fin()
# tartre : boue blanche qui déborde du rebord
for i, t in enumerate((-2.4, -1.75, -1.3, -.8)):
    L = Lot('Tartre_%d' % i); q = Matrix.Translation((CX, CY, 0))@Matrix.Rotation(t+math.pi/2, 4, 'Z')
    for j in range(6):
        u = -22+j*8+float(g.uniform(-3, 3)); hh = float(g.uniform(14, 52)); L.boite(u-2.6, u+2.6, -R-12, -R-6, 692-hh*.5, 694, 'laine_laitier', T=q); L.boite(u-1.5, u+1.5, -R-6.5, -R-3, 694-hh, 694-hh*.4, 'laine_laitier', T=q)
    L.fin()
vapeur((CX-60, CY-40, 670), (0, 0, 1), .9, .7, .45, 'vapeur', 0); vapeur((CX+80, CY+40, 670), (0, 0, 1), .7, .6, .35, 'vapeur', .25)
# potence à panier : la corbeille de pièces monte et descend dans le bain
L = Lot('Potence_panier')
L.boite(-300, 170, CY-14, CY+2, 836, 858, 'fonte'); L.boite(-300, 170, CY-18, CY+6, 832, 838, 'fer_noir')
for u in (CX-58, CX+58): L.rev([(17, -8), (17, -4), (10, -3), (10, 3), (17, 4), (17, 8)], (u, CY-24, 832), UY, 'bronze', 14, False); L.boite(u-5, u+5, CY-32, CY-16, 830, 850, 'fer_noir')
L.fin()
P_ = Lot('Panier')
for z in (628, 668, 720): P_.rev([(50, z-3), (55, z-3), (55, z+3), (50, z+3)], (CX, CY-24, 0), UZ, 'laiton_mat', 20, False)
for t in np.arange(20)*math.tau/20: P_.cyl((CX+52*math.cos(t), CY-24+52*math.sin(t), 626), (CX+52*math.cos(t), CY-24+52*math.sin(t), 722), 1.3, 'fer_noir', 4)
for u, v, r_, m in ((-18, 8, 16, 'laiton'), (14, -12, 13, 'bronze'), (22, 18, 11, 'cuivre'), (-20, -20, 10, 'acier')):
    P_.rev([(r_*.4, 628), (r_, 634), (r_, 664), (r_*.7, 670), (r_*.3, 684)], (CX+u, CY-24+v, 0), UZ, m, 10, False)
for s in (-1, 1):
    P_.tube([(CX+s*55, CY-24, 718), (CX+s*58, CY-24, 760)], 2.4, 'fer_noir', 5)
    for j in range(16): P_.boite(CX+s*58-(3 if j % 2 else 1), CX+s*58+(3 if j % 2 else 1), CY-27 if not j % 2 else CY-25, CY-21 if not j % 2 else CY-23, 758+j*6.4, 766+j*6.4, 'mailles')
anime(P_.fin(), Matrix(), (CX, CY-24, 690), (0, 0, 1), 'glisse', .09, 30, nom='panier')
# brasseur : train d'engrenages sur la face de la halle, devant la cuve
L = Lot('Platine_brasseur'); L.barreau((-258, 80, 474), (-142, 80, 622), 14, 12, 'fonte', -UY); L.barreau((-258, 80, 622), (-142, 80, 474), 14, 12, 'fonte', -UY); L.rev([(17, -7), (17, 7)], (-226, 80, 510), UY, 'bronze', 12); L.boite(-240, -224, 86, 266, 500, 516, 'fer_noir'); L.boite(-180, -164, 86, 170, 500, 516, 'fer_noir')
for x in (-254, -146):
    for z in (478, 620): L.boulon((x, 76, z), -UY, 3.4)
L.fin()
train('Train_brasseur', base3((-226, 66, 510), UX, -UY), [(2.0, 14, 40, 70.0), (2.0, 14, 30, -15.0)], .5)
barre('Arbre_brasseur', (-226, 62, 510), (-226, 92, 510), 3.6, 'acier_poli')
lampe((-240, 108, 640), 300, (1., .62, .30), 9., groupe='atelier'); lampe((125, 105, 560), 260, (1., .6, .28), 7., groupe='atelier')
for x, z in ((-240, 640), (125, 560)):
    L = Lot('Globe_cuve_%d' % int(x)); L.rev([(1, -14), (11, -8), (12, 4), (6, 12), (2, 14)], (x, 130, z), UZ, 'lampe', 10); L.cyl((x, 130, z+12), (x, 130, z+34), 1.2, 'fer_noir', 5); L.boite(min(x, -296 if x < CX else 166), max(x, -296 if x < CX else 166), 128, 132, z+30, z+35, 'fer_noir'); L.fin()

# =========================================================== seuil : portique, enseigne, lanternes
L = Lot('Portique')
for s in (-1, 1):
    x = CX+s*136
    L.rev([(15, 0), (15, 34), (10, 44), (8, 60), (7, 250), (10, 272), (14, 280)], (x, -30, 0), UZ, 'fonte', 14, False)
    for t in np.arange(8)*math.tau/8: L.cyl((x+8.6*math.cos(t), -30+8.6*math.sin(t), 62), (x+7.6*math.cos(t), -30+7.6*math.sin(t), 248), 1.3, 'fonte', 4)
    L.rev([(9, 92), (10.5, 95), (10.5, 130), (9, 133)], (x, -30, 0), UZ, 'laiton_mat', 14, False)     # polie par les épaules
    L.boite(x-18, x+18, -48, 2, 278, 290, 'fonte'); L.boite(x-5, x+5, -34, 2, 250, 280, 'fonte')
    L.col(x-12, x+12, -42, -18, 0, 280)
L.boite(CX-160, CX+160, -52, 2, 326, 336, 'zinc'); L.boite(CX-154, CX+154, -48, -40, 290, 326, 'fer_noir')
for u in np.arange(CX-150, CX+151, 20): L.boite(u-3, u+3, -50, -48, 281, 292, 'peinture_verte')
L.fin()
plaque_id((CX, -50, 362), (0, -1, 0), [('BAINS DE DÉTARTRAGE', 25)], 316, 46, 'email_blanc')
L = Lot('Pattes_enseigne')
for s in (-1, 0, 1): L.boite(CX+s*140-4, CX+s*140+4, -50, -42, 334, 348, 'fer_noir'); L.cyl((CX+s*140, -46, 372), (CX+s*140, 2, 392), 2, 'fer_noir', 6)
for s in (-1, 1): L.tube([(CX+s*90, 0, 420), (CX+s*90, -54, 412), (CX+s*90, -64, 398)], 1.8, 'laiton', 6); L.rev([(2, 4), (14, -8), (14, -10), (3, -2)], (CX+s*90, -64, 396), UZ, 'peinture_verte', 12, False)
L.fin()
for s in (-1, 1): lampe((CX+s*90, -64, 386), 45, (1., .66, .3), 3.5, d=(0, .5, -1), angle=130.)
plaque_id((CX+136, -38, 160), (0, -1, 0), [('VIDEZ VOTRE CUVE', 2.2), ('AVANT DE DESCENDRE', 1.9)], 24, 12)
for s in (-1, 1):
    applique(pan((CX+s*136, -30, 0)), 0, 222, 'gaz', 85, 8.5, sail=26, graine=s+2)
vapeur((CX, 8, 300), (0, -1, .35), 1.0, .45, .55, 'vapeur', .35)      # la buée sort par le haut de la porte
vapeur((CX-90, 2, 12), (0, -1, .15), .4, .3, .35, 'vapeur', 0)

# =========================================================== E. LA TOUR DES CONDENSEURS (x 200..620)
TX = 410.
ME = pan((TX, 0, 0))
Be = [baie(150, 112, 56, 122, 'arc', 12), baie(-168, 420, 56, 150, 'cintre'), baie(166, 420, 64, 64, 'rond'),
      baie(166, 640, 56, 150, 'cintre'), baie(-168, 700, 66, 66, 'rond'), baie(-168, 880, 54, 110, 'arc', 12), baie(168, 872, 54, 110, 'arc', 12)]
mur(ME, 420, 1063, Be, V, 36, arcs='brique', relief=5., detail=1, pas=260., suie=.2)
for i, b in enumerate(Be):
    if b['genre'] == 'rond': oeil_de_boeuf(ME, b, graine=i, allumee=.8)
    else: fenetre(ME, b, (2, 4), graine=20+i, allumee=.5, usure=.2)
MR = pan((620, 280, 0), (1, 0, 0))
Br = [baie(-150, 110, 90, 150, 'arc', 14), baie(40, 110, 90, 150, 'arc', 14), baie(-60, 670, 70, 150, 'cintre'), baie(-200, 880, 56, 110, 'arc'), baie(-60, 880, 56, 110, 'arc'), baie(80, 880, 56, 110, 'arc')]
mur(MR, 560, 1060, Br, V, 36, arcs='brique', chants='', suie=.25)
for i, b in enumerate(Br): fenetre(MR, b, (3, 4), graine=30+i, allumee=.45, usure=.18)
bow_window(MR, -60, 350, 190, 270, 46, graine=2, allumee=.9)
mur(pan((200, 280, 0), (-1, 0, 0)), 560, 180, [], 'brique', 30, z=880, chants='', col=False)
MRa = pan((TX, 560, 0), (0, 1, 0)); Ba = [baie(0, 700, 70, 140, 'arc'), baie(-100, 880, 60, 100, 'arc')]
mur(MRa, 420, 480, Ba, 'brique', 36, z=580, chants='')
for i, b in enumerate(Ba): fenetre(MRa, b, (2, 3), graine=40+i, allumee=.3)
for M_, l, on in ((ME, 420, 'gd'), (MR, 560, 'g')):
    soubassement(M_, l, 72, 9, 'pierre', [], onglets=on)
    bandeau(M_, l, 366, 'brique', 'dents', [], onglets=on) if M_ is ME else bandeau(M_, l, 320, 'brique', 'dents', [], onglets=on)
    bandeau(M_, l, 828, 'pierre', 'larmier', onglets=on)
    corniche(M_, l, 1022, 26, 52, 'brique', onglets=on, pas=70)
for x in (-195, 195): pilastre(ME, x, 72, 1020, 30, 12, 'brique', 'pierre', table=False)
pilastre(MR, 250, 72, 1020, 40, 14, 'brique', 'pierre')
terrasse(200, 620, 0, 560, 1064, 40, mur_mat='brique')
boite_col((TX, 280, 530), (420, 560, 1060))
# bâche d'eau chaude en cuivre
# bâche d'eau chaude : cuve de bronze ventrue, haut perchée sur un chevalet de fonte à croix, dôme de cuivre
BX, BY, ZB, RB, HB = 392., 285., 1234., 166., 168.
L = Lot('Chevalet_bache')
K = 112.
for sx in (-1, 1):
    for sy in (-1, 1):
        x, y = BX+sx*K, BY+sy*K
        L.boite(x-18, x+18, y-18, y+18, 1062, 1078, 'pierre', '-z'); L.cyl((x, y, 1064), (x, y, ZB-8), 9, 'fonte', 10)
        L.boite(x-14, x+14, y-14, y+14, ZB-22, ZB-8, 'fonte')
for u, v in (((-K, -K), (K, -K)), ((K, -K), (K, K)), ((K, K), (-K, K)), ((-K, K), (-K, -K))):
    A, B_ = (BX+u[0], BY+u[1]), (BX+v[0], BY+v[1])
    L.barreau((*A, 1084), (*B_, ZB-28), 5, 5, 'fer_noir', bouts=False); L.barreau((*B_, 1084), (*A, ZB-28), 5, 5, 'fer_noir', bouts=False)
    L.barreau((*A, ZB-16), (*B_, ZB-16), 10, 18, 'fer_noir', bouts=False); L.barreau((*A, 1150), (*B_, 1150), 6, 6, 'fer_noir', bouts=False)
L.rev([(60, ZB-10), (RB+22, ZB-6), (RB+22, ZB+2), (RB-2, ZB+4)], (BX, BY, 0), UZ, 'fer_noir', 28, False)      # tablier de visite
for t in np.arange(20)*math.tau/20: L.cyl((BX+(RB+19)*math.cos(t), BY+(RB+19)*math.sin(t), ZB), (BX+(RB+19)*math.cos(t), BY+(RB+19)*math.sin(t), ZB+62), 1.6, 'fer_noir', 5)
L.tube([(BX+(RB+19)*math.cos(t), BY+(RB+19)*math.sin(t), ZB+62) for t in np.arange(28)*math.tau/28], 2.4, 'laiton', 5, True)
L.fin()
L = Lot('Bache_cuivre')
L.rev([(30, ZB-30), (RB*.7, ZB-4), (RB-8, ZB+10), (RB, ZB+40), (RB+7, ZB+HB*.5), (RB, ZB+HB-20), (RB-6, ZB+HB)], (BX, BY, 0), UZ, 'bronze', 28, False)
L.rev([(RB-14, ZB+HB-10), (RB+8, ZB+HB+3), (RB+8, ZB+HB+9), (RB*.82, ZB+HB+28), (RB*.5, ZB+HB+52), (34, ZB+HB+64), (34, ZB+HB+78), (42, ZB+HB+80), (30, ZB+HB+92), (.2, ZB+HB+100)], (BX, BY, 0), UZ, 'cuivre', 28, False)
for z in (ZB+26, ZB+HB*.5, ZB+HB-18):
    rr = RB+8 if z == ZB+HB*.5 else RB+2
    L.rev([(rr-2, z-7), (rr+4, z-5), (rr+4, z+5), (rr-2, z+7)], (BX, BY, 0), UZ, 'laiton', 28, False)
    for t in np.arange(28)*math.tau/28: L.rivets([(BX+(rr+4)*math.cos(t), BY+(rr+4)*math.sin(t), z)], (math.cos(t), math.sin(t), 0), 3, 'fer_noir', True)
t = -1.9; qx, qy = math.cos(t), math.sin(t)
L.cyl((BX+(RB+14)*qx, BY+(RB+14)*qy, ZB+24), (BX+(RB+14)*qx, BY+(RB+14)*qy, ZB+HB-20), 4, 'verre', 8)      # niveau à verre
for z in (ZB+24, ZB+HB-20): L.barreau((BX+(RB-4)*qx, BY+(RB-4)*qy, z), (BX+(RB+18)*qx, BY+(RB+18)*qy, z), 8, 8, 'laiton')
L.col(BX-RB, BX+RB, BY-RB, BY+RB, 1064, ZB+HB); L.fin()
vapeur((BX, BY, ZB+HB+105), (0, 0, 1), .7, .4, .7, 'vapeur', .2); coulure(pan((0, 0, 0)), 520, 1020, 170, 12, 1)
# colonnes de condensation adossées à la tour
cd = condenseur(ME, 0, 372, 1010, 4, 14, 52, 24, 'cuivre', graine=3, detail=1)

# =========================================================== W. LA CHAUFFERIE (x -620..-330, en retrait)
WX, WY = -475., 105.
MW = pan((WX, WY, 0))
bM = baie(0, 62, 226, 268, 'arc', 46, verre='verre')
bW = [baie(-62, 440, 62, 92, 'arc'), baie(62, 420, 90, 116, 'arc')]
mur(MW, 290, 580, [bM]+bW, 'brique', 36, 'brique_vernissee', detail=1, relief=5., pas=240.)
verriere(MW, bM, (56, 66), fond=False, graine=9, detail=0, usure=.14)
for i, b in enumerate(bW): fenetre(MW, b, (2, 3), graine=50+i, allumee=.55, usure=.25)
soubassement(MW, 290, 62, 7, 'pierre', [], onglets='')
bandeau(MW, 290, 388, 'brique', 'dents', [], onglets='g')
for x in (-133, 133): pilastre(MW, x, 62, 540, 22, 10, 'brique', 'pierre', table=False)
corniche(MW, 290, 530, 24, 50, 'brique', pas=60)
loge(MW, 0, 76, 268, 310, 250, 36, 'brique_vernissee', 190)
mv = machine_a_volant(MW, -59, 76, 62, 112, tours=.55, cote=1, detail=0)
boite('Massif_machine', (WX, WY+130, 40), (268, 190, 78), 'brique', 1.)
mur(pan((-620, 1040, 0), (-1, 0, 0)), 1870, 580, [], 'brique', 30, chants='')
mur(pan((-330, 205, 0), (1, 0, 0)), 200, 580, [], 'brique', 24, chants='', col=False)
terrasse(-620, -330, WY, 1300, 580, 40, sauf='d ar')
boite_col((WX, 700, 290), (290, 1190, 580))
bal = balancier((-450, 330, 582), 108, 165, 13, .2, descente=190, detail=0)
bouquet_cheminees((-485, 980, 580), (260, 190, 330), 15, graine=4, detail=0)

# =========================================================== la cour des adoucisseurs (rue du Puisard)
MQ = pan((620, 930, 0), (1, 0, 0))
bG = baie(-40, 0, 200, 250, 'droit', passe=False)
mur(MQ, 740, 270, [bG], 'brique', 28, V, arcs='brique', detail=1)
bandeau(MQ, 740, 262, 'pierre', 'larmier', [], onglets='')
L = Lot('Grille_cour', MQ)
for u in np.arange(-136, 60, 13): L.cyl((u, 14, 0), (u, 14, 246+10*math.cos(u*.05)), 1.8, 'fer_noir', 6); L.rev([(3.2, 0), (.2, 12)], (u, 14, 246+10*math.cos(u*.05)), UZ, 'laiton_mat', 6)
for z in (18, 120, 222): L.boite(-140, 60, 11, 17, z-4, z+4, 'fer_noir')
L.boite(-48, -30, 6, 20, 100, 134, 'fonte'); L.rev([(4, 0), (4, 6)], (-39, 6, 116), -UY, 'laiton', 8); L.col(-140, 60, 8, 20, 0, 250); L.fin()
for x, y, r_, h_, m in ((420, 760, 92, 300, 'tole'), (440, 1010, 72, 390, 'fonte')):
    L = Lot('Adoucisseur_%d' % x)
    L.rev([(r_*.7, 0), (r_, 30), (r_, h_), (r_*.9, h_+16), (r_*.3, h_+34), (.2, h_+40)], (x, y, 0), UZ, m, 18, False)
    for z in (50, h_*.5, h_-20): L.rev([(r_-1, z-5), (r_+4, z-4), (r_+4, z+4), (r_-1, z+5)], (x, y, 0), UZ, 'fer_noir', 18, False)
    for t in np.arange(16)*math.tau/16: L.rivets([(x+(r_+4)*math.cos(t), y+(r_+4)*math.sin(t), h_-20)], (math.cos(t), math.sin(t), 0), 2.2, 'bronze', True)
    for j in range(7): u = -20+j*7; L.boite(x+r_-4, x+r_+5, y+u-2.5, y+u+2.5, h_-30-float(g.uniform(30, 160)), h_-22, 'porcelaine')
    L.col(x-r_*.8, x+r_*.8, y-r_*.8, y+r_*.8, 0, h_); L.fin()
depot(330, 560, 640, 900, .5, 22, 'neige', 3)
conduite([(420, 760, 338), (420, 760, 372), (440, 1010, 455), (440, 1010, 428)], 8, 'cuivre', coude=14)
conduite([(420, 670, 120), (260, 670, 120), (260, 576, 120), (228, 576, 120), (228, 576, 1010)], 9, 'cuivre', coude=18)
conduite([(228, 576, 1010), (228, 500, 1100), (300, 340, 1100)], 9, 'cuivre', coude=16)
robinet((228, 576, 210), (0, 0, 1), (1, 0, 0), 9)

# =========================================================== R. LES SÉCHOIRS (arrière) et la haute cheminée
Ar = pan((0, 1980, 0), (0, 1, 0))
AH = 606.
Bk = [baie_porte(-300, 'P3', imposte=50), baie(-500, 130, 100, 170, 'arc'), baie(-110, 130, 90, 150, 'arc'), baie(110, 160, 66, 66, 'rond'), baie(430, 130, 120, 170, 'arc'),
      baie(-440, 410, 80, 130, 'arc'), baie(-260, 410, 80, 130, 'arc'), baie(-60, 430, 60, 90, 'arc'), baie(300, 420, 110, 130, 'arc'), baie(500, 440, 60, 60, 'rond')]
mur(Ar, 1240, AH, Bk, 'brique', 36, arcs='refractaire', detail=1, pas=260., suie=.4)
porte(Ar, Bk[0], 'fermee', 'peinture_rouge', matricule='VI-0312', graine=8, detail=1)
for i, b in enumerate(Bk[1:], 1):
    if b['genre'] == 'rond': oeil_de_boeuf(Ar, b, graine=i, allumee=.6)
    else: fenetre(Ar, b, (3, 4), graine=70+i, allumee=.3 if i % 3 else .9, usure=.3)
soubassement(Ar, 1240, 80, 9, 'pierre', Bk[:1]); bandeau(Ar, 1240, 366, 'brique', 'dents', Bk)
corniche(Ar, 1240, AH-48, 30, 52, 'brique', pas=90)
for x in (-606, -185, 200, 606): pilastre(Ar, x, 80, AH-48, 34, 14, 'brique', 'pierre', table=False)
train_mural(Ar, 110, 320, dents=(16, 40, 18, 30), angles=(160., -150., 170.), tours=.3, m=2., detail=0)
faisceau(Ar, 1100, 340, (6., 4.5), lyres=(), volants=(), y0=8, graine=4, detail=0)
descente(Ar, -590, 0, AH-48, 6, graine=11); descente(Ar, 222, 0, AH-48, 6, graine=12)
bouche_purge(Ar, -30, 24, debit=.8, rythme=.09); compteur(Ar, -205, 150, .8, graine=14); applique(Ar, -215, 270, 'gaz', 70, 7., sail=24)
affiche(Ar, 260, 185, 'rec_couvercle', 60)
rapiecage(Ar, 520, 330, 90, 64, 'tole_rouillee', 9); rapiecage(Ar, -40, 250, 62, 50, 'refractaire', 3); rapiecage(Ar, -390, 560, 70, 40, 'zinc', 4)
coulure(Ar, -100, 362, 190, 14, 30); coulure(Ar, 330, 410, 260, 12, 31)
ventilateur((420, 1430, AH-5), 34, 100); souche((520, 1560, AH-2), 90, 56, 190, 2, 'brique', 'mixte', graine=6, fumee=1, detail=0)
for d, x, chants in (((1, 0, 0), 620, ''), ((-1, 0, 0), -620, '')):
    M_ = pan((x, 1640, 0), d); B = [baie(u, 130, 100, 160, 'arc') for u in (-190, 130)]+[baie(-30, 420, 66, 66, 'rond')] if x > 0 else []
    mur(M_, 680, AH, B, 'brique', 36, chants=chants)
    for i, b in enumerate(B):
        if b['genre'] == 'rond': oeil_de_boeuf(M_, b, graine=3)
        else: fenetre(M_, b, (4, 4), graine=60+i, allumee=.3, usure=.3)
    if x > 0: soubassement(M_, 680, 80, 9, 'pierre', B, onglets='d'); rapiecage(M_, 250, 310, 80, 62, 'tole_rouillee', 6)
mur(pan((410, 1300, 0), (0, -1, 0)), 420, AH, [], 'brique', 30, col=True)
sheds(-620, 300, 1310, 1950, AH-8, 2, 130, 'brique', .5, graine=3)
for y in (1310, 1630): boite('Entrait_shed', (-160, y+37, 652), (924, 34, 44), 'fer_noir', 0)
terrasse(300, 620, 1300, 1980, AH-4, 30, sauf='av g')
boite_col((0, 1640, 300), (1240, 680, 600))
haute_cheminee((462, 1760, 0), 1345, 74, 47, 260, 16, graine=2, detail=0)
vapeur((462, 1760, 1355), (0, 0, 1), 1.0, .5, 1.3, 'fumee', 0)

# =========================================================== la couronne des condenseurs : quatre évents à ailettes qui percent la corniche
for i, (u, H) in enumerate(((-78, 1205), (-26, 1320), (26, 1255), (78, 1375))):
    x = TX+u
    conduite([(x, -38, 975), (x, -62, 1000), (x, -62, H)], 13., 'cuivre', coude=20)
    L = Lot('Event_%d' % i)
    for z in np.arange(1070, H-60, 34): L.rev([(12, z-5), (22, z), (12, z+5)], (x, -62, 0), UZ, 'bronze' if i % 2 else 'cuivre', 12, False)
    L.rev([(13, H-44), (21, H-36), (21, H-6), (13, H)], (x, -62, 0), UZ, 'laiton_mat', 14, False)
    L.rev([(11, H-2), (31, H+16), (31, H+21), (8, H+40), (.2, H+44)], (x, -62, 0), UZ, 'zinc', 14, False)
    for t_ in (.4, 2.5, 4.6): L.barreau((x+12*math.cos(t_), -62+12*math.sin(t_), H-4), (x+24*math.cos(t_), -62+24*math.sin(t_), H+17), 3, 3, 'fer_noir')
    L.boite(x-5, x+5, -60, 4, 1086, 1096, 'fer_noir'); L.fin()
    vapeur((x, -62, H+30), (0, -.15, 1), .45, .18, .7, 'vapeur', .15+.13*i)
L = Lot('Lisse_events')
L.boite(TX-92, TX+92, -67, -57, 1140, 1150, 'fer_noir')
for u in (-92, 92): L.barreau((TX+u, -62, 1145), (TX+u, 0, 1092), 6, 6, 'fer_noir')
L.fin()

# =========================================================== le col de cygne : la vapeur de la cuve monte à la bâche, au-dessus de la voûte
conduite([(CX, 300, 1080), (CX, 300, 1352), (BX-RB+14, 285, 1352)], 25., 'cuivre', coude=70)
L = Lot('Col_de_cygne')
for z in (1165, 1270): L.rev([(24, z-9), (37, z-6), (37, z+6), (24, z+9)], (CX, 300, 0), UZ, 'fonte', 16, False)
for x in (60, 170): L.rev([(24, -9), (36, -6), (36, 6), (24, 9)], (x, 299-14*(x-CX)/(BX-CX), 1352), UX, 'fonte', 16, False)
L.rev([(52, 1096), (52, 1106), (30, 1122)], (CX, 300, 0), UZ, 'fonte', 16, False)
for s_ in (-1, 1): L.barreau((CX+s_*105, 300, 1070), (CX, 300, 1262), 7, 7, 'fer_noir'); L.barreau((CX, 300+s_*105, 1070), (CX, 300, 1262), 7, 7, 'fer_noir')
L.rev([(3, 0), (3, 34)], (CX, 275, 1205), -UY, 'acier', 8)
L.tube([(CX+34*math.cos(t_), 241, 1205+34*math.sin(t_)) for t_ in np.arange(16)*math.tau/16], 3.4, 'peinture_rouge', 6, True)
for t_ in (0, math.pi/2): L.barreau((CX-34*math.cos(t_), 241, 1205-34*math.sin(t_)), (CX+34*math.cos(t_), 241, 1205+34*math.sin(t_)), 3, 3, 'peinture_rouge')
L.fin()
vapeur((60, 270, 1365), (0, -.6, .8), .35, .15, .8, 'vapeur', .45)

# =========================================================== le flanc sur la cour : coursive de service, échelle, colonnes montantes
coursive(Md, 660, 462, sail=88, pas=220)
echelle(Md, 322, 0, 462, crinoline=False)
for y, r_, z1, m in ((640, 13, 870, 'cuivre'), (690, 8, 870, 'fer_noir'), (1150, 16, 900, 'tole')):
    conduite([(216+r_, y, 0), (216+r_, y, z1), (190, y, z1)], r_, m, coude=r_*2)
    L = Lot('Colliers_cour_%d' % y)
    for z in (90, 330, 640, 820): L.rev([(r_, z-6), (r_+5, z-4), (r_+5, z+4), (r_, z+6)], (216+r_, y, 0), UZ, 'fonte', 12, False); L.boite(196, 216, y-4, y+4, z-4, z+4, 'fer_noir')
    L.fin()
# le mur de la cour sur le Puisard : pilastres, rampe à bidons, lanterne
for x in (-356, 96, 232, 356): pilastre(MQ, x, 0, 262, 30, 13, 'brique', 'pierre', table=False)
L = Lot('Rampe_bidons', MQ)
L.tube([(108, -20, 112), (348, -20, 112)], 6, 'cuivre', 10)
L.tube([(348, -20, 112), (348, -4, 112)], 6, 'cuivre', 10)
for u in (132, 188, 278, 324):
    L.tube([(u, -20, 110), (u, -30, 104), (u, -33, 92)], 2.8, 'laiton', 6); L.cyl((u, -20, 114), (u, -20, 128), 1.4, 'laiton', 6)
    L.boite(u-9, u+9, -21.5, -18.5, 126, 130, 'peinture_rouge')
for u in (120, 210, 300): L.boite(u-3, u+3, -22, 2, 100, 108, 'fer_noir')
for u, h_ in ((132, 46), (188, 38), (324, 52)):
    L.boite(u-20, u+20, -46, -8, 0, 8, 'pierre', '-z'); L.rev([(14, 8), (17, 12), (17, h_), (8, h_+9), (5, h_+16), (.2, h_+17)], (u, -28, 0), UZ, 'tole', 12, False)
    L.col(u-20, u+20, -46, 0, 0, h_+16)
L.fin()
applique(MQ, 250, 205, 'gaz', 80, 8., sail=26, graine=11)
plaque_id((620+.5, 930+210, 165), (1, 0, 0), [('EAU ADOUCIE', 9), ('UN SOU LE BIDON', 7)], 104, 34, 'email_blanc')

# =========================================================== vestibule : le mur du fond, à droite de la porte
banc_veine(MB, 112, 108, graine=5)
crochets(MB, 76, 150, 172, 5)

# =========================================================== la vapeur, suivie du doigt
# arrivée du Capillaire à l'angle ouest, vanne, puis machine
conduite([(-620, 89, 344), (-362, 89, 344), (-362, 150, 344), (-362, 150, 250)], 8, 'fer_noir', coude=16)
robinet((-560, 89, 344), (1, 0, 0), (0, -1, 0), 8)
bride((-445, 89, 344), (1, 0, 0), 8)
for x in (-598, -500, -390): L = Lot('Collier_%d' % int(-x)); L.boite(x-4, x+4, 78, 107, 333, 355, 'fer_noir'); L.fin()
# échappement : de la chaufferie au collecteur des condenseurs, par la façade
e = cd['entree']
conduite([(-348, 108, 392), (-348, -16, 404), (-312, -22, 404), (186, -22, 404), (186, -22, 366), (214, -26, 366), (214, -30, e.z), (e.x, -30, e.z), (e.x, e.y, e.z)], 9.5, 'cuivre', coude=14)
for x in (-290, -200, -20, 100, 172): L = Lot('Ferrure_%d' % int(x+400)); L.boite(x-3, x+3, -24, 2, 388, 394, 'fer_noir'); L.boite(x-5, x+5, -34, -10, 390, 418, 'fer_noir'); L.fin()
for x in (-130, 40): bride((x, -22, 404), (1, 0, 0), 9.5)
robinet((-250, -22, 404), (1, 0, 0), (0, -1, 0), 9.5)
vapeur((-250, -40, 404), (0, -1, .5), .3, .12, .8, 'vapeur', .6)
# eau refroidie : de la bâche basse au caniveau, et vers le bac des bains
w = cd['eau']
conduite([(w.x, w.y, w.z+6), (w.x, -30, 300), (600, -12, 300), (600, -12, 30), (600, -44, 24)], 5.5, 'cuivre', coude=10)
vapeur((600, -48, 20), (0, -.4, -1), .3, .08, .5, 'goutte', 0)
ec = echappement(MR, 205, 0, 1190, 14, 22, detail=0, graine=4)
descente(MW, -128, 0, 528, 5, graine=3)
descente(MC, -246, 0, 866, 6, graine=5)
bouche_purge(MW, 122, 24, debit=1.1, rythme=.1)
bouche_purge(ME, -100, 22, debit=.9, rythme=.07)

# =========================================================== hauteur d'oeil
compteur(MC, -206, 146, .55, graine=2)
affiche(MC, 236, 232, 'rec_tete_seche', 46)
panneau('ens_eau', (CX+200, -13, 262), (0, -1, 0), 88)
L = Lot('Robinet_borne', MC)                                                            # fontaine à eau de tête, sous l'enseigne
L.boite(174, 226, -52, 2, 0, 16, 'pierre', '-z', col=True); L.boite(188, 212, -16, 2, 16, 108, 'fonte'); L.boite(184, 216, -22, 2, 108, 116, 'laiton_mat')
L.tube([(200, -16, 92), (200, -30, 92), (200, -34, 84)], 2.6, 'laiton', 6); L.cyl((200, -28, 92), (200, -28, 105), 1.2, 'laiton', 6); L.rev([(9, 0), (9, 2)], (200, -28, 104), UZ, 'peinture_rouge', 10, False); L.boite(191, 209, -29, -27, 104.5, 106, 'peinture_rouge')
L.rev([(10, 16), (12, 18), (13, 40), (11, 40), (10, 20)], (200, -36, 0), UZ, 'tole', 12, False); L.fin()
ancre('interaction', (CX+200, -40, 90), (0, -1, 0), action='remplir_bidon')
L = Lot('Gratte_tartre', ME)                                                            # grattoir et brosses pendus à la porte de la tour
L.boite(-204, -132, -6, 2, 282, 290, 'fer_noir')
for u, l_ in ((-194, 58), (-170, 40), (-146, 66)):
    L.tube([(u, -5, 286), (u, -12, 284), (u, -10, 276)], 1.1, 'laiton', 4); L.cyl((u, -10, 278), (u, -10, 278-l_), 1.4, 'acier', 5); L.boite(u-6, u+6, -12, -8, 278-l_-12, 278-l_, 'tole_rouillee')
L.fin()
plaque_id((TX-8, -.03, 238), (0, -1, 0), [('POSTE DES BAINS', 8), ('FILE À GAUCHE', 6)], 92, 30, 'email_blanc')
rapiecage(MC, -225, 300, 60, 46, 'zinc', 3); rapiecage(ME, 100, 230, 66, 40, 'refractaire', 8); rapiecage(MW, -100, 372, 52, 26, 'tole_rouillee', 2); rapiecage(MR, 190, 460, 70, 90, 'tole_rouillee', 7)
applique(MR, -245, 275, 'gaz', 70, 7.)
lanterne((-475, 52, 436), 26, 80, 8.5)
L = Lot('Potence_lanterne'); L.boite(-479, -471, 46, 106, 434, 442, 'fer_noir'); L.barreau((-475, 104, 400), (-475, 60, 436), 4, 4, 'fer_noir'); L.fin()
for k, (M_, x, z, h_, wd) in enumerate(((MC, -150, 416, 190, 14), (MC, 232, 416, 130, 10), (MW, -62, 436, 140, 12), (MW, 60, 418, 120, 14), (ME, 0, 366, 150, 40), (MR, -60, 348, 200, 22), (MR, 180, 800, 260, 14), (MQ, 120, 262, 140, 18), (Md, 40, 540, 300, 16))):
    coulure(M_, x, z, h_, wd, k+3)
# boue de tartre raclée au seuil, poussière sur les toits
depot(520, 590, -34, -6, .3, 7, 'neige', 5); depot(-610, -350, 500, 900, 586, 5, 'cendre', 2); depot(230, 330, 30, 130, 1068, 5, 'cendre', 4)
chasse_roue((600, -40, 0))
# à côté du poste : compteur de la bâche, seaux de tartre raclé, pelle
compteur(ME, 182, 214, .4, graine=9)
for i, (x, y, h_) in enumerate(((560, -20, 34), (532, -28, 28))):
    L = Lot('Seau_tartre_%d' % i); L.rev([(11, 0), (15, h_), (16.5, h_+1), (16.5, h_+4), (13.5, h_+3)], (x, y, 0), UZ, 'tole_rouillee' if i else 'tole', 12, False); L.rev([(15.5, h_-1), (6, h_+5), (.2, h_+8)], (x, y, 0), UZ, 'porcelaine', 12); L.tube([(x-16, y, h_), (x-10, y, h_+16), (x+10, y, h_+16), (x+16, y, h_)], .8, 'fer_noir', 4); L.col(x-14, x+14, y-14, y+14, 0, h_); L.fin()
L = Lot('Pelle'); L.cyl((584, -26, 4), (590, -3, 118), 1.8, 'fer_noir', 6); L.boite(572, 596, -36, -20, 0, 20, 'tole'); L.cyl((582, -3, 118), (598, -3, 118), 1.6, 'laiton', 6); L.fin()
ancre('accroche', (600, -12, 320), (0, -1, 0), sorte='lanterne')
ancre('poste', (CX-166, 318, 0), (0, -1, 0), metier='tenancier')
ancre('poste', (-545, 290, 0), (0, -1, 0), metier='chauffeur')
for i, x in enumerate((-55, -55, -55)): ancre('file', (CX, -70-60*i, 0), (0, 1, 0), rang=i)
ancre('chemin', (CX, -40, 0), id='bains_seuil', liens='bains_vestibule')
ancre('chemin', (CX, 190, 0), id='bains_vestibule', liens='bains_seuil')

exporter(dict(titre='Les bains de détartrage', resume='Halle vitrée de la cuve de cuivre, tour des condenseurs sous sa bâche, chaufferie à volant ; vestibule chauffé à bancs et crochets.',
              fiche='docs/soins/prevention-et-remedes-populaires.md', metier='bains'), taille=(1240, 1980, 1440))
