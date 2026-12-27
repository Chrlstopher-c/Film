"""Entrepôt du quai de la Grise, 28,8 x 17,4 x 18 m. Posé plusieurs fois côte à côte le long du quai (façade au sud).
Masses d'ouest en est : grand pignon de charge (quatre portes superposées, lucarne à palan), halle basse en retrait de 3 m sous sheds,
tour du treuil (la plus haute : roue de renvoi de 2,2 m à claire-voie dans le beffroi, contrepoids sur la façade), magasin sous berceau.
Devant : auvent continu sur colonnes de fonte et rail de 24 m du Bras de poutre avec sa crémaillère et l'ancrage des conduites à genoux.
Derrière : cour entre les deux pignons, portail sur la rue des Cornues.
Énergie : Capillaire à 320 le long du quai -> montée à la tour -> cylindre du treuil -> pignon 16 -> roue 52 -> tambour -> câble -> roue du
beffroi -> contrepoids et lucarne. Rejet : colonne d'échappement de la tour. Entretien : graisseurs, échelle, trappes, vannes.
Raccords : tout tient dans x = +-1440 ; les murs de bout sont en retrait de 30 sous les chéneaux, les organes s'arrêtent à la limite."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from archi import *; from machines import *; from export import exporter
import archi as ar, machines as mk
demarrer('entrepot_quai', 'batiment')
T1 = lambda x=0., y=0., z=0.: Matrix.Translation((x, y, z)); R = Matrix.Rotation; PI = math.pi
_n = [0]
def compte(nom):
    if not os.environ.get('COMPTE'): return
    dg = bpy.context.evaluated_depsgraph_get(); t = sum(sum(len(p.vertices)-2 for p in o.evaluated_get(dg).to_mesh().polygons) for o in bpy.context.scene.objects if o.type in ('MESH', 'CURVE', 'FONT') and o.get('col') != 2)
    print(f'{nom:24s} {t-_n[0]:6d}  total {t}'); _n[0] = t

# ---------------- cotes maîtresses
BR = ('brique', .55); BR2 = ('brique', .75); INT = ('brique', .85)
BOUT = 1440.; XO, XE = -1410., 1410.                      # limite de parcelle ; murs de bout en retrait
AX0, AX1, AH, AF = XO, -640., 1250., 1660.                # grand pignon
BX1, BY, BH, BYr = 260., 300., 660., 1150.                # halle basse en retrait
TX0, TX1, TY0, TY1 = 260., 660., 40., 520.                # tour du treuil
DX0, DX1, DY, DH = 660., XE, 60., 960.                    # magasin sous berceau
YF = 1710.                                                # façade arrière
AV = pan((0, 0, 0)); OU = pan((XO, 0, 0), (-1, 0, 0)); ES = pan((XE, 0, 0), (1, 0, 0)); AR = pan((0, YF, 0), (0, 1, 0))   # OU x=-y ; ES x=y ; AR x=-x

# ================================================================ outils du métier
def vantaux(Mx, b, mat='peinture_verte', ouvert=0., graine=0, retrait=12.):
    """porte de charge : deux vantaux de tôle à écharpes, pentures, barre et verrou de laiton"""
    g = np.random.default_rng(graine); x0, x1 = b['x']-b['l']/2, b['x']+b['l']/2; z0, z1 = b['z']+1, b['z']+b['h']-b['f']
    L = Lot('Vantaux', Mx); w = b['l']/2-2
    for s, a, c in ((-1, x0+1, x0+1+w), (1, x1-1-w, x1-1)):
        piv = a if s < 0 else c; ang = ouvert*(1.0 if s < 0 else .15); T = T1(piv, retrait)@R(-s*ang*1.9, 4, 'Z')@T1(-piv, -retrait)
        L.boite(a, c, retrait, retrait+6, z0, z1, mat, T=T)
        for zz in (z0+14, (z0+z1)/2, z1-18):
            L.boite(a+3, c-3, retrait-2.5, retrait, zz-5, zz+5, 'fer_noir', '+y', T=T); L.rivets([T@V3((u, retrait-2.5, zz)) for u in np.arange(a+10, c-6, 19)], T.to_3x3()@V3((0, -1, 0)), 1.5, 'fonte', True)
        for zz, zz2 in ((z0+20, (z0+z1)/2-6), ((z0+z1)/2+6, z1-23)): L.barreau(T@V3((a+6, retrait-1, zz)), T@V3((c-6, retrait-1, zz2)), 7, 2, 'fer_noir', V3((0, -1, 0)))
        for zz in (z0+32, z1-40): L.cyl(T@V3((piv-s*1.5, retrait-4, zz-9)), T@V3((piv-s*1.5, retrait-4, zz+9)), 3.2, 'fer_noir', 7)
        if g.random() < .8: L.boite(a+g.uniform(6, w*.4), a+g.uniform(w*.6, w-6), retrait-1.2, retrait, z0+g.uniform(30, 90), z0+g.uniform(110, 160), 'tole_rouillee', '+y', T=T)
    if b['f']:
        C = [(u, z1) for u in (x1, x0)]; A = contour(b, 0, 8); top = [p for p in A if p[1] >= z1-1]
        if len(top) > 2: L.add('tole', [(u, retrait+3, w_) for u, w_ in top], [tuple(range(len(top)))])
        for u in np.linspace(x0+b['l']*.2, x1-b['l']*.2, 4): L.boite(u-2, u+2, retrait, retrait+3, z1, z1+b['f']*.7, 'fer_noir', '+y')
        L.boite(x0, x1, retrait-4, retrait+6, z1-3, z1+5, 'fer_noir')
    if ouvert == 0:
        zb = z0+min(118, (z1-z0)*.45); L.boite(x0+20, x1-20, retrait-6, retrait-3, zb-4, zb+4, 'laiton_mat'); [L.boite(u-4, u+4, retrait-8, retrait+1, zb-8, zb+8, 'fer_noir') for u in (x0+28, b['x']-12, x1-28)]
        L.rev([(7, 0), (7, 5), (4, 7)], (b['x']+14, retrait-5, zb), V3((0, -1, 0)), 'laiton', 9)
    else: L.boite(x0, x1, 40, 43, z0, z1, 'trou')
    L.fin()

def balcon(Mx, x, z, l=240., sail=62., graine=0):
    """palier de charge : tablier larmé sur consoles, rive de fonte, garde-corps à lisse ouvrante (chaîne)"""
    L = Lot('Balcon', Mx)
    L.boite(x-l/2, x+l/2, -sail, 2, z-6, z, 'plaque_sol', col=True); L.boite(x-l/2, x+l/2, -sail-3, -sail, z-10, z+4, 'fonte')
    for u in (x-l/2+12, x+l/2-12): L.boite(u-4, u+4, -3, 2, z-62, z-6, 'fonte'); L.barreau((u, -sail+8, z-8), (u, -2, z-58), 7, 6, 'fer_noir', UX); L.boulon((u, -4, z-50), V3((0, -1, 0)), 2.6, 'acier')
    for u in (x-l/2+3, x-l*.22, x+l*.22, x+l/2-3): L.cyl((u, -sail+4, z), (u, -sail+4, z+100), 2.4, 'fer_noir', 6)
    for a, c in ((x-l/2+3, x-l*.22), (x+l*.22, x+l/2-3)):
        L.cyl((a, -sail+4, z+100), (c, -sail+4, z+100), 2.8, 'laiton_mat', 7); L.cyl((a, -sail+4, z+52), (c, -sail+4, z+52), 1.6, 'fer_noir', 5)
    for u in (x-l/2+3, x+l/2-3): L.cyl((u, -sail+4, z+100), (u, 2, z+100), 2.8, 'laiton_mat', 7)
    P = [V3((x-l*.22+u*l*.44, -sail+4, z+96-30*math.sin(PI*u))) for u in np.linspace(0, 1, 9)]; L.tube(P, 1.1, 'acier', 5)
    L.fin(); boite_col(V3((x, -sail+4, z+55)), (l, 6, 110), Mx)

def caisse(L, x, y, z, w, d, h, mat='tole', T=None, col=False):
    """caisse de ferraille : tôle, cornières aux arêtes, marque peinte"""
    L.boite(x-w/2, x+w/2, y-d/2, y+d/2, z, z+h, mat, T=T, col=col)
    for u in (x-w/2, x+w/2):
        for v in (y-d/2, y+d/2): L.boite(u-2.6, u+2.6, v-2.6, v+2.6, z-.5, z+h+1, 'fer_noir', T=T)
    for zz in (z+4, z+h-4): L.boite(x-w/2-1.5, x+w/2+1.5, y-d/2-1.5, y+d/2+1.5, zz-2, zz+2, 'fer_noir', '-z+z', T=T)

def fut(L, x, y, z, r=28., h=86., mat='tole_rouillee', col=False):
    L.rev([(r*.93, 0), (r, 6), (r*1.04, h*.5), (r, h-6), (r*.93, h)], (x, y, z), UZ, mat, 14)
    for t in (.14, .5, .86): L.rev([(r*1.08, -2.4), (r*1.08, 2.4)], (x, y, z+h*t), UZ, 'fer_noir', 14, False)
    L.boulon((x+r*.45, y, z+h), UZ, 3.4, 'laiton')
    if col: L.col(x-r, x+r, y-r, y+r, z, z+h)

def pignon_mur(Mx, x0, x1, h, faite, y=0., mat=BR, trous=(), ep=36.):
    """triangle de pignon au-dessus de l'égout h : brique, rampants à couvertines de pierre et gradins"""
    L = Lot('Pignon', Mx); xm = (x0+x1)/2
    for yy, o in ((y, (0, 1, 2)), (y+ep, (2, 1, 0))): L.add(mat, [(x0, yy, h), (x1, yy, h), (xm, yy, faite)], [o])
    for a, b in (((x0, h), (xm, faite)), ((xm, faite), (x1, h))):
        L.barreau((a[0], y+14, a[1]+8), (b[0], y+14, b[1]+8), 46, 14, 'pierre', UZ)
        for t in np.linspace(.09, .91, 7): p = V3((a[0]+(b[0]-a[0])*t, y-3, a[1]+(b[1]-a[1])*t-14)); L.boite(p.x-7, p.x+7, p.y, p.y+5, p.z-7, p.z+7, 'brique_vernissee')
    for x_, s in ((x0, 1), (x1, -1)): L.boite(*sorted((x_, x_+s*46)), y-6, y+44, h-20, h+34, 'pierre'); L.rev([(10, 0), (14, 8), (6, 20), (.3, 40)], (x_+s*22, y+18, h+34), UZ, 'fonte', 8)
    L.boite(xm-24, xm+24, y-6, y+44, faite-14, faite+30, 'pierre'); L.cyl((xm, y+18, faite+30), (xm, y+18, faite+88), 3, 'fer_noir', 6); L.rev([(1, 0), (9, 9), (1, 18)], (xm, y+18, faite+88), UZ, 'laiton', 8)
    L.fin()

