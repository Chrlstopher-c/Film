"""La remise des rouleurs (VIL-TRANS-REM), 19,4 x 19,4 x 21,6 m, rue du Puisard.
Faute de sol, on les pend : huit berceaux tournent sur deux chaînes dans une façade éventrée de 7 x 16 m.
Quatre corps : la tour de la noria (lanterneau à 21,6 m), l'aile de la machine à gauche (bâche à eau, cheminée),
l'aile de la porte à droite (en retrait, terrasse, palan), la halle basse à sheds derrière.
La vapeur : Veine 10 bar entrée au flanc gauche -> machine à balancier et huit paliers à ailettes -> échappement au toit.
L'effort : volant -> vis 1:40 -> chaîne -> arbre bas -> chaînes à berceaux ; colonnes de fonte jusqu'au pavé."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from archi import *; from archi import _tourne; from machines import *; from export import exporter
import anim, archi
from machines import _rayons, _jante, _palier, _cercles, _bride, _vanne, _manometre, _volant
demarrer('remise_rouleurs', 'batiment')
F = pan((0, 0, 0))
XN, ZB, ZH, RW = 60., 410., 1728., 140.          # axe de la noria, axe bas, axe haut, rayon des roues à empreintes
XG, XD = -310., 430.                             # poteaux de la tour
YA, YB = 50., 510.                               # plans des deux chaînes
g = np.random.default_rng(417)

# =================================================================== sols
S = Lot('Trottoir'); S.boite(-970, 970, -60, 1940, -8, .2, 'pave', '-z', col=True)
S.boite(-300, 420, 0, 560, .2, 1.4, 'plaque_sol', '-z'); [S.boite(-290+i*70, -255+i*70, -18, 0, .2, 1.2, 'peinture_creme' if i % 2 else 'peinture_noire', '-z') for i in range(10)]
S.boite(-190, 310, 40, 520, 1.3, 2.2, 'bitume', '-z'); S.boite(-90, 130, 200, 340, 2., 2.6, 'encre', '-z')   # flaque de dix rouleurs
S.fin()
S = Lot('Sol_halle'); S.boite(-860, 950, 575, 930, .2, 1.6, 'pave', '-z'); S.boite(450, 950, 0, 575, .2, 1.8, 'plaque_sol', '-z'); S.boite(562, 898, -2, 40, 1.6, 2.6, 'fonte', '-z'); S.fin()

# =================================================================== 1. LA TOUR : ossature de fonte jusqu'au pavé
def poteau_fonte(x, y, h, l=40., p=34.):
    L = Lot('Poteau', Matrix.Translation((x, y, 0))); L.boite(-l/2-9, l/2+9, -p/2-7, p/2+7, 0, 9, 'fonte', '-z'); L.boite(-l/2-4, l/2+4, -p/2-3, p/2+3, 9, 46, 'fonte'); L.boite(-l/2+6, l/2-6, -p/2+2, p/2-2, 46, h, 'fonte')
    for s in (-1, 1): L.boite(s*l/2-4 if s > 0 else -l/2, s*l/2 if s > 0 else -l/2+4, -p/2, p/2, 46, h, 'fonte', '-z')
    for z in np.arange(330, h, 345): L.boite(-l/2-3, l/2+3, -p/2-3, p/2+3, z-9, z+9, 'fonte'); L.rivets([(a, -p/2-3.4, z) for a in (-l*.3, l*.3)], (0, -1, 0), 2.6, 'bronze')
    for z in (75, 130): L.boulon((-l*.28, -p/2-3, z-30), -UY, 2.4); L.boulon((l*.28, -p/2-3, z-30), -UY, 2.4)
    L.col(-l/2, l/2, -p/2, p/2, 0, h); L.fin()
for x in (XG, XD): poteau_fonte(x, 17, 1950); poteau_fonte(x, 573, 1950)
# poutres doubles des roues hautes, avant et arrière
for y0, y1 in ((-2, 22), (556, 580)):
    L = Lot('Poutre_double')
    for z in (ZH-24, ZH+12): L.boite(XG-14, XD+14, y0, y1, z, z+12, 'fer_noir')
    L.boite(XG, XD, (y0+y1)/2-3, (y0+y1)/2+3, ZH-14, ZH+14, 'fer_noir', '-z+z'); L.couture((XG+20, y0+.3, ZH-18), (XD-20, y0+.3, ZH-18), 44, 2.4, 'bronze'); L.couture((XG+20, y0+.3, ZH+18), (XD-20, y0+.3, ZH+18), 44, 2.4, 'bronze'); L.fin()

# parois latérales de la baie : brique entre les poteaux (côté machine à gauche, couloir à droite)
def paroi(x0, x1, z0, z1, mat, nom='Paroi'):
    L = Lot(nom); L.boite(x0, x1, 30, 560, z0, z1, mat, col=(z0 < 200)); L.fin()
paroi(-332, -300, 0, 1290, 'brique'); paroi(-326, -304, 1290, 1910, 'tole')
paroi(420, 452, 0, 1150, ('brique', .5)); paroi(424, 446, 1150, 1910, 'tole_rouillee')
# couvre-joints et fenêtres de la tour, vus au-dessus des ailes
L = Lot('Flancs_tour')
for x, s, z0 in ((-326, -1, 1290), (446, 1, 1150)):
    for y in (150, 310, 450): L.boite(x+s*1-2, x+s*1+2, y-3, y+3, z0, 1905, 'fer_noir'); L.rivets([(x+s*3, y, z) for z in np.arange(z0+30, 1890, 80)], (s, 0, 0), 2.2, 'bronze')
    for y, z, al in ((230, 1420, .6), (400, 1660, .12)):
        L.boite(x-4 if s < 0 else x-1, x+1 if s < 0 else x+4, y-38, y+38, z, z+112, 'fer_noir'); L.boite(x+s*4.6-.4, x+s*4.6+.4, y-31, y+31, z+7, z+105, ('lueur', al) if al > .3 else 'vitre_sale')
        for q in (y-31, y, y+31): L.boite(x+s*5.6-.6, x+s*5.6+.6, q-1.5, q+1.5, z+5, z+107, 'fer_noir')
L.fin()

# croix de contreventement à ridoirs
def croix(a, b, c, d, r=2.2, nom='Croix'):
    """a-b-c-d : bas gauche, bas droit, haut droit, haut gauche"""
    L = Lot(nom)
    for p, q in ((V3(a), V3(c)), (V3(b), V3(d))):
        L.cyl(p, q, r, 'fer_noir', 4); m = p.lerp(q, .5 if p.x < q.x else .42); u = (q-p).normalized(); L.cyl(m-u*16, m+u*16, r*2.1, 'acier', 6); L.cyl(m-u*19, m-u*15, r*2.6, 'laiton', 6)
    for p in (a, b, c, d): p = V3(p); L.boite(p.x-9, p.x+9, p.y-4, p.y+4, p.z-9, p.z+9, 'fonte'); L.boulon(p+V3((0, -4, 0)), -UY, 2.6, 'acier')
    L.fin()
for x, z0 in ((-334, 1300), (456, 1165)):
    L = Lot('Croix_flanc')
    for z in (z0, z0+300):
        z1 = min(z+300, 1900)
        for a, b in (((x, 40, z), (x, 545, z1)), ((x, 545, z), (x, 40, z1))): L.cyl(a, b, 2.4, 'fer_noir', 4)
        for p in ((x, 40, z), (x, 545, z), (x, 40, z1), (x, 545, z1)): L.boite(p[0]-5, p[0]+5, p[1]-9, p[1]+9, p[2]-9, p[2]+9, 'fonte')
    L.fin()
croix((XG, -6, 1752), (XN-6, -6, 1752), (XN-6, -6, 1890), (XG, -6, 1890)); croix((XN+6, -6, 1752), (XD, -6, 1752), (XD, -6, 1890), (XN+6, -6, 1890))
croix((XG, 590, 520), (XD, 590, 520), (XD, 590, 900), (XG, 590, 900), 1.8); croix((XG, 590, 1740), (XD, 590, 1740), (XD, 590, 1895), (XG, 590, 1895), 1.8)

# =================================================================== 2. LA NORIA
H = ZH-ZB; LB = 2*H+2*math.pi*RW
def chemin(s):
    """position (x, z) d'un point de la chaîne : monte à gauche, passe en haut, descend à droite, passe dessous"""
    s %= LB
    if s < H: return XN-RW, ZB+s
    s -= H
    if s < math.pi*RW: a = math.pi-s/RW; return XN+RW*math.cos(a), ZH+RW*math.sin(a)
    s -= math.pi*RW
    if s < H: return XN+RW, ZH-s
    s -= H; a = -s/RW; return XN+RW*math.cos(a), ZB+RW*math.sin(a)
# chaînes : 144 maillons de 244 mm
for y in (YA, YB):
    L = Lot('Chaine_noria'); n = 100
    for i in range(n):
        (ax, az), (bx, bz) = chemin(i*LB/n), chemin((i+1)*LB/n); d = V3((bx-ax, 0, bz-az)).normalized()
        for q in ((-3.3, 3.3) if i % 2 == 0 else (0.,)):
            L.barreau(V3((ax, y+q, az))-d*3.5, V3((bx, y+q, bz))+d*3.5, 1.5, 8., 'acier', UY, bouts=False)
        if i % 10 == 0: L.cyl((ax, y-5, az), (ax, y+5, az), 3.4, 'fer_noir', 4)
    L.fin()
# roues à empreintes Ø 2 800, 36 dents
def empreintes(y, z, nom):
    L = Lot(nom); o = V3((XN, y, z)); Fv = -UY
    _jante(L, o, Fv, RW-4, 13, 16, 'fonte', 36); _jante(L, o, Fv, RW-24, 7, 6, 'peinture_rouge', 24)
    A = base3(o+V3((0, 5, 0)), UX, -UY)
    for i in range(36):
        t = 2*math.pi*(i+.5)/36; u = V3((math.cos(t), math.sin(t), 0)); v = V3((-u.y, u.x, 0))
        L.prisme([tuple((u*r+v*w)[:2]) for r, w in ((RW-6, -5), (RW+6, -2.5), (RW+6, 2.5), (RW-6, 5))], 10, 'fonte', A, True)
    _rayons(L, o, Fv, 18, RW-18, 6, 17, 7, 'fonte', .2); L.rev([(24, -12), (24, 12)], o, Fv, 'fonte', 14); L.rev([(10, -16), (10, 16)], o, Fv, 'acier_poli', 10)
    L.rivets([o+V3((18*math.cos(t), -12.3, 18*math.sin(t))) for t in np.arange(6)*math.pi/3+.2], Fv, 3.4, 'bronze')
    anime(L.fin(), Matrix(), o, Fv, 'tourne', -.22/(2*math.pi*RW*.01), nom=nom.lower())
for y, q in ((YA, 'av'), (YB, 'ar')): empreintes(y, ZB, 'Roue_basse_'+q); empreintes(y, ZH, 'Roue_haute_'+q)
L = Lot('Arbre_bas'); L.cyl((XN, 8, ZB), (XN, 556, ZB), 8, 'acier_poli', 12); anime(L.fin(), Matrix(), (XN, 8, ZB), (0, -1, 0), 'tourne', -.025, nom='arbre_bas')
L = Lot('Portees')
_palier(L, (XN, 26, ZB), UY, 9.5, 0); _palier(L, (XN, 540, ZB), UY, 9.5, 0)
for y in (26, 556):                                    # tirants qui pendent les paliers bas à la poutre haute
    L.boite(XN-7, XN+7, y-5, y+5, ZB+14, ZH-20, 'fer_noir'); L.rivets([(XN, y-5.4, z) for z in np.arange(ZB+90, ZH-60, 110)], (0, -1, 0), 2.6, 'bronze')
L.boite(XN-10, XN+10, 540, 566, ZB-14, ZB+18, 'fonte')
for y0, y1 in ((8, 44), (516, 562)): L.cyl((XN, y0, ZH), (XN, y1, ZH), 9, 'acier_poli', 10); L.boite(XN-22, XN+22, y0 if y0 < 100 else y1-20, y0+20 if y0 < 100 else y1, ZH-22, ZH+22, 'fonte')
for y in (YA, YB):                                     # vis de tension des roues hautes
    L.cyl((XN, y+(-30 if y < 100 else 40), ZH+24), (XN, y+(-30 if y < 100 else 40), ZH+120), 3.2, 'acier', 8); L.boite(XN-12, XN+12, y+(-38 if y < 100 else 32), y+(-22 if y < 100 else 48), ZH+22, ZH+34, 'laiton')
