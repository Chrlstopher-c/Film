"""Viaduc du rail aérien, arche de la rue des Chandeliers. Ferme la rue aux deux bouts. Origine : centre de l'emprise, au sol, passage selon Y, façade sur rue vers -Y.
15 m x 7 m x 16 m, ouverture 9,6 m, clef à 8 m. Pile ouest : tour du signaleur (porte, train d'engrenages du sémaphore, contrepoids, cabine en encorbellement). Pile est : échoppe d'huile recueillie
(les gouttes des éclisses descendent par une gouttière de fer-blanc jusqu'à la burette), retrait en terrasse, citerne. Entre les deux : voûte de brique cerclée de fer, tympans ajourés, caisson riveté, deux voies."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from archi import *; from machines import *; from export import exporter
demarrer('viaduc_arche', 'structure')
W = 750; Q = 350; O = 480; ZN = 320; RI, RE = 480., 545.; ZD = 1000          # demi-largeur, demi-profondeur, demi-ouverture, naissance, intrados, extrados, dessous du tablier
I4 = Matrix()

def arc(r, t, y): return (r*math.cos(t), y, ZN+r*math.sin(t))

# ================= 1. sous l'arche : le sol est celui de la rue (sol_tram) ; seulement les flaques sous les gouttes
S = Lot('Flaque')
for x, y, a, b in ((-410, -90, 38, 62), (430, 130, 30, 46), (-385, 200, 20, 28), (400, -240, 26, 20)):
    S.add('vitre_sale', [(x+a*math.cos(t)*(1+.18*math.sin(3*t+x)), y+b*math.sin(t), 1.0) for t in np.linspace(0, 2*math.pi, 14, False)], [tuple(range(14))])
S.fin()

# ================= 2. voûte : intrados de brique, extrados, voussoirs des deux têtes, cercles de fer
n = 24; T = np.linspace(0, math.pi, n+1)
V = Lot('Voute')
for k in range(n):
    a, b = T[k], T[k+1]
    V.add(('brique', .55), [arc(RI, a, -Q+4), arc(RI, a, Q-4), arc(RI, b, Q-4), arc(RI, b, -Q+4)], [(0,1,2,3)])
    V.add('brique', [arc(RE, a, -Q+4), arc(RE, b, -Q+4), arc(RE, b, Q-4), arc(RE, a, Q-4)], [(0,1,2,3)])
V.fin()
def voussoir(L, a, b, r0, r1, y0, y1, mat):
    P = [arc(r0, a, y0), arc(r1, a, y0), arc(r1, b, y0), arc(r0, b, y0), arc(r0, a, y1), arc(r1, a, y1), arc(r1, b, y1), arc(r0, b, y1)]
    L.add(mat, P, [(0,1,2,3), (4,7,6,5), (0,4,5,1), (1,5,6,2), (2,6,7,3), (3,7,4,0)])
V = Lot('Voussoirs'); g = np.random.default_rng(7); nv = 34
for s in (-1, 1):
    y0, y1 = sorted((s*(Q+5), s*(Q-22)))
    for k in range(nv):
        a, b = math.pi*k/nv+.004, math.pi*(k+1)/nv-.004; m = 'refractaire' if k % 2 == 0 else 'brique'
        if k == nv//2 or k == nv//2-1: continue
        voussoir(V, a, b, RI-1.5, RI+44+g.uniform(-1, 1), y0, y1, m if (s, k) != (-1, 9) else 'pierre')
        voussoir(V, a, b, RI+45, RE+3, y0+1.5, y1-1.5, 'brique' if k % 2 == 0 else 'refractaire')
    voussoir(V, math.pi*(nv//2-1)/nv, math.pi*(nv//2+1)/nv, RI-12, RE+20, y0-3 if s < 0 else y0, y1+3 if s > 0 else y1, 'pierre')
V.fin()
# cercles de fer qui frettent la voûte : trois fers plats sous l'intrados, boulonnés
V = Lot('Cercles')
for y in (-215, 10, 228):
    for k in range(n):
        V.barreau(arc(RI-3, T[k]-.004, y), arc(RI-3, T[k+1]+.004, y), 17, 6.5, 'fer_noir', UY, False) if False else voussoir(V, T[k], T[k+1], RI-7, RI+1, y-9, y+9, 'fer_noir')
        k % 4 == 1 and V.boulon(arc(RI-7, (T[k]+T[k+1])/2, y), tuple(-V3((math.cos((T[k]+T[k+1])/2), 0, math.sin((T[k]+T[k+1])/2)))), 2.6, 'acier')
    for s in (-1, 1): V.boite(*sorted((s*(O-12), s*(O+1))), y-16, y+16, ZN-44, ZN+6, 'fonte')   # sabots de retombée
V.fin()
# tirants à 6,2 m, avec ridoirs : ils tiennent les reins de la voûte
V = Lot('Tirants'); zt = 620; xt = math.sqrt(RI**2-(zt-ZN)**2)
for y in (-215, 228):
    V.cyl((-xt-2, y, zt), (xt+2, y, zt), 3, 'fer_noir', 8)
    for s in (-1, 1): V.cyl((s*(xt-22), y, zt), (s*(xt+2), y, zt), 6, 'fonte', 8); V.cyl((s*70, y, zt), (s*112, y, zt), 5.2, 'acier', 6)
    V.cyl((0, y, zt), (0, y, ZN+RI-4), 2, 'fer_noir', 6)
V.fin()

# ================= 3. tympans ajourés : montants de fonte, petits arcs, croix ; sommier sous le caisson
def ext(x): return ZN+math.sqrt(max(RE**2-x*x, 0))
for s, y in ((-1, -Q+14), (1, Q-14)):
    V = Lot('Tympan')
    X = [-482, -385, -270, -140, 0, 150, 285, 395, 482]
    for x in X:
        z0 = ext(x)-6
        if ZD-24-z0 < 12: continue
        V.boite(x-7, x+7, y-8, y+8, z0, ZD-18, 'fonte'); V.boite(x-13, x+13, y-11, y+11, z0-2, z0+12, 'fonte'); V.boite(x-13, x+13, y-11, y+11, ZD-34, ZD-20, 'fonte')
        if ZD-z0 > 90: V.rivets([(x, y+s*8.4, z0+22), (x, y+s*8.4, ZD-48)], (0, s, 0), 3, 'fer_noir', True)
    for a, b in zip(X, X[1:]):
        xm, w = (a+b)/2, (b-a)/2-7; zk = ZD-24; hb = min(w, zk-max(ext(a), ext(b))-4, 90)
        if hb > 18:
            P = [(xm+w*math.cos(t), y, zk-hb+hb*math.sin(t)) for t in np.linspace(0, math.pi, 9)]
            V.tube(P, 4.2, 'fer_noir', 5)
        lo = max(ext(a), ext(b))+8; hi = zk-hb-8
        if hi-lo > 60: V.barreau((a, y, lo), (b, y, hi), 8, 3, 'fer_noir', UY); V.barreau((a, y+s*3, hi), (b, y+s*3, lo), 8, 3, 'fer_noir', UY); V.rivets([((a+b)/2, y+s*4.8, (lo+hi)/2)], (0, s, 0), 3.4)
    V.boite(-484, 484, y-10, y+10, ZD-22, ZD+2, 'fer_noir')
    V.fin()

# ================= 4. tablier : deux poutres-caissons rivetées, raidisseurs, platelage, deux voies, appuis à rouleaux
for s in (-1, 1):
    y = s*(Q-12); V = Lot('Caisson')
    V.boite(-W, W, y-6, y+6, ZD+8, ZD+112, 'tole')
    for z in (ZD+4, ZD+108): V.boite(-W, W, y-13, y+13, z, z+9, 'fer_noir')
    for x in range(-700, 701, 100):
        V.boite(x-3, x+3, *sorted((y+s*4, y+s*11)), ZD+10, ZD+110, 'fer_noir'); V.rivets([(x, y+s*11.0, z) for z in range(ZD+26, ZD+105, 38)], (0, s, 0), 2.4, 'bronze' if x in (-200, 300) else 'fer_noir', True)
    V.couture((-W+10, y+s*13.5, ZD+9), (W-10, y+s*13.5, ZD+9), 44, 1.8, 'fer_noir', (0, s, 0), True)
    for x, m, z, l, h in ((-330, 'tole_rouillee', 30, 72, 52), (265, 'zinc', 48, 60, 40), (452, 'tole_rouillee', 16, 40, 76)):    # rustines boulonnées
        V.boite(x, x+l, *sorted((y+s*5.5, y+s*8)), ZD+z, ZD+z+h, m)
        for a in (5, l-5):
            for b in (5, h-5): V.boulon((x+a, y+s*8, ZD+z+b), (0, s, 0), 2.2)
    V.fin()
V = Lot('Platelage')
for i, x in enumerate(range(-W, W, 150)): V.boite(x+.6, x+149.4, -Q+4, Q-4, ZD+104+(i % 2)*.6, ZD+112+(i % 2)*.6, 'plaque_sol')
for x in range(-700, 701, 140): V.boite(x-8, x+8, -Q+14, Q-14, ZD+78, ZD+104, 'fer_noir')   # entretoises vues de dessous
V.fin()
V = Lot('Voies')
for yc in (-55, 190):
    for x in range(-728, 740, 91): V.boite(x-9, x+9, yc-78, yc+78, ZD+112, ZD+122, 'fer_noir', '-z')
    for yr in (yc-50, yc+50):
        for a, b in ((-W, -252), (-250.5, 248), (249.5, W)):                        # joints ouverts : le double choc
            V.boite(a, b, yr-6, yr+6, ZD+121, ZD+123.5, 'acier'); V.boite(a, b, yr-1.6, yr+1.6, ZD+123, ZD+131, 'fer_noir'); V.boite(a, b, yr-3.4, yr+3.4, ZD+130, ZD+134, 'acier_poli')
        for x in (-251, 249):
            V.boite(x-24, x+24, yr-4.2, yr+4.2, ZD+122.5, ZD+130, 'tole_rouillee')
            for d in (-15, -6, 6, 15): V.boulon((x+d, yr-4.2, ZD+126), (0,-1,0), 1.3)
V.fin()
V = Lot('Appuis')
for x in (-500, 500):
    for y in (-Q+12, Q-12):
        V.boite(x-34, x+34, y-20, y+20, ZD-26, ZD-12, 'fonte'); V.boite(x-34, x+34, y-20, y+20, ZD-1, ZD+10, 'fonte')
        for d in (-20, 0, 20): V.cyl((x+d, y-21, ZD-6.5), (x+d, y+21, ZD-6.5), 6.5, 'acier', 10)
V.fin()

# ================= 5. pile ouest : tour du signaleur
FA = pan((-615, -Q, 0))
bp = baie_porte(52, 'P3', 'arc'); w1 = baie(-70, 120, 72, 118, 'arc'); w2 = baie(-52, 372, 80, 132, 'cintre'); w3 = baie(58, 392, 66, 104, 'arc'); w4 = baie(62, 790, 76, 76, 'rond'); w5 = baie(-60, 772, 62, 112, 'cintre')
bA = [bp, w1, w2, w3, w4, w5]
mur(FA, 270, ZD-20, bA, ep=36, col=False, suie=.35, chants='')
porte(FA, bp, 'fermee', 'peinture_verte', matricule='4-1707', graine=4, detail=1)
fenetre(FA, w1, (2, 3), allumee=1, graine=2); fenetre(FA, w2, (3, 4), graine=5, allumee=1); fenetre(FA, w3, (2, 3), graine=9, allumee=0, usure=.5); oeil_de_boeuf(FA, w4, 3, 1); fenetre(FA, w5, (2, 4), graine=11, allumee=.2)
soubassement(FA, 270, 80, 7, baies=bA, onglets='gd', detail=2)
for x in (-122, 122): pilastre(FA, x, 80, ZD-70, 26, 12)
bandeau(FA, 270, 300, baies=bA, onglets='gd', genre='dents'); corniche(FA, 270, ZD-62, 22, 40, 'brique', onglets='gd', pas=60)
# côté passage (x = -480) : haute fenêtre sur l'intérieur, niche, coffrets ; côté mitoyen (x = -750)
FAi = pan((-O, 0, 0), (1, 0, 0)); a1 = baie(-140, 115, 80, 125, 'arc'); a2 = baie(150, 148, 54, 84, 'cintre'); a3 = baie(0, 720, 70, 110, 'cintre')
mur(FAi, 2*Q-60, ZD-20, [a1, a2, a3], ep=36, col=False, suie=.6, chants='')
fenetre(FAi, a1, (3, 4), graine=15, allumee=1, usure=.3); fenetre_muree(FAi, a2, graine=2); fenetre(FAi, a3, (2, 3), graine=16, allumee=.3)
soubassement(FAi, 2*Q-60, 62, 6, baies=[a1], detail=2)
rapiecage(FAi, 6, 120, 80, 66, 'zinc', 12); affiche(FAi, 250, 140, 'aff_quarante', 80, graine=2); rapiecage(FAi, -262, 130, 74, 92, 'tole_rouillee', 4); rapiecage(FAi, 88, 62, 60, 40, 'refractaire', 8)
applique(FAi, -262, 268, 'abat', 60, 7, graine=2)
FAo = pan((-W, 0, 0), (-1, 0, 0)); o1 = baie(90, 420, 72, 112, 'arc'); o2 = baie(-120, 660, 72, 112, 'arc')
mur(FAo, 2*Q-60, ZD-20, [o1, o2], ep=36, col=False, suie=.3, chants=''); fenetre(FAo, o1, (2, 3), graine=21, allumee=.8); fenetre(FAo, o2, (2, 3), graine=22, allumee=0)
FAr = pan((-615, Q, 0), (0, 1, 0)); r1 = baie(0, 130, 90, 140, 'arc'); r2 = baie(20, 520, 80, 120, 'cintre')
mur(FAr, 270, ZD-20, [r1, r2], ep=36, col=False, suie=.5, chants=''); fenetre(FAr, r1, (2, 3), graine=31, allumee=1, detail=0); fenetre(FAr, r2, (2, 3), graine=32, detail=0)
corniche(FAr, 270, ZD-62, 16, 40, 'brique', onglets='gd', pas=90, detail=0); soubassement(FAr, 270, 80, 7, onglets='gd')
chaine_angle(FA, 270, 80, ZD-70, 'g'); boite_col((-615, 0, ZD/2), (270, 2*Q, ZD))
descente(FAo, -285, 0, ZD-30, 6, graine=3)

# train d'engrenages du sémaphore : l'arbre sort du mur et la sortie monte à la cabine par une tringle
train_mural(FA, 2, 645, (16, 36, 16, 30), (8., -28., 42.), .3, 2.0, grille=False)
V = Lot('Tringle', FA)
V.cyl((104, -15, 668), (104, -15, ZD+150), 2.4, 'acier', 8)
for z in (700, 830, 935, 1080): V.boite(97, 111, -17, 2, z-4, z+4, 'fonte'); V.cyl((104, -15, z-9), (104, -15, z+9), 4.6, 'bronze', 8)
V.boite(94, 114, -24, -2, 660, 676, 'fonte'); V.fin()
# contrepoids de porte-signal : gueuses dans une glissière, tige qui entre dans son presse-étoupe
V = Lot('Glissiere', FA)
for x in (-124, -92): V.boite(x-2.5, x+2.5, -30, -12, 250, 615, 'fer_noir')
for z in (255, 430, 608): V.boite(-127, -89, -14, 2, z-5, z+5, 'fonte')
V.boite(-128, -88, -34, -8, 600, 616, 'fonte'); V.cyl((-108, -20, 612), (-108, -20, 930), 5, 'fonte', 8); V.rev([(16, -4), (18, 0), (16, 4)], (-108, -20, 946), (0,1,0), 'laiton_mat', 16); V.boite(-114, -102, -20, 2, 940, 952, 'fonte'); V.fin()
V = Lot('Contrepoids', FA)
for k in range(5): V.boite(-121, -95, -34, -9, 362+k*15, 375+k*15, 'fonte' if k != 2 else 'tole_rouillee')
V.cyl((-108, -20, 437), (-108, -20, 668), 2, 'acier', 6); V.boite(-124, -92, -36, -34, 366, 432, 'peinture_rouge')
anime(V.fin(), FA, (-108, -20, 400), (0, 0, 1), 'glisse', .09, 34, nom='contrepoids')
boite_livrets(FA, -10, 135, 6); compteur(FA, -118, 148, .35, 'vapeur', 0, 7); applique(FA, -12, 262, 'col', 90, 9, graine=3)
affiche(FA, -68, 265, 'aff_tampon', 58, graine=4); rapiecage(FA, 118, 96, 36, 130, 'tole_rouillee', 6)
ancre('interaction', FA@V3((-10, -20, 125)), (0,-1,0), action='livrets')

# cabine du signaleur : encorbellement sur consoles au-dessus des voies
cx0, cx1, cy0, cy1, z0, z1 = -W, -442, -385, -188, 1182, 1408; cl, cp, cx, cy = cx1-cx0, cy1-cy0, (cx0+cx1)/2, (cy0+cy1)/2
V = Lot('Plancher_cabine')
V.boite(cx0, cx1+6, cy0-6, cy1+6, z0-16, z0, 'fer_noir'); V.couture((cx0+8, cy0-6.5, z0-8), (cx1, cy0-6.5, z0-8), 18, 2, 'fer_noir', (0,-1,0), True)
for x in (cx0+14, cx1-12):
    for y in (cy0+16, cy1-12): V.boite(x-7, x+7, y-7, y+7, ZD+108, z0-12, 'fonte')
for y in (cy0+16, cy1-12): V.barreau((cx0+16, y, ZD+116), (cx1-14, y, z0-22), 8, 4, 'fer_noir', UY); V.barreau((cx0+16, y-3, z0-22), (cx1-14, y-3, ZD+116), 8, 4, 'fer_noir', UY)
V.barreau((cx1-4, cy0+8, z0-8), (cx1-42, cy0+30, ZD+114), 9, 6, 'fer_noir', UY)
V.fin()
for x in (-112, 108): console(FA, x, z0-16, 46, 'fer_noir', False)
for d, o, l, baies in (((0,-1,0), (cx, cy0, 0), cl, [baie(-72, z0+66, 112, 118, 'droit', verre='verre'), baie(72, z0+66, 112, 118, 'droit', verre='verre')]),
                       ((1,0,0), (cx1, cy, 0), cp, [baie(0, z0+66, 120, 118, 'droit', verre='verre')]),
                       ((-1,0,0), (cx0, cy, 0), cp, [baie(-20, z0+2, 82, 190, 'droit')]),
                       ((0,1,0), (cx, cy1, 0), cl, [baie(30, z0+70, 110, 100, 'arc')])):
    M = pan(o, d); mur_tole(M, l-(0 if d[1] else 24), z1-z0, baies, z0, 110, ep=12, mat='tole' if d[0] >= 0 else 'tole_rouillee', graine=int(3+d[0]+2*d[1]), usure=.35)
    for i, b in enumerate(baies):
        if d[0] == -1: volets(M, b, 0., 'fer_noir', 4)
        else: fenetre(M, b, (3, 3) if d[1] < 0 else (2, 2), graine=40+i, allumee=0, fond=False, rideau=False, usure=.05 if d[1] < 0 else .2)
    for s in (-1, 1): 
        U = Lot('Cornier', M); U.boite(s*l/2-7, s*l/2+7, -3, 9, z0, z1, 'fer_noir'); U.couture((s*l/2, -3.5, z0+10), (s*l/2, -3.5, z1-10), 24, 1.8, 'bronze', fin=True); U.fin()
    bandeau(M, l, z0+56, 'fer_noir', 'plat', baies, x=0)
# intérieur visible : table de leviers, fléau, lampe
V = Lot('Leviers')
V.boite(cx0+30, cx1-30, cy0+30, cy0+66, z0, z0+52, 'peinture_noire', '-z'); V.boite(cx0+28, cx1-28, cy0+28, cy0+68, z0+52, z0+56, 'laiton_mat')
for i in range(7):
    x = cx0+52+i*34; q = (-14, 12, -10, -16, 14, -12, 10)[i]; V.cyl((x, cy0+48, z0+50), (x, cy0+48+q, z0+138), 2.6, ['peinture_rouge', 'acier', 'fer_noir'][i % 3], 6); V.cyl((x, cy0+48+q, z0+138), (x, cy0+48+q*1.2, z0+152), 4, 'laiton', 6)
V.boite(cx0+4, cx1-4, cy1-18, cy1-13, z0, z1-8, 'brique_vernissee', '-z+y'); V.boite(cx0+2, cx1-2, cy0+2, cy1-2, z1-8, z1-2, 'fer_noir'); V.fin()
lanterne((cx+10, cy+20, z1-8), 14, 70, 7, groupe='signal', mat='laiton_mat')
ancre('poste', (cx, cy+20, z0), (0,-1,0), metier='signaleur')
# toit à deux pans, faîtage selon Y, pignon sur la rue ; épi, cheminée de poêle
V = Lot('Toit_cabine'); hf = 92
V.add('tole_rouillee', [(cx0, cy0+4, z1), (cx1, cy0+4, z1), (cx, cy0+4, z1+hf-8)], [(0,1,2)]); V.add('tole', [(cx1, cy1-4, z1), (cx0, cy1-4, z1), (cx, cy1-4, z1+hf-8)], [(0,1,2)])
for s in (-1, 1):
    e = cx+s*(cl/2+18); V.add('zinc', [(e, cy0-22, z1-9), (cx, cy0-22, z1+hf), (cx, cy1+14, z1+hf), (e, cy1+14, z1-9)], [(0,1,2,3) if s < 0 else (3,2,1,0)])
    V.add('fer_noir', [(e, cy0-22, z1-16), (cx, cy0-22, z1+hf-7), (cx, cy1+14, z1+hf-7), (e, cy1+14, z1-16)], [(3,2,1,0) if s < 0 else (0,1,2,3)])
    V.barreau((e, cy0-22, z1-12), (cx, cy0-22, z1+hf-3), 5, 11, 'fer_noir', UY)
    for y in np.linspace(cy0-8, cy1, 6): V.barreau((e, y, z1-7), (cx, y, z1+hf+2), 3, 3, 'zinc', UY)
V.boite(cx-4, cx+4, cy0-24, cy1+16, z1+hf-3, z1+hf+6, 'cuivre')
for y in (cy0-14,): V.cyl((cx, y, z1+hf), (cx, y, z1+hf+62), 2.4, 'fer_noir', 6); V.rev([(1, 0), (9, 8), (1, 18)], (cx, y, z1+hf+30), UZ, 'laiton', 10); V.rev([(1, -2), (6, 3), (6, 8), (.3, 13)], (cx, y, z1+hf+58), UZ, 'laiton_mat', 10)
V.fin()
barre('Poele_cabine', (cx0+50, cy1-30, z1+20), (cx0+50, cy1-30, z1+130), 11, 'fer_noir', n=8); vapeur((cx0+50, cy1-30, z1+140), (0,0,1), .5, .2, .7, 'fumee')
# échelle extérieure jusqu'à la cabine
echelle(FAo, 232, 0, z0, 44, 13, crinoline=False)

# ================= 6. pile est : l'échoppe d'huile recueillie, terrasse en retrait, citerne
FB = pan((615, -Q, 0)); BH = 650
dp = baie_porte(-55, 'P3', 'droit'); vt = baie(52, 92, 96, 148, 'arc', verre='verre'); u1 = baie(-54, 388, 70, 118, 'cintre', prof=26); u2 = baie(56, 402, 66, 96, 'cintre', prof=26)
mur(FB, 270, BH, [dp, vt, u1, u2], ep=30, interieur='brique_vernissee', suie=.2, chants='')
porte(FB, dp, 'battante', 'peinture_rouge', matricule='4-0417' if False else '4-0883', graine=8, vers='interieur', fond=False, detail=1)
fenetre(FB, vt, (3, 3), 'laiton_mat', fond=False, usure=.04, graine=3, rideau=False); fenetre(FB, u1, (2, 3), graine=51, allumee=1); fenetre(FB, u2, (2, 3), graine=52, allumee=.2, usure=.4)
soubassement(FB, 270, 80, 7, baies=[dp, vt], onglets='gd', detail=2)
bandeau(FB, 270, 318, baies=[], onglets='gd', genre='dents'); bandeau(FB, 270, BH-22, 'pierre', 'larmier', onglets='gd')
marquise(FB, 0, 300, 244, 52, False, 5)
enseigne_potence(FB, 122, 392, 'tarif_burette', 40, 54, 3, 'burette')
applique(FB, 4, 250, 'gaz', 75, 8, 24, 6)
# retrait : façade haute à 1,1 m en arrière, terrasse de zinc avec fûts
FBh = pan((615, -240, 0)); h1 = baie(-40, 716, 96, 150, 'cintre', prof=24); h2 = baie(76, 742, 52, 100, 'arc', prof=24)
mur(FBh, 270, ZD-20-BH, [h1, h2], z=BH, ep=26, col=False, suie=.45, chants=''); fenetre(FBh, h1, (3, 4), graine=55, allumee=1, rideau=False); fenetre(FBh, h2, (2, 3), graine=56, rideau=False)
corniche(FBh, 270, ZD-62, 20, 40, 'brique', onglets='gd', pas=55)
plancher(O, W, -Q, -240, BH+2, 'zinc', 3, pas=(92, 112), solives=False, col=False)
garde_corps([(O+6, -238, BH+2), (O+6, -Q+6, BH+2), (W-6, -Q+6, BH+2), (W-6, -238, BH+2)], 76, 90, genre='tube', col=False)
V = Lot('Futs')
for x, y, r_, h_, m in ((522, -288, 27, 78, 'peinture_verte'), (578, -270, 22, 62, 'tole_rouillee'), (712, -290, 24, 92, 'fer_blanc')):
    V.rev([(r_*.9, 0), (r_, 4), (r_, h_-4), (r_*.9, h_)], (x, y, BH+2), UZ, m, 14); [V.rev([(r_-.4, z-2), (r_+2.2, z), (r_-.4, z+2)], (x, y, BH+2), UZ, 'fer_noir', 14, False) for z in (h_*.3, h_*.72)]; V.cyl((x+8, y-6, BH+h_), (x+8, y-6, BH+h_+8), 4, 'laiton', 8)
V.fin()
ventilateur((652, -292, BH+2), 24, 70, (0,-1,0), .9)
# murs latéraux et arrière de l'échoppe
FBi = pan((O, 0, 0), (-1, 0, 0)); b1 = baie(150, 108, 80, 118, 'arc', verre='verre'); b2 = baie(-150, 150, 60, 90, 'cintre', prof=26)
mur(FBi, 2*Q-60, 310, [b1, b2], ep=30, interieur='brique_vernissee', suie=.55, chants=''); mur(FBi, 2*Q-60, ZD-330, z=310, ep=30, suie=.55, chants='', col=False)
fenetre(FBi, b1, (3, 3), graine=61, fond=False, usure=.2); fenetre(FBi, b2, (2, 3), graine=62, allumee=1)
soubassement(FBi, 2*Q-60, 62, 6, detail=2)
affiche(FBi, 62, 150, 'menu_fonds', 58, graine=3); affiche(FBi, -20, 132, 'graf_burettes', 34, cadre=None, graine=1); affiche(FBi, -255, 162, 'cons_huile_tole', 56, graine=2); rapiecage(FBi, -72, 74, 66, 46, 'refractaire', 3); rapiecage(FBi, 276, 112, 52, 86, 'tole', 9)
banc_veine(FBi, -185, 130, True, 4); applique(FBi, 250, 262, 'abat', 60, 7, graine=5)
FBo = pan((W, 0, 0), (1, 0, 0)); q1 = baie(-110, 430, 70, 110, 'arc', prof=26); q2 = baie(130, 720, 70, 100, 'arc', prof=26)
mur(FBo, 2*Q-60, 310, [], ep=30, interieur='brique_vernissee', suie=.35, chants=''); mur(FBo, 2*Q-60, ZD-330, [q1, q2], z=310, ep=30, suie=.35, chants='', col=False); fenetre(FBo, q1, (2, 3), graine=65, allumee=1); fenetre(FBo, q2, (2, 3), graine=66)
rapiecage(FBo, 60, 250, 90, 60, 'tole_rouillee', 11); descente(FBo, 285, 0, ZD-30, 6, graine=7)
FBr = pan((615, Q, 0), (0, 1, 0)); s1 = baie(0, 480, 90, 140, 'cintre', prof=26)
mur(FBr, 270, ZD-20, [s1], ep=30, interieur='brique_vernissee', suie=.5, chants=''); fenetre(FBr, s1, (2, 3), graine=71, detail=0)
corniche(FBr, 270, ZD-62, 16, 40, 'brique', onglets='gd', pas=90, detail=0); soubassement(FBr, 270, 80, 7, onglets='gd')
chaine_angle(FB, 270, 80, BH-30, 'd')
boite_col((615, -Q+15, 815), (270, 30, 0.1))
# massif au-dessus de l'échoppe
boite_col((615, 0, 660), (270, 2*Q, 660))

# ---- intérieur de l'échoppe : x 510..720, y -320..320, plafond à 300
sol_carreau(510, 720, -322, 322, 1.2, graine=4, usure=.12)
V = Lot('Plafond')
for y in range(-300, 301, 100): V.boite(510, 720, y-6, y+6, 292, 308, 'fer_noir')
V.boite(508, 722, -322, 322, 306, 312, 'tole', '+z'); V.fin()
MC = pan((650, -20, 0), (-1, 0, 0))
comptoir(MC, 0, 230, 104, 40, 'zinc', graine=4)
rayonnage(pan((615, 320, 0), (0, -1, 0)), 22, 150, 225, 5, 34, True, 9)
V = Lot('Burettes'); g = np.random.default_rng(12)
for k in range(13):
    x = 652+g.uniform(-9, 9); y = -118+k*17+g.uniform(-4, 4); h = g.uniform(10, 20); m = ['cuivre', 'fer_blanc', 'laiton_mat'][k % 3]
    V.rev([(5.4, 0), (6, h*.6), (2, h*.85), (1.8, h)], (x, y, 103.6), UZ, m, 8); V.cyl((x, y, 103.6+h*.6), (x-11, y, 103.6+h+2), .9, m, 5)
for y, r_ in ((240, 26), (182, 20)):                                  # cuve de décantation et son robinet
    V.rev([(r_, 40), (r_, 116), (r_*.3, 128)], (540 if r_ > 22 else 532, y+30, 0), UZ, 'cuivre', 14)
    for d in (-1, 1): V.boite((540 if r_ > 22 else 532)+d*13-2, (540 if r_ > 22 else 532)+d*13+2, y+28, y+32, 0, 42, 'fer_noir')
V.cyl((562, 270, 56), (578, 270, 56), 3, 'laiton', 8); V.cyl((575, 270, 56), (575, 270, 68), 1.2, 'laiton', 6)
# poêle à houille, tuyau vers le plafond
V.rev([(20, 14), (25, 30), (23, 82), (27, 88), (9, 96)], (688, 278, 0), UZ, 'fonte', 14)
for d in (-13, 13): V.boite(688+d-3, 688+d+3, 262, 292, 0, 16, 'fonte')
V.boite(677, 699, 251, 254, 38, 62, 'fer_noir'); V.boite(680, 696, 250, 251.4, 46, 52, ('lueur', 2.0)); V.cyl((688, 278, 94), (688, 278, 308), 8, 'fer_noir', 10)
V.fin()
boite_col((540, 262, 62), (58, 110, 124)); boite_col((688, 278, 55), (56, 56, 110))
affiche(pan((508, -20, 0), (1, 0, 0)), -40, 176, 'menu_consigne_burette', 42, graine=2)
affiche(pan((508, -20, 0), (1, 0, 0)), 30, 168, 'menu_ecume', 40, graine=5)
suspension((590, -200, 294), 62, 70, 6, 'logis'); suspension((612, 170, 307), 92, 60, 6, 'logis')
ancre('interaction', (626, -40, 108), (-1,0,0), action='acheter_huile')
ancre('file', (568, -40, 1), (1,0,0), rang=0); ancre('file', (568, -130, 1), (1,0,0), rang=1)
ancre('chemin', (556, -360, 0), id='seuil', liens='dedans'); ancre('chemin', (556, -200, 1), id='dedans', liens='seuil,fond'); ancre('chemin', (556, 90, 1), id='fond', liens='dedans')
# conduit du poêle : ressort au-dessus du tablier, côté mitoyen
barre('Conduit_poele', (700, 290, ZD+110), (700, 290, ZD+372), 14, 'tole', n=10); barre('Chapeau_poele', (700, 290, ZD+372), (700, 290, ZD+382), 21, 'fer_noir', n=10); vapeur((700, 290, ZD+390), (0,0,1), .8, .25, .8, 'fumee')

# ---- la gouttière à huile : des éclisses à la burette de la façade
V = Lot('Gouttiere_huile')
def auge(a, b, r=6.5):
    a, b = V3(a), V3(b); d = (b-a).normalized(); c = d.cross(UZ).normalized() if abs(d.z) < .99 else UX; h = c.cross(d).normalized()
    P = [(c*math.cos(t)-h*math.sin(t))*r for t in np.linspace(0, math.pi, 7)]
    for u, v in zip(P, P[1:]): V.add('fer_blanc', [a+u, a+v, b+v, b+u], [(0,1,2,3), (3,2,1,0)])
auge((488, -Q-12, 985), (737, -Q-12, 935)); auge((737, -Q-12, 920), (741, -Q-12, 670))
V.tube(coudes([(741, -Q-12, 672), (741, -Q-12, 560), (738, -Q-9, 420), (740, -Q-9, 172), (740, -Q-20, 152)], 9), 3, 'fer_blanc', 6)
for x, z in ((520, 978), (610, 960), (700, 942), (741, 800), (740, 600), (739, 470), (739, 300), (740, 190)): V.boite(x-4, x+4, -Q-12, -Q+(112 if 660 < z < 700 else 2), z-9, z-5, 'fer_noir')
V.boite(722, 750, -Q-32, -Q, 104, 108, 'fer_noir'); V.barreau((736, -Q, 84), (736, -Q-28, 104), 4, 4, 'fer_noir', UX)
V.rev([(9, 0), (10.5, 20), (4, 28), (3.4, 36), (6, 39)], (740, -Q-19, 108), UZ, 'cuivre', 12); V.fin()
vapeur((740, -Q-20, 150), (0,0,-1), .25, .03, .4, 'goutte', .7)
ancre('interaction', (726, -Q-34, 120), (0,-1,0), action='relever_burette')

# ---- pignons sur la mitoyenneté : chaînages de fer, ancres de tirant en S, bandeaux, conduits
for s, x, ys, g_ in ((-1, -W, (-150, 20, 195), 2), (1, W, (-215, 10, 215), 5)):
    M = pan((x, 0, 0), (s, 0, 0))
    bandeau(M, 2*Q-60, 300, genre='dents'); bandeau(M, 2*Q-60, BH-22); corniche(M, 2*Q-60, ZD-62, 14, 40, 'brique', pas=110, detail=0)
    V = Lot('Ancres', M)
    for u in (-255, -40 if s < 0 else 60, 240):
        for z in (250, 600, 905):
            V.bosse(u-6, u+6, z-40, z+40, 3, 'fer_noir', 1.5); V.boite(u-30, u+30, -5, -1, z-5, z+5, 'fer_noir', '+y', Matrix.Translation((u, 0, z))@Matrix.Rotation(math.radians(38), 4, 'Y')@Matrix.Translation((-u, 0, -z))); V.boulon((u, -5, z), (0,-1,0), 4.5)
    V.fin()
    rapiecage(M, ys[0], 340, 96, 70, 'tole_rouillee', g_); rapiecage(M, ys[2], 828, 70, 56, 'refractaire', g_+1); rapiecage(M, ys[1], 96, 64, 110, 'zinc', g_+2)
    V = Lot('Conduits', M); u = 160 if s < 0 else -200
    V.tube(coudes([(u, 1, 34), (u, -13, 46), (u, -13, 520), (u+66, -13, 586), (u+66, -13, 878), (u+66, 1, 900)], 22), 8, 'fer_noir' if s < 0 else 'cuivre', 8)
    for z in (120, 300, 480, 700, 830): V.boite((u if z < 540 else u+66)-12, (u if z < 540 else u+66)+12, -15, 1, z-4, z+4, 'fonte', '+y')
    V.fin()
    soubassement(M, 2*Q-60, 62, 6, detail=1)

# ================= 7. au-dessus : citerne à eau et sa grue, sémaphore, parapet, câbles
citerne((625, -256, ZD+112), 80, 140, 96, 'tole', 5)
V = Lot('Grue_a_eau')
V.tube(coudes([(560, -256, ZD+216), (470, -256, ZD+216), (470, -256, ZD+300), (330, -150, ZD+300), (322, -144, ZD+238)], 24), 9, 'cuivre', 9, bouts=True)
V.cyl((470, -256, ZD+110), (470, -256, ZD+216), 11, 'fonte', 10); V.cyl((470, -256, ZD+300), (470, -256, ZD+330), 4, 'fer_noir', 6); V.barreau((470, -256, ZD+326), (360, -173, ZD+304), 4, 4, 'fer_noir')
V.rev([(9, 0), (13, -6), (14, -34)], (322, -144, ZD+238), UZ, 'mailles', 10); V.fin()
volant((470, -270, ZD+180), (0,-1,0), 14, 'peinture_rouge'); barre('Tige_volant', (470, -272, ZD+180), (470, -258, ZD+180), 2.2, 'acier')
vapeur((322, -144, ZD+200), (0,0,-1), .3, .05, .6, 'goutte', .5)
# garde-corps du tablier (devant et derrière, entre la cabine et la citerne)
garde_corps([(-430, -Q+10, ZD+112), (245, -Q+10, ZD+112)], 92, 300, genre='tube', col=False)
garde_corps([(-W+8, Q-10, ZD+112), (W-8, Q-10, ZD+112)], 92, 340, genre='tube', col=False)
garde_corps([(300, -Q+10, ZD+112), (540, -Q+10, ZD+112)], 92, 200, genre='tube', col=False)
# sémaphore à pédale : mât treillis, bras émaillé rouge, lampe, gong de bronze
mx, my = 168, -296; V = Lot('Mat_signal')
for dx in (-13, 13):
    for dy in (-13, 13): V.barreau((mx+dx, my+dy, ZD+110), (mx+dx*.35, my+dy*.35, 1540), 4, 4, 'fer_noir', UX)
for k in range(8):
    za, zb = ZD+115+k*52, ZD+167+k*52; qa, qb = 13-(za-1110)*.019, 13-(zb-1110)*.019; s = 1 if k % 2 else -1
    V.barreau((mx-s*qa, my-qa, za), (mx+s*qb, my-qb, zb), 2.5, 2, 'fer_noir', UY); V.barreau((mx-qa, my-qa, za), (mx+qa, my-qa, za), 2.5, 2, 'fer_noir', UY)
    V.barreau((mx+qa, my-s*qa, za), (mx+qb, my+s*qb, zb), 2.5, 2, 'fer_noir', UX)
V.boite(mx-20, mx+20, my-20, my+20, ZD+108, ZD+118, 'fonte'); V.rev([(9, 0), (6, 10), (2, 30), (5, 36), (.5, 46)], (mx, my, 1540), UZ, 'laiton', 10); V.cyl((mx, my-20, 1500), (mx, my, 1500), 4, 'acier', 8)
V.boite(mx-42, mx-4, my-12, my, 1470, 1496, 'fonte'); V.rev([(11, 0), (11, 7), (7, 10)], (mx-26, my-12, 1483), (0,-1,0), 'signal_rouge', 12); V.rev([(12, 0), (15, 3), (15, 9), (12, 10)], (mx-26, my-12, 1483), (0,-1,0), 'laiton_mat', 12, False)
V.rev([(2, 0), (20, 3), (23, 10), (21, 11)], (mx+2, my-22, 1300), (0,-1,0), 'bronze', 16); V.cyl((mx, my-24, 1300), (mx, my, 1300), 2, 'fer_noir', 6)
V.fin()
lampe(V3((mx-26, my-34, 1483)), 45, (1.0, .16, .08), 7, groupe='signal')
V = Lot('Bras_signal'); ya = my-24
V.boite(mx-18, mx+132, ya-2, ya+2, 1488, 1520, 'email_blanc' if False else 'peinture_rouge'); V.boite(mx+94, mx+110, ya-2.6, ya+2.6, 1488, 1520, 'email_blanc'); V.boite(mx-42, mx-18, ya-3, ya+3, 1490, 1516, 'fonte'); V.boite(mx-6, mx+132, ya-3, ya+3, 1502, 1506, 'fer_noir'); V.cyl((mx, ya-7, 1500), (mx, ya+6, 1500), 8, 'laiton', 10)
anime(V.fin(), I4, (mx, ya, 1500), (0, 1, 0), 'bat', .07, .34, nom='semaphore')
V = Lot('Tringle_signal')
V.tube([(-511, -365, ZD+150), (-511, -365, ZD+138), (-440, -332, ZD+128), (mx-6, -332, ZD+128), (mx-6, -318, ZD+140)], 2.2, 'acier', 6)
for x in range(-380, 140, 130): V.boite(x-3, x+3, -336, -328, ZD+112, ZD+132, 'fonte')
V.cyl((mx-6, my-18, ZD+140), (mx-6, ya+4, 1488), 1.4, 'acier', 6); V.fin()
# câbles télégraphiques et d'alimentation sur poteaux de porcelaine, derrière
V = Lot('Lignes')
for x in (-736, -250, 250, 736):
    V.boite(x-5, x+5, Q-16, Q-6, ZD+112, ZD+330, 'fer_noir'); V.boite(x-4, x+4, Q-50, Q-2, ZD+306, ZD+314, 'fer_noir'); V.barreau((x, Q-16, ZD+260), (x, Q-46, ZD+306), 4, 4, 'fer_noir', UX)
    for y in (Q-46, Q-6): V.rev([(2, 0), (5, 3), (5, 9), (2.6, 14)], (x, y, ZD+314), UZ, 'porcelaine', 8)
for a, b in ((-736, -250), (-250, 250), (250, 736)):
    for y in (Q-46, Q-6): V.tube([(a+(b-a)*t, y, ZD+325-(20+(y % 7)*2)*4*t*(1-t)) for t in np.linspace(0, 1, 9)], 1.3, 'peinture_noire' if y > Q-10 else 'cuivre', 4)
V.fin()

# ================= 8. vapeur : capillaire calorifugé sous le caisson, vannes, purge, plaques
V = Lot('Capillaire'); yc, zc = -Q-16, ZD-2
V.tube(coudes([(W, -Q+30, zc), (W, yc, zc), (-W, yc, zc), (-W, -Q+30, zc)], 16), 10, 'laine_laitier', 9, bouts=True)
for x in range(-690, 700, 115):
    V.rev([(10.6, -3), (11.6, 0), (10.6, 3)], (x, yc, zc), UX, 'fer_noir', 10, False); V.barreau((x, yc+4, zc+10), (x, -Q-4, ZD+14), 4, 3, 'fer_noir', UX)
for x in (-390, 108, 560): V.rev([(11, -6), (16, -4), (16, 4), (11, 6)], (x, yc, zc), UX, 'fonte', 12)
V.tube(coudes([(560, yc, zc), (480, yc, zc-46), (-30, yc, zc-46), (-60, yc, zc)], 14), 4, 'cuivre', 6)
V.fin()
volant((-392, yc-22, zc), (0,-1,0), 13, 'peinture_rouge'); barre('Tige_vanne', (-392, yc-23, zc), (-392, yc-6, zc), 2, 'acier')
vapeur((110, yc-14, zc-6), (0,-1,-.2), .35, .12, 1.0, 'vapeur', .3)
affiche(FA, 12, 906, 'prop_capillaire', 40, cadre=None)
# purge de la conduite vers le bas, sur la pile ouest, et plaques
V = Lot('Purge_pile')
V.tube(coudes([(-489, yc, zc), (-489, -Q-9, zc-30), (-489, -Q-9, 74), (-489, -Q-28, 60), (-489, -Q-28, 24)], 8), 3.2, 'cuivre', 6)
for z in (840, 660, 480, 300, 140): V.boite(-495, -483, -Q-12, -Q+2, z-3, z+3, 'fer_noir')
V.rev([(8, 0), (9, 14), (5, 18)], (-489, -Q-10, 112), UZ, 'fonte', 10); V.fin()
robinet((-489, -Q-9, 150), (0,0,1), (0,-1,0), 3.2); vapeur((-489, -Q-30, 20), (0,-1,0), .4, .08, .5, 'vapeur', .2)
affiche(FAo, 170, 130, 'cons_plancher', 32, graine=1)

# ================= 9. sous l'arche : lampes, gouttières de retombée, eau, câbles pendants
for s in (-1, 1):
    V = Lot('Cheneau'); x = s*(O-8)
    V.tube([(x, -Q+8, ZN-6), (x, 0, ZN-12), (x, Q-8, ZN-20)], 7, 'zinc', 8, bouts=True)
    for y in range(-300, 321, 100): V.boite(*sorted((s*(O-16), s*(O+1))), y-3, y+3, ZN-26-(y+340)*.01, ZN-18, 'fer_noir')
    y = Q-30 if s < 0 else 60
    V.tube(coudes([(x, y, ZN-18), (x, y, ZN-40), (s*(O-7), y, 60), (s*(O-14), y, 34)], 9), 5, 'zinc' if s < 0 else 'fonte', 8)
    for z in (220, 100): V.boite(*sorted((s*(O-13), s*(O+1))), y-8, y+8, z-3, z+3, 'fer_noir')
    V.boite(*sorted((s*(O-27), s*(O-1))), y-28, y+28, 0, 30, 'fonte', '-z'); V.boite(*sorted((s*(O-24), s*(O-3))), y-24, y+24, 30, 30.6, 'vitre_sale', '-z'); V.fin()
    vapeur((s*(O-14), y, 34), (0,0,-1), .3, .03, .5, 'goutte', 1.2)
    boite_col((s*(O-14), y, 16), (28, 58, 32))
for x, y, r_ in ((-200, -215, .9), (130, 10, .6), (310, 228, .8), (-60, 250, .5), (262, -300, .7)):
    vapeur((x, y, ZN+math.sqrt((RI-8)**2-x*x)), (0,0,-1), .25, .03, .3, 'goutte', r_)
lanterne((0, 10, ZN+RI-8), 150, 110, 11, mat='laiton_mat'); lanterne((-278, -215, ZN+math.sqrt((RI-7)**2-278**2)), 186, 60, 8, mat='fer_noir'); lanterne((262, 228, ZN+math.sqrt((RI-7)**2-262**2)), 214, 55, 8, mat='laiton_mat')
V = Lot('Cables')
# les rames de 3,6 m passent dessous : aucun câble ne pend sous 4 m ; les isolateurs sont scellés sur l'intrados
sur_voute = lambda s, y, z: (s*math.sqrt((RI-6)**2-(z-ZN)**2), y, z)
for a, b, f, r_ in ((sur_voute(-1, -120, 505), sur_voute(1, -60, 520), 80, 1.8), (sur_voute(-1, 130, 480), sur_voute(1, 180, 462), 45, 1.4), ((-470, -300, 500), (-150, -310, ZN+RI-22), 90, 1.4)):
    a, b = V3(a), V3(b); V.tube([a.lerp(b, t)-UZ*f*4*t*(1-t) for t in np.linspace(0, 1, 13)], r_, 'peinture_noire', 4)
    for q in (a, b): V.rev([(5, -4), (7, 0), (4, 6)], q, UZ, 'porcelaine', 8)
V.fin()
# plaques émaillées sur la clef côté rue
affiche(pan((-615, -Q, 0)), 0, 528, 'prop_asc' if False else 'prop_compteur', 26, cadre=None)
depot(-W, -O, -Q, -Q+40, 80, 4, 'cendre', 3)

# ================= 10. usure : suie de la fumée des rames sous la voûte et sur les arêtes, coulures sous les joints, cendre sur les saillies
V = Lot('Coulures'); g = np.random.default_rng(23)
for x, yy, z, m in ((-251, -Q-13.6, ZD+8, 'tole_rouillee'), (249, -Q-13.6, ZD+8, 'tole_rouillee'), (-640, -Q-13.6, ZD+8, 'tole_rouillee'), (640, Q+13.6, ZD+8, 'tole_rouillee'), (-40, Q+13.6, ZD+8, 'tole_rouillee')):
    for k in range(3):
        u = x+g.uniform(-14, 14); h = g.uniform(16, 44); sg = -1 if yy < 0 else 1
        V.add(m, [(u-3, yy, z), (u+3, yy, z), (u+.5, yy+sg*-.6, z-h), (u-.5, yy+sg*-.6, z-h)], [(0,1,2,3), (3,2,1,0)])
V.fin()
for x0_, x1_, y0_, y1_, z_, gr in ((-750, -480, -Q-6, -Q+8, 302, 1), (480, 750, -Q-6, -Q+8, 320, 2), (482, 748, -Q-4, -Q+30, BH+2, 3), (-745, -450, -382, -360, 1182, 4)):
    depot(x0_, x1_, y0_, y1_, z_, 3.5, 'cendre', gr)
depot(-440, 440, -Q+20, Q-20, ZD+112, 2.5, 'cendre', 9)
# calcaire et rouille au pied de la purge et de la bâche
V = Lot('Trace')
for x, yy, a, b, m in ((741, -Q-24, 16, 12, 'bitume'), (-452, Q-30, 24, 30, 'bitume')):
    V.add(m, [(x+a*math.cos(t)*(1+.25*math.sin(5*t)), yy+b*math.sin(t), 1.4) for t in np.linspace(0, 2*math.pi, 11, False)], [tuple(range(11))])
V.fin()
# concrétions de calcaire sous les joints qui fuient
V = Lot('Calcaire'); g = np.random.default_rng(31)
for x, y in ((-200, -215), (130, 10), (310, 228), (-60, 250), (262, -300)):
    for k in range(2):
        u, v = x+g.uniform(-9, 9), y+g.uniform(-9, 9); z = ZN+math.sqrt((RI-2)**2-u*u)
        V.cyl((u, v, z), (u, v, z-g.uniform(9, 26)), g.uniform(2, 3.6), 'pierre', 5, False, r2=.2)
V.fin()
ancre('accroche', (-W, -Q-16, ZD-2), (-1,0,0), sorte='capillaire'); ancre('accroche', (W, -Q-16, ZD-2), (1,0,0), sorte='capillaire')

exporter(dict(titre='Viaduc des Chandeliers', resume='Arche de brique et de fer du rail aérien : tour du signaleur, échoppe d\'huile recueillie, deux voies sur caisson riveté', fiche='docs/ville/transports/lignes-de-rail-aerien.md'), taille=(1500, 740, 1600))
