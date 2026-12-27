"""Lanterne à filament pendue à un câble porteur entre deux façades (posée à l'échelle 0,7, façades à x = ±428 en cotes de la pièce).
Gauche : scellement, chaîne d'isolateurs, ridoir, treuil de rappel à engrenages (la corde de halage tire la lanterne jusqu'au mur pour changer le filament),
coupe-circuit de porcelaine et câble 110 V en guirlande sur anneaux. Droite : potence, réa de bronze et contrepoids guidé qui garde le câble tendu quand il gèle.
Au milieu : chariot à deux galets, plaque de gabarit, lanterne à six pans (un pan refait en tôle), chapeau à tirage et moulinet."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from archi import *; from export import exporter
from mathutils import Matrix
from machines import _roue_dentee
demarrer('lanterne_cable', 'objet')

XM = 428.0                      # plan des façades
ZM, XA, ZA = 99.0, 352.0, 140.0 # câble au chariot, départ à gauche
XP, ZP, RP = 388.0, 138.0, 14.0 # réa de droite
HM = 16.0                        # les deux scellements sont posés HM plus haut que leurs cotes de tracé
ZAm, ZPm = ZA-HM, ZP-HM
ZB = ZP+RP                      # brin supérieur à droite
def tete(p, n, r, mat='acier'):
    L = Lot('Tetes'); L.boulon(p, n, r, mat); L.fin()
def tour(nom, prof, M, mat, n=None):
    """révolution légère (la pièce est posée vingt fois : peu de côtés)"""
    rmax = max(q[0] for q in prof); n = min(n or 99, 6 if rmax < 5 else 10 if rmax < 15 else 14 if rmax < 30 else 16)
    L = Lot(nom); L.rev(prof, M.translation, M.to_3x3()@UZ, mat, n, prof[0] != prof[-1]); return L.fin()[0]
def barre(nom, a, b, r, mat, n=5, bv=0):
    L = Lot(nom); L.cyl(a, b, r, mat, n); return L.fin()[0]
def boite(nom, c, d, mat, bv=0, Mx=None):
    L = Lot(nom); L.boite(*[c[i]+s*d[i]/2 for i in range(3) for s in (-1, 1)], mat, T=Mx); return L.fin()[0]
def zc(x):                      # chaînette : deux brins presque droits, ventre au chariot
    t = min(1.0, abs(x)/(XA if x < 0 else XP)); ze = ZA if x < 0 else ZB
    return ZM+(ze-ZM)*(.72*t+.28*t*t)
def T(nom, pts, r, mat, n=4): return tuyau(nom, pts, r, mat, lisse=False, n=n, bouts=True)

# ====================== CABLE PORTEUR (toron d'acier) et épissure
T('Cable_gauche', [(x, 0, zc(x)) for x in np.linspace(-XA-2, 0, 17)], 1.2, 'acier')
T('Cable_droite', [(x, 0, zc(x)) for x in np.linspace(0, XP, 17)], 1.2, 'acier')
# épissure refaite : manchon ligaturé et trois serre-câbles
for x in (170, 210):
    S = base3((x, 0, zc(x)), V3((1, 0, (zc(x+4)-zc(x-4))/8)), UZ)
    boite('Serre_cable', (0, 0, -.6), (5.5, 4.6, 4.6), 'fonte', .5, Mx=S)
    for s in (-1, 1): barre('Etrier', S@V3((s*1.6, 0, -3)), S@V3((s*1.6, 0, 4.6)), .55, 'acier', n=5)
T('Ligature', [(x, (1.9 if i % 2 else -1.9), zc(x)+(0 if i % 2 else .3)) for i, x in enumerate(np.linspace(170, 210, 14))], .45, 'fer_noir', 4)
T('Brin_rapporte', [(x, 1.9, zc(x)-.4) for x in np.linspace(150, 232, 8)], .7, 'tole_rouillee', 4)

# ====================== MUR DE GAUCHE : scellement, isolateurs, ridoir
avant_murs = set(bpy.data.objects)
L = Lot('Scellement_g')
for z0_, z1_ in ((24, 80), (108, 184)): L.boite(-XM-3, -XM+2, -17, 17, z0_, z1_, 'fonte'); L.boite(-XM+1.5, -XM+3.5, -12, 12, z0_+6, z1_-6, 'tole')
for z in (29, 75, 113, 179):
    for y in (-13, 13): L.boulon((-XM+3.2, y, z), UX, 2.3, 'acier')
for z in (40, 160):   # tiges traversantes noyées dans la brique
    L.cyl((-480, 0, z), (-XM, 0, z), 2.0, 'fer_noir', 4)
L.boite(-XM+2, -XM+9, -7, 7, 118, 148, 'fonte'); L.fin()
e0 = V3((-XM+9, 0, 134)); e1 = V3((-XA, 0, ZAm)); u = (e1-e0).normalized(); P = lambda d: e0+u*d
tour('Oeil_scelle', [(2, -1.5), (5.4, -1.5), (5.4, 1.5), (2, 1.5), (2, -1.5)], repere(P(3), UY), 'fer_noir', 6)
barre('Tige_iso', P(5), P(46), .9, 'acier', n=6)
for k, d in enumerate((14, 28)):
    tour('Isolateur', [(0, -4.5), (3.6, -4.2), (7.4, -1.5), (7.8, 0), (3.2, 1.4), (2.6, 4.4), (0, 4.6)], repere(P(d), -u), 'porcelaine', 6)
tour('Cerclage_iso', [(3.4, -1.4), (3.9, -.8), (3.9, .8), (3.4, 1.4)], repere(P(25), u), 'laiton_mat', 6)
# ridoir : cage ajourée et deux vis à pas contraires
for s in (-1, 1): barre('Joue_ridoir', P(44)+V3((0, s*3.6, 0)), P(66)+V3((0, s*3.6, 0)), 1.0, 'fer_noir', n=5)
for d in (44, 66): tour('Ecrou_ridoir', [(0, -2.2), (4.6, -2.2), (4.6, 2.2), (0, 2.2)], repere(P(d), u), 'bronze', 6)
barre('Vis_ridoir', P(46), (-XA+1, 0, ZAm), .9, 'acier', n=6)
tour('Cosse', [(1.2, -1.2), (3.2, -1.2), (3.2, 1.2), (1.2, 1.2), (1.2, -1.2)], repere((-XA, 0, ZAm), UY), 'acier', 6)
T('Collier_cosse', [(-XA+4, 0, zc(-XA+4)-HM), (-XA+11, 0, zc(-XA+11)-HM)], 2.0, 'fer_noir', 4)

# ====================== TREUIL DE RAPPEL (vis du train à la main, Talon à l'échelle)
m = .8; C = V3((-393, -9, 48)); W = base3(C, UX, -UY)
L = Lot('Flasques_treuil')
L.boite(-XM+2, -380, 7.5, 9.3, 32, 70, 'fonte')
for zb in (33, 67): L.barreau((-XM+2, -12.6, zb), (-381, -12.6, zb), 1.8, 3.0, 'fonte', haut=UY)
L.barreau((-381, -12.6, 32), (-381, -12.6, 68), 2.6, 1.8, 'fonte', haut=UY)
L.boite(-XM+2, -378, -14, 10, 26, 32, 'fonte'); L.boite(-XM+2, -395, -12, 8, 70, 73, 'tole')
for x, z in ((-384, 33), (-384, 67), (-420, 33), (-420, 67)): L.boulon((x, -13.6, z), -UY, 1.6, 'laiton')
L.fin()
_roue_dentee('Roue_treuil', Matrix(), C, -UY, m, 20, 3.2, 'laiton', 0.0, x=UX)
W2, ph = engrener(W, m, 20, 12, math.radians(152))
_roue_dentee('Pignon_treuil', Matrix(), W2.translation, -UY, m, 12, 3.6, 'acier', 0.0, phase=ph, x=UX)
o2 = W2.translation
barre('Arbre_roue', (C.x, -17, C.z), (C.x, 10, C.z), 2.3, 'acier', n=8); barre('Arbre_pignon', (o2.x, -19, o2.z), (o2.x, 9, o2.z), 1.2, 'acier', n=6)
boite('Carre_manoeuvre', (o2.x, -20.5, o2.z), (3.4, 4, 3.4), 'laiton', .3)
for p in ((C.x, -17, C.z), (o2.x, -14, o2.z)): tour('Palier', [(0, -1.4), (3.8, -1.4), (3.8, .4), (2.2, 1.4), (0, 1.4)], repere(p, -UY), 'bronze', 6)
# cliquet
plaque('Cliquet', [[(-1.5, -1.6), (6, -.5), (7.6, -2.6), (8.2, .5), (-1.5, 1.8)]], 1.8, base3((C.x+13, -10.6, C.z+12), V3((-.82, 0, -.57)), -UY), 'fer_noir', .2)
barre('Broche_cliquet', (C.x+13, -13, C.z+12), (C.x+13, -9.6, C.z+12), 1.2, 'acier')
# tambour et corde enroulée
tour('Tambour', [(0, -6), (10.5, -6), (10.5, -4.6), (6, -4.4), (6, 4.4), (10.5, 4.6), (10.5, 6), (0, 6)], repere((C.x, -1, C.z), UY), 'fonte', 12)
T('Spires', [(C.x+(7.3)*math.cos(a), -5+9*a/(2*math.pi*4), C.z+7.3*math.sin(a)) for a in np.linspace(0, 2*math.pi*4, 25)], .9, 'toile', 4)
# guide de corde : anneau sous l'isolateur
T('Patte_guide', [(-XM+2, 5, 76), (-380, 5, 70), (-371, 5, 66)], 1.0, 'fer_noir', 4)
tour('Anneau_guide', [(2.4, -.8), (3.8, -.8), (3.8, .8), (2.4, .8), (2.4, -.8)], repere((-371, 5, 64), UX), 'laiton', 6)

# ====================== COUPE-CIRCUIT 110 V et guirlande électrique
L = Lot('Coupe_circuit'); L.boite(-XM+3, -XM+22, -19, 19, 142, 176, 'email_blanc'); L.boite(-XM+2, -XM+25, -20.5, 20.5, 176, 180, 'zinc'); L.boite(-XM+3, -XM+24, -20, 20, 139, 142, 'fonte')
for y in (-9, 9): L.rev([(3.2, 0), (3.6, 3), (2.6, 6), (1.2, 7)], (-XM+22, y, 164), UX, 'porcelaine', 8); L.boulon((-XM+22+7, y, 164), UX, 1.1, 'laiton')
L.fin()
panneau('cons_cable_110', (-XM+13, -20.2, 158), (0, -1, 0), 17)
for x, z in ((-XM+5, 145), (-XM+20, 172)): tete((x, -19.2, z), -UY, 1.0, 'laiton')
T('Conduit_mur', [(-480, 8, 186), (-XM+12, 8, 186), (-XM+12, 8, 178)], 2.4, 'fer_noir', 4)
# anneaux coulissants sur le porteur et boucles lâches, inégales
X = (-338, -262, -196, -112, -44)
drop = (29, 21, 36, 24)
T('Flex_depart', [(-XM+14, -4, 141), (-398, -6, 108), (-364, -6, 105), (X[0], -6, zc(X[0])-5-HM)], .9, 'fer_noir', 4)
for x in X:
    z = zc(x)
    tour('Anneau_flex', [(1.6, -.7), (2.9, -.7), (2.9, .7), (1.6, .7), (1.6, -.7)], repere((x, 0, z), UX), 'bronze', 6)
    T('Chape_flex', [(x, -1.5, z-1.8), (x, -6, z-5.5)], .6, 'acier', 4)
for k in range(4):
    a, b = X[k], X[k+1]; z0, z1 = zc(a)-6, zc(b)-6; h = drop[k]
    pts = lissage([(a, -6, z0), (a+(b-a)*.22, -6.5, z0-h*.75), (a+(b-a)*.52, -7, (z0+z1)/2-h), (a+(b-a)*.8, -6.5, z1-h*.7), (b, -6, z1)], 7)
    T('Flex_boucle', pts, .9, 'fer_noir', 4)
    if k in (2, 4): tour('Manchon', [(1.1, -5), (1.9, -4), (1.9, 4), (1.1, 5)], repere(pts[2], V3(pts[3])-V3(pts[2])), 'laiton_mat' if k == 2 else 'tole_rouillee', 6)
T('Flex_chariot', [(X[-1], -6, zc(X[-1])-6), (-9, -7, 87), (-5, -5, 82)], .9, 'fer_noir', 4)

# ====================== POTENCE DE DROITE, RÉA et CONTREPOIDS
L = Lot('Scellement_d')
for z0_, z1_, w_ in ((146, 198, 22), (60, 80, 21), (-112, -86, 21)): L.boite(XM-2, XM+3, -w_, w_, z0_, z1_, 'fonte')
for z in (172, -99, 70):
    for y in (-17, 17): L.boulon((XM-2.4, y, z), -UX, 2.3, 'acier')
for z in (-99, 170):
    L.cyl((XM, 0, z), (480, 0, z), 2.0, 'fer_noir', 4)
# bras au-dessus du réa, contrefiche montante, chape pendante
L.barreau((XM, 0, 160), (XP-14, 0, 160), 7, 6, 'fer_noir')
L.barreau((XM-1, 0, 190), (XP-8, 0, 162), 3.2, 3.2, 'fer_noir')
for y in (-5.2, 5.2): L.barreau((XP, y, 162), (XP, y, ZPm-4), 8, 1.6, 'fonte', haut=UY)
L.fin()
for p in ((XP+22, -3.6, 160), (XP-8, -3.6, 160)): tete(p, -UY, 1.4, 'acier')
tour('Rea', [(2.4, -3.2), (RP+2.2, -3.2), (RP+2.2, -2), (RP-.6, -.8), (RP-.6, .8), (RP+2.2, 2), (RP+2.2, 3.2), (2.4, 3.2), (2.4, -3.2)], repere((XP, 0, ZPm), UY), 'bronze', 20)
barre('Axe_rea', (XP, -8.5, ZPm), (XP, 8.5, ZPm), 2.3, 'acier', n=8); boite('Ecrou_rea', (XP, -8.4, ZPm), (4.6, 2, 4.6), 'laiton', .3)
tour('Godet', [(0, 0), (1.6, 0), (2.4, 2), (2.4, 4), (0, 4.6)], repere((XP, 0, 162.5), UZ), 'laiton', 6)
# brin descendant du contrepoids : arc sur le réa puis vertical
XC = XP+RP
T('Brin_rea', [(XP+RP*math.cos(a), 0, ZPm+RP*math.sin(a)) for a in np.linspace(math.pi/2, 0, 5)]+[(XC, 0, 36)], 1.2, 'acier', 4)
# guides du contrepoids, haltes et butée
L = Lot('Guides')
for y in (-18.5, 18.5):
    L.cyl((XC, y, -98), (XC, y, 70), 1.3, 'acier', 7)
    for z in (-97, 70): L.boite(XC-3, XM-2, y-2, y+2, z-3, z+3, 'fonte')
L.boite(XC-8, XM-2, -20, 20, -106, -100, 'fonte'); L.fin()
for k in range(4): tour('Ressort_butee', [(3.0, -2.7), (6.6, -2.0), (6.6, 2.0), (3.0, 2.7)], repere((XC, 0, -96+5*k), UZ), 'fer_noir', 6)
# pile de galettes de fonte : l'une refaite, l'une peinte au rouge (seuil de givre)
barre('Tige_cw', (XC, 0, -80), (XC, 0, 36), 1.5, 'acier', n=6)
tour('Manille', [(1.8, -1.4), (4.2, -1.4), (4.2, 1.4), (1.8, 1.4), (1.8, -1.4)], repere((XC, 0, 36), UY), 'fer_noir', 6)
tour('Chapeau_cw', [(0, -6), (7, -5), (5, 2), (2, 6), (0, 6)], repere((XC, 0, 26), UZ), 'fonte', 6)
z = 22
for k, (r, h, mat) in enumerate(((15.5, 17, 'fonte'), (16.4, 17, 'peinture_rouge'), (15.5, 24, 'fonte'), (14.2, 37, 'tole_rouillee'))):
    tour('Galette', [(0, -h), (r-1.4, -h), (r, -h+1.4), (r, -1.4), (r-1.4, -.3), (0, -.3)], repere((XC, 0, z), UZ), mat, 10); z -= h
for y in (-18.5, 18.5):   # patins sur les guides
    for zz in (10, -66): boite('Patin', (XC, y*.9, zz), (6, 7, 6), 'bronze', .8)
barre('Index', (XC, -13, -12), (XC+14, -24.5, -12), .7, 'laiton', n=5)
# réglette de flèche, vissée sur une patte de la plaque
L = Lot('Reglette'); L.boite(XC+12, XC+20, -23.6, -22, -66, 36, 'email_blanc'); L.boite(XC-1.4, XC+13, -22.6, -17.6, -62, -58, 'fonte'); L.boite(XC-1.4, XC+13, -22.6, -17.6, 28, 32, 'fonte')
for i in range(7): zz = -62+15.6*i; L.boite(XC+12.4, XC+(19 if i % 3 == 0 else 16), -24, -23.5, zz, zz+.9, 'encre')
L.boite(XC+12.4, XC+20, -24.1, -23.5, 12, 20, 'encre_rouge'); L.fin()
plaque_id((XM-2.4, 0, 172), -UX, [('38 KG', 5.0)], 24, 11)
for o in set(bpy.data.objects)-avant_murs:
    if o.parent is None: o.matrix_world = Matrix.Translation((0, 0, HM))@o.matrix_world
bpy.context.view_layer.update()
T('Halage', [(-393, 3, 48+HM+7.6), (-340, 5, 74), (-270, 6, 62), (-190, 6, 57), (-110, 5, 62), (-45, 4, 76), (-13, 2, 87)], .75, 'toile')

# ====================== CHARIOT à deux galets, plaque de gabarit
rw = 8.0
for s in (-1, 1):
    x = 19*s; zz = zc(x)+rw*.92
    tour('Galet', [(1.6, -2.4), (rw+1.4, -2.4), (rw+1.4, -1.6), (rw-.6, -.6), (rw-.6, .6), (rw+1.4, 1.6), (rw+1.4, 2.4), (1.6, 2.4), (1.6, -2.4)], repere((x, 0, zz), UY), 'bronze', 8)
    barre('Axe_galet', (x, -6.4, zz), (x, 6.4, zz), 1.6, 'acier', n=5)
    for y in (-6.4, 6.4): boite('Ecrou_galet', (x, y, zz), (3.2, 1.6, 3.2), 'laiton', .3)
for y in (-4.6, 4.6):
    plaque('Flasque_chariot', [[(-25, 8), (-21, 15), (-12, 12), (12, 12), (21, 15), (25, 8), (7, -20), (-7, -20)]], 1.4, base3((0, y, zc(19)+rw*.92-6), UX, -UY), 'fonte', .25)
tour('Godet_chariot', [(0, 0), (1.4, 0), (2.0, 2), (0, 3.4)], repere((0, -5.0, 99), -UY), 'laiton', 6)
boite('Sabot_frein', (-33, 0, zc(-33)+1.8), (7, 4.4, 2.6), 'peinture_rouge', .4); T('Tringle_frein', [(-21, -4.6, zc(19)+rw*.92+2.5), (-33, -3, zc(-33)+2.6)], .7, 'acier', 4)
boite('Chape_oeil', (0, 0, 86), (11, 10.4, 5), 'fonte', .5)
barre('Axe_oeil', (-6.5, 0, 83), (6.5, 0, 83), 2.0, 'acier', n=6)
# gabarit : disque émaillé, hauteur libre sous câble (pend au porteur, près du ridoir droit)
xg = 112.0; zg = zc(xg)
g = []
T('Patte_gab', [(xg, 0, zg), (xg, 0, zg-12)], .9, 'fer_noir', 4)
tour('Bride_gab', [(1.4, -1.6), (2.6, -1.6), (2.6, 1.6), (1.4, 1.6)], repere((xg, 0, zg), UX), 'fer_noir', 6)
c = V3((xg, 0, zg-30))
tour('Disque_gab', [(0, -.8), (19, -.8), (19, .8), (0, .8)], repere(c, -UY), 'email_blanc', 14)
tour('Lisere_gab', [(16, -1.05), (19.6, -1.05), (19.6, 1.05), (16, 1.05), (16, -1.05)], repere(c, -UY), 'peinture_rouge', 14)
texte('6 M', base3(c+V3((0, -1.2, 0)), UX, -UY), 15, 'encre')
texte('6 M', base3(c+V3((0, 1.2, 0)), -UX, UY), 15, 'encre')

# ====================== LANTERNE (balancement)
SW = pivot('lanterne_oscille', (0, 0, 64), None, V3((1, 0, 0))); SW['libre'] = [3.0, .27, .055, 0.0]
with pris(SW):
    T('Etrier_haut', [(-3.4, 0, 66), (-3.4, 0, 56), (0, 0, 52), (3.4, 0, 56), (3.4, 0, 66)], 1.1, 'fer_noir', 4)
    tour('Emerillon', [(0, -3), (3, -3), (3.6, 0), (3, 3), (0, 3)], repere((0, 0, 50), UZ), 'laiton', 6)
    # cheminée de tirage et chapeau : la chaleur sort sous le moulinet
    tour('Cheminee', [(8.6, 33.5), (8.6, 47), (10.8, 48.8)], repere((0, 0, 0), UZ), 'tole', 10)
    tour('Chapeau_vent', [(12.5, 46.4), (12.5, 47.4), (3, 51.4), (0, 51.8)], repere((0, 0, 0), UZ), 'zinc', 10)
    for a in range(6):
        t = a*math.pi/3+.39; L = Lot('Ouies'); L.boite(7.6, 8.5, -1.5, 1.5, 37, 43.5, 'trou', T=Matrix.Rotation(t, 4, 'Z')); L.fin()
    # grand chapeau conique, rebord rabattu, rapiéçage
    tour('Chapeau', [(40, 18.4), (42, 19), (41, 21.6), (38.4, 22), (30, 27.4), (18, 32), (9, 35.4), (8, 36)], repere((0, 0, 0), UZ), 'peinture_noire', 16)
    tour('Jonc_chapeau', [(40.4, 17.4), (43, 18.6), (41.6, 20.6), (39.6, 19)], repere((0, 0, 0), UZ), 'laiton_mat', 16)
    Rp = Lot('Rapiecage_chapeau'); t0 = -1.9
    A = [(r*math.cos(t), r*math.sin(t), z) for r, z in ((21, 31.6), (34, 25.6)) for t in (t0, t0+.28, t0+.56)]
    Rp.add('tole_rouillee', A, [(0, 1, 4, 3), (1, 2, 5, 4)]); Rp.fin()
    for p in A: tete(p, V3((p[0]*.01, p[1]*.01, 1)), .9, 'acier')
    # réflecteur émaillé sous le chapeau
    tour('Reflecteur', [(1.2, 24.6), (12, 21.5), (30, 18), (33, 17), (30, 19.4), (1.2, 27.5)], repere((0, 0, 0), UZ), 'email_blanc', 10)
    tour('Couronne_haute', [(24, 14), (28.5, 14), (28.5, 27), (24, 31)], repere((0, 0, 0), UZ), 'laiton_mat', 6)
    tour('Fond', [(0, -34), (17, -34), (22.5, -28), (23, -24), (19, -23), (0, -23)], repere((0, 0, 0), UZ), 'fonte', 6)
    tour('Jonc_fond', [(22.6, -27.4), (24.4, -26), (22.6, -24.4)], repere((0, 0, 0), UZ), 'laiton', 6)
    ang = [i*math.pi/3 for i in range(6)]
    top = [V3((26.5*math.cos(t), 26.5*math.sin(t), 15)) for t in ang]; bot = [V3((20*math.cos(t), 20*math.sin(t), -24)) for t in ang]
    for i in range(6):
        barre('Montant', bot[i], top[i], 1.5, 'laiton' if i % 3 else 'laiton_mat', n=5)
        j = (i+1) % 6
        if i % 2 == 0: barre('Traverse', top[i].lerp(bot[i], .22), top[j].lerp(bot[j], .22), .7, 'fer_noir', n=4)
    V = Lot('Vitres')
    for i in range(6):
        j = (i+1) % 6
        if i == 3: continue        # pan refait, plus bas
        V.add('verre_ambre' if i != 1 else 'vitre_sale', [bot[i]*.97, bot[j]*.97, top[j]*.97, top[i]*.97], [(0, 1, 2, 3)])
    a, b, c_, d = bot[3]*.97, bot[4]*.97, top[4]*.97, top[3]*.97
    V.add('tole_rouillee', [a, b, c_, d], [(0, 1, 2, 3)]); V.fin()
    nn = ((a+b+c_+d)/4); nn = V3((nn.x, nn.y, 0)).normalized()
    for u_, w_ in ((.15, .12), (.85, .12), (.85, .88), (.15, .88)):
        p = a.lerp(b, u_).lerp(d.lerp(c_, u_), w_); tete(p+nn*.1, nn, 1.0, 'acier')
    # ampoule à filament
    tour('Douille', [(3.2, 14), (3.8, 9), (3.0, 7.4)], repere((0, 0, 0), UZ), 'porcelaine', 6)
    barre('Tige_douille', (0, 0, 13), (0, 0, 36), 1.4, 'laiton', n=6)
    tour('Filament', [(.25, -3), (1.6, -1), (.5, 1), (1.6, 3), (.3, 5)], repere((0, 0, 0), UZ), 'lampe', 6)
    tour('Ampoule', [(3.2, 8.2), (6.6, 3), (7.4, -1), (5.6, -6), (0, -8)], repere((0, 0, 0), UZ), 'verre_ambre', 10)
    for x in (-1.4, 1.4): T('Fil_filament', [(x*.2, 0, 4.6 if x > 0 else -2.8), (x, 0, 9)], .25, 'acier')
    # cage de protection extérieure : deux anneaux et six fers
    for z_, r_ in ((2, 30.8), (-15, 26.8)):
        T('Cercle_cage', [(r_*math.cos(t), r_*math.sin(t), z_) for t in np.linspace(0, 2*math.pi, 11)], .75, 'fer_noir', 4)
    for i in range(6):
        t = ang[i]+math.pi/6
        T('Fer_cage', [(25*math.cos(t), 25*math.sin(t), 16), (31*math.cos(t), 31*math.sin(t), 2), (27*math.cos(t), 27*math.sin(t), -15), (16*math.cos(t), 16*math.sin(t), -31)], .75, 'fer_noir', 4)
    # goutte-d'eau et plaque pendue
    tour('Larmier', [(0, -46), (1.4, -44), (3, -40), (2, -36), (5, -34), (0, -34)], repere((0, 0, 0), UZ), 'laiton_mat', 6)
    for x in (-6.5, 6.5): T('Chainette', [(x, -15, -33), (x*1.05, -20, -41)], .45, 'acier', 4)
    boite('Plaque_lampe_tole', (0, -20.8, -50), (19, 1.4, 19), 'fonte', .4)
    panneau('prop_lampe', (0, -21.8, -50), (0, -1, 0), 16)
    for x in (-7.4, 7.4): tete((x, -21.7, -42.4), -UY, .8, 'laiton')
    lampe((0, 0, 0), 110, (1.0, .62, .26), 12, groupe='rue', parent=SW)
    vapeur((10, 0, 48), (0, 0, 1), .25, .12, .35, 'chaleur', parent=SW)

# lanterne agrandie de 1,3 autour de son foyer (l'origine reste dans le filament)
bpy.context.view_layer.update(); K = 1.3; S = Matrix.Scale(K, 4); enfants = [(o, o.matrix_world.copy()) for o in SW.children]
SW.matrix_world = Matrix.Translation(S@SW.matrix_world.translation)@SW.matrix_world.to_quaternion().to_matrix().to_4x4(); bpy.context.view_layer.update()
for o, Wm in enfants:
    o.matrix_world = S@Wm if o.type != 'EMPTY' else Matrix.Translation(S@Wm.translation)@Wm.to_quaternion().to_matrix().to_4x4()
bpy.context.view_layer.update(); SW['repos'] = [list(r_) for r_ in SW.matrix_local]
vapeur((0, -8, -60), (0, 0, -1), .15, .03, .5, 'goutte', rythme=.12)
ancre('accroche', (-200, 0, zc(-200)), (0, 0, -1), sorte='cable')
ancre('interaction', (o2.x, -23, o2.z+HM), (0, -1, 0), action='haler_lanterne')

exporter(dict(titre='Lanterne sur câble', resume='lanterne à filament pendue à un câble porteur, contrepoids, treuil de rappel, 110 V en guirlande', fiche='docs/energie/reseau-electrique/eclairage-public.md', courant='110 V, 55 W'),
    au_sol=False, taille=(960, 0, 0), tolerer=('Texte', 'Ajour_rea', 'Ouies', 'Reglette'))