# ================================================================ 1. MASSES
# ---------------- sol du quai, sol intérieur, cour
S = Lot('Trottoir'); g = np.random.default_rng(5)
S.boite(-BOUT, BOUT, -340, 0, -12, -1, 'pave', '-z', col=True); S.boite(AX1, BX1, 0, BYr, -12, 1.2, 'pave', '-z', col=True); S.boite(AX1, DX0, BYr, YF, -12, -.4, 'pave', '-z', col=True)
for i in range(12): S.boite(-BOUT+i*240+1, -BOUT+i*240+239, -340, -312, -3, 3+g.uniform(-.6, .6), 'pierre', '-z')          # margelle
for y in (-205, -160): S.boite(-BOUT, BOUT, y, y+5, -2, .8, 'acier_poli', '-z')                                            # voie de wagonnets
for x in np.arange(-BOUT+30, BOUT, 62): S.boite(x, x+16, -216, -144, -4, .1, 'fer_noir', '-z')
S.fin()

# ---------------- grand pignon de charge (ouest)
MA = pan((0, 0, 0)); xa = -1025.
ba = [baie(xa, 0, 250, 340, 'arc', 40, True), baie(xa, 470, 210, 300, 'arc', 34), baie(xa, 840, 190, 280, 'arc', 30)]
fa = [baie(-1310, 560, 80, 170, 'cintre'), baie(-750, 500, 100, 190, 'arc'), baie(-1318, 930, 70, 120, 'rond'), baie(-748, 905, 104, 210, 'cintre'), baie(-1300, 180, 92, 130, 'arc')]
la = AX1-(-BOUT); wa = pan(((AX1-BOUT)/2, 0, 0)); o_ = (AX1-BOUT)/2
loc = lambda b: dict(b, x=b['x']-o_)
BA = [loc(b) for b in ba]; FA = [loc(b) for b in fa]
mur(wa, la, AH, BA+FA, BR, 38, chants='h')
vantaux(wa, BA[0], 'peinture_rouge', graine=1); vantaux(wa, BA[1], 'peinture_verte', ouvert=.55, graine=2); vantaux(wa, BA[2], 'tole', graine=3); 
for i, b in enumerate(FA):
    if b['genre'] == 'rond': oeil_de_boeuf(wa, b, graine=3, allumee=.9)
    else: fenetre(wa, b, (2+(b['l'] > 90), 4), allumee=(.9, .0, 0, 1, .7)[i], usure=.2, graine=20+i)
for u in (-1387, -1170, -880, -668): pilastre(wa, u-o_, 0, AH-40, 52, 24 if u in (-1170, -880) else 17, chapiteau=True, table=False)
soubassement(wa, la, 95, 9, 'pierre', [BA[0]]); bandeau(wa, la, 436, 'pierre', 'dents', [BA[1]]); bandeau(wa, la, 1160, 'pierre', 'larmier')
corniche(wa, la, AH-30, 30, 56, 'brique', pas=100)
balcon(wa, xa-o_, 470, 290, 70); balcon(wa, xa-o_, 840, 260, 58)
pignon_mur(AV, -BOUT+8, AX1, AH+22, AF+40)
pignon_mur(AR, -AX1, BOUT-8, AH+22, AF+40)
# porte haute du pignon, sous la lucarne : vantaux bardés, encadrement de pierre, seuil avancé
gp_ = baie(0, 1300, 150, 190, 'cintre'); vantaux(dec(AV, x=xa, y=-16), gp_, 'peinture_verte', graine=4, retrait=8)
K = Lot('Encadrement'); K.suit(contour(gp_, 0, 8)[::-1], [(-1, .2), (16, .2), (16, 22), (-1, 22)], 'pierre', T=T1(xa, 0, 0), radial=True)
K.boite(xa-108, xa+108, -30, 2, 1282, 1300, 'pierre'); [K.boite(xa+u-7, xa+u+7, -22, 2, 1250, 1283, 'fonte') for u in (-80, 80)]; K.fin()
# murs de bout (sur la chaussée), de refend (au-dessus de la halle) et arrière
OW = pan((XO, YF/2+19, 0), (-1, 0, 0)); yo = lambda y: YF/2+19-y; lo = YF-38
bo = [baie(yo(y), z, l, h, 'arc') for y, z, l, h in ((260, 130, 120, 220), (620, 480, 140, 250), (620, 860, 120, 230), (1020, 150, 110, 180), (1380, 480, 140, 250), (1420, 870, 110, 210))]
mur(OW, lo, AH, bo, BR2, 36, chants='h', pas=260); [fenetre(OW, b, (2, 3), allumee=a, usure=.22, graine=31+i) for i, (b, a) in enumerate(zip(bo, (0, .9, 0, .8, 0, 1)))]
soubassement(OW, lo, 95, 9, 'pierre'); bandeau(OW, lo, 436, 'pierre', 'dents'); corniche(OW, lo, AH-30, 20, 56, 'brique', pas=130)
for y in (70, 440, 840, 1200, 1640): pilastre(OW, yo(y), 0, AH-30, 60, 19, table=False)
ea = pan((AX1, YF/2+19, 0), (1, 0, 0)); ye = lambda y: y-(YF/2+19)
be = [baie(ye(180), 840, 130, 250, 'arc', 26, True)]+[baie(ye(y), z, 110, 200, 'arc') for y, z in ((520, 930), (860, 900), (1380, 700), (1420, 300))]
mur(ea, lo, AH, be, BR2, 36, chants='h', col=False, pas=260); vantaux(ea, be[0], 'peinture_verte', ouvert=.6, graine=9); [fenetre(ea, b, (2, 4), allumee=.6, usure=.2, graine=40+i, detail=0) for i, b in enumerate(be[1:])]
boite_col((AX1-18, BY/2+19, AH/2), (36, BY-38, AH)); boite_col((AX1-18, (BY+YF)/2, AH/2), (36, YF-BY, AH))
AW = pan(((AX0-20+AX1)/2, YF, 0), (0, 1, 0)); oa = (AX0-20+AX1)/2; lw = AX1-AX0+20
br = [baie(oa-xa, 0, 190, 270, 'arc', 26, True), baie(oa-xa, 520, 160, 240, 'arc'), baie(oa+1300, 260, 90, 180, 'cintre'), baie(oa+780, 560, 110, 220, 'cintre'), baie(oa-xa, 900, 150, 220, 'arc')]
mur(AW, lw, AH, br, BR, 36, chants='h', pas=260); vantaux(AW, br[0], 'tole_rouillee', graine=11); vantaux(AW, br[1], 'peinture_verte', graine=12); [fenetre(AW, b, (2, 3), allumee=a, graine=50+i, detail=0) for i, (b, a) in enumerate(zip(br[2:], (.8, 0, .9)))]
soubassement(AW, lw, 95, 8, 'pierre', [br[0]]); corniche(AW, lw, AH-30, 22, 56, 'brique', pas=110)
# toit : faîte nord-sud, chéneaux en rive
K = Lot('Toit_pignon'); xm = (-BOUT+4+AX1+30)/2; hw = (AX1+26+BOUT)/2; yc = YF/2+10
for i in (0, 1): mk._pan_toit(K, T1(xm, yc)@R(PI/2+i*PI, 4, 'Z'), YF-40, (-hw, AH+2), (0, AF+22), pas=72, graine=6+i)
K.cyl((xm, 30, AF+24), (xm, YF-10, AF+24), 8, 'zinc', 8)
for s in (-1, 1):
    x_ = xm+s*(hw-9); K.boite(x_-9, x_+9, 36, YF-30, AH-12, AH-6, 'zinc'); K.boite(*sorted((x_+s*5, x_+s*9)), 36, YF-30, AH-6, AH+8, 'zinc')
K.col(-BOUT, AX1, 40, YF-20, AH, AH+40); K.fin()
for x_, y_ in ((-BOUT+16, 44), (AX1-6, 1600)): K = Lot('Cuvette'); K.boite(x_-15, x_+15, y_-12, y_+12, AH-44, AH-8, 'zinc'); K.fin()
compte('pignon')

