"""Les Moulins superposés (VIL-QTM, immeuble_c), 19,4 x 19,4 x 21,6 m, rue des Rivets (6 m).
Anciens moulins à coke convertis en ateliers empilés. Brique et pierre, verrières à petits fers sur trois niveaux.
Masses : le moulin à pignon (ouest), la tour à blé en retrait avec sa lucarne de levage qui avance sur la rue (centre),
la halle basse à sheds et sa cuve de tête (est), l'aile de cour (arrière ouest), la chaufferie et la haute cheminée (arrière est).
Énergie : chaudière à charbon de la cour -> conduite en façade -> machine à volant de l'atelier -> arbre de façade -> treuil du palan.
Eau : cuves des toits -> descentes -> retour à la chaudière. Entretien : mécanicien au volant, passerelle et échelle de la tour."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from archi import *; from machines import *; from export import exporter; from mathutils import Vector
demarrer('immeuble_c', 'batiment')

# ---------------------------------------------------------------- repères
def av(cx, y=0.): return pan((cx, y, 0))                    # façade sur rue : x local = x monde - cx
def dr(x, cy): return pan((x, cy, 0), (1, 0, 0))            # x local = y monde - cy
def ga(x, cy): return pan((x, cy, 0), (-1, 0, 0))           # x local = cy - y monde
def ar(cx, y): return pan((cx, y, 0), (0, 1, 0))            # x local = cx - x monde

def verrieres(Mx, B, graine, allumee=.3, **k):
    for i, b in enumerate(B):
        verriere(Mx, b, graine=graine*17+i, allumee=allumee, **k)

def bay(x, z, l, h, **k): return baie(x, z, l, h, 'arc', fleche=min(45, l*.14), **k)

sol = Lot('Trottoir'); sol.boite(-970, 970, -130, 1940, -9, .2, 'pave', '-z', col=True); sol.fin()

def tirants(Mx, pts, t=34):                                 # ancres de fer en croix qui retiennent les planchers
    L = Lot('Tirants', Mx)
    for x, z in pts:
        L.barreau((x-t/2, -3, z-t/2), (x+t/2, -3, z+t/2), 6, 3, 'fer_noir', UY); L.barreau((x-t/2, -3.6, z+t/2), (x+t/2, -3.6, z-t/2), 6, 3, 'fer_noir', UY)
        L.rev([(7, 0), (6, 4), (2.5, 6)], (x, -4, z), -UY, 'fonte', 8)
    L.fin()

# ---------------------------------------------------------------- A : le moulin à pignon (x -950..-190)
HA = 1420.; A = av(-570)
machine_vue = baie(-180, 45, 300, 300, 'arc', fleche=55, verre='verre')
porte_a = baie_porte(165, 'P3', imposte=90)
r0 = [machine_vue, porte_a]
mur(A, 760, 400, r0, interieur='brique_vernissee', suie=.15)
fenetre(A, machine_vue, (6, 6), graine=3, allumee=0, fond=False, usure=.04, forts=3, rideau=False, detail=1)
porte(A, porte_a, etat='ouverte', mat='peinture_verte', graine=4, fond=False, matricule='M-17', allumee=.9)
etages = [bay(x, z, 270, h) for z, h in ((465, 262), (805, 262), (1140, 250)) for x in (-190, 190) if not (x > 0 and z == 805)]
mur(A, 760, HA-400, etages, z=400)
bow_window(A, 190, 812, l=250, h=232, sail=80, graine=11, allumee=1., mat='fonte')
verrieres(A, etages, 2, .35, carreau=(40, 50))
for x in (-356, 0, 356):                                       # pilastres qui descendent au sol
    pilastre(A, x, 0, HA-6, l=48 if x else 40, sail=22 if x else 14, mat='brique', orne='pierre')
soubassement(A, 760, 92, 9, 'pierre', [porte_a, machine_vue], detail=1)
bandeau(A, 760, 402, 'pierre', 'larmier'); bandeau(A, 760, 744, 'brique', 'dents'); bandeau(A, 760, 1084, 'brique', 'dents')
corniche(A, 760, HA-58, 26, 58, genre='brique', pas=95)
# pignon : ferme apparente, tympan vitré, toit de zinc à la ville
halle(A, 0, 750, 1100, HA, fleche=300, genre='pignon', murs='', style='presses', allumee=.5, graine=5, debord=38)
for z in np.arange(130, HA-90, 68):                          # chaînes d'angle en pierre, harpées
    k = int(z/68) % 2
    for x, s in ((-380, 1), (380, -1)): boite('Harpe', (-570+x-s*(0 if k else 8)+s*14, -14 if x < 0 else -23, z), (30 if k else 46, 4, 34), 'pierre') if False else None
chaine_angle(A, 760, 92, HA-60, 'g')
# enseigne peinte en bandeau de tôle
G_ = Lot('Bandeau_peint', A); G_.boite(-352, 352, -27, -20, 1082, 1134, 'peinture_creme'); G_.boite(-356, 356, -29, -26, 1078, 1084, 'fer_noir'); G_.boite(-356, 356, -29, -26, 1132, 1138, 'fer_noir')
for x in (-356, -190, 0, 190, 356): G_.boite(x-7, x+7, -30, -18, 1072, 1144, 'fonte')
G_.fin()
grille_huit('MOULIN AUX TROIS MEULES', dec(A, 0, -29, 1108), False, pas=4.4, r=1.3, mat='encre', plaque=None)
# murs latéraux et arrière du moulin
for M, l, sg, cfg in ((ga(-945, 550), 1100, 0, 'g'), (dr(-190, 550), 1100, 1, 'd')):
    hauts = [bay(x, z, 200, 240) for z in (805, 1135) for x in (-330, 20, 360)]
    if sg: hauts = [b for b in hauts if b['z'] > 1100 or b['x'] > 100]
    else: hauts = hauts+[bay(-330, 455, 200, 240), bay(360, 455, 200, 240)]
    mur(M, l, HA, hauts, suie=.3 if sg else .1)
    verrieres(M, hauts, 11+sg, .25, carreau=(50, 60), detail=0)
    for x in (-540, -155, 190, 540): pilastre(M, x, 0, HA-8, l=44, sail=14, base=False, table=False)
    corniche(M, l, HA-58, 22, 58, pas=140)
    rapiecage(M, -160+90*sg, 560, 110, 75, 'tole_rouillee', graine=sg+4)
descente(ga(-945, 550), -500, 0, HA-60, y=-18, graine=2)
mur(ar(-567, 1100), 756, HA, [bay(x, z, 210, 240) for z in (1135,) for x in (-200, 200)], suie=.2)

tirants(A, [(x, z) for x in (-356, 0, 356) for z in (402, 752, 1090)], 38)
tirants(ga(-945, 550), [(x, z) for x in (-350, -160, 0, 190, 370) for z in (690, 1030)])
tirants(dr(-190, 550), [(x, z) for x in (190, 370) for z in (690, 1030)])
for M, sg in ((ga(-945, 550), 0), (ar(-567, 1100), 1)):
    rapiecage(M, -250+420*sg, 1260-600*sg, 90, 60, 'tole', graine=15+sg)
gaine(ga(-945, 550), 170, 0, HA-60, 34, 18, graine=4)
panneau_x = Lot('Reclame', ga(-945, 550)); panneau_x.boite(-230, 190, -8, -3, 510, 630, 'peinture_creme'); panneau_x.boite(-236, 196, -10, -6, 504, 512, 'fer_noir'); panneau_x.boite(-236, 196, -10, -6, 628, 636, 'fer_noir')
for x in (-236, -30, 196): panneau_x.boite(x-7, x+7, -12, 2, 498, 642, 'fonte')
panneau_x.fin()
grille_huit('MOUTURE AU COKE', dec(ga(-945, 550), -20, -8, 568), False, pas=5.2, r=1.6, mat='encre', plaque=None)

# ---------------------------------------------------------------- B : la tour à blé, en retrait (x -190..230), y 130..640
HB = 1800.; T = av(20, 130)
porte_t = baie_porte(-100, 'P3', imposte=80)
oc = [baie(x, z, 90, 90, 'rond') for x, z in ((95, 1420), (-110, 1650), (110, 1650))]
fentes = [bay(-110, z, 90, 170) for z in (900, 1220)]
mur(T, 420, HB, [porte_t]+oc+fentes, suie=.05)
porte(T, porte_t, etat='fermee', mat='peinture_rouge', graine=6, allumee=.5, matricule='M-18')
for i, b in enumerate(oc): oeil_de_boeuf(T, b, graine=i+31, allumee=.6 if i == 0 else .2)
verrieres(T, fentes, 8, .5, carreau=(44, 50))
for x in (-190, 190): pilastre(T, x, 0, HB-10, l=38, sail=14, base=True, table=False)
for z in (404, 1100, 1790): bandeau(T, 420, z, 'pierre', 'larmier', baies=[porte_t])
for M, sg in ((ga(-190, 385), 0), (dr(230, 385), 1)):
    B = [baie(x, z, 100, 100, 'rond') for x, z in ((-90, 1560), (100, 1640))]
    if sg: B += [bay(0, 1150, 130, 210), bay(80, 1400, 100, 170)]
    mur(M, 510, HB, B, z=0, chants='h', suie=.15)
    for i, b in enumerate(B):
        (oeil_de_boeuf if b['genre'] == 'rond' else verriere)(M, b, graine=40+i+sg*5, allumee=.3)
    bandeau(M, 510, 1790, 'pierre', 'larmier'); corniche(M, 510, HB-42, 16, 42, pas=110)
mur(ar(20, 640), 420, HB, [bay(x, 1150, 120, 210) for x in (-90, 90)], suie=.2)
corniche(T, 420, HB-42, 18, 42, pas=100)
# toit en croupe raide : quatre pans
for M, l in ((av(20, 130), 420), (ar(20, 640), 420)): pan_zinc(M, l+16, 215, 54, HB, g=215, d=215, graine=1, usure=.14, debord=14)
for M in (ga(-190, 385), dr(230, 385)): pan_zinc(M, 526, 215, 54, HB, g=215, d=215, graine=3, usure=.14, debord=14)
epi = Lot('Epi'); zt = HB+215*math.tan(math.radians(54))
epi.cyl((20, 345, zt-40), (20, 345, zt+96), 3, 'fer_noir', 6); epi.cyl((20, 425, zt-40), (20, 425, zt+50), 2.4, 'fer_noir', 6); epi.cyl((20, 345, zt+2), (20, 425, zt+2), 2, 'fer_noir', 5); epi.rev([(3, 0), (11, 8), (11, 14), (2, 24)], (20, 345, zt+60), UZ, 'laiton', 10); epi.fin()
gir = Lot('Girouette'); gir.boite(-34, 40, 344.2, 345.8, zt+88, zt+92, 'laiton'); gir.boite(-48, -26, 344.4, 345.6, zt+80, zt+100, 'laiton'); gir.boite(36, 50, 344.4, 345.6, zt+84, zt+96, 'laiton')
anime(gir.fin(), av(0), (20, 345, zt+90), UZ, 'bat', .08, .7, nom='girouette')

# ---------------------------------------------------------------- la lucarne de levage (avance sur la rue)
lx, lz = -100., 1455.                                          # centre, plancher
L = Lot('Lucarne_levage')
x0, x1 = lx-132, lx+132; y0, y1 = -95., 132.
L.boite(x0, x1, y0, y1, lz-9, lz, 'plaque_sol')
for x in (x0, x1-5): L.boite(x, x+5, y0, y1, lz, lz+232, 'peinture_creme')
for x in (x0-1, x1-4):
    for y in np.arange(y0+26, y1-10, 34): L.boite(x, x+5.6, y-2, y+2, lz, lz+232, 'fer_noir')
L.boite(x0+5, x1-5, y1-4, y1, lz, lz+232, 'trou', '+y')
for x in (x0, lx-64, lx+58, x1-6): L.boite(x, x+6, y0-3, y0+3, lz-10, lz+236, 'fer_noir')
for z in (lz-6, lz+112, lz+228): L.boite(x0, lx-58, y0-2, y0+1.5, z, z+8, 'fer_noir'); L.boite(lx+58, x1, y0-2, y0+1.5, z, z+8, 'fer_noir')
for s in (-1, 1): L.boite(*sorted((lx+s*59, lx+s*128)), y0, y0+4, lz, lz+232, 'peinture_creme')
L.boite(lx-58, lx+58, y0, y0+4, lz+200, lz+232, 'peinture_creme')
L.boite(x0, x1, y0-4, y1, lz+232, lz+242, 'fer_noir')
for s in (-1, 1):                                             # toit à deux pans
    P = [(lx+s*152, y0-28, lz+236), (lx, y0-28, lz+362), (lx, 132, lz+362), (lx+s*152, 132, lz+236)]
    L.add('zinc', P, [(0, 1, 2, 3) if s < 0 else (3, 2, 1, 0)])
    L.barreau((lx+s*152, y0-28, lz+234), (lx, y0-28, lz+360), 11, 11, 'fer_noir')
L.add('peinture_verte', [(x0, y0, lz+240), (lx, y0, lz+354), (x1, y0, lz+240)], [(0, 1, 2)])
L.rev([(24, -3), (30, 0), (24, 3)], (lx, y0-1, lz+282), -UY, 'fonte', 14); L.rev([(25, -.8), (.1, -.8)], (lx, y0-1, lz+282), -UY, 'vitre_sale', 14, False)
for s in (-1, 1):                                             # consoles à contrefiche
    x = lx+s*118
    L.barreau((x, 130, lz-230), (x, y0+20, lz-10), 12, 12, 'fer_noir'); L.barreau((x, 130, lz-90), (x, y0+80, lz-86), 7, 7, 'fer_noir'); L.boite(x-6, x+6, y0, 132, lz-20, lz-9, 'fer_noir'); L.boite(x-14, x+14, 124, 132, lz-262, lz+20, 'fonte')
    L.rivets([(x+a*9, 123, lz-170+k*40) for a in (-1, 1) for k in range(5)], (0, -1, 0), 2, 'bronze')
L.fin()
barre('Fil_lucarne', (lx+70, 60, lz+180), (lx+70, 60, lz+234), 1.2, 'fer_noir')
lampe_ampoule((lx+70, 60, lz+180), (0, 0, -1), 2.4, puissance=70, portee=7)
# poutre, grande réa et charge qui monte et descend
poutre_i((lx, 130, lz+196), (lx, -154, lz+196), 22, 14, 'fer_noir', rivets_pas=18)
zr, yr = lz+168, -122.
R = Lot('Rea'); R.rev([(26, -9), (36, -9), (36, -6), (30, -4), (30, 4), (36, 6), (36, 9), (26, 9), (26, -9)], (lx, yr, zr), UX, 'fonte', 20, False)
for k in range(5):
    t = k*math.tau/5; R.barreau((lx, yr, zr), (lx, yr+27*math.cos(t), zr+27*math.sin(t)), 4, 5, 'peinture_rouge')
R.cyl((lx-18, yr, zr), (lx+18, yr, zr), 5, 'acier_poli', 8); anime(R.fin(), av(0), (lx, yr, zr), UX, 'tourne', .12, nom='rea')
for s in (-1, 1): boite('Chape_rea_%d' % s, (lx+s*14, yr, zr+16), (4, 16, 44), 'fer_noir')
C = Lot('Charge_levee'); zc = 1085.; yk = yr-31; RM = 132.
C.cyl((lx, yk, zc+RM+30), (lx, yk, zr-4), 3.2, 'acier', 6)
for k in range(9): C.boite(*((lx-5, lx+5, yk-2, yk+2) if k % 2 else (lx-2, lx+2, yk-6, yk+6)), zc+RM+34+k*13, zc+RM+45+k*13, 'acier')
C.rev([(9, 0), (16, 10), (9, 24), (4, 36)], (lx, yk, zc+RM+4), UZ, 'fonte', 10)
for a, b in ((-1, 1), (1, 1)): C.barreau((lx, yk, zc+RM+12), (lx+a*RM*.62, yk, zc+RM*.8), 8, 6, 'fer_noir', UY)
# la meule debout : pierre percée d'un oeil, cerclée de fer, rayons retaillés
C.rev([(30, -24), (RM-10, -24), (RM, -16), (RM, 16), (RM-10, 24), (30, 24), (30, -24)], (lx, yk, zc), -UY, 'pierre', 32, False)
for y in (-13, 13): C.rev([(RM+1, -5), (RM+5, -3), (RM+5, 3), (RM+1, 5)], (lx, yk+y, zc), -UY, 'fer_noir', 32, False)
for k in range(10):
    t = k*math.tau/10
    for dt, r0_, r1_ in ((.0, 48, RM-14), (.2, 66, RM-14), (.38, 88, RM-14)):
        C.barreau((lx+r0_*math.cos(t+dt+.12), yk-24.5, zc+r0_*math.sin(t+dt+.12)), (lx+r1_*math.cos(t+dt+.42), yk-24.5, zc+r1_*math.sin(t+dt+.42)), 4.5, 3, 'fer_noir', UY)
C.rev([(29, -28), (46, -28), (46, -24)], (lx, yk, zc), -UY, 'peinture_rouge', 24, False); C.rev([(31, 28), (29, -28)], (lx, yk, zc), -UY, 'fonte', 24, False)
C.barreau((lx-33, yk-27, zc), (lx+33, yk-27, zc), 14, 6, 'fer_noir', UY); C.rev([(10, -36), (13, -30), (13, -22)], (lx, yk, zc), -UY, 'laiton', 12)
C.rivets([(lx+44.5*math.cos(k*math.tau/8), yk-28.5, zc+44.5*math.sin(k*math.tau/8)) for k in range(8)], (0, -1, 0), 3.4, 'laiton_mat')
anime(C.fin(), av(0), (lx, yk, zc), UZ, 'glisse', .045, 110., nom='meule_levee')

# ---------------------------------------------------------------- treuil du palan sur la tour : poulies entraînées par l'arbre
def poulie(nom, p, r, v, ep=16, mat='fonte', bras=6):
    Q = Lot(nom); x, y, z = p; d = -UY
    Q.rev([(r-9, -ep/2), (r, -ep/2), (r-3, 0), (r, ep/2), (r-9, ep/2), (r-9, -ep/2)], p, d, mat, 28, False)
    for k in range(bras):
        t = k*math.tau/bras; Q.barreau(p, (x+(r-7)*math.cos(t), y, z+(r-7)*math.sin(t)), 4.5, 6, 'peinture_rouge')
    Q.rev([(r*.18, -ep*.8), (r*.18, ep*.8)], p, d, 'laiton_mat', 12); Q.cyl((x, y-ep, z), (x, 132, z), 4.5, 'acier_poli', 8)
    anime(Q.fin(), av(0), p, -UY, 'tourne', v, nom=nom.lower())
    boite(nom+'_palier', (x, 126, z), (30, 14, 30), 'fonte')
def brin(a, b, w=9, mat='mailles', nom='Courroie'):
    B = Lot(nom); B.barreau(a, b, w, 1.4, mat, UY); B.fin()
yp = 100.; bas = (-110, yp, 470.); haut = (-110, yp, 700.)
poulie('Poulie_menee', bas, 46, .5); poulie('Tambour_treuil', haut, 74, .31, 24)
for s in (-1, 1): brin((bas[0]+s*44, yp, bas[2]), (haut[0]+s*72, yp, haut[2]))
brin((lx+2, yp-10, haut[2]+60), (lx, yr+34, zr), 2.4, 'acier', 'Cable_treuil')
cadran(repere((65, 130, 820), (0, -1, 0)), 17, 16, 12, 8, animer=(.5, .7))
plaque_id((65, 130, 770), (0, -1, 0), [('TREUIL 3', 6), ('1 800 kg', 5)], 58, 24)

# ---------------------------------------------------------------- monte-charge extérieur, sur la tour
monte_charge(av(110, 130), 0, 0, 1200, l=150, prof=110, periode=44, charge='caisses', niveaux=(404, 804))

# ---------------------------------------------------------------- C : la halle basse (x 230..950), ateliers à sheds et cuve de tête
HC = 1100.; C_ = av(590, 24)
porte_c = baie_porte(-190, 'P4', imposte=40)
eng = baie(130, 110, 250, 250, 'arc', fleche=40, verre='verre')
rc0 = [porte_c, eng]
mur(C_, 720, 400, rc0, suie=.12)
porte(C_, porte_c, etat='fermee', mat='peinture_bleue', graine=9, matricule='M-19', allumee=.3)
fenetre(C_, eng, (5, 5), graine=12, allumee=.95, forts=2, usure=.1)
hautsC = [bay(x, z, 190, 260) for z in (465, 800) for x in (-228, 228)]
mur_tole(C_, 720, HC-400, hautsC, z=400, mat='peinture_verte', ep=36., pas=118, usure=.45, graine=14)
verrieres(C_, hautsC, 6, .4, carreau=(38, 48))
for x in (-336, -114, 114, 336): pilastre(C_, x, 0, HC-6, l=44 if abs(x) < 200 else 48, sail=18, orne='pierre')
soubassement(C_, 720, 92, 9, 'pierre', [porte_c, eng], detail=1)
bandeau(C_, 720, 402, 'pierre', 'larmier'); bandeau(C_, 720, 748, 'brique', 'dents')
corniche(C_, 720, HC-62, 34, 62, genre='brique', pas=85, onglets='d')
for M, l, sg in ((dr(950, 602), 1156, 1), (ga(230, 590), 1132, 0)):
    B = [bay(x, z, 190, 240) for z in ((465, 800) if sg else (805,)) for x in ((-370, -60, 250) if sg else (-330, -60))]
    mur(M, l, HC, B, suie=.25)
    verrieres(M, B, 50+sg, .2, carreau=(50, 60), detail=0)
    for x in (-540, -215, 95, 420): pilastre(M, x, 0, HC-8, l=40, sail=14, base=False, table=False)
    corniche(M, l, HC-62, 24, 62, pas=150)
mur(ar(590, 1180), 720, HC, [bay(x, 800, 190, 240) for x in (-200, 100)], suie=.2)
descente(dr(950, 602), -570, 0, HC-62, y=-12, graine=5)
terrasse(230, 950, 24, 1180, HC, acrotere=40)
sheds(250, 700, 230, 1120, HC+4, n=3, h=200, allumee=.5, graine=3)

# la cuve de tête sur son chevalet de fer, à l'angle
citerne((815, 185, HC-1), r=112, h=200, pieds=230, mat='tole', graine=5)
echelle(av(815, 72), 70, HC, HC+420, recul=12, crinoline=False)
citerne((845, 790, HC-1), r=66, h=130, pieds=90, mat='tole_rouillee', graine=8, toit=True)
ventilateur((745, 500, HC-1), 30, 110, (0, -1, 0))

tirants(dr(950, 602), [(x, z) for x in (-540, -215, 95, 420) for z in (402, 750)])
tirants(C_, [(x, z) for x in (-336, -114, 114, 336) for z in (404, 752)])
rapiecage(dr(950, 602), -200, 620, 110, 70, 'tole_rouillee', graine=21); rapiecage(dr(950, 602), 250, 180, 130, 90, 'tole', graine=22)
gaine(dr(950, 602), 560, 0, HC-62, 30, 17, graine=6); compteur(dr(950, 602), -300, 130, .7, graine=4)
chaine_angle(C_, 720, 92, HC-60, 'd')

# ---------------------------------------------------------------- D : aile de cour arrière ouest (x -950..-120), y 1100..1930
HD = 1080.
for M, l, sg in ((ga(-945, 1515), 830, 0), (dr(-120, 1515), 830, 1), (ar(-532, 1930), 826, 2)):
    B = [bay(x, z, 170, 220) for z in (130, 465, 805) for x in (-230, 90)]
    if sg == 1: B[0] = baie_porte(-230, 'P3', imposte=60)
    mur(M, l, HD, B, suie=.3)
    for i, b in enumerate(B):
        if b.get('passe'): porte(M, b, etat='fermee', graine=20, allumee=.4)
        else: fenetre(M, b, (3, 4), graine=60+sg*9+i, allumee=.2, detail=0)
    for x in (-l/2+24, -70, l/2-24): pilastre(M, x, 0, HD-8, l=40, sail=12, base=False, table=False)
    soubassement(M, l, 80, 8, 'pierre', B, detail=0); corniche(M, l, HD-50, 20, 50, pas=160)
terrasse(-950, -120, 1100, 1930, HD, acrotere=44, sauf='av')
reservoir((-560, 1520, HD+2), 300, 76, 110, 0, graine=4)
souche((-830, 1800, HD), 130, 60, 230, 3, graine=3, fumee=2)
lucarne(ar(-532, 1930), 180, HD+2, 110, 120, 140, graine=4)

# ---------------------------------------------------------------- E : chaufferie et haute cheminée (arrière est), cour pavée
Mb = av(690, 1530)
pb = baie_porte(-110, 'P3', imposte=70); hb = bay(110, 110, 200, 190)
mur(Mb, 520, 370, [pb, hb], suie=.5)
porte(Mb, pb, etat='ouverte', mat='tole', graine=21, fond=True, allumee=0); fenetre(Mb, hb, (4, 4), graine=22, allumee=.9)
pan_zinc(av(690, 1520), 536, 410, 24, 364, graine=9, usure=.2, debord=20)
for M, l in ((ga(430, 1730), 400), (dr(950, 1730), 400)):
    mur(M, l, 370, [], suie=.4)
    for x in (-150, 0, 150): pilastre(M, x, 0, 366, l=34, sail=10, base=False, table=False)
mur(ar(690, 1930), 520, 550, [], suie=.4)
haute_cheminee((760, 1735, 0), h=2070, r0=92, r1=55, socle=300, n=14, graine=7)
# murs de cour avec portail
mur(dr(950, 1355), 350, 260, [], mat='brique', suie=.3)
mur(ar(155, 1930), 550, 372, [baie_porte(0, 'P4')], suie=.3)
porte(ar(155, 1930), baie_porte(0, 'P4'), etat='fermee', mat='tole_rouillee', graine=30)
for x in (-260, -100, 100, 260): pilastre(ar(155, 1930), x, 0, 368, l=36, sail=12, base=False, table=False)
# tas de charbon, wagonnet, passerelle entre les deux ailes
tas = Lot('Charbon')
for i, (x, y, r, h) in enumerate(((600, 1380, 130, 90), (760, 1420, 100, 70), (520, 1420, 80, 55))):
    tas.rev([(r, 0), (r*.7, h*.6), (r*.25, h), (.5, h*1.04)], (x, y, 0), UZ, 'charbon', 11)
tas.col(470, 860, 1280, 1500, 0, 60); tas.fin()
passerelle((-120, 1350, 744), (230, 1150, 744), larg=110, suspentes=0, gc='tube', plaque=False)
poutre_i((-120, 1350, 708), (230, 1150, 708), 24, 14, 'fer_noir', rivets_pas=28)
colonne((55, 1250, 0), 708, 12, 'fonte', bras=2, l_bras=45)

descente(ar(-532, 1930), -290, 0, HD-50, y=-14, graine=9); gaine(ar(-532, 1930), 130, 0, HD-50, 40, 20, graine=11); rapiecage(ar(-532, 1930), 320, 330, 120, 80, 'tole', graine=31)
faisceau(ar(690, 1930), 500, 455, rayons=(11., 6.), lyres=(-90.,), volants=(120,), y0=18, graine=8); descente(ar(690, 1930), 215, 0, 545, y=-12, graine=12); rapiecage(ar(690, 1930), -120, 190, 150, 100, 'tole_rouillee', graine=33)
gaine(ar(-567, 1100), -310, HD, HA-60, 36, 18, graine=13); rapiecage(ar(590, 1180), 210, 640, 110, 80, 'tole_rouillee', graine=35)

# ---------------------------------------------------------------- vapeur : de la chaudière au volant
faisceau(ar(590, 1180), 700, 395, rayons=(9., 5.), lyres=(0.,), volants=(-200,), y0=18, graine=3)
tu = Lot('Conduite_vapeur')
tu.tube(coudes([(470, 1545, 250), (470, 1490, 250), (470, 1490, 395), (260, 1490, 395), (260, 1205, 395)], 22), 11, 'laine_laitier', 9, bouts=True)
tu.tube(coudes([(230, 1190, 395), (212, 1190, 395), (212, 40, 395), (212, -16, 395)], 16), 8, 'laine_laitier', 9, bouts=True)
for y in (1000, 700, 400, 140): tu.boite(206, 232, y-3, y+3, 384, 406, 'fer_noir')
tu.fin()
porte_conduites(A, 700, z=392, x=-20, lyres=(150,), vannes=(-250,), purges=(), gaz=True, graine=2)
porte_conduites(C_, 700, z=392, x=0, lyres=(-60,), vannes=(200,), purges=(), gaz=False, graine=5)
conduite([(-750, -12, 392), (-750, -12, 370), (-750, 10, 355), (-750, 70, 340), (-690, 130, 300)], 6, 'cuivre', coude=12)
purge(A, -330, 392, 55, graine=2); bouche_purge(C_, 330, 30, debit=1., rythme=.11)

# ---------------------------------------------------------------- l'arbre de façade (moteur -> treuil)
arbre_transmission(A, -370, 372, 436, sail=40, tours=.8, poulies=((-300, 46), (-60, 32), (90, 24), (260, 56)), courroies=((-190, 34, 215, 42), (170, 24, 280, 30)), pas=185, r=5)
echappement(A, -356, 420, 1990, r=15, sail=40, rythme=.09, graine=4)

# ---------------------------------------------------------------- l'atelier du rez (moulin) : on entre
z0 = 0.; sol_carreau(-914, -226, 36, 640, z0+1, graine=4)
M_int = av(-570)
machine_a_volant(M_int, -180, 0, r=92, y=128, cote=1, tours=.55, detail=1)
for y in (40, 640):
    pass
cloison(pan((-570, 640, 0), (0, -1, 0)), 688, h=386, mat='brique_vernissee', frise='email_bleu')
for x in (-920, -220): boite_col((x, 340, 190), (14, 610, 380))
for M, l in ((dr(-914, 340), 608), (ga(-226, 340), 608)):
    mur(M, l, 390, [], mat='brique_vernissee', ep=6, arcs=None, appui=None, col=False, chants='')
voutains(-914, -226, 36, 640, 370, pas=172, fleche=12)
for x in (-700, -450): colonne((x, 430, 0), 368, 10, 'fonte', bras=2, l_bras=50)
# établi à meules, sous l'arbre de fond
arbre_transmission(pan((-570, 640, 0)), -330, 330, 262, sail=36, tours=1.1, poulies=((-200, 26), (60, 18), (250, 26)), pas=200)
rayonnage(pan((-570, 640, 0)), -240, 150, 230, 5, 46, graine=5)
comptoir(pan((-570, 480, 0)), 160, l=230, h=92, prof=62, dessus='zinc', mat='fonte', graine=3)
for i, x in enumerate((-480, -395, -320)):
    R = Lot('Meule_etabli'); R.rev([(24, -7), (28, -4), (28, 4), (24, 7)], (x, 478, 132), UX, 'pierre', 18); R.rev([(4, -12), (4, 12)], (x, 478, 132), UX, 'acier_poli', 8)
    anime(R.fin(), av(0), (x, 478, 132), UX, 'tourne', 1.2+i*.2, nom='meule')
    boite('Chevalet_meule_%d' % i, (x-16, 478, 112), (6, 20, 40), 'fonte'); boite('Chevalet_meule_b%d' % i, (x+16, 478, 112), (6, 20, 40), 'fonte')
    brin((x+9, 478, 140), (x+9, 604, 262), 5)
fusibles(ga(-226, 340), 120, 110, (3, 2), graine=3)
suspension((-430, 260, 370), 100, 140, 9); suspension((-800, 330, 370), 90, 110, 8); suspension((-330, 520, 370), 100, 90, 7)
for k, (x, y, r, h) in enumerate(((-870, 590, 30, 85), (-800, 596, 26, 72), (-255, 560, 28, 88), (-262, 488, 22, 62))):
    boite_col((x, y, h/2), (r*2, r*2, h))
    b = Lot('Baril_%d' % k); b.rev([(r*.9, 0), (r, h*.1), (r*1.08, h*.5), (r, h*.9), (r*.9, h), (.5, h)], (x, y, 0), UZ, 'tole_rouillee', 14); b.rev([(r*1.1, h*.3), (r*1.1, h*.34)], (x, y, 0), UZ, 'fer_noir', 14); b.fin()
ancre('poste', (-475, 375, 0), (0, 1, 0), metier='meunier'); ancre('interaction', (-420, 410, 100), (0, -1, 0), action='meule')
ancre('assise', (-258, 420, 46), (-1, 0, 0)); boite('Caisse_assise', (-250, 420, 23), (48, 60, 46), 'tole')
ancre('chemin', (-405, -60, 0), id='rue', liens='seuil'); ancre('chemin', (-405, 100, 0), id='seuil', liens='rue,atelier'); ancre('chemin', (-520, 340, 0), id='atelier', liens='seuil,etabli'); ancre('chemin', (-398, 388, 0), id='etabli', liens='atelier')
# train d'engrenages derrière la verrière de la halle basse
train_mural(av(590, 24), 130, 235, dents=(16, 44, 18, 36, 14), angles=(24., -40., 36., -30.), tours=.5, m=2.0, grille=False)

# ---------------------------------------------------------------- l'élévateur à godets : du toit de la halle au grenier de la tour
def tremie(nom, cx, cy, z, lh, lb, h, mat, haut=60.):
    """trémie rivetée : caisse carrée de demi-côté lh sur entonnoir jusqu'à lb"""
    L = Lot(nom)
    V = [(cx+sx*r, cy+sy*r, zz) for zz, r in ((z, lb), (z+h, lh), (z+h+haut, lh)) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    L.add(mat, V, [(i*4+j, i*4+(j+1) % 4, i*4+4+(j+1) % 4, i*4+4+j) for i in range(2) for j in range(4)]+[(3, 2, 1, 0)])
    L.add('charbon', [(cx+sx*(lh-3), cy+sy*(lh-3), z+h+haut-14) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))]+[(cx, cy, z+h+haut+16)], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)])
    for zz, r, e in ((z+h, lh, 6), (z+h+haut, lh, 8)):
        for s in (-1, 1): L.boite(cx-r-3, cx+r+3, cy+s*r-3, cy+s*r+3, zz-e/2, zz+e/2, 'fer_noir'); L.boite(cx+s*r-3, cx+s*r+3, cy-r-3, cy+r+3, zz-e/2, zz+e/2, 'fer_noir')
        L.rivets([(cx+u, cy-r-3.5, zz) for u in np.arange(-r+10, r, 24)], (0, -1, 0), 2.4, 'bronze')
    for sx in (-1, 1):
        for sy in (-1, 1): L.barreau((cx+sx*lb, cy+sy*lb, z), (cx+sx*lh, cy+sy*lh, z+h), 7, 7, 'fer_noir'); L.barreau((cx+sx*lh, cy+sy*lh, z+h), (cx+sx*lh, cy+sy*lh, z+h+haut), 7, 7, 'fer_noir')
    L.rev([(lb*1.25, -30), (lb*1.1, 4)], (cx, cy, z), UZ, 'fonte', 10)
    return L