L.fin()

L = Lot('Garde_noria')                                  # lisses au fond de la fosse ; rien ne passe sous les berceaux
for x in (-290, -60, 180, 400): L.boite(x-3, x+3, 576, 582, 0, 108, 'fer_noir', '-z'); L.boite(x-6, x+6, 573, 585, 0, 5, 'fonte', '-z')
for z, m in ((55, 'fer_noir'), (105, 'laiton_mat')): L.boite(-293, 403, 576.5, 581.5, z-2.5, z+2.5, m)
L.col(-300, 420, 0, 582, 0, 200); L.fin()

# ---------------- véhicules endormis (repère du berceau : axe en 0, plancher en z = -262)
ZP = -262.
def roue_pendante(L, x, y, z, r, l=11.):
    L.rev([(r-7, -l/2), (r, -l*.35), (r, l*.35), (r-7, l/2), (r-7, -l/2)], (x, y, z), UX, 'bitume', 12, False); _rayons(L, V3((x, y, z)), UX, 3, r-7, 6, 2.6, 2.2, 'laiton_mat'); L.rev([(5, -l*.7), (5, l*.7)], (x, y, z), UX, 'acier', 8)
def fiacre(L, teinte, graine):
    r = np.random.default_rng(graine); zc = ZP+62
    for y in (125, 405):
        for s in (-1, 1): roue_pendante(L, s*81, y, ZP+52, 48, 19)
        L.cyl((-81, y, ZP+52), (81, y, ZP+52), 3.4, 'fer_noir', 6); L.boite(-46, 46, y-20, y+20, ZP, ZP+19, 'fer_noir'); L.boite(-40, 40, y-9, y+9, ZP+19, zc-16, 'fonte')      # cales sous le châssis
    for s in (-1, 1): L.boite(s*44-5, s*44+5, 92, 455, zc-16, zc-4, 'fer_noir')
    prof = [(-62, zc-4), (62, zc-4), (66, zc+54), (60, zc+108), (38, zc+134), (0, zc+142), (-38, zc+134), (-60, zc+108), (-66, zc+54)]
    L.prisme([(x, z) for x, z in prof], 190, teinte, base3((0, 348, 0), UX, -UY), True)                        # caisse arrondie
    for y in (160, 255, 346): L.tube([(x*1.015, y, z+(1.5 if z > zc+10 else 0)) for x, z in prof[1:]], 2.2, 'laiton_mat', 4)
    # face avant : deux hublots clos (il dort), pare-chocs, lanterne éteinte, numéro
    for s in (-1, 1): L.rev([(19, 0), (19, 4), (15, 5.5)], (s*28, 158, zc+92), -UY, 'laiton', 12); L.rev([(14, 4.6), (.1, 5.2)], (s*28, 158, zc+92), -UY, 'vitre_sale', 12, False); L.boite(s*28-16, s*28+16, 149.5, 153, zc+91, zc+104, 'fer_noir')
    L.boite(-44, 44, 154, 159, zc+22, zc+58, 'fer_noir'); [L.boite(-38+i*12, -34+i*12, 152.6, 154.6, zc+26, zc+54, 'laiton_mat') for i in range(7)]
    L.boite(-70, 70, 140, 152, zc-12, zc+4, 'acier'); L.rev([(8, 0), (10, 9), (7, 17), (.1, 19)], (0, 150, zc+142), UZ, 'laiton', 8)
    # tambour du ressort moteur, à l'arrière, et clé
    L.rev([(54, -34), (58, -28), (58, 28), (54, 34)], (0, 405, zc+52), UX, 'fonte', 16); L.tube([(36, 405+(10+a*2.1)*math.cos(a), zc+52+(10+a*2.1)*math.sin(a)) for a in np.linspace(0, 19, 18)], 1.8, 'acier_poli', 4)
    L.cyl((0, 405, zc+52), (0, 470, zc+52), 4, 'laiton', 6); L.boite(-20, 20, 468, 476, zc+46, zc+58, 'laiton')
    for s in (-1, 1): L.boite(s*52-9, s*52+9, 146, 157, zc+30, zc+60, 'fer_noir'); L.boite(s*52-6, s*52+6, 144.6, 147, zc+34, zc+55, ('lueur', .85))        # deux lanternes de veille
    if r.random() < .7: L.bosse(-52, -12, zc+10, zc+44, 1.6, 'tole_rouillee', .6, 158)
    L.boite(62, 68, 196, 300, zc+52, zc+100, 'fer_noir'); L.boite(68, 69, 204, 292, zc+58, zc+94, 'vitre_sale')