# ---------------- halle basse en retrait, ouverte : salle des arrivages
wb = pan(((AX1+BX1)/2, BY, 0)); ob = (AX1+BX1)/2
bp = baie(-170-ob, 0, 340, 390, 'arc', 46, True); bw = [baie(100-ob, 130, 210, 250, 'arc', 34), baie(-430-ob, 130, 130, 220, 'cintre'), baie(-520-ob, 525, 130, 105, 'droit'), baie(-280-ob, 525, 130, 105, 'droit'), baie(-10-ob, 525, 170, 105, 'droit'), baie(180-ob, 525, 90, 105, 'droit')]
mur(wb, BX1-AX1, BH, [bp]+bw, BR2, 36, INT, chants='h')
for i, b in enumerate(bw): fenetre(wb, b, (4 if b['l'] > 150 else 3, 3 if b['h'] < 150 else 5), allumee=.9 if i % 3 else .3, usure=.18, graine=60+i, fond=False)
soubassement(wb, BX1-AX1, 80, 6, 'pierre', [bp]); corniche(wb, BX1-AX1, BH-6, 26, 40, 'brique', pas=90)
K = Lot('Huisserie'); x0, x1 = -340., 0.; [K.boite(a, a+12, BY-8, BY+40, 0, 346, 'fonte') for a in (x0-6, x1-6)]; K.boite(x0-10, x1+10, BY-8, BY+2, 336, 350, 'fer_noir'); K.cyl((x0-30, BY-12, 356), (x1+200, BY-12, 356), 4, 'acier', 8)
# porte roulante à demi tirée sur son rail, à galets
K.boite(0, 170, BY-14, BY-8, 12, 340, 'tole'); [K.boite(3, 167, BY-17, BY-14, z-5, z+5, 'fer_noir') for z in (30, 180, 322)]; K.barreau((10, BY-16, 36), (160, BY-16, 316), 8, 2, 'fer_noir', V3((0, -1, 0)))
for u in (25, 145): K.rev([(13, -3), (13, 3)], (u, BY-12, 368), UY, 'fonte', 12); K.boite(u-3, u+3, BY-15, BY-10, 336, 366, 'fer_noir')
K.boite(14, 20, BY-21, BY-13, 100, 160, 'laiton'); K.col(0, 170, BY-16, BY-6, 0, 340); K.fin()
# salle : mur du fond, plafond à poutres, marchandises, pesée
MF = pan((ob, BYr, 0)); bfd = [baie(u_-ob, 325, 150, 150, 'arc') for u_ in (-450, -170, 110)]
mur(MF, BX1-AX1, BH, bfd, BR, 30, INT, chants='h')
for i, b in enumerate(bfd): fenetre(MF, b, (4, 3), allumee=1, usure=.2, graine=200+i, detail=0)
arbre_transmission(MF, -600-ob, 220-ob, 270, sail=46, tours=.7, poulies=[(-330-ob, 46)], courroies=[(-500-ob, 30, 105, 48), (-40-ob, 30, 120, 40)], detail=0)
# table à galets des arrivages, le long du côté est, et palan à chaîne sur poutre
K = Lot('Convoyeur')
for x_ in (146, 232): K.boite(x_-4, x_+4, 540, 890, 66, 80, 'fer_noir'); [K.boite(x_-4, x_+4, y_-4, y_+4, 0, 66, 'fonte') for y_ in (550, 715, 880)]
for y_ in np.arange(560, 890, 36): K.cyl((150, y_, 78), (228, y_, 78), 9, 'acier_poli', 8)
caisse(K, 189, 620, 87, 64, 70, 52, 'tole_rouillee'); caisse(K, 189, 760, 87, 70, 64, 40, 'peinture_verte'); K.fin(); boite_col((189, 715, 45), (94, 350, 90))
K = Lot('Palan_salle'); hx, hy = -360., 800.
K.boite(hx-6, hx+6, BY+36, BYr, 452, 478, 'fer_noir'); K.boite(hx-16, hx+16, hy-20, hy+20, 420, 452, 'peinture_rouge')
K.rev([(30, -5), (34, 0), (30, 5)], (hx, hy, 400), UX, 'fonte', 14); K.cyl((hx, hy, 400), (hx, hy, 425), 4, 'fer_noir', 6)
for y_ in (-30, 30): K.cyl((hx, hy+y_, 400), (hx, hy+y_, 306), 2, 'acier', 5)
K.boite(hx-14, hx+14, hy-38, hy+38, 290, 308, 'fonte')
caisse(K, hx, hy, 200, 120, 100, 66, 'tole')
for s_ in (-1, 1):
    for u_ in (-1, 1): K.cyl((hx+s_*56, hy+u_*46, 266), (hx, hy+u_*30, 292), 1.6, 'acier', 5)
K.fin()
K = Lot('Plafond'); K.boite(AX1, BX1, BY+36, BYr-30, 505, 515, 'plaque_sol', col=True)
for y in (420, 640, 860, 1040): K.boite(AX1, BX1, y-8, y+8, 478, 482, 'fer_noir'); K.boite(AX1, BX1, y-2, y+2, 482, 505, 'fer_noir', '-z+z'); K.boite(AX1, BX1, y-8, y+8, 501, 505, 'fer_noir', '+z')
K.fin()
for x_ in (-395, 0): colonne((x_, 700, 0), 478, 11, bras=2, l_bras=42, n=10)
K = Lot('Marchandises'); g = np.random.default_rng(12)
for x_, y_, w, d, h, z in ((-560, 1060, 130, 110, 110, 0), (-420, 1070, 100, 90, 80, 0), (-552, 1058, 96, 92, 84, 111), (-570, 760, 110, 130, 95, 0), (60, 1060, 150, 120, 120, 0), (170, 930, 90, 90, 70, 0), (68, 1064, 100, 90, 70, 121), (-575, 480, 100, 80, 70, 0)):
    caisse(K, x_, y_, z, w, d, h, ('tole', 'tole_rouillee', 'peinture_verte')[int(g.integers(3))], col=z == 0)
for x_, y_ in ((180, 420), (206, 478), (146, 484), (-250, 1085), (-188, 1092)): fut(K, x_, y_, 0, col=True)
# bascule à romaine : tablier, colonne et fléau de laiton
K.boite(-120, 20, 800, 940, -1, 6, 'plaque_sol', col=True); K.boite(-124, 24, 796, 800, -1, 8, 'laiton_mat'); K.boite(24, 40, 860, 876, 0, 130, 'fonte', col=True); K.boite(-30, 70, 862, 872, 130, 137, 'laiton'); [K.boite(u, u+1.4, 861, 862, 131, 136, 'encre') for u in range(-24, 66, 8)]; K.rev([(9, -7), (9, 7)], (44, 867, 122), UZ, 'fer_noir', 10)
caisse(K, -50, 870, 6, 90, 80, 72, 'tole')
for i in range(10): p = V3((-600+g.uniform(-30, 30), 620+g.uniform(-45, 45), g.uniform(2, 34))); K.barreau(p, p+V3((g.uniform(-55, 55), g.uniform(-55, 55), g.uniform(-4, 8))), g.uniform(5, 12), g.uniform(3, 9), ('acier', 'fonte', 'bronze', 'tole_rouillee')[i % 4])
K.fin(); boite_col((-600, 620, 22), (90, 120, 44))
rayonnage(pan((AX1+2, 900, 0), (1, 0, 0)), 0, 220, 250, 4, 48, graine=3)
suspension((-250, 640, 478), 110, 150, 9); suspension((-30, 1040, 478), 120, 110, 8); suspension((80, 640, 478), 90, 130, 8)
ancre('poste', (-50, 760, 0), (0, 1, 0), metier='peseur'); ancre('interaction', (44, 850, 130), (0, -1, 0), action='peser'); ancre('porte', (-170, BY, 0), (0, -1, 0), classe='P5', largeur=340, vers='interieur')
ancre('chemin', (-170, BY-90, 0), id='a', liens='b'); ancre('chemin', (-190, 560, 0), id='b', liens='a,c,d'); ancre('chemin', (-250, 930, 0), id='c', liens='b'); ancre('chemin', (60, 760, 0), id='d', liens='b')
# toiture en sheds et mur de la cour
# refend est de la salle, derrière la tour : ferme l'arrivage, pilastres et volet de fer
K = Lot('Refend_est'); K.boite(BX1-30, BX1, TY1-2, BYr+30, -1, BH-8, BR2, col=True); K.boite(BX1, DX0, TY1, BYr, -12, -.4, 'pave', '-z', col=True)
for y_ in (TY1+40, 760, 990): K.boite(BX1-40, BX1-29, y_-22, y_+22, 0, BH-8, BR)
K.boite(BX1-34, BX1-29, 802, 948, 4, 290, 'tole_rouillee'); [K.boite(BX1-37, BX1-33, 802, 948, z_-4, z_+4, 'fer_noir') for z_ in (30, 150, 270)]; K.fin()
sheds(AX1+2, BX1-2, BY+30, BYr+30, BH-6, 2, 240, allumee=.7, graine=8)
terrasse(AX1, BX1, BY, BYr+30, BH-8, 4, col=True)
compte('halle basse')

# ---------------- tour du treuil
TZ = 1360.
tf = pan(((TX0+TX1)/2, TY0, 0)); tl = TX1-TX0
bt = [baie(0, 40, 300, 330, 'arc', 44), baie(-105, 560, 90, 210, 'cintre'), baie(95, 790, 90, 160, 'cintre'), baie(-95, 1100, 100, 170, 'arc')]
mur(tf, tl, TZ, bt, BR, 40, chants='h', col=False)
[fenetre(tf, b, (2, 4), allumee=a, graine=70+i) for i, (b, a) in enumerate(zip(bt[1:], (.9, 0, .8)))]
tw = pan((TX0, (TY0+TY1)/2, 0), (-1, 0, 0)); te = pan((TX1, (TY0+TY1)/2, 0), (1, 0, 0)); tb = pan(((TX0+TX1)/2, TY1, 0), (0, 1, 0))
dp = baie(100, 840, 110, 240, 'arc', 22, True)
mur(tw, TY1-TY0, TZ, [dp, baie(-90, 1070, 80, 170, 'cintre'), baie(-80, 420, 80, 150, 'arc')], BR2, 36, chants='h', col=False); vantaux(tw, dp, 'peinture_verte', graine=15)
for b in (baie(-90, 1070, 80, 170, 'cintre'), baie(-80, 420, 80, 150, 'arc')): fenetre(tw, b, (2, 4), allumee=.7, graine=int(b['z']))
be_ = [baie(-60, 1070, 100, 180, 'cintre'), baie(90, 660, 80, 160, 'arc')]; mur(te, TY1-TY0, TZ, be_, BR2, 36, chants='h', col=False); [fenetre(te, b, (2, 3), allumee=.6, graine=int(b['z'])+1) for b in be_]
bb_ = [baie(0, 880, 130, 220, 'arc')]; mur(tb, tl, TZ, bb_, BR, 36, chants='h', col=False); fenetre(tb, bb_[0], (3, 4), allumee=.5, graine=5, detail=0)
for M_, l_ in ((tf, tl), (tw, TY1-TY0), (te, TY1-TY0), (tb, tl)):
    corniche(M_, l_, TZ-58, 26, 58, 'brique', 'gd', pas=80); bandeau(M_, l_, 472, 'pierre', 'dents', (), 'gd'); [chaine_angle(M_, l_, 470, TZ-60, c, 'pierre', 44, 3.5) for c in 'g']