T0 = tremie('Tremie_pied', 660, 150, HC+70, 72, 20, 90, 'tole_rouillee', 70)
for sx in (-1, 1):
    for sy in (-1, 1): T0.barreau((660+sx*66, 150+sy*66, HC-1), (660+sx*66, 150+sy*66, HC+160), 9, 9, 'fer_noir')
    T0.barreau((660+sx*66, 84, HC+4), (660+sx*66, 216, HC+130), 5, 5, 'fer_noir', UX)
T0.fin()
P0, P1 = Vector((650, 186, HC+196)), Vector((236, 186, 1738)); D = (P1-P0).normalized(); N = Vector((-D.z, 0, D.x)); N = N if N.z > 0 else -N
E = Lot('Elevateur')
E.barreau(P0-N*14, P1-N*14, 62, 8, 'tole_rouillee', N)                      # fond de l'auge
for s in (-1, 1):
    E.barreau(P0+Vector((0, s*31, 0)), P1+Vector((0, s*31, 0)), 6, 30, 'peinture_rouge', N)   # joues
    E.barreau(P0+Vector((0, s*31, 0))+N*44, P1+Vector((0, s*31, 0))+N*44, 5, 5, 'fer_noir', N)  # lisses
    for k in range(7):
        q = P0.lerp(P1, k/6)+Vector((0, s*31, 0)); E.barreau(q-N*18, q+N*46, 6, 6, 'fer_noir', D)
    E.rivets([tuple(P0.lerp(P1, (k+.5)/22)+Vector((0, s*35, 0))) for k in range(22)], (0, s, 0), 2.6, 'bronze')