def triporteur(L, graine):
    zc = ZP+54
    roue_pendante(L, 0, 118, ZP+38, 32, 14)
    for s in (-1, 1): roue_pendante(L, s*74, 372, ZP+46, 40); L.barreau((s*3, 100, ZP+38), (s*3, 146, zc+74), 5, 6, 'fer_noir', UX)
    L.cyl((-74, 372, ZP+46), (74, 372, ZP+46), 3.6, 'fer_noir', 6); L.boite(-40, 40, 352, 392, ZP, ZP+42, 'fer_noir'); L.boite(-28, 28, 190, 225, ZP, zc-8, 'fer_noir')
    L.barreau((0, 140, zc+70), (0, 372, ZP+50), 8, 9, 'peinture_verte')
    L.cyl((0, 140, zc+60), (0, 132, zc+128), 4, 'acier', 8); L.cyl((-46, 132, zc+128), (46, 132, zc+128), 2.8, 'laiton', 6); L.rev([(13, -8), (16, 5), (13, 9)], (0, 124, zc+108), -UY, 'laiton', 10); L.rev([(12.5, 8), (.1, 11)], (0, 124, zc+108), -UY, ('lueur', .85), 10, False)
    L.boite(-24, 24, 196, 250, zc+52, zc+62, 'toile'); L.cyl((0, 220, zc+6), (0, 222, zc+52), 5, 'fer_noir', 6)
    for s in (-1, 1): L.boite(s*58-4, s*58+4, 285, 462, zc+6, zc+112, 'peinture_bleue')
    L.boite(-54, 54, 285, 293, zc+6, zc+112, 'peinture_bleue'); L.boite(-54, 54, 454, 462, zc+6, zc+112, 'peinture_bleue'); L.boite(-54, 54, 293, 454, zc+6, zc+14, 'tole')
    for z in (zc+22, zc+98): L.boite(-63, 63, 282.5, 285.5, z-3, z+3, 'laiton_mat'); L.rivets([(q, 282, z) for q in (-52, -26, 0, 26, 52)], (0, -1, 0), 2, 'bronze')
    for i in range(4): L.rev([(14, 0), (16, 8), (16, 34), (6, 40), (5, 46)], (-28+(i % 2)*56, 325+(i//2)*88, zc+13), UZ, 'cuivre' if i % 2 else 'fer_blanc', 9)
def berceau(k, charge):
    s0 = 2*H+math.pi*RW+math.pi*RW/2+k*LB/8; px, pz = chemin(s0); M = Matrix.Translation((px, 0, pz))
    p = pivot('berceau_%d' % k, (px, 280, pz)); L = Lot('Berceau', M)
    for y, sg in ((60, -1), (500, 1)):
        L.cyl((0, y+sg*24, 0), (0, y-sg*6, 0), 5.5, 'acier_poli', 8); L.rev([(12, -5), (12, 5)], (0, y, 0), UY, 'fonte', 10)
        for s in (-1, 1): L.barreau((s*3, y, -5), (s*93, y, ZP+4), 5.5, 5, 'fer_noir', UY); L.boite(s*93-9, s*93+9, y-4, y+4, ZP-8, ZP+10, 'fonte'); L.rivets([(s*93, y+sg*4.4, ZP+2)], (0, sg, 0), 2.6, 'bronze')
        if y > 100: L.barreau((-47, y, -132), (47, y, -132), 6, 4, 'fer_noir', UY)
    L.boite(-100, 100, 56, 504, ZP-8, ZP-1, 'plaque_sol')
    for s in (-1, 1):
        L.boite(s*100-3 if s > 0 else -100, 100 if s > 0 else -97, 56, 504, ZP-2, ZP+15, 'fer_noir')
        for q in (-16, 16): L.boite(s*68+q-2, s*68+q+2, 70, 490, ZP-1.4, ZP+2.6, 'acier')     # deux ornières polies
    L.boite(-100, 100, 52, 57, ZP-12, ZP+4, 'peinture_noire' if k % 3 else 'tole_rouillee')
    L.rivets([(x, 51.6, ZP-4)for x in (-84, 84)], (0, -1, 0), 2.4, 'acier')
    for x, y in ((-68, 92), (68, 92), (-68, 470), (68, 470)):        # quatre cales à vis
        L.add('peinture_rouge', [(x+a, y+b, ZP+c-1.4) for a, b, c in ((-13, -11, 0), (13, -11, 0), (13, 11, 0), (-13, 11, 0), (-13, 3, 15), (13, 3, 15), (13, 11, 15), (-13, 11, 15))], [(0, 1, 5, 4), (4, 5, 6, 7), (1, 2, 6, 5), (3, 0, 4, 7), (2, 3, 7, 6)])
    if k != 6:
        L.boite(-17, 17, 50.4, 52.4, ZP-12, ZP+9, 'email_blanc'); texte(str(k+1), base3(M@V3((0, 50, ZP-2)), UX, -UY), 15)
    else:                                                            # le septième : une entaille par nuit impayée
        for i in range(23):
            x = -64+i*5.6+(i//5)*6; L.boite(x-.8, x+.8, 51.2, 52.4, ZP-9, ZP+1, 'acier_poli')
    if charge in ('F', 'G', 'R'): fiacre(L, dict(F='peinture_noire', G='peinture_verte', R='peinture_rouge')[charge], k+3)
    elif charge == 'T': triporteur(L, k+3)
    else:
        L.tube([(-60+40*math.cos(a), 250+55*math.sin(a), ZP+3+a*.3) for a in np.linspace(0, 14, 24)], 3.4, 'mailles', 4, True); L.boite(30, 70, 330, 390, ZP, ZP+24, 'fer_noir'); L.boite(33, 67, 333, 387, ZP+24, ZP+27, 'laiton_mat')
    L.fin(p); ancre('accroche', (px, 280, pz+ZP), (0, -1, 0), parent=p, sorte='rouleur', berceau=k+1, libre=charge == '-')
    return p, s0
berceaux = [berceau(k, c) for k, c in enumerate(('F', 'T', 'G', '-', 'R', 'T', '-', 'F'))]
def noria_pose(t):
    for p, s0 in berceaux:
        a, b = chemin(s0); c, d = chemin(s0+t*LB); placer(p, c-a, 0., d-b)
anim.IPS = 2; cycle('repos', 160, noria_pose)

# =================================================================== 3. LA TÊTE DE LA TOUR : pignon, lanterneau
ZE, ZF = 1910., 2040.
L = Lot('Toit_tour')
for s, xe in ((-1, XG-32), (1, XD+32)):
    a = V3((xe, -34, ZE)); b = V3((XN+s*150, -34, ZF-35))
    L.add('zinc', [(a.x, -34, a.z-3), (b.x, -34, b.z-3), (b.x, 616, b.z-3), (a.x, 616, a.z-3), (a.x, -34, a.z+3), (b.x, -34, b.z+3), (b.x, 616, b.z+3), (a.x, 616, a.z+3)], [(3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (2, 3, 7, 6), (3, 0, 4, 7), (1, 2, 6, 5)] if s < 0 else [(0, 1, 2, 3), (7, 6, 5, 4), (4, 5, 1, 0), (6, 7, 3, 2), (7, 4, 0, 3), (5, 6, 2, 1)])
    for y in np.arange(20, 600, 66): L.barreau(a+V3((0, y+34, 5)), b+V3((0, y+34, 5)), 5, 4, 'zinc')
    L.barreau(a+V3((0, 3, -9)), b+V3((0, 3, -9)), 14, 16, 'fonte')
L.fin()
# pignon de tôle au-dessus de la baie, portant le nom
L = Lot('Pignon_tour')
L.prisme([(XG-6, ZE-16), (XD+6, ZE-16), (XD+6, ZE), (XN+150, ZF-38), (XN-150, ZF-38), (XG-6, ZE)], 8, 'tole', base3((0, -10, 0), UX, -UY), True)
L.boite(XG-24, XD+24, -40, -8, ZE-24, ZE-14, 'fonte')
L.boite(XN-190, XN+190, -23, -18, ZE-8, ZE+72, 'peinture_noire'); L.boite(XN-196, XN+196, -21, -18, ZE-13, ZE+77, 'laiton_mat')
texte('REMISE', Matrix.Translation((XN, -23.1, ZE+32))@Matrix.Rotation(math.pi/2, 4, 'X'), 66, 'email_blanc', .3)
for x in np.arange(XG+10, XD, 58): L.rivets([(x, -18.5, ZE-12)], (0, -1, 0), 3, 'bronze')
L.fin()
# lanterneau vitré, lames d'aération, où logent les roues hautes
def lanterneau():
    L = Lot('Lanterneau'); x0, x1 = XN-160, XN+160; z0, z1 = ZF-40, 2112.
    for y in (-30, 596):
        L.boite(x0, x1, y-3, y+3, z0-4, z0+6, 'fonte')
        for x in np.linspace(x0, x1, 7): L.boite(x-3, x+3, y-3, y+3, z0, z1, 'fonte')
        for i in range(6):
            a = x0+i*(x1-x0)/6+3; L.boite(a, a+(x1-x0)/6-6, y-1, y+1, z0+4, z1-4, ('lueur', .35) if i in (1, 2, 4) else 'vitre_sale')
    for x in (x0, x1):
        for k in range(4): z = z0+8+k*17; L.boite(x-3, x+3, -30, 596, z, z+5, 'zinc', T=_tourne(x, 0, 25 if x > XN else -25, 'Y', z))
        for y in np.linspace(-30, 596, 6): L.boite(x-4, x+4, y-4, y+4, z0-6, z1, 'fonte')
    for s in (-1, 1):
        L.add('zinc', [(XN+s*188, -46, z1-6), (XN, -46, 2152), (XN, 612, 2152), (XN+s*188, 612, z1-6), (XN+s*188, -46, z1-1), (XN, -46, 2157), (XN, 612, 2157), (XN+s*188, 612, z1-1)], [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (3, 2, 6, 7), (0, 3, 7, 4)] if s > 0 else [(3, 2, 1, 0), (4, 5, 6, 7), (1, 5, 4, 0), (7, 6, 2, 3), (4, 7, 3, 0)])
        for y in np.linspace(-20, 586, 9): L.barreau((XN+s*186, y, z1+1), (XN, y, 2159), 4, 3, 'zinc')
    L.prisme([(x0, z1), (x1, z1), (XN, 2150)], 2, 'vitre_sale', base3((0, -30, 0), UX, -UY), True)
    L.cyl((XN, -50, 2157), (XN, 616, 2157), 3.6, 'fer_noir', 6)
    L.fin()
lanterneau()
for x in (XN-95, XN+95):
    L = Lot('Lampe_lanterne'); L.cyl((x, 280, 2100), (x, 280, 1958), 1.2, 'fer_noir', 4); L.rev([(5, 0), (26, -18), (27, -22), (4, -10)], (x, 280, 1968), UZ, 'peinture_verte', 10, False); archi._ampoule(L, (x, 280, 1955), -UZ, 5); L.boite(x-2, x+2, 276, 284, 2094, 2104, 'fonte'); L.boite(x-2, x+2, -30, 596, 2102, 2108, 'fer_noir'); L.fin()
    lampe((x, 280, 1935), 160, portee=12, groupe='atelier')
# =================================================================== 4. AILE GAUCHE : la machine, la soute, la bâche
AG = pan((-601, 0, 0)); LG = 538.                 # x de -870 à -332
grille = baie(-1, 0, 500, 415, 'arc', fleche=62, passe=True)
mur(AG, LG, 500, [grille], 'brique', ep=34, linteau=None, chants='g', col=False)
L = Lot('Piedroits', AG); L.col(-269, -251, 0, 34, 0, 500); L.col(249, 269, 0, 34, 0, 500); L.fin()
loge(Matrix.Translation((0, 0, 0))@pan((-601, 0, 0)), 0, 0, 500, 415, prof=375, y=30, puissance=190)
L = Lot('Grille_machine', AG)
for x in np.arange(-240, 250, 18.4):
    zt = 353+62*max(0, 1-((x+1)/250)**2); L.boite(x-1.3, x+1.3, 8, 11, 0, zt, 'fer_noir', '-z')
for z in (16, 112, 300): L.boite(-250, 248, 5, 12, z-3, z+3, 'fer_noir')
L.boite(-250, 248, 3.5, 8, 108, 116, 'laiton_mat')                                    # lisse de laiton, polie par les coudes
L.boite(-250, -20, 4, 9, 18, 58, 'tole'); L.bosse(-190, -120, 24, 52, 2.6, 'tole', 1, 2.5); L.bosse(-100, -30, 20, 44, 3, 'tole_rouillee', 1.4, 4.2)
L.rivets([(x, 1.5 if x > -200 else 3.5, 54) for x in np.arange(-236, -30, 34)], (0, -1, 0), 2, 'bronze')
L.boite(150, 158, -1, 6, 0, 300, 'fonte'); [L.rev([(5, -5), (5, 5)], (154, 2, z), UZ, 'laiton', 8) for z in (60, 250)]; L.boite(168, 188, 1, 7, 118, 144, 'fonte'); L.cyl((178, 1, 131), (178, -4, 131), 4, 'laiton', 8)
L.col(-250, 249, 4, 14, 0, 415); L.fin()
ancre('interaction', AG@V3((178, 0, 131)), (0, -1, 0), action='regarder_machine')

# ---- machine à balancier : colonne, balancier de 3,2 m, cylindre, bielle, volant Ø 2 600, vis 1:40
XM, ZV = -470., 148.
L = Lot('Volant'); o = V3((XM, 180, ZV))
_jante(L, o, -UY, 130, 20, 17, 'fonte', 36); _cercles(L, o, -UY, 129.4, (-8, 8), 'laiton_mat', 36, .8, .9); _rayons(L, o, -UY, 14, 116, 8, 11, 6, 'peinture_rouge', .1); L.rev([(22, -15), (22, 15)], o, -UY, 'fonte', 14); L.rev([(8, -52), (8, 40)], o, -UY, 'acier_poli', 10)
L.prisme([(-10, -12), (32+10, -8), (32+10, 8), (-10, 12)], 7, 'acier', base3((XM, 160, ZV), UX, -UY), True); L.cyl((XM+32, 152, ZV), (XM+32, 134, ZV), 4.5, 'acier_poli', 8)
L.boite(-10, 10, -92, -56, -3, 9, 'fonte', T=base3((XM, 164, ZV), UX, -UY)); anime(L.fin(), Matrix(), o, (0, -1, 0), 'tourne', 1., nom='volant_machine')
L = Lot('Bati_machine')
_palier(L, (XM, 200, ZV), UY, 9, ZV-6); _palier(L, (XM, 219, ZV), UY, 8, ZV-6); L.boite(XM-48, XM+48, 170, 250, 0, 7, 'fonte', '-z')
xc = -632.; L.rev([(30, 0), (30, 8), (13, 16), (10, 150), (13, 300), (20, 316)], (xc, 165, 0), UZ, 'peinture_verte', 14); _cercles(L, (xc, 165, 0), UZ, 11, (60, 250), 'laiton', 14, 3, 2)
_palier(L, (xc, 165, 333), UY, 7.5, 16)
L.boite(-830, -748, 118, 212, 0, 26, 'fonte', '-z')
cyl_o = V3((-790, 165, 26)); L.rev([(30, 0), (30, 7), (22, 9), (22, 88), (30, 90), (30, 97), (12, 100), (8, 108), (4, 110)], cyl_o, UZ, 'peinture_verte', 16); _cercles(L, cyl_o, UZ, 22, (30, 52, 74), 'laiton', 16, 2, 1.4)
L.rivets([cyl_o+V3((26*math.cos(t), 26*math.sin(t), 97.5)) for t in np.arange(8)*math.pi/4], UZ, 2.6, 'acier')
L.tube(coudes([(-812, 165, 46), (-840, 165, 46), (-840, 165, 400)], 14), 7, 'laine_laitier', 9, bouts=True); _bride(L, (-840, 165, 210), UZ, 7); _vanne(L, (-840, 165, 150), UZ, -UY, 7); _manometre(L, (-825, 148, 190), -UY, 11); L.cyl((-840, 165, 190), (-825, 152, 190), 2, 'cuivre', 6)
L.rev([(4, 0), (6, 10), (8, 14), (3, 24)], (-840, 165, 240), UX, 'laiton', 8); L.cyl((-790, 140, 40), (-765, 120, 4), 2.6, 'cuivre', 6)
L.col(-830, -750, 120, 210, 0, 130); L.fin()
L = Lot('Balancier'); o = V3((xc, 158, 333))
L.prisme([(-158, -9), (0, -26), (158, -9), (158, 9), (0, 26), (-158, 9)], 9, 'peinture_noire', base3((xc, 162, 333), UX, -UY), True); L.prisme([(-120, -4), (0, -14), (120, -4), (120, 4), (0, 14), (-120, 4)], 11, 'fonte', base3((xc, 163, 333), UX, -UY), True)
L.rivets([(xc+u, 152.6, 333+s*(24-abs(u)*.105)) for u in np.linspace(-148, 148, 13) for s in (-1, 1)], (0, -1, 0), 2.2, 'bronze')
L.cyl((xc, 145, 333), (xc, 185, 333), 7, 'acier_poli', 10); [L.cyl((xc+s*158, 148, 333), (xc+s*158, 176, 333), 4.5, 'acier_poli', 8) for s in (-1, 1)]
anime(L.fin(), Matrix(), o, (0, -1, 0), 'bat', 1., .2, 0., nom='balancier_machine')
L = Lot('Tige_piston'); L.cyl((-790, 150, 130), (-790, 150, 333), 3.2, 'acier_poli', 8); L.boite(-796, -784, 144, 156, 322, 342, 'bronze'); anime(L.fin(), Matrix(), (-790, 150, 330), (0, 0, 1), 'glisse', 1., 31, .5, nom='tige_piston')
L = Lot('Bielle');
for x in (XM-7, XM+7): L.boite(x-2.5, x+2.5, 138, 146, ZV+4, 336, 'acier_poli')
for z in (ZV-38, ZV+38): L.boite(XM-44, XM+44, 138, 146, z-4, z+4, 'acier')
for x in (XM-42, XM+42): L.boite(x-3, x+3, 138, 146, ZV-38, ZV+38, 'acier')
L.boite(XM-10, XM+10, 136, 150, 326, 340, 'bronze'); anime(L.fin(), Matrix(), (XM, 142, 330), (0, 0, 1), 'glisse', 1., 31, 0., nom='bielle_machine')
# vis sans fin et roue creuse de 40 dents (module 20), carter ouvert à huile
L = Lot('Carter_vis'); L.boite(-412, -340, 236, 300, 0, 40, 'fonte', '-z'); L.boite(-408, -344, 240, 296, 40, 41, 'encre'); L.boite(-404, -350, 244, 292, 41, 41.6, 'bronze')
for x in (-410, -342): L.boite(x-6, x+6, 252, 284, 40, 64, 'fonte')
_palier(L, (-376, 300, 118), UY, 6, 112); _palier(L, (-376, 232, 118), UY, 6, 112); L.col(-412, -340, 232, 302, 0, 160); L.fin()
L = Lot('Vis_sans_fin'); L.cyl((-432, 268, 68), (-334, 268, 68), 6, 'acier_poli', 8); L.tube([(-412+t*68/(5*2*math.pi), 268+10*math.cos(t), 68+10*math.sin(t)) for t in np.linspace(0, 5*2*math.pi, 52)], 2.6, 'acier', 5, True); anime(L.fin(), Matrix(), (-432, 268, 68), (1, 0, 0), 'tourne', 1., nom='vis')
L = Lot('Roue_creuse'); o = V3((-376, 268, 118)); _jante(L, o, -UY, 38, 14, 8, 'bronze', 32); _rayons(L, o, -UY, 5, 31, 5, 7, 5, 'bronze'); L.rev([(10, -10), (10, 10)], o, -UY, 'fonte', 10); L.rev([(6, -36), (6, 36)], o, -UY, 'acier_poli', 8)
for i in range(40): t = 2*math.pi*i/40; L.barreau((-376+36*math.cos(t), 268, 118+36*math.sin(t)), (-376+42*math.cos(t), 268, 118+42*math.sin(t)), 3., 12., 'bronze', UY)
anime(L.fin(), Matrix(), o, (0, -1, 0), 'tourne', -1./40, nom='roue_creuse')
# arbre de renvoi puis chaîne montant à l'arbre bas, derrière la noria
L = Lot('Renvoi'); L.cyl((-376, 268, 118), (-376, 566, 118), 6, 'acier_poli', 8)
for x, z, r in ((-376, 118, 26), (XN, ZB, 26)): L.rev([(r, -4), (r+3, 0), (r, 4)], (x, 562, z), UY, 'fonte', 16)
for s in (-1, 1):
    a, b = V3((-376, 562, 118+s*28)), V3((XN, 562, ZB+s*28)); d = b-a
    for i in range(int(d.length/19)): p = a+d*(i*19/d.length); L.barreau(p, p+d.normalized()*16.5, 6, 3 if i % 2 else 5, 'acier', UY)
_palier(L, (-376, 530, 118), UY, 6.5, 112); L.fin()
# mécanique câblée : ancres et fumées de la machine
ancre('poste', (-700, 80, 0), (0, 1, 0), metier='remiseur'); ancre('interaction', (-840, 150, 150), (0, -1, 0), action='vanne_veine')
vapeur((-840, 140, 245), (0, -.5, 1), .35, .07, .7, rythme=.3); vapeur((-762, 118, 6), (0, -1, .2), .5, .06, .9, rythme=1.); vapeur((-376, 268, 44), (0, 0, 1), .15, .05, .2, 'chaleur')

# ---- étage de l'aile : soute du remiseur en caisse de wagon, puis retrait en tôle
A1 = pan((-601, 0, 0))
f1 = [baie(-195, 620, 96, 180, 'cintre'), baie(208, 690, 74, 108, 'droit')]
mur(A1, LG, 380, f1, ('brique', .35), ep=34, z=500, chants='g', col=False)
for i, b in enumerate(f1): fenetre(A1, b, graine=11+i, allumee=.6 if i == 0 else .2, usure=.3)
bandeau(A1, LG, 500, 'pierre', onglets='g'); bandeau(A1, LG, 868, 'pierre', onglets='g')
enc = encorbellement(A1, 16, 570, l=270, h=250, sail=68, baies='FO', style='presses', mat='tole', graine=5, allumee=.85)
L = Lot('Matricule_wagon'); L.boite(478, 604, 128.4, 131, 556, 596, 'peinture_noire'); L.fin(); texte('W 3 1178', base3((541, 128.42, 576), UX, -UY), 21, 'email_blanc')
# retrait du second étage
A2 = pan((-601, 110, 0))
f2 = [baie(-168, 960, 110, 190, 'arc', fleche=22), baie(0, 1010, 62, 62, 'rond'), baie(160, 935, 132, 232, 'droit')]
mur_tole(A2, LG, 400, f2, z=880, graine=7, usure=.35, pas=140, ep=36)
for i, b in enumerate(f2): (oeil_de_boeuf(A2, b, graine=4, allumee=.1) if b['genre'] == 'rond' else fenetre(A2, b, graine=21+i, allumee=.5 if i == 2 else .15, usure=.25))
L = Lot('Terrasse_aile'); L.boite(-870, -332, 0, 112, 872, 881, 'zinc'); L.boite(-870, -332, 110, 900, 1276, 1288, 'bitume'); L.boite(-874, -332, 100, 112, 1280, 1300, 'zinc'); L.boite(-878, -868, 100, 900, 1280, 1300, 'zinc'); L.boite(-870, -332, 890, 900, 880, 1290, 'tole'); L.fin()
garde_corps([(-866, 6, 881), (-336, 6, 881)], 100, 108, genre='tube')
croix((-862, 100, 892), (-706, 100, 892), (-706, 100, 1268), (-862, 100, 1268), 1.8); croix((-524, 100, 892), (-345, 100, 892), (-345, 100, 1268), (-524, 100, 1268), 1.8)
# linge de mailles et caisses sur la terrasse du remiseur
L = Lot('Terrasse_remiseur'); L.cyl((-860, 40, 1080), (-460, 52, 1070), .7, 'fer_noir', 4); [L.cyl((x, y, 881), (x, y, 1085), 1.8, 'fer_noir', 5) for x, y in ((-860, 40), (-460, 52))]
for x, w, h in ((-800, 56, 92), (-724, 34, 60), (-560, 70, 108)): L.add('mailles', [(x, 42, 1080), (x+w/2, 46, 1077), (x+w, 43, 1079), (x+w-3, 40, 1077-h), (x+w/2, 36, 1070-h), (x+2, 45, 1077-h*.9)], [(0, 1, 4, 5), (1, 2, 3, 4)])
L.boite(-420, -360, 26, 86, 880, 926, 'fer_noir'); L.boite(-414, -368, 34, 80, 926, 954, 'tole_rouillee'); L.fin()

# ---- toit de l'aile : bâche à eau, cheminée cerclée de la machine
L = Lot('Edicule'); L.boite(-836, -700, 200, 330, 1286, 1400, 'brique'); L.boite(-844, -692, 192, 338, 1398, 1414, 'pierre'); L.fin()
haute_cheminee((-768, 265, 1406), h=700, r0=44, r1=30, socle=50, n=14, graine=3)
rs = reservoir((-520, 500, 1286), l=270, r=92, h=58, graine=8)
L = Lot('Bache_conduite'); L.tube(coudes([(-520, 410, 1345), (-520, 120, 1345), (-520, 120, 1300), (-865, 120, 1300), (-865, -16, 1300), (-865, -16, 250)], 16), 5.5, 'zinc', 8, bouts=True)
for z in (330, 520, 760, 1000, 1200): L.boite(-873, -857, -17, -10 if z < 870 else 110, z-3, z+3, 'fer_noir')
_vanne(L, (-865, -16, 320), UZ, -UY, 5.5); L.tube([(-865, -16, 252), (-866, -24, 215), (-850, -40, 130), (-822, -38, 96), (-810, -30, 150)], 6, 'mailles', 8, True); L.rev([(6, 0), (8, 6), (7, 20)], (-810, -30, 146), UZ, 'laiton', 8); L.boite(-816, -806, -30, 1, 150, 158, 'fonte'); L.fin()
ancre('interaction', (-840, -40, 130), (0, -1, 0), action='eau_colmateuse'); vapeur((-812, -40, 96), (0, 0, -1), .3, .04, .4, 'goutte', .6)

# =================================================================== 5. AILE DROITE : la porte P5, le logis en retrait
AD = pan((711, 0, 0)); LD = 518.                 # x de 452 à 970
XP = 730.; pb = baie(XP-711, 0, 338, 432, 'droit', passe=True, nu=True)
mur(AD, LD, 500, [pb], ('brique', .3), ep=34, interieur='brique', chants='d')
L = Lot('Porte_P5'); x = XP
for s in (-1, 1):
    q = x+s*166; L.boite(q-7, q+7, -8, 36, 0, 432, 'fer_noir', '-z'); L.couture((q, -8.4, 20), (q, -8.4, 420), 40, 2.2, 'bronze'); L.boite(q-11, q+11, -12, 2, 0, 44, 'fonte', '-z'); L.boite(q-s*8-1, q-s*8+1, -10, -6, 30, 130, 'acier_poli')
for k in range(3):
    z = 404-k*15; L.bande([(2, z-15), (-1.6, z-13.5), (-1.6, z-6), (2, z-1), (2, z)], x-160, x+160, 'peinture_rouge' if k == 1 else 'tole', bouts=False, y=14)
L.boite(x-160, x+160, 11, 17, 354, 362, 'fer_noir'); L.bosse(x-30, x+30, 355, 361, 2, 'laiton', .6, 11)
L.boite(x-180, x+180, -14, 8, 420, 476, 'tole'); L.cyl((x-182, -3, 448), (x+182, -3, 448), 29, 'tole', 14); [L.cyl((x+q-4, -3, 448), (x+q+4, -3, 448), 31, 'fer_noir', 14) for q in (-176, -60, 60, 176)]
L.boite(x-186, x+186, -36, 2, 478, 486, 'zinc')
# treuil du rideau : volant, chaîne, contrepoids
q = x+196; L.boite(q-11, q+11, -13, 1, 96, 130, 'fonte'); L.cyl((q, -13, 112), (q, -21, 112), 2.4, 'acier', 8); L.tube([(q+17*math.cos(t), -21, 112+17*math.sin(t)) for t in np.arange(12)*math.pi/6], 1.4, 'laiton', 5, True)
_rayons(L, V3((q, -21, 112)), -UY, 0, 17, 4, 2, 1.6, 'fonte'); L.cyl((q, -5, 126), (q, -5, 450), 1.2, 'acier', 4); L.cyl((q+12, -5, 112), (q+12, -5, 430), .9, 'acier', 4); L.boite(q+6, q+18, -10, 0, 210, 262, 'fonte')
L.col(x-172, x-159, -8, 36, 0, 432); L.col(x+159, x+172, -8, 36, 0, 432); L.fin()
ancre('porte', (XP, 0, 0), (0, -1, 0), classe='P5', largeur=320, hauteur=360, vers='interieur', etat='ouverte'); ancre('interaction', (XP+196, -21, 112), (0, -1, 0), action='treuil_rideau')
# pilastre d'angle et soubassement
L = Lot('Angle_droit'); L.boite(930, 970, -10, 0, 0, 500, ('brique', .5), '+y'); [L.bosse(930, 970, z, z+26, 14, 'pierre', 3, 0) for z in (0, 250, 470)]; L.boite(450, 560, -5, 1, 0, 40, 'pierre', '-z'); L.fin()
# la plaque du tarif, sur le jambage qu'on touche
L = Lot('Plaque_tarif'); L.boite(451, 559, -4, 1, 132, 204, 'fer_noir', '+y'); L.bosse(455, 555, 137, 199, 2.4, 'email_blanc', .8, -3.8)
for x in (459, 551):
    for z in (141, 195): L.boulon((x, -6.2, z), -UY, 1.3, 'laiton')
L.fin()
for t, z, h in (('ROULEUR : 4 TH', 185, 11.6), ('LA NUIT,', 169, 11.6), ('CALES COMPRISES.', 152, 9.4)): texte(t, base3((505, -6.27, z), UX, -UY), h, 'encre', .12)
affiche(pan((0, 936, 0)), 130, 150, 'cons_je_monte', 90, graine=6)
affiche(F, 505, 224, 'tarif_fiacre', 76, graine=2)
compteur(F, 498, 330, .55, graine=3); L = Lot('Tube_compteur'); L.tube(coudes([(498, -2.6, 350), (498, -2.6, 470), (452, -2.6, 470), (436, -8, 470)], 8), 2.6, 'cuivre', 6, bouts=True); L.tube(coudes([(498, -2.6, 310), (498, -2.6, 250), (478, -2.6, 250), (478, -2.6, 204)], 8), 2.6, 'cuivre', 6, bouts=True); L.fin()
# retrait : terrasse, logis de tôle de wagon, palan
L = Lot('Terrasse_droite'); L.boite(452, 970, -16, 132, 492, 503, 'zinc'); L.boite(452, 970, -20, -14, 486, 505, 'fonte'); L.boite(452, 970, 130, 760, 1138, 1150, 'bitume'); L.boite(452, 970, 750, 760, 500, 1150, 'brique'); L.fin()
garde_corps([(456, -8, 503), (962, -8, 503), (962, 128, 503)], 100, 101, genre='tube')
DR2 = pan((711, 130, 0))
f3 = [baie(-176, 503, 88, 226, 'droit', passe=False), baie(-30, 960, 80, 130, 'cintre'), baie(128, 940, 190, 140, 'droit')]
mur_tole(DR2, LD, 650, f3, z=500, mat='tole', graine=13, usure=.45, pas=150, ep=36)
fenetre(DR2, f3[0], (2, 5), graine=30, allumee=.45)
fenetre(DR2, f3[1], graine=31, allumee=.1); fenetre(DR2, f3[2], (5, 3), graine=32, allumee=.65, usure=.3)
DRc = pan((970, 445, 0), (1, 0, 0))
f5 = [baie(-190, 640, 92, 150, 'cintre'), baie(90, 900, 150, 130, 'droit')]
mur_tole(DRc, 630, 650, f5, z=500, mat='tole', graine=17, usure=.5, pas=170, ep=36)
for i, b in enumerate(f5): fenetre(DRc, b, graine=34+i, allumee=.5 if i == 0 else .15, usure=.4)
L = Lot('Cote_droit', DRc)
L.tube(coudes([(-290, -14, 500), (-290, -14, 850), (-20, -14, 850), (-20, -14, 1120), (250, -14, 1120)], 20), 9, 'laine_laitier', 8, bouts=True)
for x, z in ((-290, 640), (-20, 960), (150, 1120)): L.boite(x-13, x+13, -16, 0, z-4, z+4, 'fer_noir')
for x in (-250, 280): L.barreau((x, -5, 505), (x, -5, 1145), 16, 10, 'fonte', UY)
L.barreau((-250, -4, 505), (280, -4, 1145), 5, 3, 'fer_noir', UY)
L.fin()
train_mural(DR2, 92, 746, dents=(12, 30, 14, 24), angles=(12., -30., 34.), tours=.05)
L = Lot('Arbre_compteur', DR2); L.cyl((-20, -13, 720), (-262, -13, 720), 2.6, 'acier_poli', 6); [_palier(L, (x, -13, 720), UX, 4, 0) for x in (-90, -200)]; [L.boite(x-6, x+6, -9, 1, 712, 728, 'fonte') for x in (-90, -200)]; L.fin()
croix((640, 118, 516), (952, 118, 516), (952, 118, 640), (640, 118, 640), 1.6)
# toit incliné, deux ventilateurs, gouttière et descente
L = Lot('Auvent_toit'); L.add('zinc', [(452, 96, 1150), (978, 96, 1150), (978, 420, 1232), (452, 420, 1232), (452, 96, 1157), (978, 96, 1157), (978, 420, 1239), (452, 420, 1239)], [(3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (3, 0, 4, 7), (2, 3, 7, 6)])
for x in np.arange(470, 978, 62): L.barreau((x, 96, 1160), (x, 420, 1242), 5, 4, 'zinc')
for x in (460, 966): L.add('tole', [(x-4, 130, 1150), (x+4, 130, 1150), (x+4, 420, 1150), (x-4, 420, 1150), (x-4, 420, 1232), (x+4, 420, 1232), (x-4, 130, 1158), (x+4, 130, 1158)], [(0, 3, 4, 6), (1, 7, 5, 2), (3, 2, 5, 4), (6, 4, 5, 7)])
L.boite(452, 970, 416, 424, 1150, 1232, 'tole'); L.cyl((452, 94, 1148), (978, 94, 1148), 8, 'cuivre', 8); L.fin()
ventilateur((590, 560, 1148), 44, 150, tours=1.3); ventilateur((800, 640, 1148), 30, 96, d=(1, -.3, 0), tours=2.1, mat='tole_rouillee')
descente(F, 946, 4, 1145, y=-18, graine=5)
L = Lot('Colliers_descente'); [L.boite(938, 954, -18, 134 if z > 500 else 1, z-3, z+3, 'fer_noir') for z in (120, 470, 640, 1000)]; L.fin()
crochet = palan(DR2, -212, 1096, sail=200, charge=270)
CY, CZ = crochet.y, crochet.z
L = Lot('Braise_montee'); Q = V3((499, CY, CZ-132))
L.rev([(16, 0), (27, 8), (31, 40), (34, 42)], Q, UZ, 'fer_noir', 12); L.rev([(30.6, 36), (.1, 41)], Q, UZ, ('braise', .5), 10, False)
for t in (0, 2.1, 4.2): L.cyl(Q+V3((32*math.cos(t), 32*math.sin(t), 40)), (499, CY, CZ+2), .9, 'acier', 4)
L.fin()
vapeur((499, CY, CZ-85), (0, 0, 1), .25, .1, .5, 'braises')

# =================================================================== 5 bis. LE ROULEUR PENDU DE PROFIL : on le lit de la rue, roues dans le vide
def rouleur_pendu(O, e, teinte, nom):
    """O = crochet ; e = échelle. Caisse de profil, l'avant à gauche, quatre roues Ø 1 400 pendantes"""
    L = Lot(nom, Matrix.Translation(O)@Matrix.Scale(e, 4)); A = lambda y: base3(Matrix.Translation(O)@Matrix.Scale(e, 4)@V3((0, y, 0)), UX, -UY)
    L.boite(-8, 8, -8, 8, -22, 4, 'fonte'); L.boite(-150, 150, -6, 6, -34, -22, 'fer_noir'); L.rivets([(x, -6.5, -28) for x in (-130, -70, 0, 70, 130)], (0, -1, 0), 2.6, 'bronze')
    for x in (-144, 144):
        for y in (-58, 58): L.cyl((x, 0, -30), (x, y, -268), 2.6, 'acier', 4)
    caisse = [(-172, -262), (-180, -196), (-150, -150), (-84, -136), (-66, -76), (-30, -58), (84, -58), (116, -82), (122, -150), (172, -162), (180, -262)]
    L.prisme(caisse, 96, teinte, base3((0, 48, 0), UX, -UY), True)
    L.prisme([(-74, -74), (-34, -50), (90, -50), (124, -76), (116, -84), (84, -60), (-30, -60), (-66, -78)], 108, 'tole', base3((0, 54, 0), UX, -UY), True)
    L.boite(-182, 182, -52, 52, -272, -258, 'fer_noir')
    for z in (-160, -248): L.boite(-172, 176, -50.5, -47.5, z-3.5, z+3.5, 'laiton_mat')
    L.boite(-52, 26, -50, -47, -136, -76, 'fer_noir'); L.boite(-46, 20, -51.5, -49, -130, -82, ('lueur', .6)); L.boite(-15, -11, -53, -50, -130, -82, 'fer_noir')
    L.boite(38, 100, -50, -47.5, -240, -78, 'fer_noir'); L.boite(42, 96, -51, -49, -236, -82, teinte); L.boite(86, 92, -54, -50, -168, -152, 'laiton')
    L.rev([(21, 0), (21, 5), (16, 7)], (-108, -48, -194), -UY, 'laiton', 12); L.rev([(15, 5.5), (.1, 7)], (-108, -48, -194), -UY, 'vitre_sale', 12, False); L.boite(-126, -90, -57, -54, -196, -180, 'fer_noir')      # l'œil clos
    L.boite(-192, -176, -20, 20, -236, -206, 'fer_noir'); L.boite(-195, -191, -13, 13, -231, -211, ('lueur', .85))
    L.rev([(34, -54), (38, -49), (38, 49), (34, 54)], (146, 0, -168), UY, 'fonte', 12); L.cyl((146, -56, -168), (190, -56, -168), 4.5, 'laiton', 6); L.boite(186, 196, -60, -52, -190, -146, 'laiton')
    for x in (-118, 122):
        L.cyl((x, -76, -268), (x, 76, -268), 6, 'acier_poli', 8)
        for y in (-66, 66):
            o = V3((x, y, -268))
            L.rev([(60, -9), (70, -5), (70, 5), (60, 9), (60, -9)], o, UY, 'bitume', 14, False); L.rev([(61, -6), (52, 0), (61, 6)], o, UY, 'laiton_mat', 14, False)
            _rayons(L, o, -UY, 10, 61, 8, 5, 3.5, 'peinture_creme'); L.rev([(12, -12), (12, 12)], o, UY, 'fonte', 8)
    return L.fin()
L = Lot('Potence_rouleur'); L.boite(438, 890, 8, 28, 1738, 1762, 'fer_noir'); L.boite(438, 890, 5, 31, 1760, 1768, 'fonte')
L.barreau((440, 18, 1905), (852, 18, 1766), 9, 7, 'fer_noir', UY); L.barreau((440, 18, 1560), (600, 18, 1740), 11, 9, 'fonte', UY)
for x, z in ((442, 1905), (442, 1560), (442, 1750), (852, 1766)): L.boite(x-12, x+12, 4, 32, z-14, z+14, 'fonte'); L.boulon((x, 4, z), -UY, 4, 'bronze')
L.rivets([(x, 7.6, 1750) for x in np.arange(480, 880, 55)], (0, -1, 0), 3, 'bronze')
L.rev([(8, -7), (20, -5), (16, 0), (20, 5), (8, 7)], (715, 18, 1722), UY, 'laiton', 10, False); L.boite(708, 722, 12, 24, 1722, 1740, 'fonte'); L.cyl((715, 18, 1720), (715, 18, 1692), 3, 'acier', 6); L.fin()
anime(rouleur_pendu((715, 18, 1696), 1.15, 'peinture_verte', 'Rouleur_pendu'), Matrix(), (715, 18, 1696), (0, -1, 0), 'bat', 1., .018, 0., nom='rouleur_pendu')
rouleur_pendu((722, 760, 472), .78, 'peinture_bleue', 'Rouleur_atelier')
L = Lot('Suspente_atelier'); L.cyl((722, 760, 468), (722, 760, 498), 2.4, 'acier', 6); L.boite(560, 890, 752, 768, 486, 498, 'fer_noir'); L.fin()

# =================================================================== 6. LA VEINE : arrivée, paliers chauffés, échappement
L = Lot('Veine')
chemin_v = [(-966, 150, 470), (-900, 150, 470), (-900, -30, 470), (-340, -30, 470), (-340, -30, 520), (-276, -30, 520), (-276, -30, 1660), (-276, 56, 1660)]
L.tube(coudes(chemin_v, 20), 11, 'laine_laitier', 10, bouts=True)
for x in np.arange(-800, -380, 105): _cercles(L, V3((x, -30, 470)), UX, 11, (0,), 'laiton_mat', 10, 3, 1.4); L.boite(x+38, x+46, -30, 2, 456, 466, 'fer_noir')
for z in np.arange(640, 1620, 200): _cercles(L, V3((-276, -30, z)), UZ, 11, (0,), 'laiton_mat', 10, 3, 1.4); L.boite(-292, -276, -30, 0, z-28, z-20, 'fer_noir')
_bride(L, (-925, 150, 470), UX, 11); _bride(L, (-900, 40, 470), UY, 11); _vanne(L, (-700, -30, 470), UX, -UY, 11); _manometre(L, (-628, -46, 500), -UY, 13); L.cyl((-628, -30, 478), (-628, -44, 492), 2.4, 'cuivre', 6)
L.rev([(9, 0), (11, 16), (13, 20), (6, 36), (3, 44)], (-560, -30, 478), UZ, 'laiton', 9); L.barreau((-560, -30, 524), (-520, -30, 524), 3, 3, 'acier'); L.rev([(6, -8), (6, 8)], (-520, -30, 524), UX, 'fonte', 8)
# retour vers la machine, et liaison de droite derrière la noria
L.tube(coudes([(-840, -30, 470), (-840, -30, 440), (-840, 40, 402), (-840, 165, 398)], 14), 7, 'laine_laitier', 8, bouts=True)
L.tube(coudes([(-276, -30, 600), (-276, 548, 600), (396, 548, 600), (396, 480, 600)], 18), 6, 'laine_laitier', 7, bouts=True)
for x, s in ((-276, 1), (396, -1)): L.cyl((x, 470, 180), (x, 470, 1560), 4.5, 'acier', 8)
L.fin()
vapeur((-560, -30, 526), (0, -.3, 1), .5, .09, 1.1, rythme=.12); vapeur((-925, 140, 482), (-.3, -.4, 1), .4, .08, .8)
def palier_chaud(x, s, z, k):
    if z > 1270: x += s*(-4)
    """plaque à ailettes 1,5 x 0,6 m contre la paroi, robinet, purgeur à flotteur, chandelles de glace"""
    L = Lot('Palier_chauffe'); x0 = x
    L.boite(min(x0, x0+s*5), max(x0, x0+s*5), 150, 300, z, z+60, 'fonte')
    for i in range(7):
        y = 160+i*22; dz = 0 if (i*7+k) % 11 else 5; L.boite(min(x0+s*5, x0+s*17), max(x0+s*5, x0+s*17), y-1, y+1, z+2+dz, z+58, 'peinture_noire')
    L.cyl((x0+s*11, 130, z+30), (x0+s*11, 154, z+30), 3, 'cuivre', 6); L.cyl((x0+s*11, 130, z+30), (x0+s*11, 130, z+66), 3, 'cuivre', 6); L.rev([(7, -7), (8, 0), (7, 7)], (x0+s*11, 130, z+48), UZ, 'laiton', 8); _volant(L, V3((x0+s*11, 130, z+48)), V3((s, 0, 0)), 9, tige=9)
    L.cyl((x0+s*11, 296, z+8), (x0+s*11, 322, z+8), 2.6, 'cuivre', 6); L.rev([(6, -10), (9, -3), (9, 6), (5, 10)], (x0+s*11, 326, z+8), UZ, 'bronze', 8); L.cyl((x0+s*11, 326, z-2), (x0+s*11, 326, z-22), 1.6, 'cuivre', 5)
    for q, h in ((324, 16), (328.5, 26)): L.rev([(2.2, 0), (.2, -h)][::-1], (x0+s*11, q, z-20), UZ, 'verre', 5, False)
    L.cyl((x0+s*3, 144, z+30), (x0+s*3, 470, z+30), 2.4, 'cuivre', 5); L.fin()
for k, z in enumerate((150, 550, 950, 1350)):
    palier_chaud(-300, 1, z, k); palier_chaud(420, -1, z+90, k+4)
for p in ((-288, 326, 128), (408, 326, 620), (-288, 326, 928)): vapeur(p, (0, 0, -1), .3, .03, .3, 'goutte', .4)
vapeur((-286, 330, 560), (1, 0, .6), .25, .05, .4, rythme=.2)
# échappement sur le flanc droit de la tour, au-dessus du logis
L = Lot('Depart_echappement'); L.tube(coudes([(452, 420, 620), (500, 420, 660), (500, 420, 1190)], 24), 15, 'tole', 10); L.fin()
echappement(pan((452, 420, 0), (1, 0, 0)), 0, 1180, 2120, r=21, sail=48, graine=2)
vapeur((500, 420, 2130), (0, 0, 1), 1.4, .35, 1.6, rythme=.33)
L = Lot('Colliers_echappement'); [L.boite(450, 484, 416, 424, z-4, z+4, 'fer_noir') for z in (1240, 1520, 1840)]; L.fin()

# =================================================================== 7. FLANC GAUCHE (vu des Chandeliers) : coursives et roues de rechange
GA = pan((-870, 450, 0), (-1, 0, 0))              # x local = 450 - y
f4 = [baie(230, 560, 84, 190, 'cintre'), baie(-40, 590, 120, 130, 'arc', fleche=20), baie(-300, 940, 90, 180, 'cintre'), baie(150, 975, 130, 150, 'droit'), baie(380, 1110, 56, 56, 'rond')]
mur(GA, 900, 880, f4[:2], 'brique', ep=34, interieur='brique', chants='')
mur(GA, 900, 400, f4[2:], ('brique', .2), ep=34, z=880, chants='h', col=False)
for i, b in enumerate(f4): (oeil_de_boeuf(GA, b, graine=8) if b['genre'] == 'rond' else fenetre(GA, b, graine=40+i, allumee=(.7, .15, .1, .5)[i], usure=.3))
for x in (-440, -170, 100, 370): pilastre(GA, x, 0, 870, l=46, sail=10, mat='brique')
coursive(GA, 830, 440, sail=86, x=20, pas=270, bouts='gd'); coursive(GA, 830, 870, sail=86, x=20, pas=270, bouts='gd')
echelle(GA, -330, 0, 440, recul=60); echelle(GA, 330, 440, 870, recul=30, crinoline=False)
def roue_rechange(x, z, r, mat):
    L = Lot('Roue_rechange', GA); y = -20
    L.rev([(r-9, -7), (r, -4), (r, 4), (r-9, 7), (r-9, -7)], (x, y, z), UY, 'bitume', 10, False); L.rev([(r-8, -4), (r-13, 0), (r-8, 4)], (x, y, z), UY, mat, 10, False); _rayons(L, V3((x, y, z)), UY, 4, r-11, 8 if r > 50 else 5, 4, 3, mat); L.rev([(9, -9), (9, 9)], (x, y, z), UY, 'fonte', 10)
    L.boite(x-2.5, x+2.5, -20, 1, z-2.5, z+2.5, 'fer_noir'); L.boite(x-3, x+3, -34, -28, z-6, z+6, 'laiton'); L.fin()
for x, r, m in ((300, 80, 'peinture_rouge'), (135, 70, 'laiton_mat'), (-5, 58, 'peinture_verte'), (-122, 46, 'fonte'), (-218, 34, 'laiton_mat')): roue_rechange(x, 290-(80-r)*.3, r, m)
for x, r in ((250, 46), (120, 40), (-20, 34), (-100, 26)): roue_rechange(x, 790-(46-r), r, 'fonte')
L = Lot('Ratelier', GA); L.boite(-250, 385, -5, 1, 372, 384, 'fer_noir'); L.boite(-130, 310, -5, 1, 840, 850, 'fer_noir'); texte('CALES ET ROUES AU COMPTE', base3(GA@V3((60, -5.6, 401)), GA.to_3x3()@UX, GA.to_3x3()@V3((0, -1, 0))), 16, 'email_blanc'); L.boite(-85, 205, -5, 1, 390, 413, 'peinture_noire'); L.fin()
applique(GA, -80, 700, 'abat', 70, 8, sail=40); compteur(GA, -385, 190, .7, graine=4); descente(GA, -432, 0, 1275, y=-24, graine=9)
L = Lot('Colliers_flanc', GA); [L.boite(-440, -424, -24, 0, z-3, z+3, 'fer_noir') for z in (180, 640, 1150)]; L.fin()

# =================================================================== 8. LA HALLE : sol praticable, mobilier du remiseur
L = Lot('Plancher_halle')
L.boite(-870, 940, 576, 936, 496, 512, 'plaque_sol'); L.boite(452, 940, 30, 576, 496, 512, 'plaque_sol')
for y in (130, 350, 576, 760): L.boite(452 if y < 576 else -870, 940, y-7, y+7, 468, 496, 'fer_noir')
for x in (-640, -200, 180, 640): L.boite(x-7, x+7, 576, 936, 470, 496, 'fer_noir')
L.boite(-870, -332, 396, 576, 415, 512, 'brique'); L.fin()
colonne((-200, 760, 0), 496, 10, n=8); colonne((430, 760, 0), 496, 10, n=8)
L = Lot('Mur_fond_halle'); L.boite(-870, 950, 936, 948, 0, 496, 'brique'); L.col(-870, 950, 936, 948, 0, 496)
for x in np.arange(-860, 920, 190): L.boite(x-14, x+14, 928, 937, 0, 470, 'fonte', '-z'); L.rivets([(x, 927.6, z) for z in (60, 250, 440)], (0, -1, 0), 3, 'bronze')
L.boite(-870, 950, 932, 937, 0, 96, 'tole_rouillee', '-z'); L.boite(-870, 950, 930, 937, 96, 104, 'fer_noir'); L.fin()
mur(pan((970, 470, 0), (1, 0, 0)), 940, 500, [baie(150, 180, 110, 170, 'arc', fleche=18)], 'brique', ep=34, interieur='brique', chants='')
fenetre(pan((970, 470, 0), (1, 0, 0)), baie(150, 180, 110, 170, 'arc', fleche=18), graine=51, allumee=.2)
VD = pan((970, 960, 0), (1, 0, 0))                # conduites, tirants et caisson en encorbellement sur la venelle
L = Lot('Venelle', VD)
L.tube(coudes([(-900, -12, 430), (-120, -12, 430), (-120, -12, 640), (600, -12, 640), (600, -12, 30)], 24), 8, 'zinc', 8, bouts=True)
for x in (-760, -520, -300, 140, 380): L.boite(x-6, x+6, -14, 1, (424 if x < -120 else 634), (436 if x < -120 else 646), 'fer_noir')
for z in (180, 420): L.boite(592, 608, -14, 1, z-4, z+4, 'fer_noir')
for x in (-640, -350, 420): L.boite(x-14, x+14, -5, 0, 540, 568, 'fonte'); L.boulon((x, -5, 554), -UY, 6, 'acier'); L.barreau((x-110, -2, 462), (x+110, -2, 646), 4, 3, 'fer_noir', UY)
L.boite(60, 250, -26, 1, 330, 470, 'tole_rouillee'); L.boite(52, 258, -30, 1, 470, 480, 'zinc'); L.bosse(80, 150, 352, 448, 3, 'tole', 1, -26)
for x in (78, 232): L.barreau((x, -26, 334), (x, 0, 270), 6, 6, 'fer_noir')
L.fin()
L = Lot('Flanc_droit_bas', VD)
for x, z, rr in ((-830, 70, 52), (-720, 58, 40), (-240, 64, 46)):
    L.rev([(rr-9, -6), (rr, -3), (rr, 3), (rr-9, 6), (rr-9, -6)], (x, -14, z), UY, 'bitume', 12, False); _rayons(L, V3((x, -14, z)), UY, 5, rr-8, 6, 4, 3, 'laiton_mat'); L.rev([(7, -8), (7, 8)], (x, -14, z), UY, 'fonte', 8); L.boite(x-2.5, x+2.5, -16, 1, z-2.5, z+2.5, 'fer_noir')
L.boite(-560, -420, -24, 1, 84, 180, 'tole'); L.boite(-566, -414, -28, 1, 180, 188, 'zinc'); [L.boulon((x, -24, z), -UY, 3, 'laiton') for x in (-548, -432) for z in (96, 168)]
L.tube(coudes([(-490, -12, 188), (-490, -12, 420)], 4), 5, 'zinc', 6, bouts=True); L.fin()
compteur(VD, -30, 190, .3, graine=8); rapiecage(VD, -520, 330, 90, 60, 'refractaire', 12)
# la halle : ce qui sert, ce qui traîne
L = Lot('Halle_organes')
L.tube(coudes([(-864, 918, 396), (930, 918, 396), (930, 40, 396)], 30), 8, 'laine_laitier', 8, bouts=True)
for x in (-700, -420, -140, 560, 800): _cercles(L, V3((x, 918, 396)), UX, 8, (0,), 'laiton_mat', 8, 3, 1.4); L.boite(x+20, x+28, 912, 934, 382, 390, 'fer_noir')
L.boite(-330, 440, 690, 706, 444, 470, 'fer_noir'); L.boite(-40, -12, 682, 714, 428, 446, 'fonte'); L.cyl((-26, 698, 430), (-26, 698, 250), 1.2, 'acier', 4); L.tube([(-26+9*math.sin(t), 698, 241+9*math.cos(t)) for t in np.linspace(0, 4.6, 9)], 2.2, 'fonte', 5, True)
for x, z, rr in ((-430, 300, 62), (-290, 260, 44)):                  # roues en réparation accrochées au mur
    L.rev([(rr-10, -6), (rr, -3), (rr, 3), (rr-10, 6), (rr-10, -6)], (x, 926, z), UY, 'bitume', 10, False); _rayons(L, V3((x, 926, z)), UY, 4, rr-8, 6, 4, 3, 'laiton_mat'); L.rev([(8, -8), (8, 12)], (x, 926, z), UY, 'fonte', 8); L.boite(x-2, x+2, 924, 936, z+rr-4, z+rr+14, 'fer_noir')
L.rev([(30, 0), (30, 3), (34, 5), (30, 42), (34, 46), (30, 88), (30, 92), (.1, 92)], (-190, 894, 0), UZ, 'tole_rouillee', 14); L.rev([(24, 0), (24, 66), (.1, 68)], (-128, 902, 0), UZ, 'peinture_noire', 12); L.col(-224, -100, 862, 932, 0, 90)
L.rev([(30, 1.6), (.1, 1.9)], (-200, 840, 0), UZ, 'encre', 9, False); L.boite(280, 330, 640, 690, .5, 2.4, 'fonte'); [L.boite(284+i*9, 288+i*9, 644, 686, 2.2, 3, 'trou') for i in range(5)]
L.rev([(48, -2), (48, 4), (45, 8)], (60, 932, 340), -UY, 'laiton', 16, False); L.rev([(47.6, 4), (.1, 7.6)], (60, 932, 340), -UY, 'email_blanc', 16, False)
L.barreau((60, 924.6, 340), (60, 924.6, 372), 4, 1.4, 'encre', UY); L.barreau((60, 924.4, 340), (84, 924.4, 332), 3, 1.4, 'encre', UY)
L.boite(52, 68, 930, 936, 282, 294, 'fer_noir')
L.fin()
L = Lot('Ornieres')
for x in (660, 802): L.boite(x-7, x+7, -16, 690, 1.6, 3.2, 'acier', '-z')
for y in (300,): L.boite(580, 885, y-16, y+16, 1.6, 3, 'fer_noir', '-z'); [L.boite(590+i*24, 602+i*24, y-12, y+12, 2.8, 3.4, 'trou') for i in range(12)]
L.rev([(52, 1.9), (.1, 2.2)], (735, 520, -.2), UZ, 'encre', 10, False); L.fin()
L = Lot('Paroi_outils')
L.boite(926, 938, 330, 690, 168, 180, 'fer_noir'); L.boite(918, 938, 330, 690, 96, 101, 'tole')
for i, y in enumerate((352, 376, 404, 640, 668)): L.rev([(8, 0), (9, 18), (3, 26), (1.6, 40)], (928, y, 101), UZ, 'cuivre' if i % 2 else 'fer_blanc', 7)
for y, rr in ((440, 34), (530, 44), (612, 30)):
    L.rev([(rr-8, -5), (rr, -3), (rr, 3), (rr-8, 5), (rr-8, -5)], (924, y, 172-rr), UX, 'bitume', 10, False); L.boite(918, 938, y-3, y+3, 166, 174, 'laiton')
L.tube(coudes([(930, 60, 300), (930, 300, 300), (930, 300, 240), (930, 700, 240)], 14), 6, 'cuivre', 6, bouts=True)
for y in (120, 260, 460, 660): L.boite(926, 938, y-4, y+4, 234 if y > 300 else 294, 246 if y > 300 else 306, 'fer_noir')
L.fin()
L = Lot('Arbre_atelier'); L.cyl((-720, 884, 410), (330, 884, 410), 5, 'acier_poli', 8)
for x in (-700, -320, 100, 310): _palier(L, (x, 884, 410), UX, 5.5, 0); L.boite(x-7, x+7, 878, 936, 388, 398, 'fonte')
for x, rr in ((-622, 34), (-200, 46), (220, 28)): L.rev([(rr, -9), (rr+3, 0), (rr, 9)], (x, 884, 410), UX, 'fonte', 14); L.rev([(8, -12), (8, 12)], (x, 884, 410), UX, 'laiton', 8)
for x, z1, rr in ((-622, 132, 34), (-200, 150, 46)):
    for sg in (-1, 1): L.barreau((x, 884+sg*rr, 410), (x, 884+sg*14, z1), 9, 1.6, 'toile', UX)
L.boite(-218, -182, 860, 930, 0, 128, 'fonte', '-z'); L.boite(-226, -174, 852, 932, 0, 8, 'fonte', '-z'); L.col(-240, -160, 850, 934, 0, 170); L.fin()
for x, z, rr, nm in ((-622, 132, 17, 'meule_etabli'), (-200, 150, 36, 'meule_pied')):
    L = Lot('Meule'); o = V3((x, 884, z))
    L.rev([(rr, -8), (rr, 8)], o, UX, 'pierre', 14); L.rev([(rr*.5, -10), (rr*.5, 10)], o, UX, 'laiton', 8); L.cyl((x-24, 884, z), (x+24, 884, z), 3.2, 'acier', 6); L.boite(x-24, x-18, 880, 888, z-18, z+3, 'fonte'); L.boite(x+18, x+24, 880, 888, z-18, z+3, 'fonte'); L.boite(x-24, x+24, 878, 890, z-24, z-17, 'fonte')
    anime(L.fin(), Matrix(), o, (1, 0, 0), 'tourne', .8, nom=nm)
L = Lot('Devoile_roue', Matrix.Translation((-400, 125, 0))); L.boite(-20, 140, 690, 760, 0, 10, 'fonte', '-z'); [L.boite(60+s*16-4, 60+s*16+4, 716, 734, 10, 124, 'fer_noir') for s in (-1, 1)]; L.boite(116, 124, 716, 728, 10, 190, 'fonte'); L.cyl((120, 722, 186), (60, 712, 204), 2.6, 'laiton', 6); L.col(-30, 150, 680, 770, 0, 210); L.fin()
L = Lot('Roue_devoilee'); o = V3((-340, 850, 118))
L.rev([(78, -10), (90, -6), (90, 6), (78, 10), (78, -10)], o, UY, 'bitume', 12, False); L.rev([(79, -7), (68, 0), (79, 7)], o, UY, 'laiton_mat', 12, False); _rayons(L, o, -UY, 10, 74, 6, 5, 4, 'peinture_rouge'); L.rev([(12, -13), (12, 13)], o, UY, 'fonte', 10); L.cyl((-340, 831, 118), (-340, 869, 118), 4, 'acier_poli', 8)
anime(L.fin(), Matrix(), o, (0, -1, 0), 'tourne', .12, nom='roue_devoilee')
L = Lot('Futs')
for x, y, h, m in ((250, 615, 96, 'peinture_rouge'), (318, 628, 96, 'tole_rouillee'), (288, 560, 70, 'peinture_verte'), (-330, 640, 90, 'tole_rouillee')):
    L.rev([(29, 0), (31, 6), (29, 10), (29, h*.5-3), (31, h*.5), (29, h*.5+3), (29, h-8), (31, h-3), (28, h), (.1, h-2)], (x, y, 0), UZ, m, 12); L.rev([(5, h-2), (4, h+5)], (x+12, y, 0), UZ, 'laiton', 6); L.col(x-30, x+30, y-30, y+30, 0, h)
L.rev([(58, 1.7), (.1, 2)], (290, 640, 0), UZ, 'encre', 11, False); L.fin()
L = Lot('Pneus_pendus')
for x, y, z, rr in ((-560, 576, 370, 44), (-60, 576, 385, 36), (500, 600, 390, 40), (-420, 760, 380, 38)):
    L.cyl((x, y, z+rr-4), (x, y, 472), 1.1, 'acier', 4); L.rev([(rr-9, -7), (rr, -4), (rr, 4), (rr-9, 7), (rr-9, -7)], (x, y, z), UY, 'bitume', 10, False); L.boite(x-6, x+6, y-9, y+9, z+rr-10, z+rr-2, 'fonte')
L.fin()
# flanc gauche de la halle : un plancher de berceau de rechange, des tronçons de chaîne, des caniveaux
VG = pan((-870, 1420, 0), (-1, 0, 0))
L = Lot('Rechanges', VG)
T = Matrix.Translation((-30, -34, 0))@Matrix.Rotation(math.radians(-6), 4, 'X')
L.boite(-100, 100, -5, 2, 4, 420, 'plaque_sol', T=T); [L.boite(x-3, x+3, -10, -4, 6, 418, 'fer_noir', T=T) for x in (-97, -70, -38, 38, 70, 97)]; L.boite(-22, 22, -7, -5, 340, 370, 'email_blanc', T=T)
for k, x in enumerate((-440, -396, 396)):
    L.boite(x-4, x+4, -14, 1, 392, 400, 'fer_noir')
    for i in range(9 - k % 3*2): z = 397-i*19; L.boite(x-(3.5 if i % 2 else 1.4), x+(3.5 if i % 2 else 1.4), -11-(1.4 if i % 2 else 3.5), -11+(1.4 if i % 2 else 3.5), z-22, z, 'acier' if i % 5 else 'tole_rouillee')
L.tube(coudes([(-520, -16, 30), (-520, -16, 470), (60, -16, 470), (60, -16, 560), (470, -16, 560), (470, -16, 20)], 26), 7, 'cuivre', 8, bouts=True)
for x in (-360, -180, 200, 340): L.boite(x-5, x+5, -16, 0, 466 if x < 60 else 556, 474 if x < 60 else 564, 'fer_noir')
L.boite(130, 310, -40, 0, 0, 12, 'fonte', '-z'); L.fin()

# établi, râtelier de cales, tableau des nuits, soute
L = Lot('Etabli'); L.boite(-680, -440, 862, 930, 84, 92, 'acier'); [L.boite(x-4, x+4, y-4, y+4, 0, 84, 'fonte', '-z') for x in (-672, -448) for y in (870, 922)]; L.boite(-676, -444, 866, 926, 28, 32, 'tole')
L.boite(-646, -606, 866, 900, 92, 116, 'fonte'); L.cyl((-652, 882, 106), (-600, 882, 106), 3, 'acier_poli', 6); [L.boite(-560+i*16, -554+i*16, 876, 912-i*3, 92, 95, 'acier') for i in range(6)]; L.rev([(9, 0), (9, 20), (3, 26), (2, 38)], (-466, 890, 92), UZ, 'cuivre', 9)
L.boite(-690, -430, 928, 934, 140, 230, 'fer_noir'); [L.tube([(-660+i*44+13*math.cos(t), 926, 190+13*math.sin(t)) for t in np.arange(8)*math.pi/4], 2, 'acier', 4, True) for i in range(5)]; [L.boite(-662+i*44, -658+i*44, 922, 928, 146+i*4, 180, 'acier_poli') for i in range(5)]
L.col(-680, -440, 862, 934, 0, 92); L.fin(); ancre('interaction', (-560, 850, 92), (0, 1, 0), action='etabli'); ancre('poste', (-560, 815, 0), (0, 1, 0), metier='remiseur')
L = Lot('Ratelier_cales'); L.boite(-120, 190, 900, 934, 0, 8, 'fonte', '-z'); [L.boite(x-3, x+3, 912, 930, 8, 190, 'fonte') for x in (-118, 188)]
for j, z in enumerate((30, 90, 150)):
    L.boite(-118, 188, 884, 930, z, z+5, 'tole')
    for i in range(8 if j < 2 else 5):
        x = -100+i*36+(j % 2)*8; L.add('peinture_rouge', [(x, 888, z+5), (x+24, 888, z+5), (x+24, 920, z+5), (x, 920, z+5), (x, 908, z+26), (x+24, 908, z+26), (x+24, 920, z+26), (x, 920, z+26)], [(0, 1, 5, 4), (4, 5, 6, 7), (1, 2, 6, 5), (3, 0, 4, 7), (2, 3, 7, 6)])
L.col(-122, 192, 884, 934, 0, 190); L.fin()
L = Lot('Tableau_nuits'); L.boite(240, 400, 930, 936, 110, 250, 'peinture_noire'); L.boite(234, 406, 928, 936, 104, 110, 'laiton_mat')
texte('NUITS DUES', base3((320, 930., 232), UX, -UY), 17, 'email_blanc')
for i in range(8):
    texte(str(i+1), base3((258+(i % 4)*40, 930., 205-(i//4)*48), UX, -UY), 13, 'email_blanc')
    for k in range((3, 1, 5, 0, 2, 4, 7, 1)[i]): L.boite(246+(i % 4)*40+k*4.6, 248+(i % 4)*40+k*4.6, 928.6, 930, 175-(i//4)*48, 193-(i//4)*48, 'email_blanc')
L.fin(); ancre('interaction', (320, 920, 180), (0, 1, 0), action='tableau_des_nuits')
L = Lot('Soute'); L.boite(-860, -760, 600, 800, 40, 52, 'tole'); [L.boite(x-4, x+4, y-4, y+4, 0, 40, 'fer_noir', '-z') for x in (-852, -768) for y in (608, 792)]; L.boite(-856, -764, 604, 796, 52, 66, 'laine_laitier'); L.boite(-850, -770, 610, 650, 66, 78, 'toile'); L.boite(-857, -763, 660, 797, 66, 70, 'mailles')
L.col(-862, -758, 598, 802, 0, 66); L.fin(); ancre('assise', (-760, 700, 52), (1, 0, 0))
L = Lot('Poele'); L.rev([(26, 0), (30, 10), (30, 76), (34, 80), (10, 90)], (-800, 866, 0), UZ, 'fonte', 14); L.boite(-818, -782, 833, 838, 24, 52, 'fer_noir'); [L.boite(-813+i*9, -809+i*9, 832, 834, 28, 48, ('braise', .8)) for i in range(4)]; L.tube(coudes([(-800, 866, 88), (-800, 866, 440), (-800, 930, 440)], 18), 9, 'tole', 9, bouts=True); L.col(-834, -766, 832, 900, 0, 90); L.fin()
lampe((-800, 815, 45), 45, (1., .45, .14), 5., groupe='logis'); vapeur((-800, 840, 60), (0, 0, 1), .2, .1, .3, 'chaleur')
# houille au détail pour la colmateuse : trémie, pelle, bascule
L = Lot('Houille'); L.boite(780, 932, 830, 930, 0, 8, 'fonte', '-z'); [L.boite(x, x+6, 830, 930, 8, 92, 'tole') for x in (780, 926)]; L.boite(786, 926, 924, 930, 8, 110, 'tole'); L.boite(786, 926, 830, 836, 8, 44, 'tole')
for i in range(18):
    x, y, z = 800+g.uniform(0, 112), 850+g.uniform(0, 62), 44+g.uniform(-4, 16)*(1); r = g.uniform(9, 17); L.boite(x-r, x+r, y-r*.8, y+r*.8, z-r, z+r*.6, 'charbon', T=_tourne(x, y, float(g.uniform(0, 80)), 'Z'))
L.boite(786, 926, 836, 924, 8, 40, 'charbon'); L.cyl((760, 850, 4), (748, 930, 130), 2.6, 'acier', 6); L.boite(752, 776, 836, 866, 0, 4, 'acier'); L.col(780, 932, 830, 930, 0, 100); L.fin()
ancre('interaction', (850, 815, 70), (0, 1, 0), action='houille_au_detail')
# banc des dormeurs sans véhicule contre la plaque du rez, caisses
L = Lot('Banc_halle'); L.boite(500, 700, 892, 932, 42, 50, 'tole'); [L.boite(x-4, x+4, 900, 928, 0, 42, 'fonte', '-z') for x in (512, 688)]; L.boite(500, 700, 928, 934, 60, 120, 'fonte')
for i in range(7): L.boite(506+i*30, 512+i*30, 922, 928, 64, 116, 'peinture_noire')
L.cyl((490, 926, 90), (720, 926, 90), 4, 'cuivre', 7); L.col(500, 700, 892, 934, 0, 50); L.fin(); ancre('assise', (560, 905, 50), (0, -1, 0)); ancre('assise', (640, 905, 50), (0, -1, 0))
L = Lot('Coffres')
for x, y, l, h in ((890, 250, 60, 66), (896, 325, 50, 48), (886, 260, 40, 34)):
    z = 66 if h == 34 else 0; L.boite(x-l/2, x+l/2, y-l/2, y+l/2, z, z+h, 'fer_noir', col=(z == 0))
    for q in (z+6, z+h-10): L.boite(x-l/2-1, x+l/2+1, y-l/2-1, y+l/2+1, q, q+4, 'tole_rouillee')
    L.boulon((x-l/2+.3, y, z+h*.6), -UX, 2.4, 'laiton')
L.fin()
suspension((-200, 700, 470), 120, 110, 8, 'atelier'); suspension((700, 420, 498), 118, 130, 9, 'atelier'); suspension((60, 760, 470), 110, 140, 10, 'atelier'); suspension((-520, 760, 470), 120, 90, 7, 'atelier')
for i, p in enumerate(((730, -90, 0), (730, 60, 0), (700, 450, 0), (600, 760, 0), (60, 700, 0), (-500, 740, 0))):
    ancre('chemin', p, id='abcdef'[i], liens=('b', 'a,c', 'b,d', 'c,e', 'd,f', 'e')[i])
# file des rouleurs devant la noria, poste des leviers près de la porte
for i, x in enumerate((60, -420, -880, -1340)): ancre('file', (x, -200-i*6, 0), (0, 1, 0) if i == 0 else (1, 0, 0), rang=i)
L = Lot('Leviers'); L.boite(468, 540, 190, 250, 0, 12, 'fonte', '-z')
for k, x in enumerate((482, 504, 526)):
    L.cyl((x, 220, 10), (x-4, 196+k*16, 120), 2.6, 'acier_poli', 6); L.cyl((x-4, 196+k*16, 120), (x-4.6, 193+k*16.6, 138), 4, ('laiton' if k else 'peinture_rouge'), 8)
    L.tube([(x, 220+34*math.cos(t), 12+34*math.sin(t)) for t in np.linspace(.5, 2.6, 7)], 2, 'fonte', 4)
L.cyl((468, 220, 24), (452, 220, 24), 4, 'acier', 6); L.col(466, 542, 188, 252, 0, 130); L.fin()
ancre('poste', (580, 220, 0), (-1, 0, 0), metier='remiseur'); ancre('interaction', (500, 200, 130), (1, 0, 0), action='renverser_noria')

# =================================================================== 9. LA HALLE HAUTE DU FOND : murs, sheds
ARg = pan((50, 1918, 0), (0, 1, 0))
fa = [baie(x, 190, l, h, 'arc', fleche=24) for x, l, h in ((-720, 130, 210), (-460, 130, 210), (-60, 220, 260), (340, 110, 190), (690, 130, 210))]
mur(ARg, 1840, 780, fa, ('brique', .2), ep=34)
for i, b in enumerate(fa): fenetre(ARg, b, graine=60+i, allumee=.5 if i in (1, 2) else .1, usure=.35)
for x in (-900, -590, -260, 160, 520, 900): pilastre(ARg, x, 0, 760, l=52, sail=16)
corniche(ARg, 1840, 780, sail=24, h=36, detail=0)
for Mx, l, gr in ((pan((-870, 1420, 0), (-1, 0, 0)), 1040, 70), (pan((970, 1440, 0), (1, 0, 0)), 1000, 75)):
    bs = [baie(x, 200, 120, 220, 'cintre') for x in (-250, 220)]; mur(Mx, l, 780, bs, 'brique', ep=34)
    for i, b in enumerate(bs): fenetre(Mx, b, graine=gr+i, allumee=.3, usure=.4)
    for x in (-l/2+26, 0, l/2-26): pilastre(Mx, x, 0, 760, l=48, sail=14)
    corniche(Mx, l, 780, sail=20, h=36, detail=0)
L = Lot('Toit_fond'); L.boite(-872, 972, 940, 1942, 776, 784, 'bitume'); L.boite(-870, -332, 896, 944, 776, 884, 'tole'); L.boite(-332, 970, 576, 944, 770, 784, 'zinc'); L.boite(-332, 452, 574, 586, 500, 776, 'brique'); L.boite(452, 970, 756, 944, 776, 786, 'zinc'); L.fin()
L = Lot('Dos', ARg)
L.tube(coudes([(-860, -12, 30), (-860, -12, 162), (-250, -12, 162), (-250, -12, 120), (430, -12, 120), (430, -12, 720), (640, -12, 720), (640, -12, 770)], 24), 8, 'laine_laitier', 8, bouts=True)
for x in (-780, -640, -470, -330, -140, 60, 250): L.boite(x-5, x+5, -14, 1, (156 if x < -250 else 114), (168 if x < -250 else 126), 'fer_noir'); _cercles(L, V3((x+40, -12, 162 if x < -300 else 120)), UX, 8, (0,), 'laiton_mat', 8, 3, 1.4)
_vanne(L, (-560, -12, 162), UX, -UY, 8); _manometre(L, (20, -28, 156), -UY, 13); L.cyl((20, -12, 122), (20, -26, 148), 2.2, 'cuivre', 5)
for x, z, rr in ((-720, 84, 62), (-575, 72, 50), (-452, 66, 42)):
    L.rev([(rr-9, -7), (rr, -4), (rr, 4), (rr-9, 7), (rr-9, -7)], (x, -18, z), UY, 'bitume', 12, False); _rayons(L, V3((x, -18, z)), UY, 5, rr-8, 6, 4, 3, 'laiton_mat'); L.rev([(8, -9), (8, 9)], (x, -18, z), UY, 'fonte', 8); L.boite(x-2.5, x+2.5, -20, 1, z-2.5, z+2.5, 'fer_noir')
L.boite(190, 290, -32, 1, 0, 14, 'fonte', '-z'); L.rev([(24, 14), (26, 20), (24, 104), (26, 110), (.1, 116)], (240, -16, 0), UZ, 'tole_rouillee', 12); L.cyl((240, -16, 112), (240, -12, 122), 4, 'cuivre', 6)
L.boite(760, 872, -30, 1, 70, 190, 'fer_noir'); L.bosse(768, 864, 78, 182, 3, 'tole', 1, -30); [L.boulon((x, -33, z), -UY, 3, 'laiton') for x in (774, 858) for z in (84, 176)]
L.fin()
compteur(ARg, -200, 250, .6, graine=11); descente(ARg, 560, 0, 770, y=-24, graine=12)
L = Lot('Colliers_dos', ARg); [L.boite(552, 568, -24, 1, z-3, z+3, 'fer_noir') for z in (90, 360, 660)]; L.fin()
def mes_sheds(x0, x1, y0, y1, z, n=3, h=170.):
    p = (y1-y0)/n
    for i in range(n):
        L = Lot('Dent_de_scie'); y = y0+i*p; L.boite(x0, x1, y-6, y+8, z-1, z+26, 'brique', '-z'); L.boite(x0-3, x1+3, y-10, y+12, z+24, z+29, 'zinc')
        A = lambda x, t, e=0.: (x, y+t*p*.18+e, z+28+t*(h-28))                  # verrière raide, face à la rue
        k = 14
        for j in range(k):
            a, b = x0+(x1-x0)*j/k+4, x0+(x1-x0)*(j+1)/k-4; L.add(('lueur', .3) if (j*5+i*3) % 7 < 2 else 'tole_rouillee' if (j+i*4) % 13 == 5 else 'vitre_sale', [A(a, .04), A(b, .04), A(b, .96), A(a, .96)], [(0, 1, 2, 3)])
        for j in range(k+1): x = x0+(x1-x0)*j/k; L.barreau(A(x, 0, -2), A(x, 1, -2), 7, 7, 'fer_noir', UY)
        for t in (0., .5, 1.): L.barreau(A(x0, t, -3), A(x1, t, -3), 7, 8, 'fer_noir', UZ)
        L.add('zinc', [(x0, y+p*.18, z+h), (x1, y+p*.18, z+h), (x1, y+p, z+3), (x0, y+p, z+3)], [(0, 1, 2, 3)])
        for j in range(10): x = x0+(x1-x0)*(j+.5)/10; L.barreau((x, y+p*.18, z+h+2), (x, y+p, z+5), 5, 5, 'zinc', UY)
        L.barreau((x0, y+p*.18, z+h+3), (x1, y+p*.18, z+h+3), 14, 10, 'zinc', UZ)
        for x, sg in ((x0, -1), (x1, 1)): L.add('brique', [(x, y, z), (x, y+p, z), (x, y+p*.18, z+h)], [(0, 2, 1) if sg < 0 else (0, 1, 2)])
        L.fin()
mes_sheds(-840, 940, 1000, 1900, 782)
souche((380, 720, 782), 130, 56, 170, 3, graine=4, fumee=1); citerne((760, 800, 780), 62, 100, 60, graine=5)
ventilateur((-120, 700, 782), 36, 100, d=(-1, -.4, 0), tours=1.6, mat='zinc')
depot(-860, -640, 940, 1000, 784, 9, 'cendre', 3); depot(-300, 100, 590, 660, 784, 8, 'cendre', 4)

# =================================================================== 10. LUMIÈRES ET USURE DE LA RUE
applique(F, 505, 410, 'abat', 90, 9, sail=50); applique(F, 952, 300, 'gaz', 80, 9)
applique(F, -316, 320, 'abat', 60, 7, sail=30)
L = Lot('Usure')
for x, y in ((XG, .2), (XD, .2)): L.boite(x-18, x+18, y-1.4, y, 60, 118, 'acier')        # fourreaux polis par les moyeux
L.fin()
rapiecage(AD, -215, 250, 66, 54, 'refractaire', 5); 
depot(-868, -760, -14, 6, 0, 10, 'cendre', 11); depot(906, 968, -26, -4, 0, 12, 'cendre', 12)
chasse_roue((-322, -30, 0)); chasse_roue((442, -30, 0)); chasse_roue((566, -28, 0)); chasse_roue((896, -28, 0))
bouche_purge(F, -360, 24, debit=.7, rythme=.1)
exporter(dict(titre='Remise des rouleurs', resume="Faute de sol, on les pend : huit berceaux sur une noria de façade, 4 th la nuit, cales comprises.", fiche='docs/ville/transports/remise-des-rouleurs.md'), taille=(1940, 1940, 2160))