soubassement(tf, tl, 36, 9, 'pierre', onglets='')
boite_col((TX0+22, (TY0+TY1)/2, 600), (44, TY1-TY0, 1200)); boite_col((TX1-22, (TY0+TY1)/2, 600), (44, TY1-TY0, 1200)); boite_col(((TX0+TX1)/2, 330, 600), (tl, 280, 1200))
# beffroi à claire-voie : quatre montants de fonte, croix, garde-corps et flèche de zinc
K = Lot('Beffroi'); xc, yc = (TX0+TX1)/2, (TY0+TY1)/2; z0, z1 = TZ+12, 1632.
K.boite(TX0-18, TX1+18, TY0-18, TY1+18, TZ-4, TZ+12, 'pierre')
pts = [(TX0+26, TY0+26), (TX1-26, TY0+26), (TX1-26, TY1-26), (TX0+26, TY1-26)]
for i, (x_, y_) in enumerate(pts):
    K.boite(x_-13, x_+13, y_-13, y_+13, z0, z1, 'fonte'); K.boite(x_-20, x_+20, y_-20, y_+20, z0-1, z0+10, 'fer_noir'); [K.boulon((x_+u, y_+v, z0+10), UZ, 3, 'acier') for u in (-13, 13) for v in (-13, 13)]
    a, b = pts[i], pts[(i+1) % 4]; n = V3((b[1]-a[1], a[0]-b[0], 0)).normalized()
    K.barreau((*a, z1-12), (*b, z1-12), 16, 22, 'fer_noir'); K.barreau((*a, z0+100), (*b, z0+100), 6, 5, 'laiton_mat'); K.barreau((*a, z0+55), (*b, z0+55), 4, 4, 'fer_noir')
    for t in (.25, .5, .75): K.cyl((a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t, z0), (a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t, z0+100), 2.2, 'fer_noir', 5)
    for p, q in ((a, b), (b, a)): K.barreau((*p, z1-90), (p[0]+(q[0]-p[0])*.2, p[1]+(q[1]-p[1])*.2, z1-22), 6, 5, 'fonte', n)
# flèche : quatre pans de zinc à bords relevés, lanternon et girouette en forme de crochet
top = V3((xc, yc, 1800)); E = [V3((x_, y_, z1)) for x_, y_ in ((TX0-30, TY0-30), (TX1+30, TY0-30), (TX1+30, TY1+30), (TX0-30, TY1+30))]; C = [V3((xc+u, yc+v, 1762)) for u, v in ((-50, -50), (50, -50), (50, 50), (-50, 50))]
for i in range(4):
    a, b, c, d = E[i], E[(i+1) % 4], C[(i+1) % 4], C[i]; K.add('zinc', [a, b, c, d], [(0, 1, 2, 3)]); K.add('tole', [a, d, c, b], [(0, 1, 2, 3)])
    for t in (.2, .4, .6, .8): K.barreau(a.lerp(b, t)+UZ*2, d.lerp(c, t)+UZ*2, 3, 4, 'zinc')
    K.barreau(a, d, 8, 7, 'fer_noir'); K.barreau(a, b, 10, 9, 'fer_noir')
for x_, y_ in ((-42, -42), (42, -42), (42, 42), (-42, 42)): K.boite(xc+x_-4, xc+x_+4, yc+y_-4, yc+y_+4, 1760, 1796, 'fer_noir')
K.boite(xc-58, xc+58, yc-58, yc+58, 1794, 1802, 'zinc'); K.cyl((xc, yc, 1800), (xc, yc, 1868), 2.6, 'fer_noir', 6); K.trajet([(xc-38, yc, 0), (xc+30, yc, 0)], [(-1.5, 1846), (1.5, 1846), (1.5, 1854), (-1.5, 1854)], 'laiton')
K.tube([V3((xc+30+14*math.sin(t), yc, 1834+14*math.cos(t))) for t in np.linspace(0, -4.2, 9)], 2.6, 'laiton', 5); K.col(TX0, TX1, TY0, TY1, TZ-4, TZ+12); K.fin()
lanterne((xc+100, TY0+26, z1-20), 40, 90, 10)
compte('tour')

# ---------------- magasin sous berceau (est)
dx = (DX0+DX1)/2; dl = DX1-DX0
halle(pan((0, DY, 0)), dx, dl, YF-DY, DH, 190, 'arc', murs='da', vitre=True, debord=40, style='cendre', allumee=.6, graine=4, detail=0)
gw = pan((DX0, (TY1+YF)/2, 0), (-1, 0, 0)); gb = [baie((TY1+YF)/2-y, 700, 110, 180, 'arc') for y in (760, 1140, 1500)]
mur(gw, YF-TY1, DH, gb, BR2, 36, chants='h'); [fenetre(gw, b, (2, 3), allumee=.7, graine=80+i, detail=0) for i, b in enumerate(gb)]; corniche(gw, YF-TY1, DH-34, 20, 40, 'brique', pas=140)
boite_col((DX0+18, (DY+TY1)/2, DH/2), (36, TY1-DY, DH))
wd = pan((dx, DY, 0))
bdp = baie(1140-dx, 0, 180, 300, 'arc', 26, True); bdb = baie(850-dx, 105, 250, 200, 'arc', 28); bdf = baie(1330-dx, 130, 90, 180, 'cintre')
bd2 = [baie(850-dx, 420, 100, 150, 'arc'), baie(1010-dx, 420, 100, 150, 'arc'), baie(1290-dx, 660, 150, 230, 'arc', 24, True), baie(800-dx, 660, 120, 230, 'cintre'), baie(990-dx, 700, 90, 180, 'cintre')]
mur(wd, dl, DH, [bdp, bdb, bdf]+bd2, BR, 36, chants='h')
vantaux(wd, bdp, 'peinture_verte', graine=21); vantaux(wd, bd2[2], 'peinture_rouge', ouvert=.4, graine=22)
for i, b in enumerate([bdb, bdf, bd2[0], bd2[1], bd2[3], bd2[4]]): fenetre(wd, b, (5, 3) if b['l'] > 200 else (2, 4), allumee=(1, 0, .8, 0, .3, .9)[i], usure=.16, graine=90+i)
for u in (690, 940, 1210, 1384): pilastre(wd, u-dx, 0, DH-30, 46, 16, table=False)
soubassement(wd, dl, 90, 8, 'pierre', [bdp]); bandeau(wd, dl, 612, 'pierre', 'dents', [bd2[2], bd2[3]]); corniche(wd, dl, DH-40, 30, 54, 'brique', pas=90)
coursive(wd, 500, 660, 70, x=1140-dx, pas=165)
wr = pan((dx, YF, 0), (0, 1, 0))
boite_col((dx, YF-18, DH/2), (dl, 36, DH))
compte('magasin')

# ---------------- cour : portail sur la rue des Cornues
pf = pan(((AX1+DX0)/2, YF, 0), (0, 1, 0)); pl = DX0-AX1; gm = baie(100, 0, 320, 300, 'droit', passe=True, nu=True)
mur(pf, pl, 320, [gm], BR, 36, BR, chants='h'); soubassement(pf, pl, 70, 6, 'pierre', [gm])
K = Lot('Portail', pf); K.bande([(-2, 318), (8, 318), (10, 328), (-4, 340), (-38, 328)], -pl/2, pl/2, 'pierre')
for u in np.arange(-pl/2+40, pl/2-20, 44): K.cyl((u, 16, 336), (u, 16, 382+6*math.sin(u)), 2, 'fer_noir', 5); K.rev([(3.6, 0), (.3, 16)], (u, 16, 382+6*math.sin(u)), UZ, 'fonte', 6)
K.cyl((-pl/2+30, 16, 362), (pl/2-30, 16, 362), 2.4, 'fer_noir', 5)
for s in (-1, 1):
    for i in range(10): u = 100+s*(9+16*i); K.boite(u-1.4, u+1.4, 14, 18, 8, 292, 'fer_noir')
    for w in (14, 110, 200, 286): K.boite(*sorted((100+s*3, 100+s*158)), 12, 20, w-3, w+3, 'fer_noir')
    K.boite(*sorted((100+s*4, 100+s*154)), 14, 18, 14, 108, 'tole_rouillee')
K.boite(92, 108, 6, 14, 120, 142, 'laiton'); K.col(-60, 260, 10, 24, 0, 292); K.fin()
K = Lot('Cour'); g = np.random.default_rng(2)
for i in range(16): p = V3((-440+g.normal(0, 70), 1430+g.normal(0, 70), g.uniform(2, 60))); K.barreau(p, p+V3((g.uniform(-90, 90), g.uniform(-90, 90), g.uniform(-14, 18))), g.uniform(5, 16), g.uniform(3, 9), ('tole_rouillee', 'fonte', 'acier', 'bronze')[i % 4])
for x_, y_ in ((420, 1240), (478, 1262), (446, 1310), (560, 1600)): fut(K, x_, y_, 0, col=True)
caisse(K, 120, 1210, 0, 150, 100, 110, 'tole_rouillee', col=True); K.fin(); boite_col((-440, 1430, 40), (240, 240, 80))
compte('cour')

# ================================================================ 2. MACHINES DU MÉTIER
# ---------------- treuil à vapeur derrière la grande baie de la tour, grille ouverte sur le quai
K = Lot('Loge_treuil'); x0, x1 = TX0+44, TX1-44
K.boite(x0-20, x1+20, TY0+180, TY0+186, 0, 390, 'brique_vernissee'); K.boite(x0-20, x0-14, TY0+40, TY0+180, 0, 390, 'brique_vernissee'); K.boite(x1+14, x1+20, TY0+40, TY0+180, 0, 390, 'brique_vernissee'); K.boite(x0-20, x1+20, TY0+40, TY0+180, 384, 392, 'fer_noir'); K.boite(x0-20, x1+20, TY0, TY0+182, -1, 42, 'fonte')
for x_ in (TX0+62, TX1-62): K.boite(x_-10, x_+10, TY0+104, TY0+124, 42, 232, 'fonte')
K.fin()
# pignon 16 -> roue 52, module 5 : entraxe 170
pA = V3((TX0+102, TY0+75, 118)); ang = math.degrees(math.atan2(1.05, 1.34)); MxT = base3(pA, UX, V3((0, -1, 0)))
axes, v2 = train('Treuil', MxT, [(2, 18, 60, 38.)], .42, mats=('acier', 'laiton'), ep=13)
pB = axes[-1].translation if hasattr(axes[-1], 'translation') else V3(axes[-1][:3])
K = Lot('Paliers_treuil')
for p in (pA, pB):
    K.cyl((p.x, TY0+56, p.z), (p.x, TY0+150, p.z), 6, 'acier_poli', 10)
    for y in (TY0+96, TY0+140): K.boite(p.x-15, p.x+15, y-7, y+7, p.z-13, p.z+13, 'fonte'); K.boite(p.x-9, p.x+9, y-8, y+8, p.z+11, p.z+19, 'bronze'); K.barreau((p.x, y, p.z-12), (p.x, y, 40), 14, 12, 'fonte', UX)
    K.rev([(11, 0), (11, 5), (6, 9)], (p.x, TY0+56, p.z), V3((0, -1, 0)), 'laiton', 10)