for k, f in enumerate((.3, .66)):                                            # chevalets qui descendent sur la toiture
    q = P0.lerp(P1, f)-N*16
    for s in (-1, 1): E.barreau((q.x+30, 186+s*42, HC-1), (q.x, 186+s*26, q.z), 9, 9, 'fer_noir'); E.barreau((q.x-60, 186+s*42, HC-1), (q.x, 186+s*26, q.z), 7, 7, 'fer_noir')
    E.barreau((q.x-18, 144, HC+(q.z-HC)*.5), (q.x-18, 228, HC+(q.z-HC)*.5), 6, 6, 'fer_noir')
E.boite(196, 290, 142, 232, 1700, 1800, 'peinture_rouge'); E.boite(190, 298, 136, 238, 1800, 1810, 'fer_noir')   # tête capotée contre la tour
E.rev([(58, -40), (58, 40)], (246, 186, 1806), UY, 'tole', 16)
E.boite(200, 286, 140, 144, 1712, 1786, 'fer_noir')
E.fin()
for nom, q, r, v in (('Poulie_elev_tete', Vector((246, 130, 1744)), 40, .4), ('Poulie_elev_pied', Vector((P0.x, 144, P0.z)), 34, .47)):
    Q = Lot(nom); Q.rev([(r-7, -6), (r, -6), (r, 6), (r-7, 6), (r-7, -6)], q, -UY, 'fonte', 20, False)
    for k in range(5): t = k*math.tau/5; Q.barreau(q, q+Vector((math.cos(t), 0, math.sin(t)))*(r-4), 6, 6, 'laiton_mat', UY)
    Q.rev([(9, -12), (9, 12)], q, -UY, 'laiton', 10); Q.cyl((q.x, q.y-4, q.z), (q.x, 158, q.z), 4.5, 'acier_poli', 8)
    anime(Q.fin(), av(0), q, -UY, 'tourne', v, nom=nom.lower())
