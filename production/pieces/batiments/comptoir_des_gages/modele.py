"""Comptoir des gages (VIL-INT-GAGE), au bout du quai de la Grise. 17,2 x 19,4 x 21 m.
Repère : façade -Y ; X > 304 passe au-dessus du canal (colonnes de fonte jusqu'à la banquette, z = -260).
Trois corps : la tour des réserves à gauche (guichet, monte-charge, chaudron), la halle de la roue à droite sur colonnes,
l'aile basse à sheds en arrière. La roue Ø 9,6 m tourne d'un clou toutes les 40 s : couronne 460 dents module 20, pignon 16.
La vapeur : chaudron ouvert du toit -> conduite d'eau tiède le long de la tour -> réserves, et purge sous le secteur bas de la roue.
Le courant : compteur du quai -> fusibles -> moteur de 2 kW sur socle -> réducteur à vis -> pignon -> couronne.
L'eau de pluie : toits -> chéneaux -> descentes -> canal."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from archi import *; from machines import *; from export import exporter
import anim
from meca import _developpante
demarrer('comptoir_des_gages', 'batiment')
anim.IPS = .5                                     # un tour de roue dure 29 minutes : deux poses par seconde suffiraient à peine
rg = np.random.default_rng(417)
CX, CZ = 350., 660.                               # axe de la roue
TX0, TX1 = -760., -160.                           # tour des réserves
def W(r, a, y): return V3((CX+r*math.cos(a), y, CZ+r*math.sin(a)))
def G(cx, cy, z=0.): return pan((cx, cy, z), (0, -1, 0))
def DR(x, cy): return pan((x, cy, 0), (1, 0, 0))
def GA(x, cy): return pan((x, cy, 0), (-1, 0, 0))
def AR(cx, y): return pan((cx, y, 0), (0, 1, 0))
def arc_baie(x, z, l, h, **k): return baie(x, z, l, h, 'arc', fleche=min(40, l*.14), **k)

# ================================================================ 1. TOUR DES RÉSERVES
F0 = G(-460, 0); F1 = G(-460, -50)
porte_g = baie_porte(-190, 'P3', imposte=50)
guichet_b = baie(40, 100, 140, 112, 'arc', fleche=14)
vitrine_b = arc_baie(205, 80, 104, 180, verre='verre')
mur(F0, 600, 380, [porte_g, guichet_b, vitrine_b], interieur='brique_vernissee', suie=.25)
porte(F0, porte_g, etat='ouverte', mat='peinture_rouge', graine=3, matricule='Q-24', fond=False, allumee=.9)
fenetre(F0, vitrine_b, (3, 4), graine=5, fond=False, usure=.05, allumee=0, rideau=False)
# étages en surplomb de 50 sur consoles de fonte
bow = dict(x=100, z=430, l=180, h=225)
e1 = arc_baie(250, 470, 76, 150)
e2 = [arc_baie(100, 725, 150, 185), arc_baie(250, 735, 72, 160)]
res = [baie(x, z, 112, 150, 'arc', fleche=12) for z in (1255, 1520) for x in (15, 205)]
mur(F1, 600, 1380, [e1]+e2+res, z=380, suie=.15, chants='gd')
bow_window(F1, bow['x'], bow['z'], l=bow['l'], h=bow['h'], sail=62, graine=9, allumee=1., mat='fonte')
fenetre(F1, e1, (2, 4), graine=11, allumee=.2); [fenetre(F1, b, (4 if b['l'] > 100 else 2, 4), graine=12+i, allumee=(.9 if i == 0 else 0)) for i, b in enumerate(e2)]
for i, b in enumerate(res):
    ouv = (1., 0., 0., .93)[i]
    if ouv > .5: fenetre(F1, b, (3, 4), graine=30+i, allumee=.5, retrait=14)
    else: L = Lot('Fond_reserve', F1); L.boite(b['x']-56, b['x']+56, 18, 19, b['z'], b['z']+150, 'trou', '+y'); L.fin()
    volets(F1, b, ouv, 'tole' if i % 3 else 'tole_rouillee', graine=i+2)
encorbellement(F1, 45, 965, l=300, h=228, sail=105, baies='OFO', mat='tole_rouillee', graine=14, allumee=.8, detail=0)   # réserve rapportée, en porte-à-faux
rapiecage(F1, 120, 700, 80, 46, 'tole', graine=8)
# corbeaux sous le surplomb
L = Lot('Corbeaux', F1)
for x in (-296, -178, -36, 140, 296):
    for k, (y1, z0) in enumerate(((50, 352), (34, 336), (18, 318))): L.boite(x-7, x+7, 50-y1, 50, z0, z0+17 if k else 381, 'fonte')
L.boite(-304, 304, -2, 52, 376, 386, 'pierre'); L.fin()
for x in (-300, -60, 290): pilastre(F1, x, 386, 1750, l=36, sail=13, base='cul', table=False)
for z in (690, 962, 1232, 1500): bandeau(F1, 600, z, 'brique' if z != 962 else 'pierre', 'dents' if z != 962 else 'larmier', onglets='')
corniche(F1, 600, 1690, 34, 66, genre='brique', onglets='gd', pas=130)
soubassement(F0, 600, 74, 7, 'pierre', [porte_g], detail=1)
# flancs et dos de la tour
for M, cfg in ((GA(TX0, 355), 0), (DR(TX1, 355), 1)):
    h1 = [] if cfg == 0 else []
    mur(M, 710, 380, h1, suie=.3, chants='', detail=0)
for M, cfg in ((GA(TX0, 355), 0), (DR(TX1, 355), 1)):
    fen = [arc_baie(x, z, 90, 150) for z in (1520,) for x in (-180, 170)]+([arc_baie(x, z, 90, 150) for z in (1255, 985) for x in (60,)])
    mur(M, 810, 1380, fen, z=380, suie=.25, chants='', detail=0)
    for i, b in enumerate(fen): fenetre(M, b, (2, 3), graine=50+i+cfg*9, allumee=.25 if i % 2 else 0, detail=0)
    corniche(M, 810, 1690, 30, 66, genre='brique', onglets='gd', pas=220)
mur(AR(-460, 760), 600, 1760, [arc_baie(x, z, 90, 150) for z in (1255, 1520) for x in (-150, 130)], suie=.3, chants='')
terrasse(TX0, TX1, -50, 760, 1762, 40)

# ================================================================ 2. ROUE DES GAGES
roue_p = pivot('roue', (CX, 60, CZ))
with pris(roue_p):
    L = Lot('Jantes')
    for y in (30, 90): L.rev([(466, -5), (481, -5), (481, 5), (466, 5), (466, -5)], (CX, y, CZ), UY, 'fer_noir', 72, False)
    L.rivets([W(473.5, a, 24.6) for a in np.arange(88)*math.pi/44+.01], (0, -1, 0), 2.1, 'acier', True)
    for k in range(8):                              # couvre-joints des quarts montés au treuil
        a = k*math.pi/4+.11
        for y in (24, 96): L.barreau(W(473.5, a-.035, y), W(473.5, a+.035, y), 13, 1.6, 'tole_rouillee' if k in (2, 5) else 'tole', UY)
    L.rev([(14, -44), (40, -40), (40, -30), (20, -26), (20, 30), (44, 34), (44, 46), (15, 50)], (CX, 60, CZ), UY, 'fonte', 20)
    L.cyl((CX, -30, CZ), (CX, 150, CZ), 12.5, 'acier_poli', 14)
    for k in range(16):                             # tirants croisés, tendeurs à mi-course
        a = 2*math.pi*k/16
        for yh, yr, d, r0 in ((26, 90, .2, 36), (96, 30, -.2, 40)):
            p, q = W(r0, a, yh), W(467, a+d, yr); L.cyl(p, q, 1.7, 'acier', 5, False); m = p.lerp(q, .58 if yh < 50 else .66); u = (q-p).normalized(); L.cyl(m-u*9, m+u*9, 3.2, 'laiton_mat', 6)
            L.boite(*sorted((q.x-4, q.x+4)), yr-6, yr+6, q.z-4, q.z+4, 'fonte')
    for k in range(44):                             # pattes de couronne
        a = 2*math.pi*(k+.5)/44; L.barreau(W(447, a, 96.5), W(474, a, 96.5), 9, 4.5, 'fonte', UY)
        if k % 2: L.rivets([W(450, a, 94)], (0, -1, 0), 2., 'bronze', True)
    for k in range(8):                              # secteurs boulonnés de la couronne
        a = 2*math.pi*k/8+.2; L.barreau(W(443, a-.05, 107.6), W(443, a+.05, 107.6), 12, 2.4, 'bronze' if k in (1, 6) else 'tole', UY)
    L.fin()
    Mc = repere((CX, 102, CZ), (0, -1, 0))
    plaque('Couronne', _developpante(2., 460, trou=441., k=2), 9., Mc, 'acier', 0.)
    ENGRENAGES.append(dict(o=bpy.context.scene.objects[[n for n in bpy.context.scene.objects.keys() if n.startswith('Couronne')][-1]], m=2., z=460, ep=9., tours=0., M=Mc.copy()))
ap = math.radians(232); d = Mc.to_3x3().inverted()@V3((math.cos(ap), 0, math.sin(ap)))
Mp, php = engrener(Mc, 2., 460, 16, math.atan2(d.y, d.x)); PC = V3(Mp.translation)
pig_p = pivot('pignon', PC)
with pris(pig_p):
    roue('Pignon', 2., 16, 11., Mp@Matrix.Rotation(php, 4, 'Z'), 'fer_noir', trou=4.5)
    barre('Arbre_pignon', PC+V3((0, -9, 0)), PC+V3((0, 58, 0)), 4.8, 'acier_poli')
    L = Lot('Moyeu_pignon'); L.rev([(10, 0), (10, 4), (6, 6)], PC+V3((0, -6, 0)), -UY, 'bronze', 8); L.boite(PC.x-1.5, PC.x+1.5, PC.y-13, PC.y-10, PC.z-9, PC.z+9, 'laiton'); L.fin()

# ---- les 44 clous et leurs gages
def doigt(L, p, lg, mat, pli=0.):
    a = V3(p); b = a+V3((pli, 0, -lg*.45)); c = b+V3((pli*1.8, 0, -lg*.33)); d = c+V3((pli*2.4, 0, -lg*.22))
    for u, v, r in ((a, b, 2.5), (b, c, 2.1), (c, d, 1.7)): L.cyl(u, v, r, mat, 4, False)
    for u in (b, c): L.rev([(3., -1.2), (3., 1.2)], u, UY, 'bronze', 5)
    L.cyl(d+V3((0, 0, 1)), d+V3((0, 0, -3)), 1.6, 'acier_poli', 4, True, .3)
def avant_bras(L, o, j):
    mc = ('fer_blanc', 'peinture_rouge', 'peinture_creme', 'cuivre', 'peinture_verte', 'laiton', 'peinture_bleue')[j % 7]; s = 1. if j % 2 else -1.; lg = 34+rg.uniform(-4, 7)
    L.rev([(10, 0), (11.5, -3), (11.5, -6), (8, -8)][::-1], o+V3((0, 0, -0)), UZ, 'laiton_mat', 10)
    z = o.z-8; e = V3((o.x, o.y, z-lg))
    L.cyl((o.x, o.y, z), e, 7.4, mc, 8, True, 5.2); L.cyl((o.x+s*8, o.y, z-3), (e.x+s*6.5, e.y, e.z+3), 1.7, 'acier_poli', 6); L.cyl((o.x-s*7.6, o.y, z-2), (o.x-s*7.6, o.y, z-lg*.55), 3.1, 'laiton_mat', 7)
    for q in (.22, .7): L.rev([(8.2-q*2.4, -1.5), (8.2-q*2.4, 1.5)], (o.x, o.y, z-lg*q), UZ, 'fer_noir', 9)
    L.rev([(4.6, -5), (4.6, 5)], e+V3((0, 0, -3)), UY, 'bronze', 9); L.boite(e.x-7, e.x+7, e.y-4, e.y+4, e.z-17, e.z-6, mc)
    for k in (-1, 0, 1): doigt(L, (e.x+k*4.8, e.y, e.z-17), 17-abs(k)*3, 'acier' if j % 3 else 'laiton_mat', k*1.1+.4*s)
    doigt(L, (e.x+s*8, e.y-3, e.z-9), 11, 'acier', s*2.4)
    L.tube([(o.x+7, o.y-6, z-1), (o.x+12, o.y-8, z-lg*.4), (e.x+4, e.y-5, e.z-4)], 1.1, 'mailles', 5)
def chapelet(L, o, j):
    n = 3+j % 3; L.cyl(o, o+V3((0, 0, -9)), .8, 'acier', 4, False); w = 9+n*3.4
    L.tube([o+V3((-w, 0, -22)), o+V3((0, 0, -9)), o+V3((w, 0, -22))], .7, 'acier', 4); L.barreau(o+V3((-w-2, 0, -23)), o+V3((w+2, 0, -23)), 3, 3, 'laiton_mat')
    for i in range(n):
        x = o.x-w+2*w*(i+.5)/n; z = o.z-24-rg.uniform(0, 9); L.cyl((x, o.y, o.z-23), (x, o.y, z), .5, 'acier', 4, False); doigt(L, (x, o.y, z), 19+rg.uniform(0, 9), ('acier', 'laiton_mat', 'fer_blanc', 'cuivre')[(i+j) % 4], rg.uniform(-1.2, 1.2))
def optique(L, o, j):
    L.cyl(o, o+V3((0, 0, -13)), .8, 'acier', 4, False); c = o+V3((0, 0, -27)); r = 11+rg.uniform(0, 4); mc = ('laiton', 'porcelaine', 'laiton_mat')[j % 3]
    L.tube([c+V3((-r*.9, 0, r*.5)), o+V3((0, 0, -12)), c+V3((r*.9, 0, r*.5))], 1.1, 'fer_noir', 5)
    L.rev([(r*.75, -12), (r, -9), (r, 4), (r*1.18, 6), (r*1.18, 11), (r*.9, 11.5)], c, -UY, mc, 10); L.rev([(r*.92, 10.4), (.2, 13)], c, -UY, 'verre_ambre', 10, False); L.rev([(r*.32, 12.4), (r*.3, 12.6), (.1, 12.6)], c, -UY, 'trou', 8, False)
    L.cyl(c+V3((0, 0, -r+3)), c+V3((3, 4, -r-16)), 1.2, 'mailles', 5); L.rev([(3, -3), (3, 3)], c+V3((3, 4, -r-18)), UZ, 'cuivre', 8)
def caisse(L, o, j):
    w, h, d = 17+rg.uniform(-3, 5), 30+rg.uniform(-4, 14), 17.; mc = ('peinture_creme', 'peinture_rouge', 'fer_blanc', 'peinture_verte', 'cuivre')[j % 5]; top = o.z-19
    L.tube([V3((o.x-w*.75, o.y, top)), o+V3((0, 0, -3)), V3((o.x+w*.75, o.y, top))], 1., 'fer_noir', 5)
    L.boite(o.x-w, o.x+w, o.y-d, o.y+d, top-h, top, mc)
    for x in (o.x-w*.55, o.x+w*.55): L.boite(x-2.2, x+2.2, o.y-d-1, o.y+d+1, top-h-1, top+1, 'mailles')
    L.boite(o.x-w*.3, o.x+w*.3, o.y-d-1.6, o.y-d, top-h*.7, top-h*.3, 'laiton_mat'); L.rev([(4.5, 0), (4.5, 2), (3.4, 2.4)], (o.x, o.y-d-1.6, top-h*.5), -UY, 'laiton', 10)
    L.cyl((o.x-w*.4, o.y, top-h), (o.x-w*.4, o.y, top-h-7), 3, 'cuivre', 7)
types = [avant_bras, chapelet, optique, avant_bras, caisse, avant_bras, chapelet, caisse, optique]
gages = []
for k in range(44):
    a0 = math.pi/2-2*math.pi*k/44; P = W(473, a0, 60.); gp = pivot(f'gage_{k+1}', P, roue_p); gages.append(gp)
    C = Lot(f'Clou_{k+1}')
    C.cyl((P.x, -6, P.z), (P.x, 95, P.z), 2.1, 'acier', 6); C.rev([(3.8, 0), (3.8, 2.6)], (P.x, 93.6, P.z), UY, 'bronze', 7)
    yg = 8. if k % 2 else 26.                        # en quinconce : deux voisins ne se traversent pas sur les flancs
    o = V3((P.x, 60, P.z-2)); C.rev([(7.4, -3), (7.4, 3)], (P.x, yg, P.z), UY, 'fer_noir', 8)
    C.boite(P.x-14, P.x+14, -7.6, -5.6, P.z-9, P.z+9, 'fer_blanc')          # plaque de fer-blanc au numéro
    L = Lot(f'Gage_{k+1}')
    if k == 16:                                      # le clou 17 : la main de série III, doigts graissés
        L.cyl(o, o+V3((0, 0, -12)), 1., 'acier', 5); L.boite(o.x-11, o.x+11, o.y-5, o.y+5, o.z-34, o.z-11, 'peinture_rouge'); L.rev([(6, 0), (6, 2.5)], (o.x, o.y-5, o.z-22), -UY, 'laiton', 10)
        for i, dx in enumerate((-8, -2.6, 2.8, 8.2)): doigt(L, (o.x+dx, o.y, o.z-34), 25-abs(i-1.5)*3, 'acier_poli', (i-1.5)*1.2)
        doigt(L, (o.x-12, o.y-3, o.z-24), 16, 'acier_poli', -2.5)
    else: types[(k*5+k//9) % len(types)](L, o, k)
    for d_ in L.d.values():                          # gages grossis et avancés devant la jante : on les compte du quai d'en face
        for V_ in d_[0]:
            V_[:, 0] = P.x+(V_[:, 0]-P.x)*1.6; V_[:, 2] = P.z+(V_[:, 2]-P.z)*1.34; V_[:, 1] += yg-60
    Os = C.fin()+L.fin(); Os.append(texte(str(k+1), base3((P.x, -8, P.z), (1, 0, 0), (0, -1, 0)), 14., 'encre', 0.)); Os[-1].data.resolution_u = 1
    attacher(Os, gp)
    ancre('accroche', (P.x, -6, P.z), (0, -1, 0), parent=gp, clou=k+1)

# ---- le cadran : badigeon clair derrière le cercle des clous, pour que chaque gage se découpe
L = Lot('Cadran_badigeon'); n = 60; aa = np.linspace(math.radians(-36), math.radians(216), n)
for i in range(n-1):
    L.add('peinture_creme' if i not in (7, 8, 31) else 'cendre', [W(392, aa[i], 118.6), W(540 if aa[i] > -.6 else 500, aa[i], 118.6), W(540 if aa[i+1] > -.6 else 500, aa[i+1], 118.6), W(392, aa[i+1], 118.6)], [(0, 1, 2, 3)])
L.fin()
L = Lot('Reperes_cadran')
for k in range(44):
    a = math.pi/2-2*math.pi*k/44
    if -.55 < math.atan2(math.sin(a-math.pi/2), math.cos(a-math.pi/2))+math.pi/2 < 3.7: L.barreau(W(394, a, 117.6), W(424, a, 117.6), 4, 1.6, 'fer_noir', UY)
L.tube([W(394, a, 117) for a in aa], 3, 'fer_noir', 5); L.fin()
# ---- paliers, poutre et chevalet
poutre_i((TX1-6, 118, 601), (846, 118, 601), 44, 16, 'fer_noir', rivets_pas=38)
L = Lot('Paliers')
def palier(y, pied=None):
    L.rev([(24, -9), (26, -5), (26, 5), (24, 9)], (CX, y, CZ), UY, 'bronze', 16); L.boite(CX-34, CX+34, y-9, y+9, CZ-27, CZ-17, 'fonte')
    for s in (-1, 1): L.boulon((CX+s*27, y-4, CZ-17), UZ, 3, 'acier')
    graisseur((CX, y, CZ+26), UZ, 1.6)
palier(116); palier(-20)
L.boite(CX-20, CX+20, 110, 127, 644, CZ-26, 'fonte')
for s in (-1, 1): L.prisme([(CX+s*24, 645), (CX+s*96, 645), (CX+s*24, CZ-16)][::s], 6, 'fonte', Matrix.Translation((0, 122, 0))@Matrix.Rotation(math.pi/2, 4, 'X'), True)
# chevalet avant : une jambe au quai, une sur la colonne du canal
for (bx, bz) in ((-66, 0), (706, 362)):
    a = V3((CX+(-22 if bx < CX else 22), -20, CZ-18)); b = V3((bx, -20, bz+14))
    L.barreau(a, b, 20, 12, 'fonte', UY); L.barreau(a+V3((0, -7, 0)), b+V3((0, -7, 0)), 7, 3, 'fer_noir', UY)
    L.rivets([a.lerp(b, t)+V3((0, -8.6, 0)) for t in np.linspace(.04, .96, 17)], (0, -1, 0), 2.2, 'bronze', True)
    L.boite(bx-26, bx+26, -34, -4, bz, bz+16, 'fonte'); [L.boulon((bx+s*19, -27, bz+16), UZ, 3, 'acier') for s in (-1, 1)]
L.boite(-112, -20, -36, 8, -1, 10, 'pierre')
L.fin()
boite_col((-66, -20, 60), (34, 22, 120)); boite_col((-40, -20, 160), (34, 22, 90))

# ---- demi-cercle de verre et de fonte, voûte de zinc jusqu'au mur
def arc(r, y, n=40, a0=0., a1=math.pi): return [W(r, a, y) for a in np.linspace(a0, a1, n)]
L = Lot('Verriere_roue')
L.tube(arc(508, 0), 8.5, 'fonte', 8, bouts=True); L.tube(arc(522, 2), 3.2, 'laiton_mat', 6, bouts=True); L.tube(arc(330, 2, 30), 3.4, 'fonte', 6); L.tube(arc(130, 2, 16), 4.5, 'fonte', 6)
for k in range(9):
    a = math.pi*k/8; L.barreau(W(128, a, 2), W(505, a, 2), 6, 8, 'fonte', UY)
    L.rivets([W(505, a, -7), W(330, a, -3)], (0, -1, 0), 3.4, 'bronze', True)
for k in range(8):
    a, b = math.pi*k/8, math.pi*(k+1)/8; m = (a+b)/2
    for r0, r1, i in ((135, 328, 0), (334, 500, 1)):
        if (k, i) in ((2, 1), (6, 0)):                      # deux carreaux brisés, l'un rapiécé de tôle
            if i: L.add('tole_rouillee', [W(r0, a+.02, 3), W(r1, a+.02, 3), W(r1, m, 3), W(r0, m, 3)], [(0, 1, 2, 3)]); L.add('verre', [W(r0, m, 3), W(r1, m, 3), W(r1, b, 3), W(r0, b, 3)], [(0, 1, 2, 3)])
            continue
        mat = 'vitre_sale' if (k+i*3) % 7 == 0 else 'verre'
        L.add(mat, [W(r0, a, 3), W(r1, a, 3), W(r1, m, 3), W(r1, b, 3), W(r0, b, 3), W(r0, m, 3)], [(0, 1, 2, 5), (5, 2, 3, 4)])
    L.barreau(W(232, m, 2), W(328, m, 2), 2.4, 3, 'fer_noir', UY); L.barreau(W(334, m, 2), W(500, m, 2), 2.4, 3, 'fer_noir', UY)
n = 24
P0, P1 = arc(524, -4, n+1), arc(524, 122, n+1)
for i in range(n): L.add('tole_rouillee' if i in (5, 17) else 'zinc', [P0[i], P1[i], P1[i+1], P0[i+1]], [(0, 1, 2, 3)])
for i in range(0, n+1, 3): L.barreau(P0[i]+V3((0, 0, 1)), P1[i]+V3((0, 0, 1)), 5, 3, 'fer_noir')
L.fin()
for a, i in ((math.radians(52), 0), (math.radians(128), 1)):          # deux réflecteurs sous l'arc : les gages se lisent la nuit
    q = W(486, a, 16); L = Lot('Reflecteur'); L.barreau(W(505, a, 2), q, 3, 3, 'fer_noir', UY); L.rev([(4, 6), (10, 0), (16, -9), (14.6, -9.4), (3, 4)], q, V3((CX-q.x, 30, CZ-q.z))*-1, 'peinture_verte', 10, False); L.cyl(q, q+V3((CX-q.x, 30, CZ-q.z)).normalized()*9, 4, 'lampe', 7); L.fin()
    lampe(q+V3((CX-q.x, 40, CZ-q.z)).normalized()*16, puissance=260, portee=9, d=tuple(V3((CX-q.x, 90, CZ-q.z)).normalized()), angle=110, groupe='signal')
# appuis de l'arc : poteau à droite sur la colonne, sabot à gauche dans la tour
L = Lot('Sabots')
L.boite(TX1-4, TX1+26, -14, 16, CZ-26, CZ+4, 'fonte'); L.boite(820, 870, -16, 16, CZ-18, CZ+2, 'fonte')
L.cyl((845, 0, 360), (845, 0, CZ-16), 8, 'fonte', 10); L.rev([(15, 0), (15, 8), (9, 14)], (845, 0, 360), UZ, 'fonte', 10); L.barreau((845, 0, CZ-60), (800, 118, CZ-60), 6, 6, 'fer_noir')
L.fin()

# ================================================================ 3. HALLE DE LA ROUE (brique reculée de 120)
H = G(350, 120)
bas = [arc_baie(x, 400, 130, 170) for x in (-360, -40, 290)]
hautes = [baie(x, z, 120, 170, 'cintre') for x, z in ((-290, 690), (0, 760), (290, 690))]
bande = [baie(x, 1188, 54, 54, 'rond') for x in (-440, 440)]
mur(H, 1020, 910, bas+hautes+bande, z=360, suie=.35, chants='d', detail=0)
for i, b in enumerate(bas+hautes): fenetre(H, b, (3, 4), graine=70+i, allumee=(.9, .3, .0, .55, 1., .15)[i], retrait=15, detail=0, rideau=False)
for i, b in enumerate(bande): oeil_de_boeuf(H, b, graine=90+i, allumee=.8 if i == 0 else .15)
for x in (-494, -150, 150, 494): pilastre(H, x, 646 if abs(x) < 400 else 364, 1180, l=30, sail=9, base=False, table=False)
corniche(H, 1020, 1214, 34, 56, genre='brique', onglets='d', pas=120)
grille_huit('COMPTOIR DES GAGES', dec(H, 0, 0, 1192), False, pas=3.6, r=.85, mat='laiton', plaque='peinture_noire', y=0.)
CAN = DR(860, 440)                                 # face du canal
fc = [arc_baie(x, 430, 110, 180) for x in (-170, 150)]+[arc_baie(x, 790, 96, 170) for x in (-200, 10, 215)]+[baie(x, 1100, 68, 68, 'rond') for x in (-130, 140)]
mur(CAN, 640, 910, fc, z=360, suie=.25, chants='', detail=0)
for i, b in enumerate(fc):
    if b['genre'] == 'rond': oeil_de_boeuf(CAN, b, graine=100+i, allumee=.3)
    elif i == 3: fenetre_muree(CAN, b, graine=4)
    else: fenetre(CAN, b, (3, 4), graine=100+i, allumee=.8 if i in (0, 4) else .1, detail=0)
volets(CAN, fc[1], .0, 'tole_rouillee', graine=6); rapiecage(CAN, 60, 670, 130, 70, 'tole', graine=6)
for x in (-300, -40, 300): pilastre(CAN, x, 366, 1200, l=40, sail=16, base='cul', table=False)
bandeau(CAN, 640, 690, 'brique', 'dents'); corniche(CAN, 640, 1214, 34, 56, onglets='gd', pas=110)
descente(CAN, 262, 260, 1215, r=6, y=-22, graine=3)
AH = AR(350, 760)
ar_ = [arc_baie(x, z, 100, 170) for z in (430, 790) for x in (-330, -110, 120)]
mur(AH, 1020, 910, ar_, z=360, suie=.2, chants='', detail=0)
for i, b in enumerate(ar_): fenetre(AH, b, (2, 3), graine=120+i, allumee=.6 if i % 4 == 0 else .1, detail=0)
corniche(AH, 1020, 1214, 30, 56, onglets='gd', pas=140)
terrasse(-160, 860, 120, 760, 1266, 36, sauf='g')
coupole((350, 440, 1266), r=290, h=268, tambour=96, n=10, mat='zinc', detail=0)
# plancher de la halle et ses poutres sur trois colonnes
L = Lot('Dalle_halle'); L.boite(-160, 860, 156, 760, 360, 380, 'brique', col=True); L.boite(-160, 860, 122, 156, 356, 374, 'pierre'); L.fin()
voutains(-148, 786, 170, 746, 360, pas=132, fleche=12)
for x, y, h in ((700, 20, 620), (806, 160, 620), (806, 724, 620)):
    colonne((x, y, -262), h=h-24, r=17, bras=2 if y > 500 else 4, l_bras=52, col=False, n=10, cannelee=y < 100); boite_col((x, y, 50), (44, 44, 620))
    L = Lot('Sabot_col'); L.boite(x-32, x+32, y-32, y+32, 332, 348, 'fonte'); L.rivets([(x+a*24, y-32.4, 340) for a in (-1, 0, 1)], (0, -1, 0), 3, 'bronze', True)
    for z in (-140, -90): L.rev([(21, -4), (21, 4)], (x, y, z), UZ, 'fer_noir', 12)
    L.rev([(20, -3), (23, 6), (20, 14)], (x, y, -170), UZ, 'porcelaine', 12, False); L.fin()      # manchon de glace au fil de l'eau
    vapeur((x+18, y-18, -150), (0, 0, 1), .2, .25, .2)
poutre_i((806, 10, 322), (806, 750, 322), 38, 18, rivets_pas=60)
poutre_i((-160, 160, 332), (820, 160, 332), 30, 16, rivets_pas=44); poutre_i((-160, 724, 332), (820, 724, 332), 30, 16)
poutre_i((688, 12, 334), (806, 160, 334), 28, 14); poutre_i((600, -2, 344), (864, -2, 344), 20, 14)
poutre_i((TX1, 122, 334), (864, 122, 334), 30, 16, rivets_pas=44)
L = Lot('Tirants_colonnes')
for a, b in (((806, 186, -90), (806, 700, 320)), ((806, 700, -90), (806, 186, 320)), ((712, 34, -90), (800, 140, 300))): L.cyl(a, b, 3, 'fer_noir', 6)
L.fin()
colonne((806, 116, 356), h=246, r=9, bras=2, l_bras=30, col=False, n=10, cannelee=False)
# treuil à potence sur le toit : il monte les jantes par quarts
L = Lot('Treuil')
L.boite(650, 800, 170, 300, 1266, 1278, 'fonte')
for x in (668, 772): L.prisme([(0, 0), (90, 0), (60, 92), (36, 92)], 8, 'fonte', Matrix.Translation((x+8, 190, 1276))@Matrix.Rotation(math.pi/2, 4, 'Z')@Matrix.Rotation(math.pi/2, 4, 'X'), True)
L.cyl((668, 235, 1356), (790, 235, 1356), 6, 'acier_poli', 8); L.cyl((690, 235, 1356), (756, 235, 1356), 24, 'fonte', 14)
for x in np.linspace(694, 752, 9): L.rev([(26, -2.4), (26, 2.4)], (x, 235, 1356), UX, 'acier', 14)
L.barreau((720, 320, 1274), (826, -52, 1454), 16, 22, 'fer_noir', UZ); L.barreau((720, 320, 1464), (826, -52, 1454), 5, 5, 'acier'); L.barreau((720, 320, 1269), (720, 320, 1469), 14, 14, 'fer_noir')
L.rev([(16, -4), (10, 0), (16, 4)], (826, -52, 1442), UX, 'fonte', 14); L.tube([(752, 235, 1380), (826, -40, 1456), (826, -68, 1442), (826, -68, 960)], 1.6, 'acier', 5)
L.rev([(8, 0), (10, 14), (4, 24)], (826, -68, 938), UZ, 'fonte', 10); L.tube([(826, -68, 940)]+[(826+11*math.sin(t), -68, 923+11*math.cos(t)) for t in np.linspace(0, 4.2, 9)], 2.6, 'acier', 6, bouts=True)
L.fin()
m1 = repere((800, 236, 1356), (1, 0, 0)); roue('Treuil_grande', 2., 36, 7., m1, 'bronze', trou=6, bras=4, k=2)
m2, ph2 = engrener(m1, 2., 36, 14, math.radians(20)); roue('Treuil_pignon', 2., 14, 8.5, m2@Matrix.Rotation(ph2, 4, 'Z'), 'acier', trou=3.5, k=2)
c2 = V3(m2.translation); barre('Arbre_treuil', c2+V3((-22, 0, 0)), c2+V3((22, 0, 0)), 3.8, 'acier_poli'); barre('Arbre_tambour', (786, 236, 1356), (812, 236, 1356), 6, 'acier_poli')
L = Lot('Manivelle_treuil'); L.boite(786, 800, c2.y-6, c2.y+6, 1266, c2.z-2, 'fonte'); L.barreau((c2.x+20, c2.y, c2.z), (c2.x+20, c2.y+26, c2.z-10), 5, 3, 'fer_noir'); L.cyl((c2.x+20, c2.y+26, c2.z-10), (c2.x+38, c2.y+26, c2.z-10), 2.6, 'laiton', 7); L.fin()

# ================================================================ 4. SOUS LA ROUE : moteur à découvert
L = Lot('Socle_moteur')
L.boite(2, 130, 130, 240, 0, 14, 'pierre'); L.boite(10, 122, 136, 234, 14, 222, 'brique'); L.boite(4, 128, 132, 238, 222, 236, 'pierre')
for z in (60, 140): L.boite(8, 124, 134, 236, z, z+7, 'fer_noir')
L.rivets([(x, 134.2, z+3.5) for x in (22, 66, 110) for z in (60, 140)], (0, -1, 0), 3, 'bronze', True)
L.boite(38, 78, 156, 200, 236, 264, 'fonte')                                   # pied du réducteur
L.boite(26, 92, 150, 206, 258, 314, 'fonte'); L.rev([(22, 0), (20, 7), (8, 9)], (57, 150, 285), -UY, 'laiton_mat', 14)
L.boite(30, 88, 154, 202, 314, 320, 'laiton_mat'); [L.boulon((x, y, 320), UZ, 2.6, 'acier') for x in (36, 82) for y in (160, 196)]
L.cyl((92, 178, 285), (112, 178, 285), 9, 'acier_poli', 12); L.cyl((112, 178, 285), (168, 178, 285), 27, 'peinture_verte', 18)
for x in np.arange(116, 168, 8): L.rev([(30, -1.2), (30, 1.2)], (x, 178, 285), UX, 'fonte', 18)
L.rev([(29, 0), (24, 8), (8, 11)], (168, 178, 285), UX, 'fonte', 18); L.boite(120, 156, 170, 186, 310, 324, 'porcelaine')
L.barreau((150, 178, 259), (112, 190, 150), 8, 8, 'fer_noir'); L.boite(104, 160, 160, 196, 252, 260, 'fonte')
# cric de manivelle pour le courant coupé, seau de graisse et spatule
L.cyl((26, 178, 285), (6, 178, 285), 4, 'acier', 8); L.barreau((6, 178, 285), (6, 160, 250), 6, 4, 'fer_noir'); L.cyl((6, 160, 250), (-14, 160, 250), 3, 'laiton', 8)
L.rev([(13, 0), (16, 28), (16.5, 30)], (142, 126, 1), UZ, 'zinc', 12, False); L.rev([(12, 0), (14.6, 24)], (142, 126, 1), UZ, 'bitume', 12)
L.barreau((146, 126, 20), (160, 118, 56), 2.4, 2.4, 'acier'); L.barreau((158.4, 119, 51), (164, 115.6, 66), 8, 1, 'acier_poli')
L.fin()
boite_col((76, 186, 162), (160, 112, 324))
ancre('interaction', (60, 120, 130), (0, -1, 0), action='graisser_la_couronne')
compteur(DR(TX1, 230), 0, 160, .55, genre='courant', graine=4); fusibles(DR(TX1, 345), 0, 120, (3, 2), graine=3)
L = Lot('Planches_courant'); L.boite(-161, -149, 190, 270, 104, 214, 'fonte'); L.boite(-161, -146, 298, 392, 116, 200, 'fonte'); L.fin()
L = Lot('Cables'); L.tube(coudes([(-150, 230, 190), (-110, 236, 260), (-20, 226, 300), (60, 210, 334), (130, 190, 340), (138, 178, 316)], 26), 3.4, 'fer_noir', 6); L.tube(coudes([(-148, 345, 190), (-135, 345, 226), (-150, 300, 232), (-150, 236, 205)], 14), 2.6, 'fer_noir', 5); L.fin()
plaque_id((66, 134, 180), (0, -1, 0), [('MOTEUR 2 KW · 110 V', 7), ('GRAISSER À LA RELÈVE', 6)], 92, 26)
applique(DR(TX1, 120), 0, 262, 'abat', puissance=70, portee=7)
applique(G(0, 760), 90, 250, 'abat', puissance=80, portee=8)
# mur du fond de la galerie basse, porte de service et ce qu'on y range
FD = G(-5, 760)
pf = baie_porte(-70, 'P3'); ff = arc_baie(80, 130, 90, 130)
mur(FD, 310, 360, [pf, ff], suie=.45, chants='d')
porte(FD, pf, etat='fermee', mat='tole_rouillee', graine=8, matricule='Q-24 B', detail=0); fenetre(FD, ff, (3, 3), graine=131, allumee=1., detail=0)
L = Lot('Dalle_galerie'); L.boite(-160, 296, 126, 764, -5, .6, 'pierre'); L.boite(-160, 150, 736, 764, -5, .6, 'fonte'); L.fin()
L = Lot('Reserve_quai')
for x, y, r, h, mt in ((-128, 640, 30, 86, 'tole_rouillee'), (-118, 572, 28, 80, 'peinture_verte'), (-60, 700, 24, 70, 'zinc')):
    L.rev([(r, 0), (r, 4), (r*.94, 6), (r*.94, h*.5-3), (r*1.02, h*.5), (r*.94, h*.5+3), (r*.94, h-6), (r, h-4), (r, h), (r*.8, h-1)], (x, y, 0), UZ, mt, 14); L.col(x-r, x+r, y-r, y+r, 0, h)
for i, (x, y, z) in enumerate(((60, 712, 0), (110, 706, 0), (76, 714, 46))): L.boite(x-24, x+24, y-22, y+22, z, z+44, ('tole', 'peinture_rouge', 'tole')[i], col=True); L.boite(x-25, x+25, y-23, y-21, z+8, z+13, 'fer_noir'); L.boite(x-25, x+25, y-23, y-21, z+32, z+37, 'fer_noir')
L.fin()

# ================================================================ 5. CONDUITE DU CHAUDRON ET PURGE DU SECTEUR BAS
pv = [(-600, 210, 1850), (-200, 210, 1850), (-200, -100, 1850), (-200, -100, 400), (-200, -14, 400), (-200, -14, 58), (-150, -30, 40), (268, -30, 40), (306, -10, 40), (318, 44, 40), (318, 58, 74)]
conduite(pv, 5.5, 'cuivre', ecrous=False, coude=14)
for z in (520, 820, 1100, 1380, 1620): L = Lot('Collier_cond'); L.boite(-203, -197, -100, -50, z+20, z+25, 'fer_noir'); L.cyl((-200, -100, z+17), (-200, -100, z+28), 7.2, 'fonte', 8); L.fin()
L = Lot('Supports_purge')
for x in (-90, 60, 200): L.boite(x-3, x+3, -33, -27, -1, 36, 'fer_noir'); L.boite(x-9, x+9, -39, -21, -1, 3, 'fonte')
L.cyl((318, 58, 70), (318, 60, 88), 8, 'laiton', 10, r2=13); L.fin()
robinet((-200, -14, 130), (0, 0, 1), (0, -1, 0), 5.5); robinet((100, -30, 40), (1, 0, 0), (0, 0, 1), 5.5)
purge_ = V3((318, 60, 90)); vapeur(purge_, (0, .1, 1), .5, .14, .5, rythme=.12); vapeur((-200, -22, 62), (0, -1, -.2), .2, .06, .4, 'goutte')
ancre('interaction', (100, -44, 50), (0, -1, 0), action='purger_le_givre')
# lisse de garde au quai, devant la roue
garde_corps([(-24, -42, 0), (130, -42, 0), (292, -42, 0)], h=95, genre='tube')
affiche(G(0, 134), 66, 64, 'ens_hospice', 44, cadre='fonte')

# ================================================================ 6. GUICHET, VITRINE, BOUTIQUE
def tablette():
    nx, ny = 29, 7; xs = np.linspace(-492, -348, nx); ys = np.linspace(-33, 18, ny); L = Lot('Tablette')
    zz = lambda x, y: 101-3.2*(math.exp(-((x+456)/13.)**2)+math.exp(-((x+386)/13.)**2))*math.exp(-((y+22)/14.)**2)
    V = [(x, y, zz(x, y)) for x in xs for y in ys]+[(x, y, 94) for x in xs for y in ys]; n = nx*ny; F = []
    for i in range(nx-1):
        for j in range(ny-1): a = i*ny+j; F += [(a, a+ny, a+ny+1, a+1), (n+a, n+a+1, n+a+ny+1, n+a+ny)]
        F += [(i*ny, n+i*ny, n+(i+1)*ny, (i+1)*ny), (i*ny+ny-1, (i+1)*ny+ny-1, n+(i+1)*ny+ny-1, n+i*ny+ny-1)]
    for j in range(ny-1): F += [(j, j+1, n+j+1, n+j), ((nx-1)*ny+j, n+(nx-1)*ny+j, n+(nx-1)*ny+j+1, (nx-1)*ny+j+1)]
    L.add('acier_poli', V, F); L.boite(-494, -346, -36, -33, 93, 100, 'laiton')
    for x in (-484, -356): L.barreau((x, -30, 93), (x, 1, 62), 7, 5, 'fonte', UY)
    L.boite(-448, -394, -10, 0, 82, 93, 'tole'); L.boite(-440, -402, -34, -10, 83, 91, 'tole_rouillee'); L.rev([(2.6, 0), (3.2, 3)], (-421, -34, 87), -UY, 'laiton', 8)   # tiroir à jetons, tiré de 25
    for i in range(46): x = -488.5+3.04*i; L.cyl((x, 10, 101), (x, 10, 212-14*((x+420)/70.)**2), 1.0, 'acier_poli' if abs(x+420) < 40 else 'fer_noir', 5, False)
    for z in (101, 150): L.boite(-491, -349, 8, 12, z, z+4, 'fer_noir')
    L.col(-492, -348, -34, 14, 0, 212); L.fin()
tablette()
L = Lot('Trebuchet')                                  # sur la planche intérieure
L.boite(-486, -354, 36, 72, 94, 99, 'tole'); [L.barreau((x, 66, 94), (x, 38, 66), 5, 4, 'fonte', UY) for x in (-478, -362)]
L.rev([(13, 0), (11, 3), (2.4, 5), (2, 30), (3.4, 32)], (-452, 54, 99), UZ, 'laiton', 12); L.barreau((-476, 54, 131), (-428, 54, 127), 3, 2.4, 'laiton')
for s, z in ((-1, 131), (1, 127)):
    x = -452+s*24
    for dx in (-8, 8): L.cyl((x, 54, z), (x+dx, 54, z-20), .35, 'laiton_mat', 4, False)
    L.rev([(2, -21), (10, -19), (11, -17)], (x, 54, z), UZ, 'laiton', 14, False)
for i in range(5): x = -408+(i % 3)*9+rg.uniform(-2, 2); L.rev([(3.6, 0), (3.6, .9)], (x, 48+(i//3)*9, 99+(i % 2)*.9), UZ, 'laiton_mat', 9)
L.fin()
# volet du guichet : ouvert, il fait auvent ; il se rabat à la fermeture
vh = V3((-420, -16, 232)); volet_p = pivot('volet', vh)
def vr(x, y, z): return V3((x, -16, 232))+Matrix.Rotation(math.radians(-72), 3, 'X')@V3((0, y, -z))
with pris(volet_p):
    L = Lot('Volet_guichet'); R_ = Matrix.Translation(vh)@Matrix.Rotation(math.radians(-72), 4, 'X')
    L.boite(-78, 78, -1.5, 1.5, -138, -3, 'tole', T=R_)
    for x in (-74, -25, 25, 74): L.boite(x-2, x+2, -3.6, -1.5, -138, -3, 'fer_noir', T=R_)
    for z in (-132, -70, -9): L.boite(-80, 80, -3.2, -1.5, z-2.5, z+2.5, 'fer_noir', T=R_)
    L.boite(-52, 6, -4, -1.5, -108, -84, 'tole_rouillee', T=R_); L.boite(-9, 9, -6.5, -3, -134, -128, 'laiton', T=R_)
    L.cyl((-502, -16, 232), (-338, -16, 232), 3, 'acier', 8); L.fin()
L = Lot('Gonds_volet')
for x in (-498, -342): L.boite(x-5, x+5, -18, 1, 228, 240, 'fonte')
for x, s in ((-502, -1), (-338, 1)): e = vr(x, 0, 112); L.cyl((x, -2, 176), (e.x, e.y, e.z), 1.5, 'acier', 5); L.boite(x-3, x+3, -5, 1, 170, 182, 'fonte')
L.cyl((-502, *tuple(vr(-502, 0, 112))[1:]), (-494, *tuple(vr(-494, 0, 112))[1:]), 1.6, 'acier', 5); L.cyl((-346, *tuple(vr(-346, 0, 112))[1:]), (-338, *tuple(vr(-338, 0, 112))[1:]), 1.6, 'acier', 5)
L.fin()
# plaque, barème, enseigne, lampes de rue
plaque_id((-420, -15, 62), (0, -1, 0), [('DIX JOURS. LE ONZIÈME,', 8.4), ('IL EST VENDU.', 9.4)], 132, 30, mat='fer_blanc')
L = Lot('Dos_plaque'); L.boite(-486, -354, -14.8, 1, 48, 76, 'fonte'); L.fin()
plaque_id((-545, -2.2, 150), (0, -1, 0), [('DOIGT  2 TH', 7), ('CAISSE  4 TH', 7), ('OPTIQUE  13 TH', 7), ('AVANT-BRAS  30 TH', 7), ('DIX JOURS', 7)], 82, 68, mat='laiton_mat')
enseigne(F0, 40, 252, 'ens_pret', 124)
applique(F0, -268, 270, 'col', puissance=70); lanterne((-336, -30, 318), chaine=34, puissance=90, portee=9)
L = Lot('Bras_lanterne'); L.barreau((-336, 2, 320), (-336, -32, 320), 3, 3, 'fer_noir'); L.barreau((-336, 1, 296), (-336, -22, 319), 2, 2, 'fer_noir'); L.boite(-341, -331, -2, 1, 288, 330, 'fonte'); L.fin()
ancre('file', (-420, -75, 0), (0, 1, 0), rang=0)
for i in (1, 2, 3): ancre('file', (-420-4*i, -75-85*i, 0), (0, 1, 0), rang=i)
ancre('interaction', (-420, -48, 110), (0, -1, 0), action='gager')
# sol, plafond, cloisons
L = Lot('Sol_boutique'); L.boite(-724, -196, 36, 420, -4, 1.2, 'carreau_ciment', col=True); L.boite(-712, -588, 0, 36, -4, 1.4, 'fonte', col=True); L.boite(-640, -600, 60, 250, 1.2, 1.9, 'plaque_sol'); L.fin()
voutains(-724, -196, 36, 420, 346, pas=132, fleche=12)
cloison(G(-460, 420), 528, 334, ep=14)
cloison(DR(-552, 170), 268, 300, ep=10)
L = Lot('Grille_preteur')                              # la cloison s'arrête : une grille basse ferme à demi le passage
for y in (307, 314): L.cyl((-556, y, 0), (-556, y, 110), 1.4, 'fer_noir', 6)
L.boite(-558, -554, 303, 317, 108, 112, 'laiton_mat'); L.col(-560, -552, 303, 316, 0, 112); L.fin()
boite_col((-448, 56, 50), (204, 46, 100))
L = Lot('Pupitre')                                     # le siège du prêteur et son pupitre à reçus de fer-blanc
L.rev([(17, 0), (15, 3), (3.4, 6), (3, 46), (17, 48), (17, 52), (14, 53)], (-420, 140, 1), UZ, 'fonte', 14)
L.boite(-330, -262, 110, 160, 92, 96, 'tole'); L.boite(-300, -292, 130, 140, 1, 92, 'fonte'); L.boite(-316, -276, 118, 152, 0, 4, 'fonte')
for i in range(9): L.boite(-322+rg.uniform(-2, 2), -286+rg.uniform(-2, 2), 118+rg.uniform(-2, 2), 148+rg.uniform(-2, 2), 96+i*.9, 96.8+i*.9, 'fer_blanc')
L.cyl((-272, 150, 96), (-272, 150, 108), 1, 'acier', 5); L.col(-437, -403, 123, 157, 0, 53); L.col(-332, -262, 110, 160, 0, 96); L.fin()
ancre('poste', (-420, 118, 0), (0, -1, 0), metier='preteur'); ancre('assise', (-420, 140, 53), (0, -1, 0))
# réserve du jour : tringle à gages derrière le prêteur, casiers
L = Lot('Tringle'); L.cyl((-530, 384, 236), (-214, 384, 236), 2.4, 'acier', 8); [L.boite(x-2, x+2, 382, 408, 232, 240, 'fer_noir') for x in (-528, -372, -216)]
for i, x in enumerate((-495, -370)):
    o = V3((x, 384, 232)); L.tube([(x, 384, 239), (x+4, 384, 232), (x, 384, 228)], 1, 'acier', 5); [avant_bras, caisse][i](L, o+V3((0, 0, -3)), 20+i)
L.fin()
rayonnage(G(-460, 420), 190, l=130, h=250, n=5, prof=40, graine=7)
# salle du client : banc, barème, horloge à gages échus
L = Lot('Banc'); L.boite(-724, -688, 130, 310, 44, 50, 'tole'); [L.boite(-720, -692, y-4, y+4, 1, 44, 'fonte') for y in (138, 220, 302)]; L.boite(-724, -721, 130, 310, 70, 96, 'tole'); [L.boite(-722, -692, y-32, y+32, 50, 51.4, 'acier_poli') for y in (175, 268)]; L.col(-724, -688, 130, 310, 0, 50); L.fin()
for y in (175, 265): ancre('assise', (-700, y, 51), (1, 0, 0))
affiche(G(-640, 420), 4, 110, 'tarif_jetons', 56)
# vitrine des gages échus
L = Lot('Vitrine')
L.boite(-312, -200, 36, 90, 78, 84, 'fonte'); L.boite(-312, -200, 88, 92, 84, 262, 'email_bleu', col=True)
for z in (140, 198): L.boite(-308, -204, 38, 86, z, z+2.4, 'verre'); [L.boite(x-1.5, x+1.5, 38, 88, z-3, z, 'laiton_mat') for x in (-308, -204)]
for x in (-308, -204): L.boite(x-2, x+2, 38, 42, 1, 262, 'fer_noir')
avant_bras(L, V3((-284, 66, 258)), 3); optique(L, V3((-230, 62, 196)), 1); caisse(L, V3((-228, 64, 148)), 2); chapelet(L, V3((-270, 62, 198)), 2); caisse(L, V3((-278, 64, 148)), 4); chapelet(L, V3((-240, 60, 140)), 1)
for x, z, s in ((-280, 84, '0417'), (-232, 84, 'M-88')): L.boite(x-14, x+14, 40, 41, z, z+10, 'fer_blanc')
L.boite(-312, -200, 36, 92, 266, 272, 'fonte'); L.col(-312, -200, 36, 90, 0, 84); L.fin()
for x, s in ((-280, 'M-2119'), (-232, 'F-507')): texte(s, base3((x, 39.8, 89), (1, 0, 0), (0, -1, 0)), 6, 'encre', 0.)
lampe_ampoule((-260, 60, 270), (0, 0, -1), 2.4, puissance=30, portee=3)
suspension((-420, 190, 346), chute=100, puissance=90, portee=6, groupe='atelier')
suspension((-642, 220, 346), chute=80, puissance=55, portee=5, groupe='logis')

# ================================================================ 7. MONTE-CHARGE, TOITS DE LA TOUR
monte_charge(G(-662, -50), 0, 430, 1560, l=112, prof=92, periode=52, niveaux=[690, 962, 1232])
L = Lot('Recettes')
for z in (962, 1232, 1500): L.boite(-716, -606, -52, -46, z, z+150, 'trou', '+y'); L.boite(-722, -716, -56, -48, z-4, z+156, 'fonte'); L.boite(-606, -600, -56, -48, z-4, z+156, 'fonte'); L.boite(-722, -600, -56, -48, z+150, z+160, 'fonte')
L.fin()
descente(F1, 284, 386, 1692, r=6, y=-44, graine=5)
L = Lot('Foyer')                                       # chaudron ouvert : eau tiède sans pression
L.boite(-700, -500, 110, 310, 1762, 1776, 'pierre'); L.boite(-690, -510, 120, 300, 1776, 1846, 'brique')
L.boite(-640, -560, 117, 121, 1784, 1832, 'braise'); L.boite(-644, -556, 115, 118, 1832, 1840, 'fonte'); [L.boite(x-2, x+2, 113, 117, 1782, 1834, 'fonte') for x in (-624, -600, -576)]
L.rev([(56, 0), (84, 16), (90, 62), (95, 70), (95, 78), (84, 78), (80, 70)], (-600, 210, 1844), UZ, 'cuivre', 20, False); L.rev([(89.5, 60), (.2, 60)], (-600, 210, 1844), UZ, 'verre', 18, False)
for z in (1864, 1900): L.rev([(91 if z > 1880 else 87, -3), (92 if z > 1880 else 88, 3)], (-600, 210, z), UZ, 'fer_noir', 20, False)
for x in (-702, -498):
    for y in (100, 330): L.boite(x-5, x+5, y-5, y+5, 1762, 2004-(y > 200)*-22, 'fer_noir')
P_ = [(-718, 80, 1998), (-482, 80, 1998), (-482, 346, 2030), (-718, 346, 2030)]
L.add('tole_rouillee', P_+[(x, y, z+3) for x, y, z in P_], [(4, 5, 6, 7), (3, 2, 1, 0), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)])
for x in (-660, -600, -540): L.barreau((x, 80, 2002.4), (x, 346, 2034.4), 6, 3, 'zinc')
L.col(-700, -500, 110, 310, 1762, 1900); L.fin()
lampe((-600, 80, 1808), puissance=140, portee=7, couleur=(1., .45, .14), groupe='forge')
vapeur((-600, 210, 1930), (0, 0, 1), 1.2, .9, .5); vapeur((-600, 118, 1810), (0, -1, 0), .2, .2, .3, 'braises')
cheminee((-452, 300, 1762), 338, 24, mat='tole', brides=1)
L = Lot('Hotte'); L.tube([(-510, 260, 1830), (-452, 280, 1830), (-452, 300, 1870)], 20, 'tole', 10); L.fin()
vapeur((-452, 300, 2108), (0, 0, 1), 1.4, .5, 1.1, 'fumee')
citerne((-300, 560, 1762), r=84, h=140, pieds=90, graine=4)
L = Lot('Alim_citerne'); L.tube(coudes([(-300, 560-57, 1812), (-300, 420, 1812), (-540, 420, 1812), (-540, 270, 1866)], 14), 4.5, 'cuivre', 8); L.fin()
# échauguette du guetteur de la roue, à l'angle droit de la tour, et pignon du monte-charge
tourelle((-172, -40, 0), r=66, h=440, genre='ronde', toit='cone', z0=1376, niveaux=2, allumee=.9, graine=6, detail=0)
fronton(F1, -202, 190, 1756, h=120, genre='pas', oculus=44)
garde_corps([(-240, -44, 1800), (-440, -44, 1800)], h=70, genre='tube', col=False)
echelle(DR(TX1, 690), 0, 1270, 1762, crinoline=False)

# ================================================================ 8. AILE BASSE À SHEDS, en retrait
AE = DR(150, 1350)
pa = baie_porte(-300, 'P3', imposte=60)
be = [pa, arc_baie(-60, 100, 130, 170), arc_baie(150, 100, 130, 170), arc_baie(390, 100, 130, 170)]+[arc_baie(x, 500, 150, 220) for x in (-380, -130, 130, 390)]
mur(AE, 1180, 880, be, suie=.2, chants='d', detail=0)
porte(AE, pa, etat='fermee', mat='peinture_bleue', graine=11, matricule='Q-24 C', detail=1)
for i, b in enumerate(be[1:]): fenetre(AE, b, (3, 3), graine=140+i, allumee=.7 if i in (1, 4) else .15, detail=0)
for x in (-440, -240, 40, 270, 520): pilastre(AE, x, 0, 850, l=40, sail=14, table=False)
corniche(AE, 1180, 820, 30, 56, pas=190); soubassement(AE, 1180, 70, 6, 'pierre', [pa], detail=1)
coursive(AE, 900, 430, sail=92, x=110, gc='tube')
echelle(AE, 560, 0, 430, crinoline=False)
rapiecage(AE, -240, 380, 100, 60, 'tole_rouillee', graine=12)
RA = AR(-305, 1940)
pr = [arc_baie(x, z, 110, 180) for z in (100, 500) for x in (-280, 0, 280)]
mur(RA, 910, 880, pr, suie=.3, chants='gd', detail=0, arcs=None)
for i, b in enumerate(pr): fenetre(RA, b, (2, 3), graine=160+i, allumee=.6 if i == 4 else .1, detail=0)
for x in (-430, -140, 140, 430): pilastre(RA, x, 0, 850, l=38, sail=12, table=False)
corniche(RA, 910, 820, 28, 56, pas=220)
descente(RA, 168, 0, 830, graine=7)
GC = GA(TX0, 1350)
mur(GC, 1180, 880, [arc_baie(x, 560, 90, 150) for x in (-350, 0, 350)], suie=.4, chants='', col=True, detail=0, arcs=None)
for i, x in enumerate((-350, 0, 350)): fenetre(GC, arc_baie(x, 560, 90, 150), (2, 3), graine=180+i, allumee=.2, detail=0)
L = Lot('Entraits'); [L.boite(-750, 140, y-4, y+4, 978, 990, 'fer_noir') for y in (806, 1203, 1594)]; L.boite(-82, -74, 1566, 1576, 882, 984, 'fer_noir'); L.fin()
sheds(-760, 150, 760, 1940, 879, n=3, h=200, allumee=.5, graine=4)
bouche_purge(AE, 260, 22, debit=.8)

# ================================================================ 9. LE BRAS JAMAIS RACHETÉ : potence sur le canal, l'enseigne sans lettres
BX, BY = 1105., 150.
poutre_i((850, BY, 1205), (BX+40, BY, 1205), 30, 18, rivets_pas=44)
L = Lot('Potence_bras')
L.barreau((860, BY, 1040), (BX-30, BY, 1203), 16, 10, 'fonte', UY); L.barreau((860, BY, 1350), (BX+20, BY, 1236), 4, 4, 'acier', UY)
for z in (1040, 1205, 1350): L.boite(852, 870, BY-20, BY+20, z-16, z+16, 'fonte')
L.cyl((BX, BY, 1205), (BX, BY, 1135), 3.5, 'acier', 7); L.rev([(17, -5), (12, 0), (17, 5)], (BX, BY, 1192), UY, 'fonte', 12)
# épaule, bras, coude, avant-bras, main ouverte : 4,4 m de membre de colosse
L.rev([(16, 0), (52, -8), (56, -30), (44, -40)], (BX, BY, 1140), UZ, 'laiton_mat', 14)
L.cyl((BX, BY, 1102), (BX+22, BY, 955), 38, 'peinture_rouge', 12, True, 30)
for t in (.25, .75): q = V3((BX, BY, 1102)).lerp(V3((BX+22, BY, 955)), t); L.rev([(39-t*8, -6), (39-t*8, 6)], q, UZ, 'fer_noir', 14)
E = V3((BX+24, BY, 935)); L.rev([(40, -30), (44, -20), (44, 20), (40, 30)], E, UY, 'fonte', 16); L.rev([(22, -36), (22, 36)], E, UY, 'bronze', 12); L.rivets([E+V3((31*math.cos(a), -31, 31*math.sin(a))) for a in np.arange(8)*math.pi/4], (0, -1, 0), 4.5, 'acier_poli', True)
W_ = V3((BX-6, BY, 785)); L.cyl(E+V3((-4, 0, -20)), W_, 33, 'tole', 12, True, 19)
L.cyl(E+V3((40, -6, 16)), W_+V3((22, -6, 26)), 6.5, 'acier_poli', 8); L.cyl(E+V3((34, -6, 6)), E.lerp(W_, .55)+V3((33, -6, 0)), 11, 'laiton', 10)
L.rev([(25, -9), (25, 9)], W_, UZ, 'fer_noir', 14); L.boite(W_.x-38, W_.x+38, BY-17, BY+17, W_.z-70, W_.z-10, 'peinture_rouge')
for i, dx in enumerate((-28, -9, 10, 29)):
    a = V3((W_.x+dx, BY, W_.z-70)); e = (i-1.5)*13.
    b = a+V3((e*.8, 0, -46)); c = b+V3((e*.7, -10, -36)); d = c+V3((e*.4, -18, -24))
    for u, v, r in ((a, b, 9), (b, c, 7.6), (c, d, 6)): L.cyl(u, v, r, 'laiton_mat', 7); L.rev([(r+2.5, -6), (r+2.5, 6)], u, UY, 'fer_noir', 8)
a = V3((W_.x-36, BY-6, W_.z-30)); b = a+V3((-36, 0, -18)); c = b+V3((-10, -8, -42))
for u, v, r in ((a, b, 11), (b, c, 8.5)): L.cyl(u, v, r, 'laiton_mat', 7); L.rev([(r+3, -7), (r+3, 7)], u, UY, 'fer_noir', 8)
L.boite(BX-38, BX+54, BY-50, BY-46, 862, 900, 'fer_blanc'); L.cyl((BX+8, BY-46, 896), (BX+10, BY-26, 935), 1.2, 'acier', 5)
for d_ in L.d.values():                              # membre de colosse : un quart plus grand que nature
    for V_ in d_[0]:
        bas_ = V_[:, 2] < 1138
        V_[bas_] = np.array((BX, BY, 1138.))+(V_[bas_]-np.array((BX, BY, 1138.)))*1.22
L.fin()
texte('ÉCHU', base3((BX+10, BY-61.8, 824.5), (1, 0, 0), (0, -1, 0)), 33., 'encre', 0.)
q = V3((930, BY-50, 1190)); L = Lot('Reflecteur_bras'); L.barreau((930, BY-7, 1208), q, 3, 3, 'fer_noir', UY); d_ = (V3((BX, BY, 900))-q).normalized(); L.rev([(4, -6), (12, 0), (18, 9), (16.6, 9.4), (3, -4)], q, d_, 'peinture_verte', 10, False); L.cyl(q, q+d_*10, 4.5, 'lampe', 7); L.fin()
lampe(q+d_*18, puissance=220, portee=8, d=tuple(d_), angle=80, groupe='signal')
# deux projecteurs au ras du quai : les gages du bas se lisent la nuit
L = Lot('Lisse_basse'); L.boite(-28, 296, -44, -36, -1, 5, 'fonte'); L.fin()
for x in (40, 236):
    L = Lot('Projecteur_quai'); q = V3((x, -16, 22)); d_ = V3((.15, .25, 1)).normalized()
    L.boite(x-9, x+9, -42, -8, -1, 8, 'fonte'); L.cyl((x, -16, 6), q, 4, 'fonte', 8); L.rev([(8, -6), (15, 8), (16.5, 14), (14.6, 14), (6, -2)], q, d_, 'laiton_mat', 12, False); L.cyl(q, q+d_*11, 6, 'lampe', 8); L.fin()
    lampe(q+d_*22, puissance=170, portee=8, d=(.1, .2, 1.), angle=100, groupe='signal')
# au dos de l'aile : la gaine qui tire l'air des réserves, et deux reprises de tôle
gaine_saillie(RA, -150, 250, 940, l=100, sail=80, graine=4, detail=0)
rapiecage(RA, 150, 330, 150, 80, 'tole_rouillee', graine=21); rapiecage(RA, 285, 720, 90, 120, 'tole', graine=22)

# ================================================================ cycles : un clou toutes les 40 s, le volet
PAS_A = 360./44
def pose_roue(t):
    s = t*44*40.; n = int(s//40); u = s-40*n; th = PAS_A*(n+lisse01(0, 8, u))
    bal = {10: 4.5, 12: -2.2}.get(int(round(u)), 0.)
    tourner(roue_p, y=th); tourner(pig_p, y=-th*4.)          # 16 dents : quatre pas de clou font un tour identique du pignon
    for i, g in enumerate(gages): tourner(g, y=-th+bal*(1 if i % 3 else .6))
cycle('roue', 44*40., pose_roue)
cycle('volet', 16., lambda t: tourner(volet_p, x=72*(lisse01(.1, .3, t)-lisse01(.7, .9, t))))

exporter(dict(titre='Comptoir des gages', resume='Maison de prêt sur membres : la roue des gages tourne d\'un clou toutes les 40 s au-dessus du canal', fiche='docs/ville/interieurs/comptoir-des-gages.md'), au_sol=False, tolerer=('Texte',))

# ----------------------------------------------------------------