K.fin()
tam = Lot('Tambour'); tam.rev([(34, -34), (50, -30), (50, -24), (34, -22), (34, 22), (50, 24), (50, 30), (34, 34)], (pB.x, TY0+118, pB.z), UY, 'fonte', 18)
for k in range(6): tam.rev([(36, -3), (38.5, 0), (36, 3)], (pB.x, TY0+101+k*7.2, pB.z), UY, 'acier', 16, False)
tam.boite(pB.x-3, pB.x+3, TY0+80, TY0+86, pB.z-46, pB.z+46, 'laiton_mat')
anime(tam.fin(), Matrix(), (pB.x, TY0+118, pB.z), (0, -1, 0), 'tourne', v2)
# manivelle, bielle et cylindre couché sur le pignon
K = Lot('Manivelle'); K.rev([(34, -4), (36, 0), (34, 4)], (pA.x, TY0+44, pA.z), UY, 'fonte', 20); K.boite(pA.x-6, pA.x+6, TY0+34, TY0+44, pA.z-5, pA.z+30, 'acier'); K.cyl((pA.x, TY0+30, pA.z+24), (pA.x, TY0+44, pA.z+24), 5, 'acier_poli', 8)
anime(K.fin(), Matrix(), (pA.x, TY0+40, pA.z), (0, -1, 0), 'tourne', .42)
K = Lot('Cylindre'); cz = 290.; cx = pA.x
K.rev([(32, 0), (32, 5), (26, 6), (26, 62), (32, 63), (32, 68), (12, 76)], (cx, TY0+40, cz-72), UZ, 'peinture_verte', 18); [K.rev([(27.4, -2), (27.4, 2)], (cx, TY0+40, z), UZ, 'laiton', 18, False) for z in (cz-58, cz-24)]
[K.boulon((cx+29*math.cos(t), TY0+40+29*math.sin(t), cz-4), UZ, 2.2, 'acier') for t in np.arange(8)*PI/4]; K.boite(cx-34, cx+34, TY0+56, TY0+110, cz-50, cz-24, 'fonte'); K.fin()
K = Lot('Tige'); K.cyl((cx, TY0+40, cz-72), (cx, TY0+40, cz-124), 4, 'acier_poli', 8); K.barreau((cx, TY0+38, cz-118), (cx, TY0+36, pA.z+24), 8, 5, 'acier', UX); K.boite(cx-9, cx+9, TY0+33, TY0+47, cz-126, cz-112, 'bronze')
anime(K.fin(), Matrix(), (cx, TY0+40, cz), (0, 0, 1), 'glisse', .42, amp=14.)
conduite([(cx+26, TY0+40, cz-30), (cx+70, TY0+40, cz-30), (cx+70, TY0+40, 372), (TX1-60, TY0-12, 372), (TX1-30, TY0-12, 320)], 7, 'laine_laitier', coude=12)
robinet((cx+70, TY0+40, cz+40), (0, 0, 1), (0, -1, 0), 7)
lampe((TX0+90, TY0+58, 350), 130, (1., .55, .2), 6, groupe='atelier'); lampe_ampoule((TX0+90, TY0+58, 360), (0, 0, -1), 4, puissance=.1)
vapeur((cx, TY0+10, cz-78), (.2, -.6, -.2), .7, .12, .8, 'vapeur', .84)
K = Lot('Grille_treuil', tf)
for u in np.arange(-138, 140, 23): K.cyl((u, 4, 40), (u, 4, 328+40*math.cos(u/150*PI/2)), 2, 'fer_noir', 6)
for z in (52, 138, 264): K.boite(-150, 150, 1, 7, z-3, z+3, 'fer_noir')
K.boite(-152, 152, -4, 8, 134, 142, 'laiton_mat'); K.fin(); boite_col(((TX0+TX1)/2, TY0+2, 200), (300, 12, 330))
# levier de débrayage, frein : on y touche du quai
K = Lot('Levier'); K.boite(TX1-52, TX1-22, TY0-22, TY0-2, 0, 14, 'fonte'); K.barreau((TX1-37, TY0-12, 10), (TX1-37, TY0-58, 112), 6, 4, 'fer_noir', UX); K.rev([(2.4, 0), (4, 4), (4, 20), (2, 24)], (TX1-37, TY0-56, 108), V3((0, -.4, .9)), 'laiton', 8); K.boite(TX1-48, TX1-26, TY0-36, TY0-4, 40, 46, 'acier'); K.fin()
ancre('interaction', (TX1-37, TY0-66, 125), (0, 1, 0), action='treuil'); ancre('poste', (TX0+110, TY0-70, 0), (0, 1, 0), metier='treuilliste')
compte('treuil')

# ---------------- roue de renvoi du beffroi : 2,2 m, huit bras, le câble monte dessus
rw = 100.; wz = TZ+138; wy = TY0+34; v3 = v2*36/rw
K = Lot('Roue_cable')
for o, r_ in ((-9, rw+9), (0, rw), (9, rw+9)): K.rev([(rw-12, o-3), (r_, o-3), (r_, o+3), (rw-12, o+3)], (xc, wy, wz), UY, 'fonte' if o else 'fer_noir', 36, False)
for i in range(8):
    t = i*PI/4; K.barreau((xc+16*math.cos(t), wy, wz+16*math.sin(t)), (xc+(rw-9)*math.cos(t), wy, wz+(rw-9)*math.sin(t)), 11, 7, 'peinture_rouge', UY)
K.rev([(20, -18), (24, -10), (24, 10), (20, 18)], (xc, wy, wz), UY, 'fonte', 14); K.rev([(9, -22), (9, -18)], (xc, wy, wz), UY, 'laiton', 10)
K.boite(xc+rw-30, xc+rw-14, wy-11, wy+11, wz-7, wz+7, 'laiton_mat')
anime(K.fin(), Matrix(), (xc, wy, wz), (0, -1, 0), 'tourne', v3)
K = Lot('Chevalet_roue'); K.cyl((xc, wy-30, wz), (xc, wy+40, wz), 7, 'acier_poli', 10)
for y in (wy-24, wy+30): K.boite(xc-16, xc+16, y-7, y+7, wz-14, wz+14, 'fonte'); K.boite(xc-9, xc+9, y-8, y+8, wz+14, wz+21, 'bronze'); [K.barreau((xc+s*56, y, TZ+10), (xc+s*10, y, wz-8), 10, 9, 'fer_noir', UY) for s in (-1, 1)]
for s in (-1, 1): K.cyl((xc+s*(rw-6), wy, wz), (xc+s*(rw-6), wy, TZ-6 if s < 0 else TZ+12), 1.6, 'acier', 6)
K.fin()
# contrepoids sur la façade de la tour, entre deux guides ; son câble vient de la roue
cxw = xc+100
K = Lot('Guides')
for u in (cxw-30, cxw+30): K.boite(u-3, u+3, TY0-16, TY0-4, 440, TZ+8, 'fer_noir'); [K.boite(u-7, u+7, TY0-8, TY0+2, z-5, z+5, 'fonte') for z in np.arange(470, TZ, 170)]
K.boite(cxw-42, cxw+42, TY0-24, TY0+2, 428, 444, 'fonte'); K.cyl((cxw, TY0-20, 444), (cxw, TY0-20, 456), 9, 'bronze', 10)
K.boite(cxw-20, cxw+20, TY0-30, TY0+2, TZ+6, TZ+14, 'fer_noir'); K.rev([(20, -5), (22, 0), (20, 5)], (cxw, TY0-16, TZ+30), UY, 'fonte', 16); K.fin()
K = Lot('Contrepoids'); zc = 760.
for i in range(6): K.boite(cxw-26, cxw+26, TY0-22, TY0-2, zc+i*19, zc+i*19+17, 'fonte')
K.boite(cxw-28, cxw+28, TY0-24, TY0, zc+114, zc+124, 'fer_noir'); K.boite(cxw-12, cxw+12, TY0-24, TY0-22, zc+52, zc+66, 'laiton'); K.cyl((cxw, TY0-12, zc+124), (cxw, TY0-12, TZ+120), 1.6, 'acier', 6)
anime(K.fin(), Matrix(), (cxw, TY0-12, zc), (0, 0, 1), 'glisse', .03, amp=150.)
K = Lot('Cable_tour'); K.tube([V3((xc+rw-6, wy, TZ+60)), V3((cxw, TY0-12, TZ+50)), V3((cxw, TY0-12, TZ+30))], 1.6, 'acier', 6); K.fin()
panneau('cote_poids', (cxw-78, TY0-6, 468), (0, -1, 0), 40)
# compteur des pesées à tambours sur la face de la tour
horloge_tambours(tf, -70, 1010, 417, 3, 24, 22, .02, puissance=40)
compte('beffroi, contrepoids')

# ---------------- grand palan du pignon : potence en treillis sous capuchon de zinc, plateau chargé pendu devant l'auvent
py = -400.; pz = 1490.; zc = 690.
K = Lot('Potence_pignon')
K.boite(xa-12, xa+12, py-52, 60, pz, pz+8, 'fer_noir'); K.boite(xa-4, xa+4, py-52, 60, pz+8, pz+34, 'fer_noir', '-z+z'); K.boite(xa-12, xa+12, py-52, 60, pz+34, pz+42, 'fer_noir')
K.barreau((xa, -2, 1190), (xa, py+40, pz+2), 16, 16, 'peinture_rouge', UX); K.boite(xa-26, xa+26, -8, 2, 1160, 1230, 'fonte')
for t in (.3, .55, .8):
    q = V3((xa, -2, 1190)).lerp(V3((xa, py+40, pz+2)), t); K.barreau(q, (xa, q.y, pz+2), 9, 9, 'fer_noir', UX); K.barreau(q, (xa, q.y+100, pz+2), 7, 7, 'fer_noir', UX)