for k in range(10):
    q = P0.lerp(P1, (k+.6)/10.6)+N*2; G = Lot('Godet_%d' % k)
    pts = [q-D*18-N*13, q+D*16-N*13, q+D*20+N*20, q-D*6+N*14]
    V = [tuple(p+Vector((0, s*25, 0))) for s in (-1, 1) for p in pts]
    G.add('tole' if k % 4 else 'laiton_mat', V, [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (3, 7, 4, 0)])
    G.add('charbon', [tuple(Vector(V[i])-N*3) for i in (2, 6, 7, 3)]+[tuple(q+D*6+N*28)], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)])
    anime(G.fin(), av(0), tuple(q), tuple(D), 'glisse', .55, 17., nom='godet')

# la trémie de façade de la halle : le coke descend à la goulotte, au-dessus du passant
zt0 = 700.
TF = tremie('Tremie_facade', 590, -46, zt0, 96, 30, 130, 'tole_rouillee', 150)
for s in (-1, 1):
    x = 590+s*100
    TF.barreau((x, 26, zt0+40), (x, -112, zt0+128), 10, 10, 'fer_noir'); TF.boite(x-6, x+6, -140, 26, zt0+126, zt0+138, 'fer_noir'); TF.boite(x-12, x+12, 14, 26, zt0+10, zt0+300, 'fonte')
