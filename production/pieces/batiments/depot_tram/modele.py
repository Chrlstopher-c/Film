"""Dépôt des tramways à câble (VIL-TRANS-CABLE, BES-ROUL-TRAM), 17,2 x 19,8 x 16,8 m.
Quatre corps : la tour de renvoi (ouest, sur la rue du Gel) avec la poulie de 4 m, son train z16 / z84 et le mât tendeur à contrepoids ;
la halle des deux portes P5 sous son berceau vitré ; la cabine d'aiguillage en encorbellement ; les sheds de l'atelier à l'arrière.
La vapeur vient de la Veine (faisceau) au petit moteur du pignon, repart par la colonne d'échappement ; la haute cheminée tire la forge des pinces.
L'effort va : moteur -> pignon 16 -> roue 84 -> poulie de 4 m -> câble, qui descend sous la rue et remonte au tendeur."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from archi import *; from machines import *; from export import exporter
demarrer('depot_tram', 'batiment')
X0, X1 = -860., 860.; PR = 1955.                       # emprise
XT = -360.; YT = 760.                                  # tour : x X0..XT, y 0..YT
HT, HH, HR = 1150., 620., 560.                         # murs : tour, halle, arrière
PF = 1200.                                             # fond de l'intérieur praticable
V1, V2 = -80., 440.                                    # axes des deux voies (portes)
def compte(n):
    t = sum(len(p.vertices)-2 for o in bpy.context.scene.objects if o.type == 'MESH' for p in o.data.polygons); print('  ~', n, t)
BR = ('brique', .35); INT = 'brique_vernissee'

# ================================ 1. TOUR DE RENVOI
TF = pan(((X0+XT)/2, 0, 0))                            # façade : x local = monde + 610
TG = pan((X0, YT/2, 0), (-1, 0, 0))                    # rue du Gel : x local = 380 - monde y
bf = [baie(-105, 100, 190, 520, 'cintre', verre='verre'), baie_porte(150, 'P3', 'arc', imposte=60, fleche=24), baie(-105, 720, 150, 190, 'arc'), baie(70, 740, 90, 150, 'cintre'), baie(-70, 980, 70, 70, 'rond'), baie(80, 980, 70, 70, 'rond')]
mur(TF, 500, HT, bf, BR, 40, INT, chants='', pas=200)
verriere(TF, bf[0], (48, 62), graine=3, allumee=.0, fond=False)
porte(TF, bf[1], 'fermee', 'peinture_verte', matricule='DC 04', graine=5)
fenetre(TF, bf[2], (3, 3), graine=11, allumee=.8); fenetre(TF, bf[3], (2, 3), graine=12, allumee=.2)
for b, g in zip(bf[4:], (1, 2)): oeil_de_boeuf(TF, b, graine=g)
soubassement(TF, 500, 80, 9, 'pierre', bf[:2], detail=2, onglets='g')
bg = [baie(0, 90, 560, 600, 'cintre', verre='verre'), baie(-190, 800, 120, 170, 'arc'), baie(0, 800, 120, 170, 'arc'), baie(190, 800, 120, 170, 'arc'), baie(0, 1020, 76, 76, 'rond')]
mur(TG, YT, HT, bg, BR, 40, INT, chants='', pas=200)
verriere(TG, bg[0], (78, 92), graine=21, allumee=0., fond=False)
for b, g in zip(bg[1:4], (31, 32, 33)): fenetre(TG, b, (3, 3), graine=g, allumee=(.9, .1, .7)[g-31], usure=.2)
oeil_de_boeuf(TG, bg[4], graine=9)
soubassement(TG, YT, 80, 9, 'pierre', bg[:1], detail=2, onglets='d')
TB = pan(((X0+XT)/2, YT, 0), (0, 1, 0)); bb = [baie(0, 900, 160, 170, 'arc')]; mur(TB, 500, HT, bb, BR, 36, None, z=0, chants='', col=True); fenetre(TB, bb[0], (3, 3), graine=14)
TD = pan((XT, YT/2, 0), (1, 0, 0)); bd = [baie(180, 0, 170, 270, 'cintre', nu=False, passe=True), baie(-150, 800, 130, 160, 'arc')]; mur(TD, YT, HT, bd, BR, 36, INT, chants='h', pas=200); fenetre(TD, bd[1], (3, 3), graine=15, allumee=.6)
for M_, l_ in ((TF, 500), (TG, YT)):
    og = 'g' if l_ == 500 else 'd'
    bandeau(M_, l_, 708 if M_ is TF else 728, 'pierre', 'dents', onglets=og); bandeau(M_, l_, 938 if M_ is TF else 985, 'pierre', 'larmier', onglets=og) if M_ is TF else None
    corniche(M_, l_, HT-75, 34, 75, 'brique', onglets=og, pas=80)
corniche(TD, YT, HT-75, 24, 75, 'brique'); corniche(TB, 500, HT-75, 24, 75, 'brique')
for x in (-228, 40, 228): pilastre(TF, x, 0, HT-80, 44 if x == 40 else 40, 22 if x != 40 else 14, BR, 'pierre')
for x in (-345, 345): pilastre(TG, x, 0, HT-80, 56, 24, BR, 'pierre')
pilastre(TG, -225 , 790, HT-80, 24, 10, BR, 'pierre', base='cul'); pilastre(TG, 225, 790, HT-80, 24, 10, BR, 'pierre', base='cul')
terrasse(X0+6, XT-6, 6, YT-6, HT-8, 58, couvre='zinc')
compte('tour murs')

# rideau P5 propre au dépôt : celui de la bibliothèque pose un fond noir derrière la porte ouverte et boucherait l'intérieur
def rideau(xm, ouv, graine):
    x = xm-HC; r = np.random.default_rng(graine); L = Lot('Rideau', HF); w = 163.; y = 16.; zb = 420*ouv
    for i in range(max(0, int((420-zb)/15))):
        q = 420-i*15; m = 'peinture_rouge' if 40 < q < 90 and r.random() < .85 else 'tole_rouillee' if r.random() < .12 else 'tole'; d = r.uniform(-2, 1) if 70 < q < 260 and r.random() < .35 else 0
        L.bande([(-y-1, q-15), (-y+1.8, q-13.5), (-y+1.8, q-6), (-y-1, q-1), (-y-1, q)], x-w, x+w, m, bouts=False, y=d); L.rivets([(x+s*(w-10), y-2.4+d, q-8) for s in (-1, 1)], (0, -1, 0), 1.6, 'fer_noir', True)
    L.boite(x-w, x+w, y-3, y+2.5, zb-4, zb+6, 'fer_noir'); [L.rev([(3, 0), (4, 3), (1.5, 6)], (x+u, y-3, zb+1), -UY, 'laiton', 8) for u in (-110, 110)]
    for s_ in (-1, 1): q = x+s_*164.5; L.boite(q-5.5, q+5.5, y-8, y+8, 0, 432, 'fer_noir', '-z'); L.couture((q, y-8, 20), (q, y-8, 420), 46, 1.6, 'fer_noir'); L.boite(q-8, q+8, y-12, y+6, 0, 34, 'fonte', '-z'); L.boite(q-6, q+6, y-10, y+4, 34, 38, 'laiton_mat')
    L.cyl((x-170, y+28, 436), (x+170, y+28, 436), 17+6*ouv, 'tole', 12); [L.rev([(24+6*ouv, -3), (24+6*ouv, 3)], (x+u, y+28, 436), UX, 'fonte', 16) for u in (-168, 168)]
    q = x+195; L.boite(q-11, q+11, -13, 1, 96, 130, 'fonte', '+y'); L.cyl((q, -13, 113), (q, -20, 113), 2.6, 'acier', 8); L.tube([(q+16*math.cos(t), -20, 113+16*math.sin(t)) for t in np.arange(12)*np.pi/6], 1.3, 'fonte', 5, True)
    for t in (.3, 1.87, 3.45, 5.0): L.barreau((q, -20, 113), (q+15*math.cos(t), -20, 113+15*math.sin(t)), 1.8, 1.6, 'fonte', UY)
    L.cyl((q+15*math.cos(.8), -19, 113+15*math.sin(.8)), (q+15*math.cos(.8), -29, 113+15*math.sin(.8)), 1.6, 'laiton', 8); L.cyl((q, -7, 128), (q, -7, 425), 1.8, 'acier', 6)
    if ouv < .45: L.col(x-160, x+160, y-2, y+4, zb, 420)
    L.fin(); p = V3((xm, 0, 0)); ancre('porte', p, (0, -1, 0), classe='P5', largeur=320, hauteur=420, vers='interieur', etat='ouverte'); ancre('interaction', p+V3((195, -20, 113)), (0, -1, 0), action='treuil_rideau')

# ================================ 2. HALLE DES PORTES
HC = (XT+X1)/2; HL = X1-XT                              # 250, 1220
HF = pan((HC, 0, 0))                                    # x local = monde - 250
dg1 = baie_porte(V1-HC, 'P5'); dg2 = baie_porte(V2-HC, 'P5'); p3 = baie_porte(755-HC, 'P3', 'arc', imposte=40, fleche=18)
fh = [dg1, dg2, p3, baie(755-HC, 440, 100, 120, 'arc')]
mur(HF, HL, HH, fh, BR, 40, INT, chants='', pas=200)
rideau(V1, 1.0, 2); rideau(V2, .5, 8)
porte(HF, p3, 'fermee', 'peinture_rouge', matricule='DT 17', graine=17)
fenetre(HF, fh[3], (3, 2), graine=40, allumee=.9)
soubassement(HF, HL, 80, 9, 'pierre', fh[:3], detail=2, onglets='d')
bandeau(HF, HL, 500, 'pierre', 'dents', baies=fh[3:])
pilastre(HF, XT+38-HC, 0, HH-4, 70, 24, BR, 'pierre'); pilastre(HF, (V1+V2)/2-HC, 0, 496, 62, 20, BR, 'pierre', chapiteau=True)
pilastre(HF, 672-HC, 0, HH-4, 46, 20, BR, 'pierre'); pilastre(HF, X1-30-HC, 0, HH-4, 54, 24, BR, 'pierre')
L = Lot('Linteaux', HF)                                  # poitrails de fer riveté au-dessus des portes
for x in (V1-HC, V2-HC):
    L.boite(x-205, x+205, -9, 4, 431, 473, 'fer_noir', '+y'); L.boite(x-210, x+210, -13, 4, 473, 481, 'fer_noir', '+y'); L.boite(x-210, x+210, -13, 4, 425, 431, 'fer_noir', '+y')
    L.couture((x-196, -9, 440), (x+196, -9, 440), 34, 2.4, 'laiton_mat', (0, -1, 0), True); L.couture((x-196, -9, 464), (x+196, -9, 464), 34, 2.4, 'fer_noir', (0, -1, 0), True)
    for u in (-188, 0, 188): L.bosse(x+u-9, x+u+9, 431, 473, 15, 'fonte', 1.5)
# contrepoids des rideaux : poulie, chaîne et gueuses dans deux fers-guides, à droite de chaque porte
for x, q in ((V1-HC+218, 105.), (V2-HC+222, 245.)):
    for s in (-15, 15): L.boite(x+s-2.5, x+s+2.5, -20, -12, 0, 520, 'fer_noir', '-z'); [L.boite(x+s-4, x+s+4, -12, 1, z-4, z+4, 'fonte', '+y') for z in (30, 250, 470)]
    for k in range(5): L.boite(x-12, x+12, -21, -11, q+k*19, q+k*19+17, 'fonte' if k != 3 else 'tole_rouillee'); L.rivets([(x, -21, q+k*19+9)], (0, -1, 0), 2.2, 'laiton_mat', True)
    L.boite(x-2, x+2, -18, -14, q+95, q+108, 'acier'); L.tube([(x, -16, q+108), (x, -16, 505)], 1.3, 'acier', 5); L.tube([(x, -16, 505), (x, -13, 521), (x-12, -12, 528), (x-30, -6, 526), (x-44, -1, 505)], 1.3, 'acier', 5)
    L.rev([(19, -4), (21, -2), (17, 0), (21, 2), (19, 4)], (x-18, -10, 508), UY, 'laiton', 16); L.boite(x-22, x-14, -8, 2, 480, 515, 'fonte')
L.fin()
grille_huit('DÉPÔT 4', dec(HF, x=V1-HC, z=545), pas=8, r=1.6, mat='laiton', plaque='fonte', y=-1)
horloge_tambours(HF, (V1+V2)/2-HC, 538, valeur=412, rangs=3, r=26, l=24, tours=1/60, puissance=40)
compte('halle façade')
halle(pan((HC, 0, 0)), 0, HL, 620, HH, 240, 'arc', murs='', style='fonderie', lanterneau=True, allumee=.5, graine=9, debord=45)
compte('halle')

# ================================ 3. CABINE D'AIGUILLAGE, en encorbellement à l'angle est
CB = encorbellement(pan((0, 0, 0)), 728, 560, 230, 300, 85, 'F', style='fonderie', mat='tole', graine=4, allumee=1.)
L = Lot('Adossement'); L.boite(606, 858, 1, 40, HH-10, 905, BR); L.boite(600, 860, -3, 44, 905, 917, 'zinc'); L.boite(600, 860, -6, 2, 888, 905, 'pierre'); L.fin()
L = Lot('Cabine'); L.couture((622, -85.6, 575), (834, -85.6, 575), 26, 2., 'laiton_mat', (0, -1, 0), True)
for x in (616, 840): L.cyl((x, -86, 565), (x, -86, 850), 2.2, 'laiton', 8)
L.fin()
compte('cabine')

# ================================ 4. ARRIÈRE : atelier sous sheds, murs et façade de la rue des Rivets
ARB = pan((0, PR, 0), (0, 1, 0))
ab = [baie(x, 100, 170, 260, 'arc') for x in (-640, -390, 120, 380)]+[baie_porte(650, 'P3', 'arc')]+[baie(x, 440, 70, 70, 'rond') for x in (-640, -390, -140, 120, 380)]
mur(ARB, X1-X0, HR, ab, BR, 36, None, chants='', pas=260, detail=0)
for i, b in enumerate(ab[:4]): fenetre(ARB, b, (4, 5), graine=50+i, allumee=(.9, .2, .6, .1)[i], usure=.25, detail=0)
porte(ARB, ab[4], 'fermee', 'peinture_verte', matricule='DT 18', graine=19, detail=1)
for b in ab[5:]: oeil_de_boeuf(ARB, b, graine=int(b['x']) % 13)
soubassement(ARB, X1-X0, 80, 8, 'pierre', ab[:5], onglets='d'); corniche(ARB, X1-X0, HR-56, 26, 56, 'brique', onglets='d', pas=130)
for x in (-830, -515, -265, -10, 250, 515, 830): pilastre(ARB, x, 0, HR-60, 44, 20, BR, 'pierre')
AG = pan((X0, (YT+PR)/2, 0), (-1, 0, 0)); lg = PR-YT  # x local = (YT+PR)/2 - y
gb = [baie(x, 110, 190, 270, 'arc') for x in (-400, -130, 140)]+[baie_porte(430, 'P4', 'arc')]
mur(AG, lg, HR, gb, BR, 36, None, chants='', pas=220, detail=0)
for i, b in enumerate(gb[:3]): fenetre(AG, b, (4, 5), graine=60+i, allumee=(.8, .15, .7)[i], usure=.3, detail=0)
porte(AG, gb[3], 'fermee', 'peinture_verte', matricule='DT 19', graine=23, detail=1)
soubassement(AG, lg, 80, 8, 'pierre', gb, onglets='g'); corniche(AG, lg, HR-56, 30, 56, 'brique', onglets='g', pas=100)
for x in (-590, -265, 5, 278, 590): pilastre(AG, x, 0, HR-60, 46, 24, BR, 'pierre')
AD = pan((X1, PR/2, 0), (1, 0, 0)); mur(AD, PR, HR, [], BR, 36, None, chants='', pas=330, detail=0)
for y0, y1 in ((0, 640),): L = Lot('Rehausse'); L.boite(X1-36, X1, y0, y1, HR-4, HH, BR, ''); L.fin()
for x in (-660, -220, 220, 660): pilastre(AD, x, 0, HR-60, 40, 14, BR, 'pierre', table=False, chapiteau=False)
compte('arrière murs')
sheds(X0, X1, YT, PR, HR-6, 3, 215, allumee=.55, graine=7)
L = Lot('Toit_bas'); L.boite(XT, X1, 620, YT+10, HR-8, HR-2, 'zinc'); L.boite(XT, X1, 620, 628, HR-2, HR+40, 'brique'); L.fin()
compte('sheds')

# ================================ 5. INTÉRIEUR PRATICABLE (0 à 12 m)
FX0, FX1, FY0, FY1 = V2-58., V2+58., 330., 880.          # fosse de visite sous la voie 2
plancher(XT, X1-36, 0, PF, 0, 'plaque_sol', 3., trou=(FX0, FX1, FY0, FY1), pas=(150, 300), solives=False, col=False, graine=3)
plancher(X0+36, XT, 30, YT-30, 0, 'plaque_sol', 3., pas=(150, 240), solives=False, col=False, graine=4)
for x0, x1, y0, y1 in ((XT, FX0, 0, PF), (FX1, X1, 0, PF), (FX0, FX1, 0, FY0), (FX0, FX1, FY1, PF), (X0, XT, 0, YT), (X0, X1, PF, PR)): boite_col(((x0+x1)/2, (y0+y1)/2, -20), (x1-x0, y1-y0, 40))
D = -52.
L = Lot('Fosse'); L.boite(FX0-4, FX1+4, FY0-4, FY1+4, D-6, D, ('brique', .7), '-z', col=True)
for x0, x1 in ((FX0-4, FX0), (FX1, FX1+4)): L.boite(x0, x1, FY0, FY1, D, -2, INT, '-z')
for y0, y1 in ((FY0-4, FY0), (FY1, FY1+4)): L.boite(FX0, FX1, y0, y1, D, -2, INT, '-z')
for x in (FX0+2, FX1-2): L.boite(x-6, x+6, FY0, FY1, -12, -4, 'fer_noir'); [L.boite(x-5, x+5, y-5, y+5, D, -12, 'fonte', '-z') for y in np.arange(FY0+40, FY1, 90)]
for k in range(3): L.boite(FX0+4, FX1-4, FY0+k*22, FY0+(k+1)*22, D, D+(3-k)*13.7, 'plaque_sol', '-z')
L.pente((V2, FY0-4, 0), (V2, FY0+70, D), FX1-FX0-8)
L.boite(FX0+8, FX0+40, FY1-150, FY1-118, D, D+20, 'fer_noir', '-z'); L.rev([(8, 0), (8, 16), (5, 19)], (FX1-18, FY0+200, D), UZ, 'cuivre', 10); L.boite(FX1-30, FX1-8, FY1-60, FY1-30, D, D+3, 'tole_rouillee', '-z')
for x in (FX0+1, FX1-1): L.boite(x-2.5, x+2.5, FY0+30, FY0+44, D+28, D+36, 'laiton')
L.fin(); lampe((V2, 640, -30), 45, (1., .62, .3), 3.5, groupe='atelier')
# voies : deux rails à gorge et la fente du câble, du trottoir au heurtoir
L = Lot('Voies')
for c in (V1, V2):
    for s in (-1, 1):
        for y0, y1 in ((-80, PF-60),):
            L.boite(c+s*62 if s > 0 else c-69, c+69 if s > 0 else c-62, y0, y1, -3, 1.0, 'acier_poli', '-z')
            L.boite(c+s*55.5 if s > 0 else c-57.5, c+57.5 if s > 0 else c-55.5, y0, y1, -3, .6, 'fer_noir', '-z')
            L.boite(c+s*57.5 if s > 0 else c-62, c+62 if s > 0 else c-57.5, y0, y1, -3, -1.6, 'trou', '-z')
        L.boite(c+s*1.6 if s > 0 else c-8, c+8 if s > 0 else c-1.6, -80, PF-60, -2, .8, 'fer_noir', '-z')
    L.boite(c-1.6, c+1.6, -80, PF-60, -6, -1.4, 'trou', '-z')
    for y in np.arange(-40, PF-80, 150): L.couture((c-5, y, .9), (c+5, y, .9), 10, 1.4, 'fer_noir', (0, 0, 1), True)
    for s in (-1, 1):                                    # heurtoirs de fonte à tampons de bronze
        x = c+s*62; L.boite(x-10, x+10, PF-68, PF-40, 0, 66, 'fonte', '-z'); L.rev([(9, 0), (9, 6), (13, 8), (13, 14)], (x, PF-68, 52), -UY, 'bronze', 12)
    L.boite(c-70, c+70, PF-52, PF-42, 40, 64, 'peinture_rouge')
L.col(V1-72, V1+72, PF-70, PF-38, 0, 80); L.col(V2-72, V2+72, PF-70, PF-38, 0, 80)
L.fin()
compte('intérieur sols')
# fond et cloison de la machinerie
FD = pan((HC, PF, 0)); fb = [baie(V1-HC, 0, 340, 400, 'arc', fleche=60, nu=False), baie(V2-HC, 0, 340, 400, 'arc', fleche=60)]
mur(FD, HL-36, HR, fb, INT, 30, None, chants='', col=False, arcs='refractaire', detail=0)
for b in fb:
    L = Lot('Grille_fond', FD); u = b['x']
    for x in np.arange(u-160, u+161, 20): L.boite(x-1.6, x+1.6, 6, 10, 0, 396-((x-u)/170)**2*60, 'fer_noir', '-z')
    for z in (40, 210, 340): L.boite(u-170, u+170, 4, 12, z-4, z+4, 'fer_noir')
    L.fin()
boite_col((HC, PF+15, 200), (HL, 30, 400))
L = Lot('Chambre_reas'); L.boite(XT, X1-36, PF-4, PF+210, -6, -.5, 'plaque_sol'); L.boite(XT, X1-36, PF+200, PF+215, 0, 420, ('brique', .8)); L.boite(XT-2, X1-34, PF-2, PF+210, 412, 420, ('tole', .7))
for c in (V1, V2):
    for x, r, z in ((c-85, 78, 96), (c+80, 56, 190)):
        L.boite(x-9, x+9, PF+108, PF+120, 0, z, 'fonte'); L.boite(x-30, x+30, PF+100, PF+130, 0, 10, 'fonte'); L.rev([(12, -8), (12, 8)], (x, PF+104, z), UY, 'bronze', 10)
    L.tube([(c-163, PF+92, 0), (c-163, PF+92, 100), (c-140, PF+92, 165), (c-85, PF+92, 174), (c+80, PF+92, 246), (c+125, PF+92, 225), (c+136, PF+92, 190), (c+136, PF+92, 0)], 2.6, 'acier_poli', 5)
    L.cyl((c-170, PF+150, 330), (c+170, PF+150, 330), 7, 'acier', 8); [L.boite(c+u-6, c+u+6, PF+142, PF+204, 322, 338, 'fonte') for u in (-150, 150)]; L.tube([(c-60, PF+180, 0), (c-60, PF+180, 300), (c+60, PF+180, 300), (c+60, PF+180, 412)], 11, ('laine_laitier', .5), 8)
L.fin()
for c in (V1, V2):
    for k, (x, r, z, w) in enumerate(((c-85, 78, 96, .35), (c+80, 56, 190, -.5))):
        L = Lot('Rea'); o = (x, PF+92, z); L.rev([(r-9, -7), (r+3, -7), (r-4, 0), (r+3, 7), (r-9, 7), (r-9, -7)], o, UY, 'fonte', 20, False); L.rev([(14, -10), (14, 10)], o, UY, 'laiton', 10)
        for j in range(5): t = j*2*math.pi/5; u = V3((math.cos(t), 0, math.sin(t))); L.barreau(V3(o)+u*10, V3(o)+u*(r-6), 10, 7, 'peinture_rouge', UY, False)
        anime(L.fin(), Matrix(), o, UY, 'tourne', w, nom='rea_%d_%d' % (k, c))
    lampe((c, PF+45, 300), 38, (1., .55, .22), 4, groupe='atelier')
L = Lot('Plafond'); L.boite(XT, X1-36, 628, PF, HR-10, HR-6, ('tole', .5)); [L.boite(x-6, x+6, 628, PF, HR-24, HR-10, 'fer_noir') for x in np.arange(XT+150, X1-60, 190)]; L.fin()
for y in (610, 900, 1180): poutre_treillis((XT, y, HR-66), (X1-36, y, HR-66), 40, 18)
for y in (150, 420): ferme((XT+4, y, HH-10), (X1-40, y, HH-10), 200, n=4)
for x in ((V1+V2)/2, 730.): colonne((x, 610, 0), HR-64, 12, bras=2); colonne((x, 900, 0), HR-64, 12, bras=2)
colonne((XT+24, 900, 0), HR-64, 11, bras=2); colonne((XT+24, 1180, 0), HR-64, 11, bras=2); colonne((730, 1180, 0), HR-64, 11, bras=2)
mur(pan((XT+14, 980, 0), (1, 0, 0)), 440, HR, [], INT, 28, None, chants='g', col=True, arcs=None, pas=220, detail=0)
compte('intérieur charpente')

# --- la rame en réparation sur la voie 1 (caisse arrière, levée sur ses vérins, soufflet ouvert)
RY0, RY1 = 460., 1050.; L = Lot('Rame', Matrix.Translation((V1, 0, 0)))
zc = 92.
L.boite(-105, 105, RY0, RY1, zc, zc+14, 'fer_noir'); L.couture((-105, RY0+10, zc+7), (-105, RY1-10, zc+7), 40, 2., 'laiton_mat', (-1, 0, 0), True); L.couture((105, RY0+10, zc+7), (105, RY1-10, zc+7), 40, 2., 'laiton_mat', (1, 0, 0), True)
ZV, ZH, ZT = zc+108, zc+200, zc+236                     # appui de fenêtre, linteau, naissance du toit
for s in (-1, 1):                                        # flancs : tôle rouge à nervures, baies à montants de laiton, frise crème
    x0, x1 = sorted((s*103, s*109)); L.boite(x0, x1, RY0+4, RY1-4, zc+14, ZV, 'peinture_rouge'); L.boite(x0, x1, RY0+4, RY1-4, ZH, ZT, 'peinture_creme')
    for z in (zc+30, ZV-4, ZH+4): L.boite(s*110-1.5, s*110+1.5, RY0, RY1, z-2.5, z+2.5, 'laiton_mat')
    for y in np.arange(RY0+4, RY1, 97):
        L.boite(s*109-4, s*109+4, y-5, y+5, zc+14, ZT, 'peinture_verte'); L.rivets([(s*113, y, z) for z in (zc+22, zc+60, ZV-14, ZH+18)], (s, 0, 0), 2.2, 'bronze', True)
    for y in np.arange(RY0+4, RY1-60, 97):
        q = s*105; L.boite(q-1, q+1, y+10, y+87, ZV+3, ZH-3, 'vitre_sale'); L.boite(q-3, q+3, y+47, y+50, ZV, ZH, 'laiton_mat'); L.boite(q-3, q+3, y+5, y+92, ZV+58, ZV+61, 'laiton_mat')
    L.cyl((s*116, RY0+20, zc+84), (s*116, RY1-20, zc+84), 2., 'laiton', 8)
    for y in np.arange(RY0+20, RY1, 190): L.boite(min(s*108, s*117), max(s*108, s*117), y-2, y+2, zc+81, zc+87, 'fonte')
for y, n in ((RY0, -1), (RY1, 1)):                       # les deux bouts : tablier, trois vitres, frise à girouette de destination
    L.boite(-107, 107, y-4, y+4, zc+14, ZV, 'peinture_rouge')
    for u in (-58, 58): L.boite(u-38, u+38, y+n*4-1.5, y+n*4+1.5, zc+30, zc+36, 'laiton_mat'); L.boite(u-38, u+38, y+n*4-1.5, y+n*4+1.5, ZV-18, ZV-12, 'laiton_mat'); [L.boite(u+v-3, u+v+3, y+n*4-1.5, y+n*4+1.5, zc+36, ZV-18, 'laiton_mat') for v in (-35, 35)]
    L.rivets([(u, y+n*4, zc+21) for u in np.arange(-96, 97, 24)], (0, n, 0), 2.6, 'bronze', True)
    for u in (-105, -37, 37, 105): L.boite(u-6, u+6, y-6, y+6, zc+14, ZT, 'peinture_verte')
    for u, w in ((-71, 28), (0, 31), (71, 28)):
        L.boite(u-w, u+w, y-1, y+1, ZV+6, ZH-6, 'vitre_sale')
        for z in (ZV+4, ZH-6, ZV+60): L.boite(u-w, u+w, y-4, y+4, z-2, z+2, 'laiton_mat')
        for v in (-w+2, w-2): L.boite(u+v-2, u+v+2, y-4, y+4, ZV, ZH, 'laiton_mat')
    L.boite(-107, 107, y-5, y+5, ZH, ZT, 'peinture_creme'); L.boite(-108, 108, y-7, y+7, ZV-4, ZV+3, 'laiton')
    for u in (-70, 70): L.cyl((u, y+n*3, zc+6), (u, y+n*24, zc+6), 6, 'acier', 10); L.rev([(16, 0), (16, 4), (9, 8)], (u, y+n*23, zc+6), V3((0, n, 0)), 'fonte', 14)
    L.tube([(0, y+n*3, zc+4), (0, y+n*20, zc+2), (0, y+n*26, zc-8), (0, y+n*20, zc-16), (0, y+n*12, zc-10)], 3.5, 'fer_noir', 6)
    L.boite(-80, 80, y+n*2-9, y+n*2+9, zc-24, zc-20, 'plaque_sol'); [L.boite(u-2, u+2, y-3, y+3, zc-20, zc, 'fer_noir') for u in (-70, 70)]
# toit cintré à débord, lanterneau, aérateurs et archet
us = np.linspace(-116, 116, 9); zr = ZT+26*(1-(us/116)**2)
V_ = [(u, yy, z) for yy in (RY0-12, RY1+12) for u, z in zip(us, zr)]+[(u, yy, ZT-3) for yy in (RY0-12, RY1+12) for u in (-116, 116)]
L.add('zinc', V_, [(i, i+1, i+10, i+9) for i in range(8)]+[(0, 18, 19, 8), (9, 17, 21, 20), (0, 9, 20, 18), (8, 19, 21, 17), (18, 20, 21, 19)]+[])
L.add('peinture_rouge', [(u, RY0-12.6, z) for u, z in zip(us, zr)]+[(-116, RY0-12.6, ZT-3), (116, RY0-12.6, ZT-3)], [(9, 10)+tuple(range(8, -1, -1))])
L.boite(-52, 52, RY0+70, RY1-70, ZT+22, ZT+44, 'peinture_creme'); L.boite(-62, 62, RY0+60, RY1-60, ZT+44, ZT+50, 'zinc')
for y in np.arange(RY0+90, RY1-100, 60): [L.boite(s*52-1.5, s*52+1.5, y, y+40, ZT+27, ZT+40, 'verre_ambre') for s in (-1, 1)]
for y in (RY0+30, RY1-30): L.rev([(8, 0), (8, 14), (15, 18), (4, 24)], (0, y, ZT+24), UZ, 'cuivre', 10)
# trappe de flanc ouverte sur la pince : volant de serrage et mâchoire qui descend à la fente du câble
L.boite(108, 110, RY0+205, RY0+290, zc+38, zc+96, 'trou'); L.boite(108, 124, RY0+292, RY0+298, zc+36, zc+98, 'tole_rouillee')
for k in range(2): L.rev([(17, 0), (17, 5), (5, 7)], (110, RY0+230+k*36, zc+66), UX, 'laiton' if k else 'acier', 14)
L.boite(-3, 3, RY0+235, RY0+262, 8, zc, 'acier'); L.boite(-7, 7, RY0+228, RY0+268, 4, 14, 'bronze')
# un bogie resté en place, l'autre ôté : essieux et roues
for y in (RY0+90, RY0+170):
    L.cyl((-66, y, 36), (66, y, 36), 6, 'acier', 8)
    for s in (-1, 1): L.rev([(36, -5), (36, 4), (41, 5), (41, 8)], (s*63, y, 36), V3((s, 0, 0)), 'fer_noir', 18); L.rev([(12, 8), (12, 16), (7, 18)], (s*63, y, 36), V3((s, 0, 0)), 'bronze', 10)
for s in (-1, 1): L.boite(s*78-7, s*78+7, RY0+50, RY0+215, 46, 62, 'fonte'); L.boite(s*78-10, s*78+10, RY0+100, RY0+160, 62, zc, 'fer_noir')
for y in (RY1-160, RY1-40):                             # vérins de levage
    for s in (-1, 1): x = s*122; L.boite(x-18, x+18, y-18, y+18, 0, 10, 'fonte', '-z'); L.rev([(10, 10), (10, 52), (7, 54), (7, zc-6)], (x, y, 0), UZ, 'acier_poli', 10); L.boite(x-s*22-6, x+6, y-8, y+8, zc-6, zc+2, 'fer_noir') if s > 0 else L.boite(x-6, x-s*22+6, y-8, y+8, zc-6, zc+2, 'fer_noir'); L.cyl((x, y-8, 34), (x, y-30, 34), 1.6, 'laiton', 6)
L.col(-132, 132, RY0-60, RY1+8, 0, 345); L.fin()
plaque_id((V1, RY0-8, zc+218), (0, -1, 0), [('LIGNE 7', 15), ('N° 0417', 7)], 90, 32, 'laiton_mat')
L = Lot('Lampe_rame', Matrix.Translation((V1, 0, 0))); o = (0, RY0-2.5, zc+62)
L.rev([(17, 0), (21, 6), (21, 12), (15, 14)], o, -UY, 'laiton', 18, False); L.rev([(21.6, 7), (.1, 7)], o, -UY, ('lueur', .45), 18, False); L.boite(-30, 30, RY0-22, RY0-4, zc+90, zc+94, 'fonte')
L.fin()
compte('rame')

# --- banc d'ajusteur, forge à pinces, rateliers
L = Lot('Etabli'); bx = X1-150
L.boite(bx, X1-40, 250, 620, 78, 90, 'fer_noir'); [L.boite(x, x+7, y, y+7, 0, 78, 'fonte', '-z') for x in (bx+4, X1-52) for y in (256, 606)]; L.boite(bx+8, X1-44, 262, 608, 30, 34, 'tole')
L.boite(bx-4, bx+8, 300, 346, 90, 108, 'fonte'); L.cyl((bx-20, 323, 99), (bx+4, 323, 99), 2.6, 'acier_poli', 8)
for k, y in enumerate((360, 400, 432, 500)): L.boite(bx+30, bx+66, y, y+9, 90, 93, ('acier', .4)); L.boite(bx+66, bx+78, y-5, y+14, 90, 93, 'bronze')
L.rev([(14, 0), (14, 24), (10, 28)], (bx+60, 560, 90), UZ, 'cuivre', 12); L.col(bx, X1-40, 250, 620, 0, 110); L.fin()
rayonnage(pan((X1-40, 900, 0), (-1, 0, 0)), 0, 240, 260, 4, 46, graine=5)
banc_veine(pan((XT+4, 300, 0), (1, 0, 0)), 0, 180)
for x, y, z, c in ((V1-190, 150, HH-10, 210), ((V1+V2)/2, 420, HH-10, 210), (V2+160, 420, HH-10, 210), (V1, 150, HH-10, 210), (V2, 900, HR-28, 150), (730, 610, HR-28, 150)): suspension((x, y, z), c, 80, 6.5)
ancre('poste', (V2, 560, D), (0, 1, 0), metier='visiteur de fosse'); ancre('poste', (bx-45, 323, 0), (1, 0, 0), metier='ajusteur de pinces'); ancre('poste', (V1-170, 760, 0), (1, 0, 0), metier='chaudronnier de caisse')
compte('atelier')

# ================================ 6. LA MACHINE : poulie de 4 m, train z16/z84, moteur
AX = V3((-590, 390, 385)); Wg = .24; R_ = 200.
Mz = lambda x, p: repere((x, p[1], p[2]), UX)
# poulie : jante à gorge, huit rais, moyeu
L = Lot('Poulie'); P_ = [(R_-30, -16), (R_-4, -18), (R_+4, -14), (R_+4, -9), (R_-9, -3), (R_-9, 3), (R_+4, 9), (R_+4, 14), (R_-4, 18), (R_-30, 16), (R_-30, -16)]
L.rev(P_, AX, UX, 'fonte', 48, False)
L.rev([(R_-31, -20), (R_-24, -20), (R_-24, 20), (R_-31, 20), (R_-31, -20)], AX, UX, 'peinture_rouge', 48, False)
for k in range(8):
    t = k*math.pi/4+.2; u = V3((0, math.cos(t), math.sin(t))); L.barreau(AX+u*34, AX+u*(R_-26), 22, 16, 'peinture_rouge', UX, False); L.boulon(AX+u*(R_-42)+UX*-7, -UX, 3.2, 'fer_noir'); L.boulon(AX+u*48+UX*-11, -UX, 3.2, 'laiton')
L.rev([(30, -28), (44, -22), (44, 22), (30, 28)], AX, UX, 'fonte', 20)
anime(L.fin(), Matrix(), AX, UX, 'tourne', Wg, nom='poulie')
# câble : brin montant vers le tendeur (arrière), brin qui descend sous la rue (avant)
for dy, up in ((-R_+1, False), (R_-1, True)):
    q = AX+V3((0, dy, 0))
    if up: tuyau('Cable_haut', [(AX.x, q.y, AX.z), (AX.x, q.y, 1130)], 3., 'acier', False)
    else: tuyau('Cable_bas', [(AX.x, q.y, AX.z), (AX.x, q.y, -8)], 3., 'acier', False)
L = Lot('Fosse_cable'); y = AX.y-R_+1
for s in (-1, 1): L.boite(AX.x-22, AX.x+22, y+s*16-3, y+s*16+3, 0, 5, 'fonte', '-z'); L.boite(AX.x+s*22-3, AX.x+s*22+3, y-19, y+19, 0, 5, 'fonte', '-z')
L.boite(AX.x-19, AX.x+19, y-13, y+13, -.5, .6, 'trou', '-z'); L.fin()
# paliers et arbre
L = Lot('Paliers')
L.cyl(AX+UX*-230, AX+UX*120, 13, 'acier_poli', 16)
for dx in (-222, 95):
    p = AX+UX*dx; L.rev([(17, -16), (17, 16)], p, UX, 'bronze', 16); L.boite(p.x-18, p.x+18, p.y-28, p.y+28, p.z-28, p.z+24, 'fonte'); [L.barreau((p.x, p.y+s*62, 10), (p.x, p.y+s*18, p.z-24), 12, 14, 'fonte', UX) for s in (-1, 1)]; L.barreau((p.x, p.y-44, p.z*.38), (p.x, p.y+44, p.z*.38), 8, 10, 'fonte', UX); L.boite(p.x-24, p.x+24, p.y-78, p.y+78, 0, 14, 'fonte', '-z'); L.boulon((p.x, p.y-60, 14), UZ, 4); L.boulon((p.x, p.y+60, 14), UZ, 4); L.rev([(5, 0), (5, 9), (8, 12), (2, 17)], (p.x, p.y, p.z+23), UZ, 'laiton', 10)
L.fin()
# roue 84, pignon 16, module 20 mm
F1 = Mz(AX.x-195, AX); ang = math.radians(-40)     # le X local de repere(.., UX) : voir engrener
F2, ph = engrener(F1, 2., 84, 16, ang)
w84 = Wg; w16 = -Wg*84/16
roue('Roue_84', 2., 84, 20., F1, 'laiton_mat', w84, trou=13.5, bras=6, moyeu=30, jante=16)
roue('Pignon_16', 2., 16, 22., F2@Matrix.Rotation(ph, 4, 'Z'), 'acier', w16, trou=5.5)
pc = F2.translation; cyl_y = pc.y+170
L = Lot('Moteur')                                       # moteur à deux cylindres : bâti, cylindres à calorifuge, tiges, boîte à vapeur
L.cyl((pc.x-30, pc.y, pc.z), (pc.x+60, pc.y, pc.z), 6, 'acier_poli', 10)
L.boite(pc.x-34, pc.x+34, pc.y+40, cyl_y+90, 0, 18, 'fonte', '-z'); L.boite(pc.x-26, pc.x+26, pc.y+80, cyl_y+80, 18, pc.z-26, 'fonte', '-z')
for dx in (-22, 22):
    L.cyl((pc.x+dx, cyl_y, pc.z), (pc.x+dx, cyl_y+90, pc.z), 18, ('laine_laitier', .4), 14)
    for q in (0, 22, 45, 68, 90): L.rev([(18, -3), (21, -2), (21, 2), (18, 3)], (pc.x+dx, cyl_y+q, pc.z), UY, 'laiton_mat', 14, False)
    L.cyl((pc.x+dx, cyl_y-12, pc.z), (pc.x+dx, cyl_y, pc.z), 6, 'laiton', 10); L.rev([(17, 0), (17, 6), (9, 10)], (pc.x+dx, cyl_y+90, pc.z), UY, 'fonte', 14)
L.boite(pc.x-24, pc.x+24, cyl_y+20, cyl_y+70, pc.z+14, pc.z+36, 'cuivre'); L.rivets([(pc.x+u, cyl_y+v, pc.z+36) for u in (-18, 18) for v in (26, 64)], UZ, 2., 'laiton')
L.tube(coudes([(pc.x, cyl_y+45, pc.z+36), (pc.x, cyl_y+45, 600), (pc.x, YT+57, 600), (X0-16, YT+57, 600), (X0-16, YT+57, 450), (X0-16, YT+80, 450)], 22), 9, 'cuivre', 10, bouts=True)
L.tube(coudes([(pc.x+22, cyl_y+90, pc.z-6), (pc.x+22, cyl_y+120, pc.z-6), (pc.x+22, cyl_y+120, 90), (X0+44, cyl_y+120, 90), (X0+44, 40, 90), (X0+8, 40, 90)], 18), 7.5, ('fer_noir', .4), 8, bouts=True)
L.col(pc.x-40, pc.x+40, pc.y+40, cyl_y+100, 0, pc.z+40); L.fin()
for k, dx in enumerate((-22, 22)):
    o = tour('Tige_moteur', [(3.2, 0), (3.2, 176)], repere((pc.x+dx, pc.y+14, pc.z), UY), 'acier_poli', 8); piston(o, 26, abs(w16), k*.25)
L = Lot('Manivelle_moteur'); L.rev([(22, -4), (22, 4)], (pc.x+40, pc.y, pc.z), UX, 'fonte', 16); L.boite(pc.x+34, pc.x+47, pc.y-5, pc.y+5, pc.z, pc.z+18, 'acier'); anime(L.fin(), Matrix(), (pc.x, pc.y, pc.z), UX, 'tourne', abs(w16)*(-1 if w16 < 0 else 1), nom='manivelle_moteur')
robinet((pc.x, cyl_y+45, 540), UZ, -UX, 9, 'laiton')
L = Lot('Prise_manometre'); L.cyl((pc.x, cyl_y+45, 470), (pc.x-34, cyl_y+45, 470), 3.2, 'laiton', 8); L.fin()
cadran(repere((pc.x-30, cyl_y+45, 470), (-1, 0, 0)), 13, 10, 9, 6.4, 20, animer=(.8, 2.))
# garde-corps autour des organes, côté intérieur
garde_corps([(X0+56, 80, 0), (XT-120, 80, 0), (XT-120, 330, 0)], 110, 120, genre='barreaux')
boite_col((AX.x, AX.y, 115), (110, 2*R_-40, 230)); boite_col((AX.x-195, AX.y, 115), (60, 190, 230))
# parois peintes, lampes et passerelle de graissage
for x, y in ((-700, 190), (-480, 650)): suspension((x, y, 726), 110, 150, 7)
poutre_treillis((X0+40, AX.y+225, 690), (XT-36, AX.y+225, 690), 34, 16)
poutre_treillis((X0+40, 90, 690), (XT-36, 90, 690), 34, 16)
L = Lot('Plafond_tour'); L.boite(X0+40, XT-36, 40, YT-36, 724, 730, ('tole', .6)); L.fin()
lampe((-800, 520, 300), 90, (1., .6, .28), 6, groupe='atelier')
lampe((-830, 170, 330), 120, (1., .7, .4), 5, groupe='atelier')
train_mural(pan((XT-35, 660, 0), (-1, 0, 0)), 0, 420, (18, 40, 22), (15., -40.), .3, 2., marge=14)
ancre('interaction', (X0+80, AX.y-30, 160), (-1, 0, 0), action='graisser_palier'); ancre('poste', (XT-90, 600, 0), (-1, 0, 0), metier='machiniste du treuil')
compte('machine')

# ================================ 7. MÂT TENDEUR sur la tour : chariot, poulie, contrepoids de 5,1 t
ZT0 = HT-8; ZT1 = 1672.; cx, cy = -590., AX.y+R_-1
L = Lot('Mat_tendeur')
pieds = [(cx+sx*150, cy+sy*70) for sx in (-1, 1) for sy in (-1, 1)]; haut = [(cx+sx*135, cy+sy*42) for sx in (-1, 1) for sy in (-1, 1)]
for (x, y), (u, v) in zip(pieds, haut): L.barreau((x, y, ZT0), (u, v, ZT1-20), 13, 13, 'fer_noir'); L.boite(x-20, x+20, y-20, y+20, ZT0, ZT0+9, 'fonte', '-z')
P3D = lambda i, z: V3((pieds[i][0]+(haut[i][0]-pieds[i][0])*(z-ZT0)/(ZT1-20-ZT0), pieds[i][1]+(haut[i][1]-pieds[i][1])*(z-ZT0)/(ZT1-20-ZT0), z))
for a, b in ((0, 2), (1, 3), (0, 1), (2, 3)):
    zs = [ZT0+10, ZT0+185, ZT0+350, ZT1-30]
    for z0, z1 in zip(zs, zs[1:]):
        L.barreau(P3D(a, z1), P3D(b, z1), 7, 7, 'fer_noir')
        if a in (0, 1) and b in (2, 3): L.barreau(P3D(a, z0), P3D(b, z1), 4, 4, 'fer_noir'); L.barreau(P3D(b, z0), P3D(a, z1), 4, 4, 'fer_noir')
        elif (z0 != zs[1]): L.barreau(P3D(a, z0), P3D(b, z1), 4, 4, 'fer_noir')
L.boite(cx-160, cx+160, cy-60, cy+60, ZT1-22, ZT1-6, 'fer_noir'); L.boite(cx-150, cx+150, cy-50, cy+50, ZT1-6, ZT1, 'zinc')
for s in (-1, 1): L.rivets([(cx+x, cy+s*60, ZT1-14) for x in np.arange(-140, 141, 35)], (0, s, 0), 2.6, 'laiton_mat')
# guides du chariot
for s in (-1, 1): L.boite(cx+s*92-4, cx+s*92+4, cy-6, cy+6, ZT0+200, ZT1-22, 'acier', '-z')
L.fin()
PZ = 1455.; PR_ = 105.
L = Lot('Chariot')
L.boite(cx-100, cx+100, cy+14, cy+22, PZ-18, PZ+18, 'fonte'); L.boite(cx-100, cx+100, cy-22, cy-14, PZ-18, PZ+18, 'fonte')
for s in (-1, 1):
    for z in (PZ-40, PZ+40): L.rev([(14, -8), (14, 8)], (cx+s*92, cy-12, z), UY, 'bronze', 12); L.boite(cx+s*92-8, cx+s*92+8, cy-20, cy+20, z-6, z+6, 'fonte')
    L.boite(cx+s*92-6, cx+s*92+6, cy-20, cy+20, PZ-40, PZ+40, 'fer_noir')
O = L.fin(); ch = pivot('chariot', V3((cx, cy, PZ)), None, UZ); attacher(O, ch)
L = Lot('Poulie_tendeur'); o = (cx, cy, PZ)
L.rev([(PR_-22, -11), (PR_-3, -12), (PR_+3, -8), (PR_-7, 0), (PR_+3, 8), (PR_-3, 12), (PR_-22, 11), (PR_-22, -11)], o, UY, 'fonte', 36, False)
for k in range(6): t = k*math.pi/3; u = V3((math.cos(t), 0, math.sin(t))); L.barreau(V3(o)+u*14, V3(o)+u*(PR_-18), 12, 9, 'peinture_rouge', UY, False)
L.rev([(16, -16), (24, -12), (24, 12), (16, 16)], o, UY, 'laiton_mat', 16)
L.cyl((cx, cy-26, PZ), (cx, cy+26, PZ), 6, 'acier_poli', 10)
anime(L.fin(), Matrix(), o, UY, 'tourne', Wg*R_/PR_, parent=ch, nom='poulie_tendeur')
# câble : la poulie tendeuse renvoie vers le bas par le second brin ; chaîne et gueuses par-dessus un réa de tête
tuyau('Cable_tendeur_montant', [(AX.x, cy, 1125), (cx, cy, PZ)], 3., 'acier', False)
L = Lot('Contrepoids'); gx = cx+125
L.rev([(30, -6), (33, -3), (26, 0), (33, 3), (30, 6)], (gx-30, cy, ZT1-52), UY, 'laiton', 20); L.boite(gx-36, gx-24, cy-5, cy+5, ZT1-22-18, ZT1-22, 'fonte')
L.tube([(cx+8, cy, PZ+16), (cx+8, cy, ZT1-52), (gx-60, cy, ZT1-20), (gx-30, cy, ZT1-19), (gx, cy, ZT1-52), (gx, cy, 1330)], 2., 'acier', 5)
L.fin()
L = Lot('Gueuses'); gz = 1200.
for k in range(7): L.boite(gx-30, gx+30, cy-30, cy+30, gz+k*18, gz+k*18+16, 'fonte' if k != 4 else 'tole_rouillee'); L.rivets([(gx+u, cy-30, gz+k*18+8) for u in (-20, 20)], (0, -1, 0), 2.6, 'laiton_mat', True)
L.boite(gx-4, gx+4, cy-4, cy+4, gz+126, gz+138, 'fer_noir'); O = L.fin()
pc_ = pivot('gueuses', V3((gx, cy, gz)), None, UZ); attacher(O, pc_)
tuyau('Chaine_bas', [(gx, cy, gz+136), (gx, cy, 1330)], 2., 'acier', False)
def pose(t): placer(ch, dz=7*math.sin(2*math.pi*t)); placer(pc_, dz=-7*math.sin(2*math.pi*t))
cycle('repos', 5., pose)
cadran(repere((cx-160, cy-62, 1215), (0, -1, 0)), 16, 100, 85, 52, 10)
compte('mât')

# ================================ 8. TOIT : cheminée, citerne, ventilateur, lanterneaux
haute_cheminee((730, 1860, 0), 1660, 64, 42, 200, 14, echelle_=True, graine=3, detail=0)
citerne((-460, 640, HT-8), 55, 95, 40, graine=2)
ventilateur((-780, 650, HT-8), 30, 90, (-1, 0, 0))
bouquet_cheminees((-770, 140, HT-8), (230, 150, 300), 14, graine=4, fumee=1)
reservoir((-220, 700, HR-2), 210, 52, 80, 90, graine=2)
compte('toit organes')

# ================================ 9. VAPEUR ET EAU SUR LES FAÇADES
# échappement de la tour (rue du Gel, angle avant)
echappement(TG, 340, 100, HT+90, 17, 40, graine=2)
faisceau(AG, 1100, 450, (10, 6), lyres=(-80,), volants=(300,), x=-10, graine=3)
faisceau(TG, 380, 752, (8, 5), lyres=(), volants=(-100,), x=-10, graine=4)
descente(HF, X1-HC-72, 0, HH-10, 6, graine=2); descente(TF, -250+22, 0, HT-80, 6, graine=3)
descente(AG, -600+40, 0, HR-50, 6, graine=4)
compte('conduites')

# vapeur de la rue : piquage sur la Veine, robinet, manomètre, puis le long de la façade jusqu'à la tour
L = Lot('Piquage'); px = XT+90
tuyau_ = coudes([(px, -34, -6), (px, -34, 300), (px-40, -34, 300), (px-40, -34, 486), (XT-12, -34, 486), (XT-12, 6, 486)], 14); L.tube(tuyau_, 7, ('laine_laitier', .4), 10, bouts=True)
for z in (40, 140, 240): L.rev([(8.4, -3), (9, 0), (8.4, 3)], (px, -34, z), UZ, 'laiton_mat', 12, False); L.boite(px-10, px+10, -34, 1, z+8, z+12, 'fer_noir', '+y')
for x in (px-70, px-110): L.rev([(8.4, -3), (9, 0), (8.4, 3)], (x, -34, 486), UX, 'laiton_mat', 12, False); L.boite(x-2, x+2, -34, 1, 476, 481, 'fer_noir', '+y')
L.rev([(11, 0), (11, 8), (5, 11)], (px, -34, 0), UZ, 'fonte', 12); L.fin()
robinet((px, -34, 108), UZ, -UY, 7, 'laiton'); cadran(repere((px, -47, 190), (0, -1, 0)), 9, 16, 13, 8, 16, animer=(.5, 2.)); L = Lot('Prise_cadran'); L.cyl((px, -34, 190), (px, -52, 190), 3.4, 'laiton', 8); L.fin()
vapeur((px, -44, 24), (0, -1, 0), .35, .1, .5, 'vapeur', .4); vapeur((XT-12, -34, 486), (0, -1, .3), .3, .12, .4, 'goutte', .1)

# ================================ 11. ATELIER : bobine de câble de rechange, palan sur poutre, pince de rechange au mur
def bobine(x, y, r):
    L = Lot('Bobine'); o = (x, y, r)
    for dx in (-44, 44): L.rev([(14, -4), (r, -4), (r+2, 0), (r, 4), (14, 4)], (x+dx, y, r), UX, 'tole_rouillee', 22); [L.barreau((x+dx-6, y, r), (x+dx-6, y+(r-8)*math.cos(t), r+(r-8)*math.sin(t)), 9, 5, 'fonte', UX, False) for t in np.arange(5)*1.2566]
    L.cyl((x-52, y, r), (x+52, y, r), 10, 'acier', 10)
    for k in range(9): L.rev([(r*.62-4, -4), (r*.62, -3), (r*.62+3, 0), (r*.62, 3), (r*.62-4, 4)], (x-36+k*9, y, r), UX, 'acier' if k % 3 else 'acier_poli', 22, False)
    L.tube([(x+36, y, r-r*.62), (x+60, y+30, 3), (x+40, y+80, 2), (x-30, y+90, 2), (x-60, y+50, 2), (x-20, y+40, 2)], 2.2, 'acier', 5)
    for s in (-1, 1): L.boite(x+s*56-6, x+s*56+6, y-40, y+40, 0, 8, 'fonte', '-z'); L.boite(x+s*56-4, x+s*56+4, y-8, y+8, 8, r+4, 'fonte')
    L.col(x-64, x+64, y-r, y+r, 0, 2*r); L.fin()
bobine(750, 710, 55)
L = Lot('Pinces'); px_ = X1-37
for k, y in enumerate((700, 760, 830)):
    L.boite(px_-3, px_+1, y-30, y+30, 196, 204, 'fer_noir'); L.boite(px_-7, px_-3, y-4, y+4, 130, 204, 'acier' if k != 1 else 'tole_rouillee'); L.boite(px_-9, px_-4, y-13, y+13, 112, 134, 'bronze'); L.barreau((px_-6, y, 204), (px_-6, y+18, 236), 5, 5, 'fer_noir', UX); L.rev([(4, 0), (4, 6)], (px_-6, y+18, 236), -UX, 'laiton', 8)
L.fin()
L = Lot('Poutre_palan'); PY0, PY1 = 640., 1190.
L.boite(V2-5, V2+5, PY0, PY1, 440, 470, 'fer_noir'); L.boite(V2-14, V2+14, PY0, PY1, 468, 474, 'fer_noir'); L.boite(V2-14, V2+14, PY0, PY1, 436, 442, 'fer_noir')
for y in (PY0+10, PY1-10): L.boite(V2-6, V2+6, y-6, y+6, 474, HR-24, 'fer_noir')
L.fin()
L = Lot('Chariot_palan'); y = 820.
for s in (-1, 1): [L.rev([(8, -3), (8, 3)], (V2+s*12, y+d, 450), UX*s, 'fonte', 12) for d in (-18, 18)]; L.boite(V2+s*14-2, V2+s*14+2, y-26, y+26, 420, 456, 'peinture_rouge')
L.boite(V2-16, V2+16, y-10, y+10, 414, 424, 'fer_noir'); L.cyl((V2, y, 414), (V2, y, 300), 1.6, 'acier', 6); L.rev([(10, -6), (11, 0), (10, 6)], (V2, y, 296), UX, 'laiton_mat', 14); L.tube([(V2, y, 288), (V2, y, 274), (V2+6, y, 266), (V2, y, 258), (V2-6, y, 266)], 2.4, 'fer_noir', 6)
L.cyl((V2-40, y, 258), (V2+40, y, 258), 4, 'acier', 8); [L.rev([(30, -4), (30, 4), (10, 5)], (V2+s*36, y, 258), UX*s, 'fer_noir', 16) for s in (-1, 1)]
anime(L.fin(), Matrix(), (V2, y, 450), UY, 'glisse', 1/34, 150, nom='palan')

# parois intérieures : soubassement peint, conduites d'atelier, tableau des rampes, râtelier de rechange
L = Lot('Parois_int')
for x0, x1 in ((XT+20, V1-172), (V1+172, V2-172), (V2+172, X1-40)):
    L.boite(x0, x1, PF-4, PF+1, 0, 118, 'peinture_verte', '+y'); L.boite(x0, x1, PF-6, PF+1, 118, 126, 'laiton_mat', '+y'); [L.boite(u-2, u+2, PF-7, PF+1, 0, 118, 'fer_noir', '+y') for u in np.arange(x0+30, x1, 76)]
L.boite(XT, XT+19, 770, PF-10, 0, 118, 'peinture_verte', '-x'); L.boite(XT, XT+21, 770, PF-10, 118, 126, 'laiton_mat', '-x')
L.tube(coudes([(XT+24, PF-12, 480), (X1-44, PF-12, 480), (X1-44, 640, 480)], 20), 9, ('laine_laitier', .5), 10, bouts=True); L.tube(coudes([(XT+24, PF-12, 450), (X1-58, PF-12, 450), (X1-58, 640, 450)], 16), 5, 'cuivre', 8, bouts=True)
for x in np.arange(XT+120, X1-80, 150): L.boite(x-3, x+3, PF-16, PF+1, 440, 492, 'fer_noir', '+y')
for x, w_ in (((V1+V2)/2, 150), (680, 150)):                 # tableau des rampes : cadre, trois pistes et jetons de laiton
    L.boite(x-w_/2, x+w_/2, PF-8, PF+1, 200, 340, 'ardoise' if 'ardoise' in NOMS_MATIERES else 'fer_noir', '+y'); [L.boite(x-w_/2-6+k*(w_+12), x-w_/2+k*(w_+12), PF-11, PF+1, 194, 346, 'laiton_mat', '+y') for k in (0, 1)]
    for z in (232, 270, 308): L.boite(x-w_/2+10, x+w_/2-10, PF-11, PF-8, z-1.4, z+1.4, 'laiton', '+y'); [L.rev([(6, 0), (6, 4), (3, 6)], (x+u, PF-9, z), -UY, 'laiton' if u < 10 else 'peinture_rouge', 10) for u in (-w_*.3+(z-232)*.6, w_*.16)]
L.fin()
ancre('interaction', ((V1+V2)/2, PF-12, 250), (0, -1, 0), action='lire_tableau_des_rampes'); ancre('assise', (XT+30, 270, 50), (1, 0, 0))

# ================================ 9 bis. LES DEUX GRANDS MURS DE LA HALLE
EX = X1-36
L = Lot('Mur_est')
L.boite(EX-3, EX+1, 20, PF-4, 0, 118, 'peinture_verte', '+x'); L.boite(EX-5, EX+1, 20, PF-4, 118, 126, 'laiton_mat', '+x')
for y in (190, 690, 1150): L.boite(EX-20, EX+1, y-26, y+26, 0, HR-12, BR, '+x'); L.boite(EX-24, EX+1, y-30, y+30, 0, 30, 'pierre', '+x'); L.boite(EX-24, EX+1, y-32, y+32, 455, 472, 'pierre', '+x'); L.boite(EX-23, EX+1, y-28, y+28, 126, 134, 'fer_noir', '+x')
for y in (690, 1150): boite_col((EX-10, y, 100), (20, 52, 200))
# tableau d'outils au-dessus de l'établi : pinces, clés et calibres à leur silhouette
L.boite(EX-7, EX+1, 262, 612, 140, 300, 'peinture_noire', '+x'); [L.boite(EX-9, EX+1, 258, 616, z, z+7, 'laiton_mat', '+x') for z in (136, 298)]
for k, y in enumerate(np.arange(290, 600, 44)):
    x = EX-12; L.cyl((EX-7, y, 280), (x, y, 280), 2.6, 'laiton', 6); h = (92, 112, 76)[k % 3]; m = 'tole_rouillee' if k == 4 else 'acier'
    L.barreau((x, y, 278), (x, y-9, 278-h), 6, 5, m, UX, False); L.barreau((x, y, 278), (x, y+9, 278-h), 6, 5, m, UX, False); L.rev([(7, -3), (7, 3)], (x, y, 248), UX, 'bronze', 10); L.rev([(10, -2.5), (13, 0), (10, 2.5)], (x, y, 270-h), UX, 'fonte', 10) if k % 2 == 0 else None
# essieux de rechange sur corbeaux, au-dessus du rayonnage
for k, y in enumerate((790, 915, 1070)):
    z = 350; L.boite(EX-44, EX+1, y-7, y+7, z-5, z+5, 'fer_noir', '+x'); L.barreau((EX, y, z-60), (EX-34, y, z-4), 7, 7, 'fer_noir', UY, False)
    L.rev([(58, -7), (58, 4), (66, 5), (66, 8), (48, 9), (48, -7), (58, -7)], (EX-34, y, z), -UX, 'tole_rouillee' if k == 1 else 'fonte', 16, False); L.rev([(15, -12), (15, 14), (8, 18)], (EX-34, y, z), -UX, 'bronze', 10)
    for j in range(5): t = j*2*math.pi/5+k*.4; u = V3((0, math.cos(t), math.sin(t))); L.barreau(V3((EX-34, y, z))+u*12, V3((EX-34, y, z))+u*50, 9, 6, 'fer_noir', UX, False)
# câble en couronne à son crochet, paliers de l'arbre, meule de l'établi
for k in range(3): L.tube([(EX-10-k*4.5, 110+(48-k*2)*math.cos(t), 230+(48-k*2)*math.sin(t)) for t in np.arange(10)*np.pi/5], 2.6, 'acier', 4, True)
L.boite(EX-22, EX+1, 104, 116, 276, 286, 'fer_noir', '+x')
for y in (90, 330, 560, 760, 1010): L.boite(EX-34, EX+1, y-5, y+5, 418, 424, 'fonte', '+x'); L.rev([(10, -7), (10, 7)], (EX-34, y, 410), UY, 'bronze', 10); L.barreau((EX, y, 380), (EX-30, y, 416), 6, 6, 'fonte', UY, False)
L.boite(EX-44, EX-24, 424, 432, 90, 128, 'fonte'); L.boite(EX-44, EX-24, 468, 476, 90, 128, 'fonte'); L.cyl((EX-34, 420, 126), (EX-34, 482, 126), 3, 'acier', 8)
for x in (EX-34-13, EX-34+13): L.boite(x-1.2, x+1.2, 444, 456, 126, 410, 'toile')
L.fin()
L = Lot('Arbre_atelier'); L.cyl((EX-34, 70, 410), (EX-34, 1040, 410), 4.5, 'acier_poli', 8)
for y, r in ((250, 26), (450, 34), (640, 22), (860, 30)):
    L.rev([(r-4, -9), (r, -9), (r+1.5, 0), (r, 9), (r-4, 9), (r-4, -9)], (EX-34, y, 410), UY, 'fonte', 16, False)
    for j in range(4): t = j*math.pi/2; u = V3((math.cos(t), 0, math.sin(t))); L.barreau(V3((EX-34, y, 410)), V3((EX-34, y, 410))+u*(r-3), 6, 5, 'peinture_rouge', UY, False)
anime(L.fin(), Matrix(), (EX-34, 450, 410), UY, 'tourne', .7, nom='arbre_atelier')
M = Lot('Meule'); M.rev([(20, -7), (22, -5), (22, 5), (20, 7)], (EX-34, 450, 126), UY, 'pierre', 18); M.rev([(9, -10), (9, -8)], (EX-34, 450, 126), UY, 'laiton', 8); M.boite(EX-36, EX-32, 448, 452, 140, 147, 'laiton'); anime(M.fin(), Matrix(), (EX-34, 450, 126), UY, 'tourne', 1.1, nom='meule')
# mur de la tour, côté halle : soubassement, rack de mâchoires, ardoise des rames, galets de rechange
L = Lot('Mur_tour')
for y0, y1 in ((34, 455), (668, 752)): L.boite(XT-1, XT+4, y0, y1, 0, 118, 'peinture_verte', '-x'); L.boite(XT-1, XT+6, y0, y1, 118, 126, 'laiton_mat', '-x')
L.boite(XT-1, XT+6, 40, 190, 262, 274, 'fer_noir', '-x')
for k, y in enumerate((58, 86, 114, 142, 170)): L.boite(XT+4, XT+8, y-3, y+3, 168, 262, 'acier' if k != 2 else 'tole_rouillee'); L.boite(XT+3, XT+13, y-10, y+10, 146, 170, 'bronze'); L.rev([(4, 0), (4, 4)], (XT+8, y, 268), UX, 'laiton', 8)
L.boite(XT-1, XT+5, 228, 440, 160, 300, 'peinture_noire', '-x'); [L.boite(XT-1, XT+8, 222, 446, z, z+8, 'laiton_mat', '-x') for z in (154, 298)]; [L.boite(XT-1, XT+8, y-4, y+4, 162, 298, 'laiton_mat', '-x') for y in (226, 442)]
for k, z in enumerate((184, 214, 244, 274)):
    L.boite(XT+5, XT+7, 242, 428, z-1.2, z+1.2, 'laiton'); [L.boite(XT+5, XT+9, y, y+16, z-9, z+9, ('email_blanc', 'peinture_rouge', 'fer_blanc')[(j+k) % 3]) for j, y in enumerate((250+(k*47) % 60, 350+(k*29) % 50))]
for k, (y, r) in enumerate(((100, 46), (240, 34), (362, 52), (500, 30), (700, 40))):
    z = 385+(k % 2)*26; o = (XT+16, y, z); L.cyl((XT, y, z), (XT+20, y, z), 5, 'fer_noir', 8); L.rev([(r-10, -6), (r, -6), (r-5, 0), (r, 6), (r-10, 6), (r-10, -6)], o, UX, 'fonte' if k != 3 else 'tole_rouillee', 18, False); L.rev([(9, -8), (9, 8)], o, UX, 'bronze', 8)
    for j in range(4): t = j*math.pi/2+k; u = V3((0, math.cos(t), math.sin(t))); L.barreau(V3(o)+u*7, V3(o)+u*(r-9), 7, 5, 'peinture_rouge', UX, False)
L.tube(coudes([(XT+12, 6, 330), (XT+12, 462, 330), (XT+12, 462, 470), (XT+12, 752, 470)], 16), 6, 'cuivre', 8, bouts=True)
for y in (60, 200, 330, 440, 540, 660): z = 330 if y < 462 else 470; L.boite(XT-1, XT+14, y-3, y+3, z-9, z-5, 'fer_noir', '-x')
L.fin()
compte('grands murs')

# ================================ 9 ter. POTENCE À TOURETS sur le toit bas : la réserve de câble, visible de toute la rue
L = Lot('Potence'); gx, gy = 620., 690.
for s in (-1, 1): L.barreau((gx+s*70, gy, HR-4), (gx+s*14, gy, 1262), 14, 14, 'fer_noir', UY, False); L.boite(gx+s*70-18, gx+s*70+18, gy-18, gy+18, HR-4, HR+8, 'fonte')
for z0, z1 in ((HR+20, 780), (780, 950), (950, 1110)):
    w = lambda z: 70-56*(z-HR)/(1262-HR); L.barreau((gx-w(z0), gy, z0), (gx+w(z1), gy, z1), 6, 6, 'fer_noir', UY, False); L.barreau((gx+w(z0), gy, z0), (gx-w(z1), gy, z1), 6, 6, 'fer_noir', UY, False); L.barreau((gx-w(z1), gy, z1), (gx+w(z1), gy, z1), 8, 8, 'fer_noir', UY, False)
L.boite(gx-18, gx+18, 250, gy+70, 1250, 1278, 'peinture_rouge'); L.couture((gx-18, 260, 1264), (gx-18, gy+60, 1264), 24, 2.6, 'laiton_mat', (-1, 0, 0), True)
L.barreau((gx, gy, 1030), (gx, 390, 1250), 11, 11, 'fer_noir', UX, False); L.barreau((gx, gy, 1390), (gx, 285, 1278), 4, 4, 'acier', UX, False); L.barreau((gx, gy, 1390), (gx, gy+66, 1278), 4, 4, 'acier', UX, False); L.barreau((gx, gy, 1262), (gx, gy, 1394), 12, 12, 'fer_noir', UX, False)
L.boite(gx-34, gx+34, gy+48, gy+92, 1196, 1250, 'fonte'); L.rivets([(gx+u, gy+92, 1222) for u in (-20, 0, 20)], (0, 1, 0), 3, 'laiton_mat', True)
L.rev([(30, -8), (24, 0), (30, 8)], (gx, 285, 1236), UX, 'laiton', 16); [L.boite(gx+s*12-2, gx+s*12+2, 272, 298, 1230, 1252, 'fer_noir') for s in (-1, 1)]
# le touret suspendu : deux joues de tôle à rais, spires de câble, élingue en V
TZ = 1010.; o = (gx, 285, TZ)
for s in (-1, 1):
    q = (gx+s*52, 285, TZ); L.rev([(84, -5), (100, -5), (100, 5), (84, 5), (84, -5)], q, UX, 'tole_rouillee', 18, False); L.rev([(18, -8), (18, 8)], q, UX, 'bronze', 12)
    for j in range(6): t = j*math.pi/3+.3; u = V3((0, math.cos(t), math.sin(t))); L.barreau(V3(q)+u*14, V3(q)+u*88, 17, 7, 'peinture_rouge', UX, False)
L.cyl((gx-72, 285, TZ), (gx+72, 285, TZ), 8, 'acier', 10); L.cyl((gx-47, 285, TZ), (gx+47, 285, TZ), 52, 'fer_noir', 18)
for k in range(8): L.rev([(56, -5.5), (66, 0), (56, 5.5)], (gx-42+k*12, 285, TZ), UX, 'acier' if k % 4 else 'acier_poli', 16, False)
L.tube([(gx-70, 285, TZ), (gx, 285, 1170), (gx+70, 285, TZ)], 2.6, 'acier', 5); L.tube([(gx, 285, 1170), (gx, 285, 1206)], 3., 'acier', 5); L.tube([(gx, 315, 1236), (gx, 660, 1244), (gx, gy, 660)], 2.2, 'acier', 5)
L.cyl((gx-40, gy-16, 640), (gx+40, gy-16, 640), 24, 'fonte', 14); [L.boite(gx+s*44-4, gx+s*44+4, gy-28, gy-2, HR-4, 660, 'fer_noir') for s in (-1, 1)]
L.fin()
garde_corps([(X0+22, 22, HT-2), (XT-22, 22, HT-2), (XT-22, YT-22, HT-2), (X0+22, YT-22, HT-2)], 78, 150, ferme=True, col=False)
# seuil de raccord au bout des voies : plaque de fonte striée et boîte d'aiguille à levier
L = Lot('Seuil')
for c in (V1, V2):
    L.boite(c-92, c+92, -92, -76, -3, 2.2, 'fonte', '-z'); L.rivets([(c+u, -84, 2.2) for u in (-80, -40, 40, 80)], (0, 0, 1), 2.6, 'laiton_mat', True)
L.boite(V1+92, V1+132, -88, -58, -2, 16, 'fonte', '-z'); L.cyl((V1+112, -73, 14), (V1+126, -73, 84), 3, 'fer_noir', 8); L.rev([(4, 0), (8, 4), (4, 12)], (V1+125.6, -73, 82), V3((.2, 0, 1)), 'laiton', 10); L.rev([(13, -4), (13, 4)], (V1+104, -73, 28), UX, 'peinture_rouge', 12)
L.fin()
compte('potence')

# ================================ 12. USURE : reprises de brique, plaques boulonnées, cendre sur les corniches et toits
rapiecage(TF, -190, 620, 70, 55, 'refractaire', graine=3); rapiecage(TB, 120, 250, 55, 70, 'tole_rouillee', graine=4); rapiecage(HF, X1-90-HC, 250, 55, 80, 'tole_rouillee', graine=6); rapiecage(AG, -270, 330, 90, 60, 'refractaire', graine=7); rapiecage(ARB, -515, 350, 70, 90, 'tole_rouillee', graine=8)
depot(X0+10, XT-10, -30, 20, HT+1, 6, 'cendre', 1); depot(XT+10, X1-60, 628, 700, HR-1, 7, 'cendre', 2); depot(X0+20, XT-20, YT-70, YT-10, HT-7, 8, 'cendre', 3); depot(V1-60, V1+60, -74, -10, .6, 2.2, 'cendre', 4)
compte('atelier 2')

# ================================ 10. CE QU'ON TOUCHE À HAUTEUR D'YEUX
affiche(HF, XT+36-HC+62, 150, 'tram_arret', 34)
affiche(HF, (V1+V2)/2-HC, 185, 'tram_ligne7_horaire', 50, y=-22)
affiche(TF, 40, 135, 'tarif_tram', 46, y=-16)
affiche(TF, -105, 640, 'cons_tram_cheminee', 110, y=-6)
compteur(TF, -215, 130, .55, graine=3)
boite_livrets(HF, 690-HC+18, 122)
applique(TF, 40, 320, 'gaz', 90, 8); applique(HF, XT+40-HC, 340, 'col', 90, 8); applique(dec(HF, y=-15), 672-HC, 285, 'hublot', 80, 7); applique(TG, -345, 270, 'gaz', 70, 7)
applique(AG, 278, 300, 'gaz', 70, 7)
bouche_purge(TG, 150, 22)
chasse_roue((V1-210, -20, 0)); chasse_roue((V1+210, -20, 0)); chasse_roue((V2+210, -20, 0)); chasse_roue((V2-210, -20, 0))
train_mural(TF, 150, 440, (16, 44, 20), (35., -30.), .35, 2., marge=14)
L = Lot('Levier_timbre', HF)                             # le timbre de sortie : marteau, levier à main en laiton
x = 610-HC
L.boite(x-9, x+9, -16, 1, 0, 8, 'fonte', '-z'); L.cyl((x, -8, 8), (x, -8, 100), 3, 'fer_noir', 8); L.barreau((x, -8, 98), (x+26, -26, 128), 3.4, 3.4, 'acier'); L.rev([(4, 0), (5, 6), (4, 12)], (x+26, -26, 126), V3((.6, -.4, .7)), 'laiton', 8)
L.rev([(17, 0), (19, 6), (15, 18), (5, 24)], (x, -17, 215), -UY, 'bronze', 16); L.boite(x-4, x+4, -18, 1, 232, 245, 'fonte'); L.tube([(x+2, -10, 100), (x+2, -10, 190), (x+16, -26, 215)], 1.2, 'acier', 5)
L.fin(); ancre('interaction', HF@V3((x+26, -30, 128)), (0, -1, 0), action='sonner_depart')
ancre('chemin', (V1, -60, 0), id='a', liens='b'); ancre('chemin', (V1-150, 220, 0), id='b', liens='a,c,d'); ancre('chemin', (XT-90, 560, 0), id='c', liens='b'); ancre('chemin', ((V1+V2)/2, 300, 0), id='d', liens='b,e'); ancre('chemin', ((V1+V2)/2, 900, 0), id='e', liens='d,f'); ancre('chemin', (680, 900, 0), id='f', liens='e')
ancre('accroche', (XT+40, -24, 420), (0, -1, 0), sorte='lanterne')
compte('détails')
exporter(dict(titre='Dépôt des tramways à câble', resume='Tour de renvoi à poulie de 4 m, halle à deux portes P5, mât tendeur à contrepoids et sheds d\'atelier', fiche='docs/ville/transports/tramways-a-cable.md'), taille=(1720, 1980, 1680), tolerer=('Fenetre_trou', 'Fenetre_lueur', 'Fenetre_toile', 'Fenetre_laine_laitier', 'Graduation'))