for s_ in (-1, 1):
    Q = [(xa, py-40, pz+170), (xa+s_*120, py-40, pz+70), (xa+s_*120, 4, pz+70), (xa, 4, pz+170)]
    K.add('zinc', Q, [(0, 1, 2, 3) if s_ > 0 else (3, 2, 1, 0)]); K.add('tole', [(x, y, z-4) for x, y, z in Q], [(3, 2, 1, 0) if s_ > 0 else (0, 1, 2, 3)])
    K.barreau((xa, py-40, pz+168), (xa+s_*120, py-40, pz+68), 12, 14, 'fer_noir', UZ); K.barreau((xa+s_*120, py-40, pz+68), (xa+s_*120, 4, pz+68), 10, 10, 'fer_noir', UZ)
    for y_ in (-20, py*.55): K.barreau((xa+s_*112, y_, pz+74), (xa+s_*8, y_, pz+20), 7, 7, 'fer_noir', UY)
    K.boite(xa+s_*16-3, xa+s_*16+3, py-9, py+9, pz-52, pz+2, 'fer_noir')
K.cyl((xa, py-46, pz+172), (xa, 6, pz+172), 7, 'cuivre', 8)
K.cyl((xa-20, py, pz-48), (xa+20, py, pz-48), 5, 'laiton', 8); K.fin()
K = Lot('Poulie_pignon'); K.rev([(40, -9), (46, -5), (36, 0), (46, 5), (40, 9)], (xa, py, pz-48), UX, 'fonte', 18)
for a_ in range(4): t = a_*PI/4; K.barreau((xa, py-40*math.cos(t), pz-48-40*math.sin(t)), (xa, py+40*math.cos(t), pz-48+40*math.sin(t)), 8, 5, 'peinture_rouge', UX)
anime(K.fin(), Matrix(), (xa, py, pz-48), (1, 0, 0), 'tourne', .12)
K = Lot('Charge')
K.boite(xa-112, xa+112, py-62, py+62, zc, zc+12, 'plaque_sol'); K.boite(xa-116, xa+116, py-66, py+66, zc-10, zc, 'fer_noir')
caisse(K, xa-52, py, zc+12, 100, 108, 96, 'tole_rouillee'); caisse(K, xa+56, py, zc+12, 100, 108, 72, 'peinture_verte'); caisse(K, xa+50, py, zc+85, 84, 92, 60, 'tole')
for s_ in (-1, 1):
    for u_ in (-1, 1): K.cyl((xa+s_*106, py+u_*58, zc+8), (xa, py, zc+252), 3.2, 'acier', 5)
K.rev([(10, 0), (16, 12), (10, 24)], (xa, py, zc+244), UZ, 'laiton', 10); K.cyl((xa, py-44, zc+262), (xa, py-44, pz+10), 4.5, 'acier', 6); K.cyl((xa, py, zc+262), (xa, py-44, zc+262), 3, 'fer_noir', 5)
anime(K.fin(), Matrix(), (xa, py, zc), (0, 0, 1), 'glisse', .045, amp=70.)
# arbre de renvoi : le câble de la tour court sur le mur jusqu'à la lucarne
K = Lot('Renvoi_toit')
K.tube([V3((TX0+20, TY0+100, TZ+40)), V3((AX1-10, 120, AF-150)), V3((xa+40, 40, pz+30))], 1.5, 'acier', 5)
for p in (V3((TX0+20, TY0+100, TZ+40)), V3((AX1-10, 120, AF-150))): K.rev([(14, -4), (16, 0), (14, 4)], p, UY, 'fonte', 12); K.barreau(p, p+V3((0, 30, -34)), 6, 5, 'fer_noir')
K.barreau((AX1-10, 150, AF-184), (AX1-60, 150, AH+170), 8, 8, 'fer_noir'); K.fin()

# ---------------- palan roulant du magasin (est)
palan_roulant(wd, 760-dx, 1360-dx, 935, 120, 110, 44., 'plaque', pas=200)
compte('palans')

# ---------------- passerelle entre le pignon et la tour, par-dessus la cour du quai
passerelle((AX1, 190, 840), (TX0, 190, 840), 130, suspentes=0)
K = Lot('Potences')
for x_ in (-420, -170, 80): K.barreau((x_, BY+2, 640), (x_, 140, 816), 10, 8, 'fer_noir', UX); K.boite(x_-9, x_+9, 132, BY+2, 812, 824, 'fer_noir'); K.boite(x_-14, x_+14, BY-5, BY+2, 614, 668, 'fonte'); K.boite(x_-4, x_+4, BY+2, BY+12, 640, 815, 'fer_noir')
K.fin(); compte('passerelle')

# ================================================================ 3. AUVENT, RAIL DU BRAS DE POUTRE
COLS = [-1374., -925., -470., 10., 455., 925., 1374.]
for i, x_ in enumerate(COLS):
    colonne((x_, -300, 0), 440, 12, bras=2, l_bras=46, n=8, cannelee=i % 2 == 0)
    K = Lot('Console_rail'); K.boite(x_-7, x_+7, -300, -176, 440, 456, 'fonte'); K.boite(x_-5, x_+5, -200, -176, 418, 440, 'fer_noir'); K.barreau((x_, -296, 388), (x_, -214, 440), 8, 7, 'fer_noir', UX); [K.boulon((x_, y, 456), UZ, 2.6, 'acier') for y in (-192, -240)]
    yw = BY if AX1 < x_ < BX1 else (TY0 if TX0 < x_ < TX1 else DY if x_ > DX0 else 0.)
    K.barreau((x_, -316, 462), (x_, 0, 528), 9, 12, 'fer_noir'); K.barreau((x_, -300, 456), (x_, -2, 468), 6, 6, 'fer_noir'); K.barreau((x_, -150, 462), (x_, -150, 494), 5, 5, 'fer_noir', UY); K.barreau((x_, -300, 458), (x_, -150, 492), 5, 4, 'fer_noir', UX)
    if yw > 0: K.barreau((x_, -4, 528), (x_, yw+2, 528), 9, 12, 'fer_noir'); K.barreau((x_, yw-2, 440), (x_, yw-110, 522), 7, 7, 'fer_noir', UX); K.boite(x_-12, x_+12, yw-4, yw+2, 410, 534, 'fonte')
    K.fin()
# couverture : travées de tôle ondulée dépareillées et de verre armé, lambrequin découpé, chéneau continu
K = Lot('Auvent'); g = np.random.default_rng(31); a, b = V3((0, -336, 468)), V3((0, 2, 536)); n = 36; w = 2*BOUT/n
for i in range(n):
    u0 = -BOUT+i*w; u1 = u0+w; r = g.random()
    if 21 <= i <= 25: continue
    mg = i > 25; a, b = V3((0, -336, 468+(46 if mg else 0))), V3((0, 62 if mg else 2, 536+(46 if mg else 0))); verre = (i % 9 in (4, 5)) or (AX1 < u0 < BX1-w and i % 2 == 0)
    mat = 'vitre_sale' if verre else 'tole_rouillee' if r < .3 else 'zinc' if r < .5 else 'tole'; dz = g.uniform(0, 3); dy = g.uniform(-9, 6) if not verre else 0
    V = [(u0, a.y+dy, a.z+dz), (u1, a.y+dy, a.z+dz), (u1, b.y, b.z+dz), (u0, b.y, b.z+dz)]; K.add(mat, V, [(0, 1, 2, 3)]); K.add(mat, [(x, y, z-2) for x, y, z in V], [(3, 2, 1, 0)])
    K.barreau((u0+2.5 if i == 0 else u0, a.y+3, a.z+2), (u0+2.5 if i == 0 else u0, b.y, b.z+2), 5, 5, 'fer_noir')
    if not verre:
        for k in (1, 2): K.barreau((u0+k*w/3, a.y+dy+1, a.z+dz+1.4), (u0+k*w/3, b.y, b.z+dz+1.4), 6, 2.4, mat)
    for k in range(2): x_ = u0+w*(.25+.5*k); dh = 46 if mg else 0; K.add('fer_noir', [(x_-w*.23, -332, 454+dh), (x_+w*.23, -332, 454+dh), (x_+w*.2, -332, 440+dh), (x_, -332, (428 if (i+k) % 11 else 446)+dh), (x_-w*.2, -332, 440+dh)], [(0, 1, 2, 3, 4)[::-1]])
for k_, (u0, u1, dh) in enumerate(((-1440, -1200, 0), (-1200, -960, 0), (-960, -720, 0), (-720, -480, 0), (-480, -240, 0), (-240, 0, 0), (0, 240, 0), (640, 880, 46), (880, 1120, 46), (1120, 1280, 46), (1280, 1440, 46))):
    yg = -342; K.boite(u0+.5, u1-.5, yg, yg+16, 454+dh, 458+dh, 'zinc'); K.boite(u0+.5, u1-.5, yg-3, yg, 454+dh, 470+dh, 'cuivre' if k_ % 5 == 2 else 'zinc'); K.boite(u1-4, u1, yg-4, yg+18, 450+dh, 472+dh, 'fer_noir')