TF.boite(560, 620, -70, -20, 585, 604, 'fer_noir')
TF.fin()
conduite([(590, -46, 600), (590, -46, 560), (590, -20, 500), (590, 36, 470)], 16, 'fer_noir', coude=20)
barre('Levier_trappe', (622, -60, 594), (668, -92, 500), 2.4, 'acier'); boite('Poignee_trappe', (668, -92, 496), (7, 7, 22), 'peinture_rouge')
grille_huit('COKE', av(590, -46-99), False, pas=8, r=2.4, mat='peinture_creme', plaque=None) if False else None

# le rouet : grande roue à alluchons du moulin, à cheval sur le pignon, qui se découpe sur le ciel
RX, RZ, RR, RY = -738., 1718., 152., 40.
W = Lot('Rouet'); o = Vector((RX, RY, RZ))
W.rev([(RR-30, -13), (RR, -13), (RR, 13), (RR-30, 13), (RR-30, -13)], o, -UY, 'fonte', 36, False)
for y in (-15, 15): W.rev([(RR-24, -2), (RR-6, -2), (RR-6, 2), (RR-24, 2), (RR-24, -2)], o+Vector((0, y, 0)), -UY, 'tole_rouillee', 36, False)
for k in range(24):
    t = k*math.tau/24; u = Vector((math.cos(t), 0, math.sin(t)))
    W.barreau(o+u*(RR-6), o+u*(RR+26), 17, 15, 'laiton_mat' if k % 8 == 3 else 'acier', UY)
