"""Aux Sept Cheminées, cantine à huile (VIL-INT-TAV ; VIE-REPAS ; VIL-ARCHI-TOIT). 14,4 x 19,8 x 14,4 m, rue des Chandeliers, façade vers la rue (-Y).
Cinq corps : W tour du moulin à grésil (machine à volant, noria, silo), C salle basse à pignon sous sept cheminées, E maison d'Eulalie à alambic de réchauffe (encorbellement, tourelle d'angle),
R réserve sur la rue des Rivets (sheds), et la cour entre eux.
Vapeur : retour de condensats -> machine à volant (W) -> tamis du grésil et noria ; fourneau de l'alambic (E) -> col de cygne -> tube au-dessus de la porte -> serpentin -> fût tiédi de la salle.
Fumée : brasero -> hotte -> cheminée de tôle ; fourneaux et calorifère -> les sept souches. Eau : noues -> gouttières -> descentes."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from archi import *; from machines import *; from export import exporter
import archi, machines as mc
demarrer('taverne', 'batiment')
_mur = mur
def mur(*a, **k): return _mur(*a, **{'pas': 320., 'detail': 0, **k})

XW0, XW1, XE0, XE1 = -720., -300., 300., 720.   # corps latéraux
YF, YI0, YI1, YC = 104., 140., 940., 976.       # façade de la salle, intérieur, fond
HC, FL = 390., 170.                             # égout et flèche du pignon de la salle
def toit(x): return HC+FL*max(0., 1-abs(x)/300.)

def eclairer(M, b, k, petits=(3, 3), allumee=.7, usure=.12):
    fenetre(M, b, petits, graine=k, allumee=allumee, usure=usure, detail=0)

# =========================================================== sol, seuil
sol_carreau(-210, 210, YI0, YI1, .3, 'brique', 'pierre', graine=4, usure=.06)
S = Lot('Seuil'); S.boite(-86, 36, 60, YI0+2, -8, .4, 'pierre', '-z', col=True)
S.boite(-70, 20, 68, 130, .2, 1.4, 'mailles', '-z')                      # tapis de chaînes contre la suie
for u in np.arange(-68, 20, 9): S.boite(u, u+2.4, 68, 130, 1.2, 2.2, 'fer_noir', '-z')
S.fin()

# =========================================================== C. LA SALLE : façade basse, pignon, rideau de chaînes, buée
P = -25.                                                               # axe de la porte
MC = pan((0, YF, 0))
bP = baie(P, 0, 124, 238, 'arc', 22, True)
bG = baie(-168, 100, 74, 150, 'arc', 14, verre='verre'); bD = baie(128, 88, 136, 180, 'arc', 22, verre='verre')
mur(MC, 600, HC, [bP, bG, bD], 'brique', 36, 'brique_vernissee', detail=1, relief=4.5, pas=200.)
fenetre(MC, bG, (3, 4), graine=3, allumee=0, usure=.14, detail=0, fond=False); fenetre(MC, bD, (5, 4), graine=7, allumee=0, usure=.2, detail=0, fond=False)
soubassement(MC, 600, 52, 6, 'pierre', [bP], onglets='')
bandeau(MC, 600, 284, 'brique', 'dents', [bP], onglets='')
for x in (-290, -98, 48, 290): pilastre(MC, x, 52, HC-20, 24, 9, 'brique', 'pierre', table=False)
rapiecage(MC, 232, 190, 62, 48, 'tole_rouillee', 4); rapiecage(MC, -235, 270, 50, 38, 'zinc', 6); rapiecage(MC, 70, 320, 70, 40, 'refractaire', 9)
# rideau de chaînes : deux pans relevés, un passage de 100 au milieu
def chaines(x0, x1, sens, k):
    L = Lot('Rideau_%d' % k)
    for i, u in enumerate(np.arange(x0, x1+.1, 3.6)):
        z = 227.; j = 0; tire = sens*max(0., 1-abs(u-(x0 if sens < 0 else x1))/26)
        while z > 6+((i*7) % 5)*2:
            t = (227-z)/227; d = -tire*14*math.sin(math.pi*min(1, t*1.25))**2
            if j % 2: L.boite(u+d-1.5, u+d+1.5, YF+7.4, YF+8.4, z-6.4, z, 'mailles')
            else: L.boite(u+d-.5, u+d+.5, YF+6.4, YF+9.4, z-6.4, z, 'fer_noir' if (i+j) % 9 else 'laiton_mat')
            z -= 5.4; j += 1
    L.cyl((x0-2, YF+8, 227), (x1+2, YF+8, 227), 2, 'laiton_mat', 6)
    return L.fin()
for k, (x0, x1, s) in enumerate(((P-59, P-50, -1), (P+50, P+59, 1))):
    anime(chaines(x0, x1, s, k), Matrix(), (P, YF+8, 227), (1, 0, 0), 'bat', .23+.04*k, .022, .3*k, nom='rideau_%d' % k)
L = Lot('Tringle'); L.boite(P-64, P+64, YF+5, YF+11, 225, 231, 'fer_noir'); [L.boulon((P+s*60, YF+4, 228), -UY, 2.2) for s in (-1, 1)]
for i, u in enumerate(np.arange(P-48, P+50, 5.2)):                       # courtes chaînes du haut : la tête passe dessous
    for j in range(3): L.boite(u-(1.4 if j % 2 else .7), u+(1.4 if j % 2 else .7), YF+(7.6 if j % 2 else 7), YF+(8.8 if j % 2 else 9.6), 226-j*5.2-6-(i % 3)*.4, 226-j*5.2, 'mailles' if j % 2 else 'fer_noir')
L.fin()
ancre('porte', (P, YF+18, 0), (0, -1, 0), classe='P3', largeur=120, vers='interieur')
# appuis polis, buée, gouttes
L = Lot('Appuis_cuivre')
for b in (bG, bD):
    L.boite(b['x']-b['l']/2-8, b['x']+b['l']/2+8, YF-10, YF+4, b['z']-5, b['z']+1, 'cuivre')
    L.boite(b['x']-b['l']/2+6, b['x']+b['l']/2-6, YF-11, YF-8, b['z']-3, b['z']-.5, 'laiton')
    for u in np.linspace(b['x']-b['l']/2+10, b['x']+b['l']/2-10, 3): L.boite(u-2, u+2, YF-7, YF+2, b['z']-18, b['z']-4, 'fer_noir', '+y')
L.fin()
vapeur((-168, YF-6, 108), (0, -1, .5), .18, .15, .2, 'goutte', .3); vapeur((128, YF-6, 96), (0, -1, .5), .15, .12, .2, 'goutte', .25)
vapeur((P+70, YF-4, 236), (0, -1, .6), .25, .22, .5, 'vapeur', .4)                 # la buée sort par le haut de la porte

# pignon et toit : ferme apparente, tympan vitré, zinc
halle(MC, 0, 600, YC-YF, HC, FL, 'pignon', murs='', vitre=True, debord=46, lanterneau=False, allumee=.55, graine=5)
bpy.data.objects.remove(bpy.data.objects['Halle_trou']) if 'Halle_trou' in bpy.data.objects else None
# --- les côtés de la salle là où la cour les laisse voir
for x, d, y0, y1 in ((XW1, -1, 720, YC), (XE0, 1, 620, YC)):
    M = pan((x, (y0+y1)/2, 0), (d, 0, 0)); b = baie(0, 150, 80, 120, 'arc', 14)
    mur(M, y1-y0, HC, [b], 'brique', 34, chants=''); eclairer(M, b, 11+d, (2, 3), .9)
    gouttiere(M, y1-y0, HC-4, 14, graine=3+d); descente(M, (y1-y0)/2-40 if d > 0 else -(y1-y0)/2+40, 0, HC-14, 5, graine=d+4)
L = Lot('Plancher_comble'); L.boite(XW1+10, XE0-10, YF+36, YC, 300, 306, 'tole', '+z'); L.fin()

# =========================================================== les sept cheminées
def haubans(L, x, y, z, r):
    for dx, dy in ((-60, -45), (60, 30)): L.cyl((x, y, z), (x+dx, y+dy, toit(x+dx)+3), .7, 'acier', 4, False)
def cheminee_k(x, y, top, k):
    z = toit(x)-30; L = Lot('Cheminee_%d' % k)
    if k == 0:                                                                  # la mère : brique ronde cerclée
        L.boite(x-52, x+52, y-52, y+52, z-40, z+90, 'brique'); L.boite(x-58, x+58, y-58, y+58, z+86, z+100, 'pierre')
        L.rev([(46, z+96), (37, top-90), (41, top-82), (37, top-70), (47, top-50), (47, top-30), (32, top-30), (31, top-48)], (x, y, 0), UZ, 'brique', 16, False); L.rev([(31.8, top-44), (.1, top-44)], (x, y, 0), UZ, 'trou', 14, False)
        for q in np.linspace(z+170, top-140, 6): rr = 46-9*(q-z-96)/(top-90-z-96); L.rev([(rr-1, q-5), (rr+3, q-5), (rr+3, q+5), (rr-1, q+5)], (x, y, 0), UZ, 'fer_noir', 18, False)
        for q in np.arange(z+120, top-100, 38): L.boite(x-18, x+18, y-52+9*(q-z)/(top-z), y-45+9*(q-z)/(top-z), q, q+2.6, 'fer_noir')
        L.rev([(46, top-40), (50, top-26), (50, top-20), (30, top-16)], (x, y, 0), UZ, 'fonte', 16, False)
        for a in range(4): t = a*math.pi/2+.4; L.cyl((x+40*math.cos(t), y+40*math.sin(t), top-30), (x+40*math.cos(t), y+40*math.sin(t), top), 2, 'fer_noir', 5)
        L.rev([(58, top-14), (48, top-8), (12, top)], (x, y, 0), UZ, 'zinc', 14)
    elif k == 2:                                                                # souche carrée, deux poteries
        souche((x, y, z), 100, 62, top-z-62, 2, 'brique', 'poterie', graine=12, fumee=1)
    elif k == 5:
        souche((x, y, z), 76, 60, top-z-62, 1, 'refractaire', 'poterie', graine=3, fumee=0)
    else:
        r, m, br = {1: (34, 'tole', 4), 3: (31, 'cuivre', 4), 4: (28, 'tole_rouillee', 3), 6: (33, 'fonte', 3)}[k]
        h = top-z
        L.rev([(r+10, 0), (r+10, 30), (r+2, 46)], (x, y, z), UZ, 'fonte', 12, False)
        if k == 4:                                                              # coudée : un tronçon refait en travers
            L.cyl((x, y, z+40), (x, y, z+h*.45), r, m, 12); L.tube([(x, y, z+h*.45), (x+26, y, z+h*.58), (x+26, y, top-36)], r, m, 12)
            xt = x+26
        else: L.cyl((x, y, z+40), (x, y, top-36), r, m, 14); xt = x
        for i in range(br): q = z+60+(h-120)*i/br; L.rev([(r-1, -4), (r+3.6, -4), (r+3.6, 4), (r-1, 4)], (xt if k == 4 and q > z+h*.5 else x, y, q), UZ, 'fer_noir' if i % 2 else 'laiton_mat', 14, False)
        if k in (1, 6):                                                         # mitre girouette
            L.rev([(r*.85, top-36), (r*1.5, top-30), (r*1.5, top-24), (r*.5, top-6), (.2, top)], (xt, y, 0), UZ, 'zinc', 12, False)
            L.cyl((xt, y, top-12), (xt, y, top), 1.6, 'acier', 5)
        else:
            L.rev([(r*.9, top-36), (r*1.45, top-20), (r*1.3, top-14), (r*.9, top-14)], (xt, y, 0), UZ, m, 12, False); L.rev([(r*1.6, top-9), (.2, top)], (xt, y, 0), UZ, 'fonte', 10)
            for a in (0, math.pi): L.cyl((xt+r*math.cos(a), y, top-18), (xt+r*1.3*math.cos(a), y, top-8), 1.4, 'fer_noir', 4)
        L.rev([(r*1.06, top-37), (.1, top-35)], (xt, y, 0), UZ, 'trou', 10, False)
        L.rev([(r-1, top-58), (r+1.6, top-57), (r+1.6, top-45), (r-1, top-44)], (xt, y, 0), UZ, 'braise', 14, False)      # la lueur de tirage
        for q in (top-62, top-41): L.rev([(r-1, q-3), (r+5, q-3), (r+5, q+3), (r-1, q+3)], (xt, y, 0), UZ, 'laiton', 14, False)
        for a in range(8): t = a*math.tau/8; L.cyl((xt+(r+3)*math.cos(t), y+(r+3)*math.sin(t), top-62), (xt+(r+3)*math.cos(t), y+(r+3)*math.sin(t), top-41), 1.4, 'fer_noir', 4)
        if h > 300: haubans(L, xt, y, z+h*.68, r)
    L.fin()
CH = [(70, 862, 1440), (-190, 760, 1370), (200, 600, 1290), (-70, 490, 1205), (-205, 340, 1125), (55, 290, 1045), (200, 210, 965)]   # un escalier de sept, lisible de la rue
for k, (x, y, t) in enumerate(CH):
    cheminee_k(x, y, t, k)
    vapeur((x+(26 if k == 4 else 0), y, t+4), (0, 0, 1), .8 if k == 0 else .4, .24, 1.1, 'fumee', 0)
# rail de visite sur le faîtage, garde-neige
L = Lot('Rail_toit'); zf = HC+FL+18
L.boite(-3, 3, 120, 900, zf, zf+4, 'fer_noir'); [L.boite(-2, 2, y-2, y+2, zf-14, zf+1, 'fer_noir') for y in range(130, 900, 120)]; L.boite(-8, 8, 400, 418, zf+3, zf+9, 'acier'); L.boite(-4, 4, 898, 904, zf, zf+14, 'peinture_rouge'); L.fin()
for s in (-1, 1):
    L = Lot('Garde_neige_%d' % (s+1))
    for y in np.arange(150, 940, 90):
        x = s*232; L.boite(x-3, x+3, y-3, y+3, toit(x)+2, toit(x)+20, 'bronze')
    for y0, y1 in ((146, 420), (430, 604 if s > 0 else 700), (640 if s > 0 else 730, 930)): L.cyl((s*232, y0, toit(232)+17), (s*232, y1, toit(232)+17), 1.6, 'fer_noir', 5)
    L.fin()

# =========================================================== BALANCIER D'ENSEIGNE (devant le pignon)
BX, BY, BZ = 30., 30., 492.
L = Lot('Potence_balancier')
L.boite(BX-12, BX+12, YF-6, YF+6, HC-46, BZ+46, 'fonte'); [L.boulon((BX+a, YF-6, z), -UY, 2.6) for a in (-7, 7) for z in (HC-34, BZ+32)]
L.barreau((BX, YF, BZ+10), (BX, BY-6, BZ+10), 7, 10, 'fer_noir', UZ); L.barreau((BX, YF, HC-30), (BX, BY+8, BZ), 5, 6, 'fer_noir', UX)
for s in (-1, 1): L.boite(BX-9, BX+9, BY+s*9-3, BY+s*9+3, BZ-12, BZ+20, 'fonte')
L.rev([(9, -16), (9, 16)], (BX, BY, BZ), UY, 'bronze', 12); L.fin()
B = Lot('Balancier_enseigne')
B.cyl((BX, BY-18, BZ), (BX, BY+18, BZ), 4.5, 'acier_poli', 10)
B.boite(BX-236, BX+118, BY-3, BY+3, BZ-5, BZ+5, 'fer_noir')
B.barreau((BX-232, BY, BZ+4), (BX, BY, BZ+40), 2.4, 2.4, 'fer_noir', UY); B.barreau((BX+114, BY, BZ+4), (BX, BY, BZ+40), 2.4, 2.4, 'fer_noir', UY); B.cyl((BX, BY, BZ), (BX, BY, BZ+40), 2.6, 'fer_noir', 6)
for x in (BX-224, BX-40):
    for j in range(7): B.boite(x-1.2 if j % 2 else x-.5, x+1.2 if j % 2 else x+.5, BY-.5 if j % 2 else BY-1.4, BY+.5 if j % 2 else BY+1.4, BZ-6-(j+1)*4.6, BZ-6-j*4.6, 'mailles')
zs = BZ-38
B.boite(BX-245, BX-19, BY-2, BY+2, zs-78, zs, 'tole'); [B.boite(BX-249, BX-15, BY-3.4, BY+3.4, q-2.4, q+2.4, 'laiton_mat') for q in (zs, zs-78)]; [B.boite(x-2.4, x+2.4, BY-3.4, BY+3.4, zs-78, zs, 'laiton_mat') for x in (BX-245, BX-19)]
B.rivets([(x, BY-3.5, q) for x in np.arange(BX-236, BX-20, 36) for q in (zs, zs-78)], -UY, 1.6, 'acier')
# contrepoids : la grande burette de l'enseigne, pendue par son anse, long bec levé
cx = BX+108
B.cyl((cx, BY, BZ-4), (cx, BY, BZ-28), 1.8, 'acier', 6)
B.tube([(cx-18, BY, BZ-50), (cx-20, BY, BZ-30), (cx, BY, BZ-24), (cx+20, BY, BZ-30), (cx+18, BY, BZ-50)], 3, 'laiton', 6)
B.rev([(.3, -124), (32, -122), (38, -114), (38, -72), (32, -62), (15, -50), (10, -48), (10, -42), (13, -40), (13, -36), (.3, -32)], (cx, BY, BZ), UZ, 'cuivre', 18)
for q, rr in ((-112, 38.6), (-74, 38.6), (-61, 32.4)): B.rev([(rr-1, q-3), (rr+1.8, q-3), (rr+1.8, q+3), (rr-1, q+3)], (cx, BY, BZ), UZ, 'laiton', 18, False)
B.rivets([(cx+39*math.cos(t), BY+39*math.sin(t), BZ-92) for t in np.arange(3.5, 6.0, .35)], -UY, 2, 'laiton', True)
B.tube([(cx+28, BY, BZ-66), (cx+58, BY, BZ-52), (cx+96, BY, BZ-22), (cx+108, BY, BZ-18)], 4.6, 'laiton_mat', 8)
B.rev([(4, -4), (7, 3), (6, 5)], (cx+108, BY, BZ-18), V3((1, 0, .35)).normalized(), 'laiton', 10, False)
# les sept cheminées en réduction, sur le fléau : le nom se lit sans la lettre
for i, (h, r) in enumerate(((58, 9), (50, 7.5), (44, 8), (38, 6.5), (32, 7.5), (27, 6), (22, 7))):
    x = BX-214+i*30.; m = ('laiton', 'cuivre', 'laiton_mat')[i % 3]
    B.boite(x-r-2, x+r+2, BY-13, BY+1, BZ+2, BZ+7, 'fer_noir')
    B.rev([(r, 5), (r*.82, h)], (x, BY-7, BZ), UZ, m, 10, False)
    B.rev([(r*.8, h-5), (r*1.45, h-1), (r*1.45, h+3), (r*.5, h+9), (.2, h+10)], (x, BY-7, BZ), UZ, 'laiton', 10, False)
    B.rev([(r*.9, h*.45), (r*1.15, h*.45+4), (r*.85, h*.45+8)], (x, BY-7, BZ), UZ, 'fer_noir', 10, False)
oB = B.fin()
eB = anime(oB, Matrix(), (BX, BY, BZ), (0, 1, 0), 'bat', .16, .055, 0, nom='balancier_enseigne')
panneau('ens_sept_cheminees', (BX-132, BY-2.6, zs-39), (0, -1, 0), 216, parent=eB)
panneau('ens_sept_cheminees', (BX-132, BY+2.6, zs-39), (0, 1, 0), 216, parent=eB)
L = Lot('Col_enseigne'); L.tube([(BX-190, YF, zs-18), (BX-190, 66, zs+24), (BX-170, 44, zs+40)], 1.8, 'laiton_mat', 6); L.cyl((BX-190, YF-6, zs-18), (BX-190, YF+4, zs-18), 4, 'fonte', 8); L.rev([(2, 2), (8, -4), (9, -9)], (BX-170, 44, zs+40), V3((0, -.3, 1)).normalized(), 'peinture_verte', 12, False); L.fin()
lampe((BX-160, 40, zs+30), 55, portee=6, d=(.1, -.1, -1), angle=140, groupe='rue')

# =========================================================== W. LA TOUR DU MOULIN À GRÉSIL
HW = 940.; WX = (XW0+XW1)/2
MW = pan((WX, 0, 0))
bM = baie(0, 36, 318, 322, 'cintre', verre='verre')
bW1 = baie(-132, 500, 72, 150, 'cintre'); bW2 = baie(132, 470, 72, 120, 'arc', 16); bW3 = baie(-132, 720, 72, 110, 'arc', 14); bW4 = baie(134, 690, 66, 66, 'rond')
mur(MW, 420, HW, [bM, bW1, bW2, bW3, bW4], 'brique', 36, pas=240., detail=1)
def claire_voie(M, b, pas=46.):
    L = Lot('Claire_voie', M); a = b['x']-b['l']/2; c = b['x']+b['l']/2; top = b['z']+b['h']; zr = top-b['f']
    for u in np.arange(a+pas, c-4, pas): L.boite(u-1.6, u+1.6, 12, 15, b['z']-1, zr+math.sqrt(max(0, (b['l']/2)**2-(u-b['x'])**2))+1 if b['f'] else top+1, 'fer_noir', '-z+z')
    for q in (b['z']+118, zr): L.boite(a-1, c+1, 11, 16, q-2.2, q+2.2, 'fer_noir', '-x+x')
    L.boite(a-1, c+1, 8, 18, b['z']-2, b['z']+5, 'fonte', '-x+x')
    L.fin()
claire_voie(MW, bM)
eclairer(MW, bW1, 4, (2, 3), .8); eclairer(MW, bW2, 5, (2, 3), .1, .3); eclairer(MW, bW3, 6, (2, 2), .9); oeil_de_boeuf(MW, bW4, 2, 1.)
soubassement(MW, 420, 36, 8, 'pierre', [bM])
bandeau(MW, 420, 408, 'pierre', 'larmier'); bandeau(MW, 420, 662, 'brique', 'dents', [bW2]); corniche(MW, 420, HW-36, 30, 56, 'brique', '', 110)
chaine_angle(MW, 420, 40, HW-40, 'g', 'pierre')
pilastre(MW, -188, 40, 400, 30, 12); pilastre(MW, 188, 40, 400, 30, 12); pilastre(MW, -188, 420, HW-80, 26, 8, chapiteau=True)
# loge et machine
loge(MW, 0, 0, 352, 390, 270, 36, 'brique_vernissee', 170)
mv = machine_a_volant(MW, -72, 8, 78, 132, tours=.42, cote=1, axe_z=96, vapeur_=True, detail=1)
# tamis à trois calibres, secoué par la bielle : trémie, grilles, trois bacs
L = Lot('Tremie', MW)
L.add('tole', [(20, 190, 300), (150, 190, 300), (150, 290, 300), (20, 290, 300), (65, 220, 216), (105, 220, 216), (105, 258, 216), (65, 258, 216)], [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]); L.boite(18, 152, 188, 192, 296, 306, 'fer_noir'); L.boite(78, 92, 250, 286, 200, 392, 'fer_noir')
L.boite(15, 155, 286, 292, 296, 390, 'tole'); L.fin()
T = Lot('Tamis', MW)
for i, q in enumerate((196, 166, 136)): T.boite(30+i*10, 160+i*4, 192, 270, q, q+3, ('mailles', 'fer_noir', 'mailles')[i]); [T.boite(30+i*10, 160+i*4, y, y+3, q, q+12, 'laiton_mat') for y in (192, 267)]
for x in (44, 150): T.cyl((x, 232, 136), (x, 232, 200), 2.4, 'acier', 6)
anime(T.fin(), MW, (90, 232, 170), (1, 0, 0), 'glisse', 1.3, 4, 0, nom='tamis')
L = Lot('Bacs_gresil', MW)
for i, (x, h) in enumerate(((40, 60), (100, 48), (150, 36))):
    L.boite(x-24, x+24, 196, 260, 0, h, 'tole_rouillee', '-z'); L.boite(x-26, x+26, 194, 262, h-4, h, 'fer_noir', '-z'); L.add('charbon', [(x-22, 198, h-.6), (x+22, 198, h-.6), (x+22, 258, h-.6), (x-22, 258, h-.6), (x, 228, h+22-i*5)], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)])
    for q in (-18, 18): L.boite(x+q-2, x+q+2, 192, 196, 2, h-4, 'fer_noir')
L.boite(-170, -130, 270, 300, 0, 204, 'fonte', '-z'); L.cyl((-150, 270, 150), (-150, 262, 150), 16, 'laiton', 12); L.fin()
cadran(base3((WX-150, 271, 186), UX, -UY), 12, 8, 6, 3.6, animer=(.3, 2.2))
# grille au pied de la baie, rail de garde poli
L = Lot('Garde_baie', MW)
for u in np.arange(-150, 151, 20): L.cyl((u, -9, 36), (u, -9, 112), 1.3, 'fer_noir', 5)
L.cyl((-164, -10, 114), (164, -10, 114), 3, 'laiton', 8); L.cyl((-160, -9, 62), (160, -9, 62), 1.6, 'fer_noir', 5); [L.boite(s*164-3, s*164+3, -10, 4, 108, 120, 'fonte') for s in (-1, 1)]; L.col(-160, 160, -12, 0, 0, 114); L.fin()
ancre('interaction', (WX, -40, 112), (0, -1, 0), action='regarder')
# noria : le charbon monte du moulin au silo
nz = noria(MW, 8, 392, 862, 56, 96, .17, 62, charge='charbon', detail=1)
# retour des parois : mur ouest (mitoyen), est au-dessus de la salle, fond
mur(pan((XW0, 360, 0), (-1, 0, 0)), 720, HW, [], 'brique', 30, col=True, pas=600.)
ME = pan((XW1, 360, 0), (1, 0, 0))
b1 = baie(-150, 560, 72, 140, 'arc', 14); b2 = baie(120, 600, 64, 120, 'cintre'); b3 = baie(150, 780, 60, 60, 'rond')
mur(ME, 720, HW, [b1, b2, b3], 'brique', 34, pas=300., col=False); eclairer(ME, b1, 8, (2, 3), .7); eclairer(ME, b2, 9, (2, 3), .2); oeil_de_boeuf(ME, b3, 3, .6)
bandeau(ME, 720, 662, 'brique', 'dents'); corniche(ME, 720, HW-36, 24, 56, 'brique', '', 140)
rapiecage(ME, 40, 480, 90, 56, 'tole_rouillee', 12)
L = Lot('Collision_W'); L.col(XW0, XW1, 30, 36, 0, 40); L.fin()
boite_col((XW1-15, YF/2+18, HC/2), (30, YF+36, HC))                       # le retour de la tour devant la salle
boite_col((XW1-15, 420, HC/2), (30, 560, HC))
MN = pan((WX, 720, 0), (0, 1, 0)); bn = baie(0, 560, 80, 140, 'arc', 14); mur(MN, 420, HW, [bn], 'brique', 38, pas=300.); eclairer(MN, bn, 4, (2, 3), .5)
terrasse(XW0+20, XW1-20, 24, 696, HW-20, 46, 'bitume', 'brique', 'zinc', 22, col=False)
# --- arrivée de vapeur : monte de la rue, vanne et manomètre à hauteur d'œil, entre dans la loge par la baie
L = Lot('Arrivee_vapeur', MW)
AV = [(-181, -26, 0), (-181, -26, 236), (-168, -26, 258), (-136, -26, 262), (-124, -14, 262), (-124, 46, 262), (-108, 92, 236), (-96, 130, 210)]
L.tube(AV, 10, 'toile', 10)                                                   # calorifuge de toile d'amiante
L.rev([(19, 0), (19, 6), (11, 10)], (-181, -26, 0), UZ, 'fonte', 12, False); L.col(-193, -169, -38, -12, 0, 200)
for z in (44, 82, 176, 214): L.rev([(9.6, -3), (11.8, -3), (11.8, 3), (9.6, 3)], (-181, -26, z), UZ, 'fer_noir', 12, False)
for z in (60, 196): L.boite(-185, -177, -20, 2, z-3, z+3, 'fer_noir'); L.rev([(14, -2.5), (14, 2.5)], (-181, -26, z), UZ, 'fer_noir', 12, False)
L.rev([(12, -13), (16, -9), (16, 9), (12, 13)], (-181, -26, 128), UZ, 'laiton', 12, False)
L.cyl((-181, -26, 154), (-181, -40, 154), 3, 'laiton', 8)
L.rev([(9.6, -4), (13, -4), (13, 4), (9.6, 4)], (-124, -2, 262), UY, 'laiton_mat', 12, False)
L.fin()
volant((WX-181, -44, 128), (0, -1, 0), 15, tige=8)
cadran(base3((WX-181, -40, 154), UX, -UY), 11, 10, 7, 5.2, animer=(.3, 1.7))
vapeur((WX-181, -38, 108), (0, -1, -.6), .3, .1, .5, 'vapeur', .35)
# échappement : du dessus de la baie au-delà de la corniche, à gauche de la noria
L = Lot('Echappement_moulin', MW)
L.boite(-82, -42, -20, 2, 352, 384, 'fonte'); L.rivets([(-62+a, -19.8, z) for a in (-14, 14) for z in (358, 378)], -UY, 2, 'laiton')
L.tube([(-62, -8, 372), (-62, -24, 398), (-62, -24, 862), (-62, -46, 898), (-62, -46, HW+84)], 12, 'tole_rouillee', 10)
for z in (432, 560, 690, 820, 990): yy = -24 if z < 880 else -46; L.rev([(11.6, -3.5), (14.6, -3.5), (14.6, 3.5), (11.6, 3.5)], (-62, yy, z), UZ, 'fer_noir', 12, False); L.boite(-66, -58, yy+11, 2, z-3, z+3, 'fer_noir')
L.rev([(13, HW+80), (21, HW+88), (21, HW+92), (13, HW+92)], (-62, -46, 0), UZ, 'fonte', 12, False); L.rev([(25, HW+104), (.3, HW+120)], (-62, -46, 0), UZ, 'zinc', 12, False)
for s_ in (-1, 1): L.cyl((-62+s_*14, -46, HW+88), (-62+s_*18, -46, HW+112), 1.6, 'fer_noir', 5)
L.fin()
vapeur((WX-62, -46, HW+96), (0, -.3, 1), .7, .3, 1., 'vapeur', 0)
# transmission du moulin : renvoi d'angle, arbre vertical, boîte haute, deux roues vers la manivelle de la noria
zt = 920.
L = Lot('Transmission_noria', MW)
for x0, x1, z0, z1, y0 in ((76, 112, 354, 394, -74), (78, 108, zt-74, zt-40, -72)):
    L.boite(x0, x1, y0, 2, z0, z1, 'fonte'); L.boite(x0-3, x1+3, y0-2, y0+4, z0+(z1-z0)/2-4, z0+(z1-z0)/2+4, 'fer_noir')
    L.rivets([(x, y0+.3, z) for x in (x0+7, x1-7) for z in (z0+7, z1-7)], -UY, 2.4, 'laiton')
L.cyl((93, -56, 392), (93, -56, zt-68), 5, 'acier_poli', 10)
L.cyl((40, -56, zt), (66, -56, zt), 3.2, 'acier_poli', 8); L.cyl((66, -56, zt-48), (82, -56, zt-48), 3.6, 'acier_poli', 8)
for z, r in ((zt, 4.4), (zt-48, 6.4)): L.cyl((56, -56, z), (73, -56, z), r, 'laiton_mat', 10)                      # moyeux clavetés
for z in (470, 600, 730): L.rev([(8, -7), (10, -5), (10, 5), (8, 7)], (93, -56, z), UZ, 'bronze', 10, False); L.boite(89, 97, -48, 2, z-4, z+4, 'fer_noir'); L.boite(83, 103, -2, 2, z-12, z+12, 'fonte')
L.fin()
M_ = Lot('Manchons', MW)
for z in (428, 534, 668, 800): M_.rev([(5, -12), (9.5, -10), (9.5, 10), (5, 12)], (93, -56, z), UZ, 'laiton', 8, False); M_.boite(93+8, 93+12, -58.4, -53.6, z-7, z+7, 'fer_noir'); M_.boite(93-12, 93-8, -58.4, -53.6, z-7, z+7, 'fer_noir')
anime(M_.fin(), MW, (93, -56, 600), (0, 0, 1), 'tourne', .283, nom='arbre_noria')
train('Train_noria', MW@base3((64, -56, zt-48), UY, UX), [(2, 18, 30, math.pi/2)], .283, ep=12)

# --- couronnement : silo à grésil, citerne des condensats, ventilateur, palan
ZT = HW-18
SX, SY = -520., 190.
L = Lot('Silo')
for a in range(4): t = a*math.pi/2+math.pi/4; L.barreau((SX+112*math.cos(t), SY+112*math.sin(t), ZT), (SX+80*math.cos(t), SY+80*math.sin(t), ZT+150), 10, 10, 'fer_noir', UZ)
for a in range(4):
    t, u = a*math.pi/2+math.pi/4, (a+1)*math.pi/2+math.pi/4; L.cyl((SX+104*math.cos(t), SY+104*math.sin(t), ZT+28), (SX+84*math.cos(u), SY+84*math.sin(u), ZT+132), 2, 'acier', 4)
L.rev([(16, ZT+60), (92, ZT+152), (96, ZT+160), (96, ZT+300), (92, ZT+306), (100, ZT+308), (14, ZT+368), (.3, ZT+372)], (SX, SY, 0), UZ, 'tole', 18)
for q in (168, 232, 294): L.rev([(95, q-4), (99, q-4), (99, q+4), (95, q+4)], (SX, SY, ZT), UZ, 'fer_noir', 18, False); L.rivets([(SX+99.5*math.cos(t), SY+99.5*math.sin(t), ZT+q) for t in np.linspace(3.4, 6.0, 8)], -UY, 2.4, 'laiton_mat')
L.boite(SX-18, SX+18, SY-101, SY-94, ZT+190, ZT+250, 'laiton_mat'); L.boite(SX-13, SX+13, SY-103, SY-100, ZT+196, ZT+244, 'verre_ambre')
L.cyl((SX, SY, ZT+362), (SX, SY, ZT+420), 8, 'fonte', 8); L.rev([(20, 0), (26, 8), (.3, 30)], (SX, SY, ZT+420), UZ, 'zinc', 12)
L.tube([(WX+8, -18, 866), (WX+8, -40, ZT+100), (SX+60, SY-86, ZT+270), (SX+40, SY-70, ZT+292)], 9, 'tole_rouillee', 8)      # goulotte de la noria au silo
L.fin()
citerne((-398, 540, ZT), 78, 140, 66, graine=8)
ventilateur((-640, 560, ZT), 34, 96, (0, -1, 0))
palan(MW, -150, 884, 90, 120)
depot(XW0+40, XW1-40, 40, 660, ZT+2, 7, 'neige', 3)
L = Lot('Lanterneau_W'); L.boite(-690, -600, 300, 440, ZT-4, ZT+44, 'fer_noir', '-z'); L.add('vitre_sale', [(-690, 300, ZT+44), (-600, 300, ZT+44), (-600, 370, ZT+84), (-690, 370, ZT+84), (-690, 440, ZT+44), (-600, 440, ZT+44)], [(0, 1, 2, 3), (3, 2, 5, 4)]); L.add('tole', [(-690, 300, ZT+44), (-690, 440, ZT+44), (-690, 370, ZT+84)], [(0, 1, 2)]); L.add('tole', [(-600, 440, ZT+44), (-600, 300, ZT+44), (-600, 370, ZT+84)], [(0, 1, 2)]); L.fin()

# =========================================================== E. LA MAISON D'EULALIE : alambic au rez, étage en encorbellement, tourelle
EX = (XE0+XE1)/2; YE = 56.; HE = 812.
ME_ = pan((EX, YE, 0))
bA = baie(-4, 56, 270, 292, 'cintre', verre='verre')
mur(ME_, 420, 420, [bA], 'brique', 36, detail=1, pas=200.)
claire_voie(ME_, bA, 54.)
soubassement(ME_, 420, 56, 9, 'pierre', [], onglets='d'); chaine_angle(ME_, 420, 60, 400, 'd', 'pierre')
bandeau(ME_, 420, 400, 'pierre', 'larmier', onglets='d')
E1 = baie(-110, 480, 70, 130, 'arc', 14); E2 = baie(95, 690, 56, 78, 'droit')
mur(ME_, 420, HE-420, [E1, E2], 'brique', 36, z=420, pas=240., col=False)
eclairer(ME_, E1, 14, (2, 3), .9); eclairer(ME_, E2, 15, (2, 2), .1)
corniche(ME_, 420, HE-30, 30, 54, 'brique', 'd', 100)
eb = encorbellement(ME_, 30, 470, 300, 250, 86, 'FOF', 'presses', mat='tole', toit=True, graine=9, allumee=.7)
# angle venelle : tourelle en cul-de-lampe
tourelle((XE1-32, YE+44, 0), 66, 440, 'ronde', 'cone', z0=470, niveaux=2, graine=6, allumee=.8)
# mur venelle (lierre sur x=720), cour, fond
MV = pan((XE1, (YE+620)/2, 0), (1, 0, 0)); v1 = baie(-20, 130, 62, 110, 'arc', 12); v2 = baie(170, 500, 70, 130, 'arc', 14); v3 = baie(-140, 560, 60, 100, 'droit')
mur(MV, 620-YE, HE, [v1, v2, v3], 'brique', 36, pas=200.); eclairer(MV, v1, 21, (2, 3), .5, .25); eclairer(MV, v2, 22, (2, 3), .8); eclairer(MV, v3, 23, (2, 2), .2)
soubassement(MV, 620-YE, 56, 7, 'pierre', [], onglets='g'); bandeau(MV, 620-YE, 400, 'brique', 'dents', onglets='g'); corniche(MV, 620-YE, HE-30, 22, 54, 'brique', 'g', 120)
MVN = pan((EX, 620, 0), (0, 1, 0)); n1 = baie(40, 500, 80, 140, 'arc', 14); mur(MVN, 420, HE, [n1], 'brique', 38, pas=300.); eclairer(MVN, n1, 24, (2, 3), .4)
mur(pan((XE0, 310+YE/2, 0), (-1, 0, 0)), 620-YE, HE, [], 'brique', 30, pas=300., col=False)
boite_col((XE0+15, (YE+YF+36)/2, HC/2), (30, YF+36-YE, HC))
# toit E : pan de zinc qui descend vers la rue, lucarne, souche, cheminée d'alambic
terrasse(XE0, XE1-10, YE+6, 610, HE-20, 0, 'bitume', 'brique', 'zinc', 20, col=False, sauf='av ar g d')
T, S_ = pan_zinc(pan((EX, 40, 0)), 420, 270, 38, z=HE+22, g=60, d=60, graine=8)
T2, S2 = pan_zinc(pan((EX, 580, 0), (0, 1, 0)), 420, 270, 38, z=HE+22, g=60, d=60, graine=9)
L = Lot('Faite_E'); zE = HE+22+270*math.tan(math.radians(38)); L.cyl((XE0+60, 310, zE), (XE1-60, 310, zE), 7, 'zinc', 8)
for s, x0 in ((-1, XE0), (1, XE1)):
    xi = x0-s*60; L.add('zinc', [(x0, 40, HE+22), (x0, 580, HE+22), (xi, 310, zE)], [(0, 1, 2) if s > 0 else (1, 0, 2)])
L.boite(XE0+4, XE1-4, 40, 580, HE+4, HE+24, 'brique', '-z'); L.fin()
lucarne(pan((EX, 112, 0)), -50, HE+76, 100, 110, 130, 38, 1., 5)
souche((XE1-120, 420, HE+136), 110, 56, 190, 2, 'brique', 'mixte', graine=17, fumee=1)
gouttiere(pan((EX, 40, 0)), 420, HE+22, 10, graine=12)
descente(ME_, -188, 0, HE-30, 5.5, graine=9)
# --- la loge de l'alambic
loge(ME_, -4, 40, 290, 322, 250, 36, 'brique_vernissee', 140)
AX, AY = EX-34, 205.
L = Lot('Fourneau')
L.boite(AX-80, AX+80, AY-70, AY+70, 0, 100, 'brique', '-z', col=False); L.boite(AX-86, AX+86, AY-76, AY+76, 96, 108, 'fonte')
L.boite(AX-34, AX+34, AY-74, AY-70, 16, 66, 'fonte'); L.boite(AX-26, AX+26, AY-75, AY-73, 24, 56, 'trou'); L.boite(AX-24, AX+24, AY-74.6, AY-72.6, 26, 34, 'braise')
for u in np.arange(-24, 25, 8): L.cyl((AX+u, AY-76, 22), (AX+u, AY-76, 60), 1.2, 'fer_noir', 5)
L.boite(AX-40, AX+40, AY-90, AY-70, 0, 6, 'tole_rouillee'); L.add('charbon', [(AX-30, AY-88, 6), (AX+10, AY-92, 6), (AX-4, AY-74, 6), (AX-12, AY-84, 24)], [(0, 1, 3), (1, 2, 3), (2, 0, 3)])
L.rev([(52, 108), (70, 128), (74, 160), (62, 192), (36, 212), (22, 222), (22, 244), (30, 248), (30, 254), (14, 268), (9, 276)], (AX, AY, 0), UZ, 'cuivre', 22)
for q, rr in ((132, 71), (168, 73), (212, 37)): L.rev([(rr-1, q-3), (rr+2.4, q-3), (rr+2.4, q+3), (rr-1, q+3)], (AX, AY, 0), UZ, 'laiton_mat', 22, False); L.rivets([(AX+(rr+2.6)*math.cos(t), AY+(rr+2.6)*math.sin(t), q) for t in np.arange(3.6, 5.9, .3)], -UY, 1.6, 'laiton', True)
L.cyl((AX+52, AY-55, 160), (AX+52, AY-70, 160), 3, 'laiton', 6); L.cyl((AX+52, AY-70, 160), (AX+52, AY-70, 118), 2, 'laiton', 6)
L.fin()
barre('Prise_mano', (AX-30, AY-25, 196), (AX-74, AY-73, 196), 2.2, 'laiton')
cadran(base3((AX-56, AY-70, 196), UX, -UY), 14, 10, 7, 4.2, animer=(.25, 3.1))
lampe((AX, AY-100, 46), 40, (1., .35, .12), 4, groupe='forge')
vapeur((AX+52, AY-72, 118), (0, -1, -.5), .3, .08, .5, 'goutte', .5)
L = Lot('Jarres_alambic')
for i, (dx, r, h) in enumerate(((96, 24, 66), (122, 16, 44))):
    L.rev([(r*.6, 0), (r, h*.2), (r, h*.66), (r*.45, h*.85), (r*.4, h), (.2, h+2)], (EX+dx, 150+i*30, 40), UZ, 'fer_blanc' if i else 'cuivre', 12)
    L.boite(EX+dx-r-3, EX+dx+r+3, 150+i*30-r-3, 150+i*30+r+3, 36, 41, 'fonte', '-z')
L.boite(EX+80, EX+140, 100, 230, 0, 40, 'fonte', '-z'); L.fin()
# --- le col de cygne : sort au-dessus de la baie, traverse la façade, descend au serpentin
A = Lot('Alambic_traversant')
V_ = [(AX, AY, 270), (AX, AY, 320), (AX, AY-60, 366), (AX, 96, 372), (AX, 32, 372), (AX-70, 30, 372), (XE0+10, 30, 356), (250, 72, 346), (150, 80, 342), (60, 80, 338), (-20, 80, 330), (-110, 80, 312), (-196, 80, 308), (-240, 76, 300)]
A.tube(V_, 11, 'cuivre', 12)
for p, d in (((AX, AY, 296), UZ), ((AX, 74, 372), UY), ((XE0+40, 36, 360), UX), ((120, 80, 340), UX), ((-60, 80, 322), UX)): A.rev([(17, -3.4), (17, 3.4)], p, d, 'laiton_mat', 12); A.rivets([V3(p)+V3(d).normalized()*3.6+V3(d).orthogonal().normalized()*14], V3(d), 1.8, 'acier')
for x in (240, 90, -55, -190): A.cyl((x, 80, 320), (x, YF+2, 320), 2.6, 'fer_noir', 6); A.boite(x-4, x+4, 76, 84, 316, 334 if x > 0 else 312, 'fer_noir'); A.boite(x-9, x+9, YF-3, YF+1, 308, 334, 'fonte')
# serpentin refroidisseur en façade, dans son bac à eau de neige
sx, sy = -247., 66.
pts = [(sx+28*math.cos(t), sy+28*math.sin(t)*.9, 296-t*5.4) for t in np.arange(0, 6.3*math.pi, math.pi/5)]
A.tube(pts, 6, 'cuivre', 8)
for a in (0, 2.1, 4.2): A.cyl((sx+33*math.cos(a), sy+30*math.sin(a), 168), (sx+33*math.cos(a), sy+30*math.sin(a), 300), 2, 'laiton_mat', 6)
A.rev([(38, 150), (40, 156), (40, 194), (36, 198), (33, 198), (33, 158)], (sx, sy, 0), UZ, 'tole', 14, False); A.rev([(34, 190), (.3, 190)], (sx, sy, 0), UZ, 'verre', 14, False)
for q in (162, 190): A.rev([(39, q-2.4), (42, q-2.4), (42, q+2.4), (39, q+2.4)], (sx, sy, 0), UZ, 'fer_noir', 14, False)
A.boite(sx-30, sx+30, sy, YF+2, 142, 150, 'fer_noir'); A.barreau((sx, sy, 144), (sx, YF, 96), 5, 5, 'fer_noir', UX)
A.tube([(sx, sy, 190), (sx+28, sy-4, 182), (sx+14, sy, 130), (sx+14, YF+14, 122)], 4.4, 'cuivre', 8)       # vers le fût, à travers le mur
A.rev([(8, -3), (8, 3)], (sx+14, YF-2, 123), UY, 'laiton_mat', 10)
A.fin()
volant((-60, 80, 340), (0, -1, 0), 13)
volant((AX, 32, 388), (0, -1, 0), 12)
vapeur((XE0+10, 24, 372), (0, -.4, 1), .5, .15, .9, 'vapeur', .35); vapeur((sx, sy-30, 196), (0, -.3, 1), .3, .2, .4, 'vapeur', 0)

# =========================================================== LA COUR : le mur bas sur la venelle, la trappe à seaux
MQ = pan((XE1, (620+YC)/2, 0), (1, 0, 0))
mur(MQ, YC-620, 300, [bq := baie(30, 0, 104, 228, 'arc', 16)], 'brique', 30, pas=240.)
bandeau(MQ, YC-620, 300, 'pierre', 'plat')
L = Lot('Grille_cour', MQ)
for u in np.arange(-168, 169, 13): L.cyl((u, 14, 298), (u, 14, 372+10*math.cos(u*.05)), 1.3, 'fer_noir', 5)
L.cyl((-178, 14, 356), (178, 14, 356), 2.2, 'fer_noir', 6)
for u in np.arange(-22, 84, 11): L.cyl((u, 14, 0), (u, 14, 226), 1.6, 'fer_noir', 5)
for q in (40, 140, 210): L.boite(-24, 84, 12, 17, q, q+5, 'fer_noir')
L.boite(52, 68, 8, 15.4, 112, 126, 'laiton'); L.col(-22, 84, 10, 18, 0, 228); L.fin()
def seaux(cx, cy, n, k):
    L = Lot('Seaux_%d' % k)
    for i in range(n):
        x, y = cx+(i % 2)*52, cy+(i//2)*54
        L.rev([(20, 0), (25, 44), (26, 46), (23, 46), (21, 40)], (x, y, 0), UZ, ('tole_rouillee', 'tole', 'fer_blanc')[i % 3], 12, False); L.rev([(22.4, 42), (.3, 46)], (x, y, 0), UZ, 'charbon', 12, False)
        L.tube([(x-24, y, 44), (x-12, y, 64), (x+12, y, 64), (x+24, y, 44)], 1, 'acier', 5)
    L.fin()
seaux(600, 700, 5, 1); seaux(-640, 800, 4, 2)
boite_col((625, 750, 25), (110, 160, 50))
faisceau(pan((-300, 848, 0), (-1, 0, 0)), 250, 210, (9., 6.), (), (), graine=3)
reservoir((-520, 850, 0), 250, 68, 90, 0, graine=12)
boite_col((-520, 850, 100), (260, 140, 200))

# =========================================================== R. LA RÉSERVE (rue des Rivets) : sheds, porte de derrière
RH = 600.; YR = 1870.; RY = (YC+YR)/2
MR = pan((0, YR, 0), (0, 1, 0))
ar = motif_facade(MR, 1440, 2, 'DQMG', 'cendre', 21, hn=240, rdc=360, arbre=False, tuyaux=True, onglets='g', allumee=.35, detail=0, largeurs=None)
print('nus arrière', ar['nus'])
rh = ar['mur']
MRE = pan((720, RY, 0), (1, 0, 0))
re_ = motif_facade(MRE, YR-YC, 2, 'FTF', 'cendre', 4, hn=240, rdc=360, arbre=False, tuyaux=False, onglets='g', allumee=.35, detail=0)
print('nus venelle', re_['nus'])
mur(pan((-720, RY, 0), (-1, 0, 0)), YR-YC, rh, [], 'brique', 30, pas=600.)
MF = pan((0, YC, 0)); f1 = baie(-520, 430, 90, 120, 'arc', 14); f2 = baie(520, 420, 90, 130, 'arc', 14)
mur(MF, 1440, rh, [f1, f2, baie(35, 0, 156, 236, 'arc', 16, True)], 'brique', 34, pas=300., col=False, relief=3.)
eclairer(MF, f1, 30, (2, 3), .7); eclairer(MF, f2, 31, (2, 3), .3)
bandeau(MF, 1440, rh-90, 'brique', 'dents')
boite_col((-515, YC+17, 300), (410, 34, 600)); boite_col((520, YC+17, 300), (400, 34, 600))
sheds(-700, 700, YC+20, YR-20, rh-8, 3, 186, 'brique', allumee=.6, graine=7)
L = Lot('Porte_derriere'); L.boite(-706, 706, YC+10, YR-4, rh-26, rh-10, 'bitume', '-z'); L.fin()
ancre('interaction', (-ar['x'][1], YR+20, 120), (0, 1, 0), action='regarder')
applique(MR, ar['x'][1]-110, 270, 'gaz', 70)
# monte-en-charge du charbon et évents au toit
bouquet_cheminees((-520, 1360, rh+40), (320, 250, 400), 19, graine=14, fumee=1)
ventilateur((470, 1500, rh+60), 36, 120, (0, 1, 0))

# sol des cours et de la venelle arrière ; les rideaux des sheds, pendus dans le vide, sont retirés
for o in [o for o in bpy.context.scene.objects if o.name.startswith(('Fenetre_toile', 'Fenetre_laine')) and (o.matrix_world@V3(o.bound_box[0])).y > YC]: bpy.data.objects.remove(o)
L = Lot('Sol_cours')
for x0, x1, y0, y1 in ((-718, -298, 716, YC+2), (298, 718, 616, YC+2), (-720, 720, YR-4, 1976)):
    L.boite(x0, x1, y0, y1, -8, .2, 'pave', '-z', col=True)
L.fin()

# =========================================================== hauteur d'oeil, façade sur rue
banc_veine(MW, -96, 130, graine=3)
boite_livrets(MC, -106, 112, 4)
L = Lot('Volet_prix'); L.boite(-288, -228, YF-6, YF+1, 92, 196, 'tole'); L.boite(-292, -224, YF-8, YF+1, 190, 199, 'fer_noir'); [L.boulon((x, YF-6.4, z), -UY, 1.8) for x in (-282, -234) for z in (98, 184)]
[L.boite(-280+i*3, -240-(i*7) % 11, YF-6.8, YF-6, 170-i*14, 172-i*14, 'porcelaine') for i in range(5)]; L.fin()
plaque_id((P+80, YF-6.2, 182), (0, -1, 0), [('AUX 7 CHEM.', 4.2), ('F-41 · n° 0386', 2.6)], 34, 15)
compteur(ME_, -176, 150, .55, graine=5)
affiche(ME_, 172, 150, 'tarif_seau', 40, y=0)
affiche(MC, 48, 130, 'tarif_burette', 30, y=-9)
bouche_purge(MW, -204+14, 24, debit=.8)
chasse_roue((XE1-20, 18, 0)); chasse_roue((XW0+22, -16, 0))
L = Lot('Bac_granules'); bx, by = 668., 14.
L.boite(bx-42, bx+42, by-22, by+30, 0, 70, 'tole_rouillee', '-z'); L.boite(bx-46, bx+46, by-26, by+34, 66, 74, 'fer_noir'); L.add('charbon', [(bx-38, by-20, 72), (bx+38, by-20, 72), (bx+38, by+26, 72), (bx-38, by+26, 72), (bx+6, by, 96)], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)])
L.rivets([(bx+a, by-22.5, z) for a in (-36, 0, 36) for z in (10, 56)], -UY, 2.2, 'fer_noir'); L.cyl((bx-32, by-28, 4), (bx+10, by-28, 98), 2, 'acier', 5); L.boite(bx-44, bx-24, by-34, by-20, 0, 8, 'acier'); L.col(bx-46, bx+46, by-26, by+34, 0, 74); L.fin()
for x, y, z in ((-258, YF-1, 214), (70, YF-1, 222)): lanterne((x, y-24, z+86), 14, 55, 7)
L = Lot('Crochets_lanternes')
for x, z in ((-258, 300), (70, 308)):
    L.barreau((x, YF+2, z), (x, YF-26, z), 3, 4, 'fer_noir', UZ); L.barreau((x, YF+2, z-30), (x, YF-20, z-2), 2, 2, 'fer_noir', UX); L.boite(x-6, x+6, YF-3, YF+1, z-36, z+8, 'fonte')
L.fin()
ancre('accroche', (250, YF-4, 300), (0, -1, 0), sorte='lanterne')
# plaque de rue : la place est réservée en x = 700, z = 310 (posée par le quartier)

# =========================================================== INTÉRIEUR
def cloison_salle(x, d):
    M = pan((x, (YI0+YI1)/2, 0), (d, 0, 0))
    cloison(M, YI1-YI0, 296, ep=14, mat='brique_vernissee', frise='email_bleu', plinthe='carreau_ciment')
cloison_salle(-210, 1); cloison_salle(210, -1)
MB = pan((0, YI1, 0))
mur(MB, 448, 300, [baie(35, 0, 150, 232, 'arc', 16, True)], 'brique_vernissee', 36, arcs='refractaire', appui=None)
voutains(-214, 214, YI0, YI1, 294, 143, 14, 'brique', 'fer_noir', 20)
L = Lot('Tirants_plafond')
for y in (300, 620): L.cyl((-212, y, 268), (212, y, 268), 1.6, 'fer_noir', 6); [L.boite(x-3, x+3, y-6, y+6, 260, 276, 'fonte') for x in (-208, 208)]
L.fin()
# --- renfoncement de jeu
L = Lot('Renfoncement')
L.boite(-42, 122, YI1+34, 1086, -6, .3, 'brique', '-z', col=True)
L.boite(-56, -40, YI1+34, 1096, 0, 250, 'brique_vernissee', col=True); L.boite(120, 136, YI1+34, 1096, 0, 250, 'brique_vernissee', col=True)
L.boite(-42, 122, 1080, 1096, 0, 250, 'brique_vernissee', col=True); L.boite(-42, 122, YI1+34, 1082, 236, 250, 'tole')
L.boite(-40, 120, 1077, 1080, 108, 120, 'email_bleu')
# jeu du Train sur tabouret de fonte
for a in range(3): t = a*2.1; L.barreau((40+20*math.cos(t), 1030+20*math.sin(t), 0), (40+9*math.cos(t), 1030+9*math.sin(t), 52), 4, 4, 'fonte', UX)
L.rev([(30, 52), (31, 55), (28, 58)], (40, 1030, 0), UZ, 'fonte', 14); L.boite(18, 62, 1014, 1046, 57, 60, 'laiton_mat')
for i in range(5): L.boite(21+i*8, 25+i*8, 1018, 1042, 59.6, 60.6, 'fer_noir')
for i in range(12): L.rev([(2.2, 0), (2.2, 1.4), (.2, 2)], (22+(i*13) % 37, 1017+(i*7) % 27, 60.6+(i % 3 == 0)*1.4), UZ, 'laiton' if i % 2 else 'fer_blanc', 8)
# clés de chauffeurs en tas
for i in range(7): a = i*.9; L.barreau((80+6*math.cos(a), 1010+5*math.sin(a), 61+i*.7), (80-13*math.cos(a), 1010-11*math.sin(a), 61+i*.7), 2.4, 1.2, 'acier', UZ)
L.rev([(18, 56), (19, 60), (.2, 60.6)], (80, 1010, 0), UZ, 'fonte', 12); L.cyl((80, 1010, 0), (80, 1010, 58), 3, 'fonte', 6); L.rev([(15, 0), (6, 4)], (80, 1010, 0), UZ, 'fonte', 10)
# cornet d'oreille et affiche des tournées
L.rev([(2, 0), (3, 26), (10, 40), (12, 43)], (-28, 1078, 170), V3((.3, -1, .1)).normalized(), 'laiton', 10, False); L.fin()
lanterne((40, 1024, 238), 18, 28, 4)
affiche(pan((40, 1080, 0)), 16, 140, 'menu_fonds', 46, y=0)

# --- comptoir à gouttière : 4 000 x 450 x 1 100, quatre tréteaux, jarre
CX0, CX1, CY0, CY1 = -126., -81., 330., 730.
L = Lot('Comptoir')
for y in (346, 468, 592, 714):
    for x in (CX0+6, CX1-6): L.barreau((x+(-4 if x < -103 else 4), y, 0), (x, y, 105), 6, 7, 'fonte', UY); L.boite(x-8, x+8, y-7, y+7, -.2, 2.6, 'fonte', '-z'); L.boulon((x, y-4.5, 2.6), UZ, 2)
    L.boite(CX0+2, CX1-2, y-3.4, y+3.4, 100, 106, 'fonte'); L.boite(CX0+8, CX1-8, y-2, y+2, 34, 39, 'fonte')
L.boite(CX0+.6, CX1-.6, CY0+.6, CY1-.6, 105.5, 108, 'fer_noir'); L.boite(CX0, CX1, CY0, CY1, 107.6, 110.2, 'laiton_mat')
for y in (452, 596): L.boite(CX1-19, CX1-2, y-24, y+24, 110, 110.5, 'laiton')           # plages claires aux coudes
L.cyl((CX1+1.4, CY0, 110), (CX1+1.4, CY1, 110), 2, 'laiton', 8)
# gouttière 3 x 2,5 en pente vers la jarre (fond de salle)
L.boite(CX1+2.4, CX1+5.4, CY0, CY1, 104.8, 105.6, 'laiton_mat'); L.boite(CX1+5, CX1+6, CY0, CY1, 105, 108.6, 'laiton_mat')
L.boite(CX1+1, CX1+7, CY1-2, CY1+8, 104, 107, 'laiton_mat')
L.boite(CX1+1, CX1+7, CY1+1, CY1+7, 103, 104.4, 'mailles')
L.col(CX0, CX1+6, CY0, CY1, 0, 110); L.fin()
L = Lot('Jarre_fonds'); jx, jy = CX1+3, CY1+5
L.rev([(10, 0), (17, 16), (18, 40), (12, 58), (7, 66), (10, 70), (8.6, 71), (6, 66)], (jx-2, jy+8, 0), UZ, 'fer_blanc', 14, False); L.rev([(16.4, 50), (.2, 50)], (jx-2, jy+8, 0), UZ, 'bitume', 14, False)
L.tube([(jx, jy, 103), (jx-1, jy+6, 92), (jx-2, jy+8, 72)], 1.1, 'laiton_mat', 5)
L.rev([(3.4, 70), (3.6, 76)], (jx-2, jy+8, 0), UZ, 'laiton_mat', 8, False); L.col(jx-20, jx+16, jy-10, jy+26, 0, 72); L.fin()
vapeur((jx-2, jy+8, 74), (0, 0, -1), .25, .02, .2, 'goutte', .6)
# sur le comptoir : godets, burette des fonds, balance, entonnoirs, chiffon de mailles, lampe de district
def godet(L, x, y, z, m='fer_blanc', r=4.4):
    L.rev([(r*.75, 0), (r, r*1.8), (r*.9, r*1.8), (r*.66, .6)], (x, y, z), UZ, m, 10, False); L.tube([(x, y-r, z+r*1.5), (x, y-r-3, z+r), (x, y-r*.8, z+r*.5)], .7, m, 4)
def burette(L, x, y, z, m='fer_blanc', e=1.):
    L.rev([(4.6*e, 0), (5.2*e, 2), (5.2*e, 11*e), (2*e, 15*e), (1.3*e, 21*e), (2*e, 22*e), (.2, 23*e)], (x, y, z), UZ, m, 9); L.tube([(x, y, z+13*e), (x+3*e, y, z+17*e), (x+7.6*e, y, z+19*e)], .8*e, 'laiton_mat', 4)
L = Lot('Service')
for x, y, m in ((-96, 368, 'fer_blanc'), (-112, 392, 'cuivre'), (-92, 420, 'fer_blanc'), (-116, 544, 'fer_blanc'), (-95, 672, 'cuivre')): godet(L, x, y, 110.2, m)
burette(L, -110, 640, 110.2, 'tole', 1.25); L.rev([(4, 28), (8, 30)], (-110, 640, 110.2), UZ, 'fer_blanc', 9, False)
for x, y in ((-108, 466), (-100, 486)): burette(L, x, y, 110.2, 'fer_blanc')
# balance à burettes
L.boite(-120, -98, 690, 722, 110, 114, 'fonte'); L.cyl((-109, 706, 113), (-109, 706, 142), 1.6, 'laiton', 6); L.boite(-110.5, -107.5, 686, 726, 140, 142.6, 'laiton')
for y in (688, 724):
    for a in (-1, 1): L.cyl((-109, y, 141), (-109+a*7, y, 125), .3, 'acier', 3, False)
    L.rev([(9, 123), (8, 125), (1, 123.6)], (-109, y, 0), UZ, 'laiton_mat', 12, False)
# lampe de district
L.rev([(9, 110), (10, 113), (4, 115)], (-112, 512, 0), UZ, 'laiton', 12); L.rev([(2, 114), (2, 143)], (-112, 512, 0), UZ, 'laiton', 8)
L.rev([(8, 134), (9.6, 137), (5.4, 138)], (-112, 512, 0), UZ, 'laiton', 12); L.rev([(5.4, 138), (7, 148), (5, 158), (2.4, 162)], (-112, 512, 0), UZ, 'verre_ambre', 14, False); L.rev([(1.6, 141), (3, 148), (.3, 155)], (-112, 512, 0), UZ, 'lampe', 8)
for a in range(4): t = a*math.pi/2+.7; L.tube([(-112+9*math.cos(t), 512+9*math.sin(t), 137), (-112+10*math.cos(t), 512+10*math.sin(t), 150), (-112, 512, 167)], .5, 'laiton_mat', 4)
# chiffon de mailles, fiole sans cachet sous le comptoir, seringue
L.boite(-122, -104, 560, 576, 110, 111.6, 'mailles'); L.boite(-118, -108, 564, 582, 111.4, 112.4, 'mailles')
L.boite(-124, -86, 620, 660, 66, 68, 'tole'); burette(L, -110, 634, 68, 'verre_ambre', .9); L.cyl((-96, 646, 69.6), (-96, 656, 69.6), 1.6, 'acier', 6); L.cyl((-96, 656, 69.6), (-96, 668, 69.6), .5, 'acier', 4)
L.fin()
lampe((-108, 512, 172), 36, (1., .62, .26), 6, groupe='logis', ombre=True)
# entonnoirs et seau de craie
L = Lot('Accessoires_derriere')
for i, y in enumerate((352, 372)): L.rev([(1.2, 0), (1.4, 8), (8-i*2, 18-i*3), (8.6-i*2, 19-i*3)], (-198, y, 112), UZ, 'fer_blanc', 10, False)
L.boite(-210, -180, 340, 390, 108, 112, 'tole'); [L.barreau((-208, y, 86), (-188, y, 108), 2.4, 2.4, 'fer_noir', UY) for y in (346, 384)]
# trois bacs de grésil, pois, gros grains, avec la pelle
for i, y in enumerate((426, 474, 522)):
    L.boite(-209, -168, y-21, y+21, 40, 76, 'tole', '-z'); L.boite(-210, -166, y-23, y+23, 72, 77, 'laiton_mat', '-z'); L.add('charbon', [(-205, y-17, 74), (-171, y-17, 74), (-171, y+17, 74), (-205, y+17, 74), (-190, y, 86-i*3)], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)])
    L.boite(-206, -170, y-18, y+18, 0, 40, 'fer_noir', '-z'); L.boite(-169, -167.4, y-8, y+8, 54, 62, 'porcelaine')
L.boite(-188, -174, 436, 452, 80, 82, 'acier'); L.cyl((-181, 452, 82), (-181, 474, 90), 1.6, 'acier', 6)
# cloche de fermeture
L.boite(-210, -188, 556, 562, 214, 220, 'fer_noir'); L.rev([(10, 0), (8, 3), (6, 12), (2, 17), (.3, 18)], (-189, 559, 192), UZ, 'bronze', 14); L.cyl((-189, 559, 208), (-189, 559, 216), .6, 'acier', 4); L.cyl((-189, 559, 186), (-189, 559, 194), 1.2, 'fer_noir', 5); L.tube([(-189, 559, 186), (-196, 556, 164), (-206, 552, 148)], .4, 'mailles', 3)
L.fin()

# --- ardoise à dix clous (le onzième scié), prix, affiches
L = Lot('Ardoise')
L.boite(-210, -207, 590, 652, 152, 186, 'peinture_noire'); [L.boite(-210, -204.6, 586, 656, q, q+3, 'laiton_mat') for q in (150, 184.6)]; [L.boite(-210, -204.6, y, y+3, 150, 188, 'laiton_mat') for y in (586, 653)]
for i in range(10):
    y = 597+(i % 5)*12; z = 176-(i//5)*14; tordu = .9 if i == 7 else 0
    L.cyl((-207, y, z), (-201, y+tordu*3, z+.8-tordu*4), .7, 'fer_noir', 5); L.boite(-204, -202.8, y-3.4, y+3.4, z-9-tordu*3, z+.4-tordu*3, 'fer_blanc'); L.boite(-202.8, -202.4, y-2, y+2, z-5, z-4.4, 'porcelaine')
L.cyl((-211, 657, 172), (-205, 657, 172), .8, 'acier', 5)                                 # le onzième, scié au ras
L.fin()
ME_i = pan((-210, (YI0+YI1)/2, 0), (1, 0, 0))                                                # x local = y - 540
affiche(ME_i, 621-540, 192, 'menu_ardoise', 46, y=0)
affiche(ME_i, 800-540, 130, 'cons_huile_tole', 46, y=0) if False else None
MD_i = pan((210, (YI0+YI1)/2, 0), (-1, 0, 0))                                                # x local = 540 - y
affiche(MD_i, 540-262, 112, 'menu_sept', 66, y=0)
affiche(MD_i, 540-720, 150, 'menu_ecume', 40, y=0)
affiche(ME_i, 196-540, 190, 'cons_huile_tole', 44, y=0)

# --- rail des burettes : 3 600 à 2 050, quarante places, huit crochets vides, un à ruban de cuivre
RX, RZ = -100., 206.
L = Lot('Rail_burettes')
L.boite(RX-2, RX+2, 344, 704, RZ, RZ+3, 'fer_noir')
for y in (350, 524, 698): L.cyl((RX, y, RZ+2), (RX, y, 293), 1.2, 'fer_noir', 5); L.boite(RX-6, RX+6, y-6, y+6, 280, 284, 'fonte')
L.fin()
vides = {3, 9, 10, 17, 22, 28, 29, 36}
G = [Lot('Burettes_%d' % k) for k in range(3)]
rg = np.random.default_rng(5)
for i in range(40):
    y = 348+i*9.; g = G[i*3//40]
    g.tube([(RX, y, RZ+1), (RX, y+1.3, RZ-2.4), (RX, y, RZ-5)], .35, 'acier', 3)
    if i == 31: g.boite(RX-.4, RX+.4, y-1.2, y+1.2, RZ-17, RZ-4, 'cuivre')
    elif i not in vides:
        e = (1., .86, 1.12)[int(rg.integers(3))]; m = ('fer_blanc', 'fer_blanc', 'cuivre', 'laiton_mat')[int(rg.integers(4))]; z = RZ-5-23*e
        g.rev([(3.4*e, 0), (3.9*e, 2), (3.9*e, 11*e), (1.6*e, 16*e), (1.1*e, 21*e), (1.6*e, 23*e)], (RX, y, z), UZ, m, 8)
        g.tube([(RX, y, z+13*e), (RX+3.4*e, y, z+17*e), (RX+7*e, y, z+20*e)], .6, 'laiton_mat', 3)
for k, g in enumerate(G): anime(g.fin(), Matrix(), (RX, 408+k*120, RZ+1), (0, 1, 0), 'bat', .42+.06*k, .045, k*.33, nom='burettes_%d' % k)
ancre('interaction', (-62, 560, 120), (1, 0, 0), action='burettes')

# --- brasero sous la plaque d'essai, hotte, conduit
bx, by = -163., 244.
L = Lot('Brasero_essai')
for a in range(3): t = a*2.094+.5; L.barreau((bx+25*math.cos(t), by+25*math.sin(t), 0), (bx+16*math.cos(t), by+16*math.sin(t), 56), 4, 4, 'fonte', UX)
L.rev([(10, 40), (18, 46), (20, 76), (22, 80), (18, 80), (16, 50)], (bx, by, 0), UZ, 'fonte', 14, False)
for a in range(10): t = a*math.tau/10; L.cyl((bx+19.4*math.cos(t), by+19.4*math.sin(t), 48), (bx+20.6*math.cos(t), by+20.6*math.sin(t), 74), 1, 'fer_noir', 4)
L.rev([(17, 70), (9, 76), (.3, 78)], (bx, by, 0), UZ, 'braise', 12, False)
for y in (by-18, by+18): L.cyl((bx, y, 78), (bx, y, 99), 2.2, 'fonte', 6)
L.boite(bx-15, bx+15, by-25, by+25, 98.8, 100, 'fonte'); L.boite(bx-15.6, bx+15.6, by-25.6, by+25.6, 97.4, 99, 'fer_noir')
for i in range(9): L.rev([(1.3+(i % 3)*.7, 0), (.3, .12)], (bx-10+(i*7) % 21, by-19+(i*11) % 38, 100), UZ, 'trou' if i % 3 == 0 else 'tole_rouillee', 9)
L.tube([(bx-14, by-22, 86), (bx-30, by-30, 60), (-208, by-38, 74)], .7, 'acier', 4); L.boite(-210, -207, by-42, by-34, 70, 80, 'fonte')
# hotte Ø 250 et conduit
L.rev([(27, 150), (28, 153), (12.5, 176), (12.5, 292)], (bx, by, 0), UZ, 'tole', 16, False); L.rev([(12, 150), (27, 150)], (bx, by, 0), UZ, 'trou', 16, False)
for q in (180, 240, 288): L.rev([(12, q-2), (14.6, q-2), (14.6, q+2), (12, q+2)], (bx, by, 0), UZ, 'fer_noir', 16, False)
L.cyl((bx-26, by, 152), (-208, by, 190), 1, 'fer_noir', 4)
# tisonnier et seau marqué
L.cyl((bx-20, by+34, 2), (-208, by+46, 92), 1.1, 'fer_noir', 5); L.rev([(14, 0), (17, 30), (15, 30), (13, 2)], (-184, by+66, 0), UZ, 'tole_rouillee', 12, False); L.rev([(15, 26), (.3, 30)], (-184, by+66, 0), UZ, 'charbon', 12, False)
L.col(bx-24, bx+22, by-28, by+28, 0, 102); L.col(-202, -167, by+48, by+84, 0, 30); L.fin()
lampe((bx+4, by-2, 88), 26, (1., .32, .1), 3.2, groupe='forge')
vapeur((bx+4, by+6, 102), (0, 0, 1), .25, .05, .35, 'fumee', .0); vapeur((bx, by, 84), (0, 0, 1), .3, .12, .5, 'braises', .4)
ancre('interaction', (bx+38, by, 100), (1, 0, 0), action='essayer')

# --- fût tiédi : 100 L, Ø 450 x 650, chantier à 600, serpentin, flotteur
fx, fy = -170., 838.
L = Lot('Fut')
for x in (fx-19, fx+19):
    for y in (fy-20, fy+20): L.boite(x-2.5, x+2.5, y-2.5, y+2.5, -.2, 58, 'fer_noir', '-z'); L.boite(x-5, x+5, y-5, y+5, -.2, 2, 'fer_noir', '-z')
for y in (fy-20, fy+20): L.boite(fx-24, fx+24, y-3, y+3, 56, 61, 'fer_noir'); L.barreau((fx-19, y, 8), (fx+19, y, 52), 2.4, 2.4, 'fer_noir', UY)
L.rev([(19, 60), (22.5, 66), (22.5, 119), (19, 125), (.3, 127)], (fx, fy, 0), UZ, 'cuivre', 20)
for q in (70, 92, 116): L.rev([(22, q-2.4), (23.8, q-2.4), (23.8, q+2.4), (22, q+2.4)], (fx, fy, 0), UZ, 'laiton_mat', 20, False)
L.tube([(fx+22.4*math.cos(t), fy+22.4*math.sin(t), 74+t*2.1) for t in np.linspace(-1.4, 6.6, 34)], 1.8, 'cuivre', 6)
L.cyl((fx+22, fy-10, 68), (fx+34, fy-14, 68), 2, 'laiton', 8); L.cyl((fx+34, fy-14, 71), (fx+34, fy-14, 62), 1.6, 'laiton', 6); L.boite(fx+30, fx+38, fy-18, fy-10, 71, 73, 'peinture_rouge')
L.cyl((fx, fy, 125), (fx, fy, 140), .8, 'acier', 5); L.rev([(3, 138), (3, 141)], (fx, fy, 0), UZ, 'laiton', 8)
for z in (80, 112): L.tube([(fx-20, fy+6, z), (-206, fy+6, z), (-208, fy+30, z)], 2.4, 'cuivre', 6); L.rev([(4.5, -3), (4.5, 3)], (-196, fy+6, z), UX, 'laiton_mat', 10)
for i, z in enumerate((84, 94, 101, 107)): L.boite(fx+23.6, fx+24.2, fy-4+i, fy+4+i, z, z+.8, 'porcelaine')
L.col(fx-25, fx+25, fy-25, fy+25, 0, 128); L.fin()
volant((-190, fy+6, 80), (0, -1, 0), 5); volant((-190, fy+6, 112), (0, -1, 0), 5)
cadran(base3((-207, 782, 156), -UY, UX), 9, 6, 5, 2.4, animer=(.2, 1.3))
L = Lot('Mano_tuyau'); L.tube([(-206, fy+6, 112), (-208, fy-6, 150), (-208, 782, 150)], 1.4, 'cuivre', 5); L.boite(-210, -207, 774, 790, 140, 170, 'fonte'); L.fin()
vapeur((-188, fy+10, 84), (0, 0, 1), .15, .06, .2, 'vapeur', .25)

# --- six bancs-perchoirs : profil creux 2 200 x 40 x 80 à 78, trois pieds rivetés
def banc_perchoir(x, y0, k):
    L = Lot('Banc_%d' % k); l = 218
    L.boite(x-20, x+20, y0, y0+l, 70, 78, 'fer_noir'); L.boite(x-20.6, x-19, y0, y0+l, 76, 78.6, 'acier'); L.boite(x+19, x+20.6, y0, y0+l, 76, 78.6, 'acier')
    for i in range(4): yy = y0+30+i*54+((k*7+i*5) % 11); L.boite(x-19+(i % 2)*30, x-11+(i % 2)*30, yy+(i*k) % 7, yy+9+(k+i*3) % 8, 77.8, 78.3, 'acier_poli')
    for y in (y0+16, y0+l/2, y0+l-16):
        L.barreau((x, y, 70), (x, y, 2), 7, 5, 'fonte', UX); [L.barreau((x, y, 42), (x+s*15, y, 70), 3, 3, 'fonte', UY) for s in (-1, 1)]
        L.boite(x-14, x+14, y-6, y+6, .2, 2.6, 'fonte'); L.rivets([(x+s*10, y+t*3, 2.6) for s in (-1, 1) for t in (-1, 1)], UZ, 1.3, 'acier', True)
    L.bosse(x-9, x+9, 71.4, 76.6, .5, 'laiton', .3, y0)
    for ya in [ya for xa, ya in ASSISES if xa == x and y0 <= ya <= y0+l]:        # la selle : cuvette polie et coussin de mailles
        L.rev([(15, 77.6), (18, 79), (17.4, 83.4), (15, 84), (14, 82), (.3, 80.6)], (x, ya, 0), UZ, 'laiton_mat' if (ya//10) % 3 else 'bronze', 14, False)
        L.rev([(14.5, 82), (10, 84.6), (.3, 80.4)], (x, ya, 0), UZ, 'mailles', 12, False)
        L.boite(x+16, x+22, ya-15, ya+15, 78, 101, 'fer_noir'); L.cyl((x+21, ya-19, 101), (x+21, ya+19, 101), 3.4, 'laiton', 8)   # dosseret bas
    L.cyl((x-25, y0+8, 25), (x-25, y0+l-8, 25), 2.4, 'laiton_mat', 8)
    for y in (y0+16, y0+l/2, y0+l-16): L.barreau((x, y, 20), (x-25, y, 25), 3, 3, 'fonte', UY)
    L.col(x-20, x+20, y0, y0+l, 60, 78); L.col(x-4, x+4, y0+12, y0+l-12, 0, 60); L.fin()
ROWS = (48., 164.); BY0 = (178., 410., 642.)
ASSISES = ((48, 222), (48, 322), (48, 452), (48, 552), (48, 690), (164, 260), (164, 470), (164, 560), (164, 740))
for i, x in enumerate(ROWS):
    for j, y in enumerate(BY0): banc_perchoir(x, y, i*3+j)
for x, y in ASSISES:
    ancre('assise', (x, y, 82), (-1, 0, 0))
# patères à capes et râtelier à béquilles près de la porte
L = Lot('Pateres')
L.boite(206, 210, 156, 232, 172, 178, 'fer_noir')
for y in (164, 188, 212): L.tube([(208, y, 175), (198, y, 172), (196, y, 180)], 1.1, 'laiton', 5)
L.boite(195, 199, 168, 204, 90, 172, 'toile'); L.boite(197, 202, 174, 198, 92, 150, 'mailles')
L.boite(196, 210, 330, 420, 88, 94, 'fer_noir'); [L.boite(196, 200, y, y+3, 94, 110, 'fer_noir') for y in range(332, 420, 22)]
for y in (343, 387): L.cyl((188, y, 0), (200, y, 108), 2, 'acier', 6); L.boite(192, 208, y-3, y+3, 106, 112, 'laiton_mat'); L.rev([(4, 0), (3, 5)], (188, y, 0), UZ, 'fonte', 8)
L.fin()
# lanterne de la porte de derrière, et deux suspensions basses au-dessus des bancs
suspension((106, 330, 293), 80, 18, 4.5, 'logis', 'laiton_mat')
suspension((106, 650, 293), 80, 18, 4.5, 'logis', 'laiton_mat')
lampe((-20, 150, 232), 12, (1., .5, .2), 3, groupe='logis')
# conduite de retour le long du mur est, le serpentin de chauffe de la salle
L = Lot('Retour_chauffe')
L.tube([(206, 160, 26), (206, 900, 26)], 5, 'cuivre', 8); L.tube([(206, 160, 44), (206, 900, 44)], 3.4, 'cuivre', 6)
for y in np.arange(200, 900, 116): L.boite(203, 211, y-3, y+3, 14, 52, 'fer_noir'); L.rev([(7.4, -3), (7.4, 3)], (206, y+40, 26), UY, 'laiton_mat', 10)
L.col(200, 210, 160, 900, 14, 52); L.fin()
# rail du sol d'Eulalie derrière le comptoir
L = Lot('Rail_eulalie')
for x in (-188, -150): L.boite(x-2.5, x+2.5, 336, 724, .2, 2.4, 'acier', '-z'); L.boite(x-1.2, x+1.2, 336, 724, 2.2, 2.8, 'acier_poli', '-z')
for y in np.arange(350, 724, 46): L.boite(-196, -142, y-4, y+4, .2, 1.2, 'fer_noir', '-z')
for y in (330, 728): L.boite(-192, -146, y-4, y+4, .2, 9, 'peinture_rouge', '-z')
L.fin()

# --- lambris de tôle rivetée jusqu'à hauteur d'épaule, poli là où l'on s'adosse, rapiécé là où il a rouillé
rl = np.random.default_rng(41)
for sx_, x0 in ((-1, -210), (1, 210)):
    L = Lot('Lambris_%d' % (sx_+1)); y = YI0+2
    while y < YI1-2:
        w = min(YI1-2-y, float(rl.uniform(62, 104))); h = 96+float(rl.uniform(-3, 3)); m = str(rl.choice(['peinture_verte', 'peinture_verte', 'peinture_verte', 'tole', 'tole_rouillee']))
        L.boite(min(x0, x0-sx_*2.2), max(x0, x0-sx_*2.2), y+.6, y+w-.6, 16, h, m)
        L.rivets([(x0-sx_*2.2, y+q, z) for q in (5, w-5) for z in (22, h-6, (h+16)/2)], (-sx_, 0, 0), 1.4, 'fer_noir', True)
        y += w
    L.boite(min(x0, x0-sx_*4), max(x0, x0-sx_*4), YI0+2, YI1-2, 96, 101, 'laiton_mat')
    L.boite(min(x0, x0-sx_*4.4), max(x0, x0-sx_*4.4), 420, 520, 96.6, 101.4, 'laiton')
    L.fin()
# mur est : étagère aux godets, tableau des condensats, conduite, appliques basses
L = Lot('Mur_est')
for z in (148, 188):
    L.boite(190, 210, 300, 470, z, z+2.5, 'tole'); [L.barreau((209, y, z-22), (192, y, z), 2, 2, 'fer_noir', UY) for y in (312, 458)]
for i, y in enumerate(np.arange(316, 462, 24)):
    z = 150.5 if i % 2 else 190.5
    godet(L, 199, y, z, ('fer_blanc', 'cuivre', 'laiton_mat')[i % 3], 5); burette(L, 199, y+9, 188.5+2 if i % 2 else 150.5, 'fer_blanc' if i % 3 else 'verre_ambre', 1.1)
L.tube([(206, 150, 252), (206, 560, 252), (206, 572, 232), (206, 900, 232)], 4, 'cuivre', 8)
for y in (190, 330, 470, 640, 790): L.rev([(6, -3), (6, 3)], (206, y, 252 if y < 560 else 232), UY, 'laiton_mat', 10); L.boite(206, 211, y-2, y+2, 250 if y < 560 else 230, 266, 'fer_noir')
L.boite(207, 211, 600, 680, 128, 205, 'fonte')
for i in range(3): L.boite(205, 208, 608+i*24, 626+i*24, 138, 144, 'laiton')
L.fin()
for i, y in enumerate((614, 640, 666)): cadran(base3((207.4, y, 180-(i == 1)*4), UY, -UX), 10, 6, 5, (3.4, 1.6, 4.2)[i], animer=(.12, 1.5+i))
volant((206, 560, 252), (-1, 0, 0), 7)
applique(pan((210, (YI0+YI1)/2, 0), (-1, 0, 0)), 540-560, 214, 'abat', 14, 3.5, 26, groupe='logis')
# taches de suie au-dessus du brasero et sous les voûtes
L = Lot('Suie_murale')
for y, z, a, b in ((244, 232, 34, 52), (250, 196, 20, 26), (238, 262, 46, 24)): L.add('cendre', [(-209.6, y-a, z-b*.4), (-209.6, y-a*.2, z-b), (-209.6, y+a*.7, z-b*.5), (-209.6, y+a, z+b*.3), (-209.6, y+a*.1, z+b*.7), (-209.6, y-a*.8, z+b*.4)], [(0, 1, 2, 3, 4, 5)])
L.fin()

# --- quarante ans de fumée : carreaux remplacés, coulures de rouille, joints noircis en haut des murs
rs = np.random.default_rng(77)
for sx_, x0 in ((-1, -210), (1, 210)):
    L = Lot('Usure_mur_%d' % (sx_+1))
    for i in range(16):                                                          # carreaux dépareillés, posés à la place des éclatés
        y = float(rs.uniform(YI0+20, YI1-60)); z = 108+int(rs.uniform(0, 20))*7.5; n = int(rs.integers(1, 4)); m = str(rs.choice(['refractaire', 'cendre', 'brique']))
        for j in range(n): L.boite(min(x0, x0-sx_*.7), max(x0, x0-sx_*.7), y+j*15, y+j*15+14, z, z+7, m)
    for y in np.arange(YI0+40, YI1-30, 41):                                      # la suie coule depuis la naissance des voûtes, en filets
        y += float(rs.uniform(-14, 14)); a = float(rs.uniform(1.4, 4.5)); b = float(rs.uniform(18, 92))
        L.add('cendre', [(x0-sx_*.9, y-a, 292), (x0-sx_*.9, y-a*.5, 292-b*.6), (x0-sx_*.9, y, 292-b), (x0-sx_*.9, y+a*.6, 292-b*.5), (x0-sx_*.9, y+a, 292)], [(0, 1, 2, 3, 4) if sx_ < 0 else (4, 3, 2, 1, 0)])
    L.boite(min(x0, x0-sx_*1), max(x0, x0-sx_*1), YI0+2, YI1-2, 284, 294, 'cendre')       # bandeau noirci sous la voûte
    L.fin()

# --- la venelle : purge, compteur, conduite de chauffe basse, plaques rapportées
M = pan((XE1, 620, 0), (1, 0, 0))                                                             # x local = y - 620
bouche_purge(M, -500, 24, debit=.7, rythme=.06); plaque_id((XE1+.04, 405, 152), (1, 0, 0), [('VENELLE SUD-OUEST', 3.4), ('purge F-41 · 0386', 2.6)], 36, 15); affiche(M, -385, 150, 'graf_burettes', 34, cadre=None, y=-1)
rapiecage(M, -445, 210, 62, 46, 'tole_rouillee', 33); rapiecage(M, 40, 60, 74, 52, 'refractaire', 34)
L = Lot('Conduite_venelle', M); L.tube([(-552, -6, 30), (-552, -10, 96), (-240, -10, 96), (-228, -10, 112), (-90, -10, 112), (-78, -10, 96), (180, -10, 96), (180, 4, 96)], 6, 'fonte', 8)
for u in range(-520, 180, 130): L.boite(u-3, u+3, -12, 2, 88 if not -228 < u < -90 else 104, 104 if not -228 < u < -90 else 120, 'fer_noir'); L.rev([(9, -3), (9, 3)], (u+44, -10, 96 if not -228 < u+44 < -90 else 112), UX, 'laiton_mat', 10)
L.col(-552, 180, -16, 0, 90, 118); L.fin()
volant((XE1+10, 620-160, 112), (1, 0, 0), 9)
applique(M, -310, 262, 'gaz', 60, 7)

# --- la venelle, à l'étage : balcon de service de l'alambic, tuyaux et descente (le lierre et le nichoir gardent le bas)
M = pan((XE1, (YE+620)/2, 0), (1, 0, 0))                                                      # x local = y - 338
coursive(M, 300, 478, 52, x=60, pas=140, gc='croix', claire=True)
faisceau(M, 300, 636, (7., 4.5), (), (40,), x=40, y0=10, graine=8)
descente(M, -256, 0, HE-30, 5.5, graine=19)
gaine(M, 236, 120, HE+10, 22, 14, graine=3)
rapiecage(M, -200, 690, 66, 48, 'zinc', 35); rapiecage(M, 100, 700, 54, 40, 'tole_rouillee', 36)
L = Lot('Cuve_balcon', M); L.rev([(17, 0), (24, 14), (24, 62), (16, 72), (.3, 74)], (-40, -30, 478), UZ, 'cuivre', 12); L.rev([(24.6, 30), (25.6, 34), (24.6, 38)], (-40, -30, 478), UZ, 'fer_noir', 12, False); L.tube([(-40, -30, 551), (-40, -30, 590), (-40, -8, 636)], 2.6, 'laiton_mat', 6); L.fin()

# =========================================================== ancres de jeu
ancre('poste', (-168, 530, 0), (1, 0, 0), metier='taverniere')
ancre('interaction', (-66, 500, 105), (1, 0, 0), action='boire')
ancre('interaction', (-66, 410, 105), (1, 0, 0), action='parler')
for r, (x, y) in enumerate(((-38, 430), (-38, 340), (-38, 250))): ancre('file', (x, y, 0), (-1, 0, 0) if r == 0 else (0, 1, 0), rang=r)
ancre('chemin', (P, 40, 0), id='taverne_seuil', liens='taverne_salle')
ancre('chemin', (P, 180, 0), id='taverne_salle', liens='taverne_seuil,taverne_allee')
ancre('chemin', (-30, 540, 0), id='taverne_allee', liens='taverne_salle,taverne_fond')
ancre('chemin', (30, 900, 0), id='taverne_fond', liens='taverne_allee,taverne_jeu')
ancre('chemin', (40, 970, 0), id='taverne_jeu', liens='taverne_fond')

exporter(dict(titre='Aux Sept Cheminées', resume='Cantine à huile d\'Eulalie, salle basse sous sept conduits', fiche='docs/ville/interieurs/taverne-a-huile.md'), taille=(1440, 1980, 1440), tolerer=('Graduation',))