for x_ in (925, 1374): K.boite(x_-6, x_+6, -306, -294, 456, 522, 'fonte'); K.boite(x_-6, x_+6, -8, 4, 520, 576, 'fonte')
K.barreau((-1440+80*26, -336, 512), (-1440+80*26, 62, 580), 8, 10, 'fer_noir'); K.barreau((240, -336, 468), (240, 2, 536), 8, 10, 'fer_noir')
K.boite(-BOUT, BOUT, -312, -296, 452, 466, 'fonte')
# part couverte de la halle en retrait : verre armé à plat
for u in np.arange(AX1, BX1-10, 150): K.boite(u+2, u+148, 2, BY-2, 534, 536, 'vitre_sale' if int(u) % 4 else 'tole'); K.boite(u-3, u+3, 2, BY, 529, 540, 'fer_noir')
K.fin(); boite_col((0, -168, 495), (2*BOUT, 330, 20))
for x_, x2 in ((-1180, -1180), (1180, 1180)): descente(pan((x_+220, -336, 0)), 0, 8, 452 if x_ < 0 else 496, 5, 'zinc', y=0, cuvette=False, graine=int(x_))
compte('auvent')
# rail de 24 m : poutre en I, chemin de roulement poli, crémaillère m 20 en flanc, butoirs
K = Lot('Rail'); ry = -188.
K.boite(-1200, 1200, ry-13, ry+13, 414, 420, 'fer_noir'); K.boite(-1200, 1200, ry-3, ry+3, 386, 414, 'fer_noir', '-z+z'); K.boite(-1200, 1200, ry-13, ry+13, 380, 386, 'fer_noir'); K.boite(-1196, 1196, ry-11, ry-5, 378.6, 380, 'acier_poli'); K.boite(-1196, 1196, ry+5, ry+11, 378.6, 380, 'acier_poli')
K.boite(-1200, 1200, ry+13, ry+19, 401, 414, 'acier')
for x_ in np.arange(-1198, 1190, 12.56): K.add('acier', [(x_, ry+25, 392.5), (x_+7.8, ry+25, 392.5), (x_+5.8, ry+25, 401.5), (x_+2, ry+25, 401.5), (x_, ry+19, 392.5), (x_+2, ry+19, 401.5), (x_+7.8, ry+19, 392.5), (x_+5.8, ry+19, 401.5)], [(0, 1, 2, 3), (4, 0, 3, 5), (1, 6, 7, 2)])
for x_ in np.arange(-1190, 1200, 180): K.boite(x_-3, x_+3, ry-11, ry+11, 386, 414, 'fer_noir', '-z+z');
for s in (-1, 1): K.boite(*sorted((s*1200, s*1218)), ry-20, ry+22, 350, 424, 'fonte'); K.rev([(11, 0), (11, 8), (8, 12)], (s*1200, ry, 366), V3((-s, 0, 0)), 'fer_noir', 12); K.boite(*sorted((s*1218, s*1222)), ry-14, ry+16, 356, 420, 'peinture_rouge')
for k in range(23): x_ = 1060+k*5.4+(k//5)*4; K.boite(x_, x_+1.2, ry-13.6, ry-13, 381, 385, 'laiton')              # entailles des pesées, côté du butoir
K.fin()
# ancrage des conduites à genoux, au milieu du rail, 1,5 m en retrait
K = Lot('Ancrage'); ax, ay = 60., ry+150
K.boite(ax-26, ax+26, ay-18, ay+18, 418, 424, 'fonte'); K.cyl((ax, ay, 396), (ax, ay, 462), 10, 'fonte', 12); [K.rev([(14, -4), (14, 4)], (ax+s*10, ay, 402), UZ, 'bronze', 12) for s in (-1, 1)]; K.barreau((ax, ay, 420), (ax, -2, 462), 10, 8, 'fer_noir', UX); K.barreau((ax, ay, 430), (ax, ay-2, 528), 8, 8, 'fer_noir', UX)
K.tube(coudes([(ax-10, ay, 402), (ax-190, ay-60, 402), (ax-300, ry+60, 396)], 30), 5.5, 'laine_laitier', 9); K.tube(coudes([(ax+10, ay, 394), (ax+180, ay-50, 394), (ax+300, ry+60, 396)], 30), 5.5, 'cuivre', 9)
for x_ in (ax-300, ax+300): K.rev([(9, -7), (9, 7)], (x_, ry+60, 396), UZ, 'bronze', 10); K.boite(x_-12, x_+12, ry+13, ry+66, 386, 392, 'fer_noir')
K.fin()
conduite([(ax, ay, 462), (ax, 20, 480), (ax+40, 20, 320), (ax+40, BY-14, 320)], 5, 'cuivre', coude=16)
volant((ax, 2, 478), (0, -1, 0), 15, tige=18)
vapeur((ax-298, ry+60, 390), (0, -.3, -1), .25, .08, .6, 'vapeur', .2)
compte('rail')

# ================================================================ 4. FLUIDES : Capillaire et courant le long du quai, raccords à +-1440
def ligne(z, dy, r, mat):
    pts = [(-BOUT, -12+dy), (AX1-6, -12+dy), (AX1-6+14, BY-14+dy), (BX1-24, BY-14+dy), (BX1-10, TY0-14+dy), (DX0+4, TY0-14+dy), (DX0+22, DY-14+dy), (1384, DY-14+dy), (1420, -12+dy), (BOUT, -12+dy)]
    conduite([(x, y, z) for x, y in pts], r, mat, ecrous=False, coude=10)
ligne(320, 0, 7, 'laine_laitier'); ligne(347, 4, 1.8, 'fer_noir')
K = Lot('Colliers')
for x_ in np.arange(-1350, 1400, 120):
    yw = 0 if x_ < AX1-20 else BY if x_ < BX1-24 else TY0 if x_ < DX0+4 else DY
    if -350 < x_ < 10 or TX0+40 < x_ < TX1-40: continue
    K.boite(x_-2.5, x_+2.5, yw-20, yw+1, 309, 313, 'fer_noir'); K.boite(x_-3.5, x_+3.5, yw-22, yw-19, 311, 329, 'fer_noir'); K.cyl((x_, yw-10, 347), (x_, yw+1, 347), 2.6, 'porcelaine', 7)
K.fin()
purge(AV, -1372, 320, 50, 4, .4); compteur(wa, -1180-o_, 150, .55, graine=4); compteur(wd, 1262-dx, 150, .3, 'courant', graine=6)
# colonne d'échappement de la tour, sur son flanc est, au-dessus du magasin
echappement(te, 130, 320, 1690, 14, 34, rythme=.11, graine=2)
conduite([(TX0+102, TY0+52, cz-4), (TX0+102, TY0+52, 420), (TX1+30, TY0+52, 420), (TX1+32, 150, 420)], 8, 'tole', coude=14)
descente(AV, -BOUT+22, 8, AH-30, 6, 'zinc', graine=3); descente(AV, AX1-28, 540, AH-30, 6, 'fonte', graine=5, dauphin=False); descente(wd, 1426-dx-18, 545, DH-30, 5.5, 'zinc', graine=8, dauphin=False)
descente(AR, -DX1+24, 8, DH-30, 6, 'fonte', graine=9)
compte('fluides')

# ---------------- arrière et toits
condenseur(gw, -235, 90, 560, 4, 12, 40, graine=2, detail=0)
bouquet_cheminees((-520, 1090, BH-10), (520, 420, 610), 19, graine=5, fumee=2, detail=0)
reservoir((120, 1420, 0), 260, 74, 330, 0, graine=7, detail=0)
conduite([(120, 1420, 318), (120, 1300, 318), (60, 1150, 470), (60, 1120, 470)], 6, 'cuivre', coude=14)
souche((1230, 1420, DH+40), 110, 56, 270, 3, graine=4, fumee=1)
ventilateur((880, 760, DH+170), 30, 90, (0, -1, 0), 1.1)
citerne((-640+190, 700, BH+150), 60, 100, 40, graine=3)
K = Lot('Chevetre'); [K.barreau((-450+s*48, 700+u*48, BH+152), (-450+s*48, 700+u*48, BH-8), 9, 9, 'fer_noir', UX) for s in (-1, 1) for u in (-1, 1)]; K.fin()
lucarne(pan((-1310, 900, 0), (-1, 0, 0)), 0, AH+105, 100, 110, 130, 42, .8, graine=2)
K = Lot('Trappes_toit', T1(xm-200, 1150, AH+222)@R(-math.atan((AF+20-AH)/hw), 4, 'Y'))
K.boite(-60, 60, -70, 70, 0, 9, 'tole_rouillee'); K.boite(-52, 52, -62, 62, 9, 11, 'zinc'); K.fin()
# pignon arrière du magasin : deux portes de charge aveuglées de tôle, bandeau, ancres de tirants, potence sous l'oculus
for u_, z_, m_ in ((-dx-262, 330, 'tole_rouillee'), (-dx+130, 620, 'peinture_verte')):
    gp_ = baie(0, z_, 130, 190, 'arc', 24); vantaux(dec(AR, x=u_, y=-15), gp_, m_, graine=int(z_), retrait=8)
    K = Lot('Encadrement_arriere', AR); K.suit(contour(gp_, 0, 6)[::-1], [(-1, .2), (14, .2), (14, 18), (-1, 18)], 'refractaire', T=T1(u_, 0, 0), radial=True); K.boite(u_-90, u_+90, -24, 2, z_-16, z_, 'pierre'); K.fin()
K = Lot('Tirants_arriere', AR)
K.bande([(-1, 570), (7, 572), (8, 584), (-1, 590)], -DX1+4, -DX0-4, 'pierre')
for u_ in (-DX1+110, -dx-60, -dx+280):
    for z_ in (470, 850): [K.barreau((u_-s*24, -5, z_-24), (u_+s*24, -5, z_+24), 9, 6, 'fer_noir', V3((0, -1, 0))) for s in (-1, 1)]; K.boite(u_-5, u_+5, -10, 2, z_-5, z_+5, 'fonte')
K.boite(-dx-7, -dx+7, -40, 2, DH+40, DH+54, 'fer_noir'); K.barreau((-dx, -2, DH-30), (-dx, -34, DH+42), 8, 6, 'fer_noir', UX); K.rev([(11, -3), (13, 0), (11, 3)], (-dx, -34, DH+28), UX, 'fonte', 12); K.cyl((-dx, -34, DH+28), (-dx, -34, 700), 1.6, 'acier', 5); K.fin()
compte('arrieres et toits')

# ---------------- ce qu'on lit, touche et entretient
K = Lot('Enseigne_auvent'); K.boite(-1178, -872, -352, -346, 468, 560, 'fer_noir'); K.boite(-1170, -880, -354, -352, 476, 552, 'email_blanc'); [K.boite(u-3, u+3, -346, -330, 456, 560, 'fer_noir') for u in (-1168, -882)]; K.fin()
panneau('ens_porteurs', (-1025, -356, 514), (0, -1, 0), 180)
panneau('cons_je_monte', (-1185, -30, 250), (0, -1, 0), 50)
K = Lot('Plaques'); K.boite(TX0+8, TX0+36, TY0-3, TY0+3, 181, 199, 'fer_noir'); K.boite(-1213, -1157, -28, -24, 232, 268, 'fer_noir'); K.boite(-1190, -1180, -26, 2, 244, 256, 'fer_noir'); K.fin()
panneau('numero_2', (-850, -20, 215), (0, -1, 0), 24)
plaque_id((10, -309.5, 165), (0, -1, 0), [('FONDERIE', 3.6), ('PORTEUR 3 T', 3), ('N° 2291', 2.6)], 26, 17)
plaque_id((TX0+22, TY0-3, 190), (0, -1, 0), [('TREUIL', 4), ('900 KG', 3.4)], 30, 18)
boite_livrets(wd, 1262-dx+6, 232, graine=3)
applique(wa, -1190-o_, 370, 'gaz', 70, 8, 30, groupe='rue'); applique(wb, 140-ob, 420, 'abat', 90, 9, 46, groupe='rue'); applique(wd, 1022-dx, 372, 'col', 80, 9, 50); applique(AR, -xa+130, 300, 'gaz', 50, 7)
lampe((-1025, -250, 420), 70, portee=8); lampe_ampoule((-1025, -250, 432), (0, 0, -1), 4, puissance=.1)
lampe((760, -240, 420), 70, portee=8); lampe_ampoule((760, -240, 432), (0, 0, -1), 4, puissance=.1)
K = Lot('Tiges_lampes'); [K.cyl((x_, -250 if x_ < 0 else -240, 430), (x_, -250 if x_ < 0 else -240, 505 if x_ < 0 else 545), 1.4, 'fer_noir', 5) for x_ in (-1025, 760)]; K.cyl((TX0+90, TY0+58, 358), (TX0+90, TY0+58, 386), 1.4, 'fer_noir', 5); K.fin()
# chaîne d'amarre, chasse-roues, marchandises en attente sous l'auvent (passage libre de 110 cm le long des portes)
for x_ in (-362, 22): chasse_roue((x_, BY-52, 0))
K = Lot('Attente'); g = np.random.default_rng(9)
for x_, y_, w_, h_ in ((-1320, -270, 90, 80), (-700, -262, 100, 90), (-702, -266, 74, 60), (1180, -262, 110, 74), (330, 150, 90, 78)):
    zz = 90 if w_ == 74 else 0; caisse(K, x_, y_, zz, w_, 68, h_, 'tole_rouillee' if x_ > 0 else 'tole', col=zz == 0)
for x_, y_ in ((-610, -250), (-560, -268), (1270, -255), (1322, -270), (840, -268)): fut(K, x_, y_, 0, col=True)
# bobine de câble et bollards d'amarrage au bord du quai
for x_ in (-1180, -240, 1220):
    K.rev([(22, 0), (20, 8), (13, 14), (12, 40), (20, 50), (21, 58), (6, 66)], (x_, -318, 0), UZ, 'fonte', 12); K.rev([(11, 20), (15, 24), (11, 28)], (x_, -318, 0), UZ, 'acier_poli', 12, False); K.col(x_-18, x_+18, -336, -300, 0, 60)
bx, by_ = 700., -262.
for s in (-1, 1): K.rev([(48, -3), (52, 0), (48, 3)], (bx, by_+s*28, 52), UY, 'fonte', 18)
K.rev([(26, -25), (26, 25)], (bx, by_, 52), UY, 'acier', 16); [K.rev([(27, -2), (28.6, 0), (27, 2)], (bx, by_+k, 52), UY, 'fer_noir', 14, False) for k in range(-18, 20, 18)]; K.col(bx-52, bx+52, by_-34, by_+34, 0, 104)
K.tube([V3((bx+20, by_, 66)), V3((bx+70, by_-30, 6)), V3((bx+150, by_-20, 3)), V3((bx+200, by_-52, 3)), V3((1220, -320, 34))], 2.2, 'acier', 6)
K.fin()
rapiecage(wa, -700-o_, 190, 70, 100, graine=2); rapiecage(wb, 215-ob, 70, 60, 46, 'tole_rouillee', graine=5); rapiecage(wd, 1000-dx, 250, 64, 80, 'brique', graine=7); rapiecage(OW, yo(820), 260, 90, 120, graine=9); rapiecage(tf, -172, 410, 44, 60, graine=4)
echelle(te, -170, 0, 1360, 40, 16, crinoline=False)
ancre('porte', (xa, 0, 0), (0, -1, 0), classe='P4', largeur=250, vers='interieur'); ancre('porte', (1140, DY, 0), (0, -1, 0), classe='P3', largeur=180, vers='interieur')
ancre('poste', (-760, -110, 0), (-1, 0, 0), metier='porteur'); ancre('poste', (1000, -90, 0), (0, 1, 0), metier='manutention')
ancre('interaction', (ax, ay-50, 0), (0, 1, 0), action='vanne'); ancre('assise', (-1330, -268, 82), (0, 1, 0)); ancre('assise', (1180, -262, 76), (0, 1, 0))
for x_ in (-700, 250, 900): ancre('accroche', (x_, -300, 440), (0, -1, 0), sorte='lanterne')
ancre('chemin', (-1200, -110, 0), id='q1', liens='q2'); ancre('chemin', (-170, -110, 0), id='q2', liens='q1,q3,a'); ancre('chemin', (460, -110, 0), id='q3', liens='q2,q4'); ancre('chemin', (1250, -110, 0), id='q4', liens='q3')
# bout est (rue du Puisard) : monte-charge muré, descentes qui se croisent, reprises de brique, évent à lames
rapiecage(ES, 420, 130, 150, 190, 'brique', graine=11); rapiecage(ES, 1180, 380, 100, 80, 'tole_rouillee', graine=12); rapiecage(ES, 760, 700, 130, 110, graine=13)
conduite([(XE+13, 150, 40), (XE+13, 150, 560), (XE+13, 520, 700), (XE+13, 1500, 700), (XE+13, 1500, 930)], 9, 'fonte', coude=30, ecrous=False)
conduite([(XE+10, 1640, 30), (XE+10, 1640, 320), (XE+10, 1050, 320), (XE+10, 1050, 190)], 6, 'cuivre', coude=20, ecrous=False)
K = Lot('Bout_est', ES)
for y_ in (150, 450, 700, 960, 1200, 1500): K.boite(y_-4, y_+4, -24, 2, 690 if 450 < y_ < 1500 else 556, 710 if 450 < y_ < 1500 else 568, 'fer_noir')
for y_ in (300, 560, 830): K.boite(y_-60, y_+60, -8, 1, 470, 590, 'fer_noir'); [K.boite(y_-54, y_+54, -16, -6, z_, z_+6, 'tole', T=None) for z_ in range(478, 580, 20)]
K.boite(330, 510, -14, 1, 230, 244, 'fer_noir'); K.boite(330, 510, -10, 0, 232, 242, 'laiton_mat'); K.fin()
applique(ES, 1090, 270, 'gaz', 60, 8, 14)
compte('bout est')
# bout ouest (chaussée) : ancres de tirants en X, colonne montante calorifugée, potence de guet et plaques rapportées
K = Lot('Bout_ouest', OW)
for y_, z_ in ((140, 420), (520, 420), (940, 420), (1280, 420), (1600, 420), (340, 795), (770, 795), (1200, 795), (1520, 795), (460, 1130), (1120, 1130)):
    u = yo(y_); [K.barreau((u-s*26, -5, z_-26), (u+s*26, -5, z_+26), 9, 5, 'fer_noir', V3((0, -1, 0))) for s in (-1, 1)]; K.rev([(9, 0), (7, 6), (3, 8)], (u, -7, z_), V3((0, -1, 0)), 'fonte', 8); K.boite(u-4, u+4, -6, 2, z_-4, z_+4, 'fer_noir')
for y_ in (330, 1140): u = yo(y_); K.boite(u-30, u+30, -20, 2, 640, 652, 'fonte'); K.barreau((u, -18, 650), (u, -2, 690), 6, 6, 'fer_noir', UX)
u = yo(1050); K.boite(u-70, u+70, -10, 1, 300, 380, 'fer_noir'); K.boite(u-64, u+64, -13, -10, 306, 374, 'email_blanc'); K.fin()
panneau('cote_poids', (XO-15, 1050, 325), (-1, 0, 0), 100)
conduite([(XO-13, 120, 20), (XO-13, 120, 640), (XO-13, 330, 660), (XO-13, 330, 1120), (XO-13, 700, 1180)], 9, 'laine_laitier', coude=28, ecrous=False)
conduite([(XO-10, 1700, 1150), (XO-10, 1460, 1150), (XO-10, 1460, 40)], 6, 'cuivre', coude=18, ecrous=False)
rapiecage(OW, yo(430), 330, 80, 60, 'tole_rouillee', graine=15); rapiecage(OW, yo(1560), 620, 70, 130, 'brique', graine=16)
applique(OW, yo(800), 300, 'gaz', 60, 8, 14); compteur(OW, yo(1200), 150, .4, graine=9);
def arcade(Mx, u, l, h, z=95.):
    """arc de décharge en saillie de 22 cm, de la plinthe à la corniche : casse les grands pans de brique"""
    A = Lot('Arcade', Mx); b = baie(u, z, l, h, 'cintre'); A.suit(contour(b, 0, 10)[::-1], [(-1, .2), (22, .2), (22, 30), (-1, 30)], ('brique', .5), radial=True)
    A.boite(u-18, u+18, -27, 1, z+h-14, z+h+36, 'pierre'); [A.boite(u+s_*(l/2+14)-24, u+s_*(l/2+14)+24, -26, 1, z+h-l/2-12, z+h-l/2+10, 'pierre') for s_ in (-1, 1)]; A.fin()
for y_, l_ in ((255, 300), (640, 320), (1020, 290), (1420, 370)): arcade(OW, yo(y_), l_, 1085)
for y_, l_ in ((255, 300), (640, 320), (1020, 290), (1420, 370)): arcade(ES, y_, l_, 800 if y_ < 500 else 840)
for u_ in (-1225, -875): arcade(AR, u_, 320, 810)
compte('bout ouest')
compte('usage')

exporter(dict(titre='Entrepôt du quai de la Grise', resume='Pignon à palans, tour du treuil à roue de renvoi, halle en retrait et magasin sous berceau ; auvent et rail de 24 m du Bras de poutre', fiche='docs/ville/quartier-des-trois-marteaux.md'), taille=(2880, 0, 1870), tolerer=('Fenetre_toile', 'Fenetre_laine_laitier', 'Fenetre_lueur', 'Fenetre_trou', 'Graduation', 'Aiguille', 'Chariot_fonte', 'Halle_brique', 'Halle_pierre', 'Rive_fer_noir', 'Compteur_email_blanc', 'Compteur_laiton', 'Compteur_encre', 'Ampoule', 'Filament', 'Grille_laiton_mat', 'Grille_bronze'))