for k in range(6):
    t = k*math.tau/6+.2; u = Vector((math.cos(t), 0, math.sin(t))); W.barreau(o+u*18, o+u*(RR-24), 22, 16, 'peinture_rouge', UY)
W.rev([(34, -20), (34, 20)], o, -UY, 'fonte', 14); W.rev([(14, -28), (14, 28)], o, -UY, 'laiton', 10)
anime(W.fin(), av(0), tuple(o), -UY, 'tourne', .06, nom='rouet')
V_ = Lot('Chevalet_rouet'); V_.cyl((RX, RY-38, RZ), (RX, RY+64, RZ), 8, 'acier_poli', 10)
for y in (RY-32, RY+52):
    for dx in (-86, 86): V_.barreau((RX+dx, y, 1420+300*(1-abs(RX+dx+570)/380)-24), (RX, y, RZ), 13, 13, 'fer_noir', UY)
    V_.barreau((RX-52, y, RZ-101), (RX+52, y, RZ-101), 8, 8, 'fer_noir', UY); V_.boite(RX-17, RX+17, y-7, y+7, RZ-16, RZ+16, 'fonte')
V_.fin()

# deux meules usées, déposées contre les pilastres
for nom, x, r, inc in (('Meule_usee_a', 862, 58, .2),):
    M = Lot(nom); Mr = Matrix.Translation((x, -44 if x > 0 else -46, 0)) @ Matrix.Rotation(-inc, 4, 'X')
    M.rev([(12, -11), (r-4, -11), (r, -7), (r, 7), (r-4, 11), (12, 11), (12, -11)], (0, 0, r+1), -UY, 'pierre', 24, False, T=Mr)
    for k in range(8): t = k*math.tau/8; M.barreau(Mr@Vector((16*math.cos(t), -11.4, r+1+16*math.sin(t))), Mr@Vector(((r-7)*math.cos(t+.5), -11.4, r+1+(r-7)*math.sin(t+.5))), 3, 2, 'fer_noir', UY)
    M.col(x-r, x+r, -62, -22, 0, r*2); M.fin()

# ---------------------------------------------------------------- à hauteur d'yeux
enseigne(dec(A, y=-24), 20, 345, 'ens_ajusteur', 170, 2)
applique(A, 285, 272, 'col', 90); compteur(A, 300, 130, .55, graine=3); affiche(A, -356, 175, 'aff_cle', 36, y=-24)
boite_livrets(A, 285, 195)
banc_veine(C_, -40, 140); applique(C_, -300, 260, 'gaz'); compteur(dec(C_, y=-18), -114, 140, .3, genre='courant'); boite_livrets(C_, -330, 128)
affiche(C_, 325, 165, 'tarif_alcove', 56)
marquise(C_, -190, 370, 230, 105, graine=2)
applique(T, 0, 290, 'hublot', 70); affiche(T, 5, 150, 'aff_cle', 40)
chasse_roue((-936, -40, 0)); chasse_roue((940, -28, 0)); chasse_roue((215, -30, 0))
reverbere((-900, -90, 0), 380, (0, -1, 0))
applique(dr(950, 602), -460, 270, 'gaz', 80); applique(ar(-532, 1930), 0, 265, 'abat', 80); lanterne((55, 1250, 640), 50, 120, 9)
vapeur((690, 1500, 345), (0, -.4, 1), .7, .2, .6, 'fumee'); vapeur((830, 1545, 110), (0, -1, .3), .4, .1, .5, 'braises')
depot(-930, -220, -18, 14, 402, 3, 'cendre', 2); depot(250, 940, 6, 40, 402, 3, 'cendre', 5); 

exporter(dict(titre='Les Moulins superposés', resume='Anciens moulins à coke convertis en ateliers empilés : lucarne de levage, meule en l\'air, cuve de tête', fiche='docs/ville/architecture/README.md'), taille=(1940, 2070, 2160), tolerer=('Charge_levee_laiton_mat', 'Charge_levee_laiton', 'Tremie_facade_bronze', 'Tremie_pied_bronze', 'Compteur_email_blanc', 'Compteur_laiton', 'Compteur_encre', 'Graduation', 'Ampoule', 'Filament', 'Lucarne_levage_vitre_sale'))
