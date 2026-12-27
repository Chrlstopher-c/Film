"""Tableau des cours : 7,4 x 1,6 x 8,9 m, encastré dans le pignon est de la Halle au Seau.
Repère : y = 0 plan du tableau (face rue vers -Y, envers côté halle vers +Y), +X = nord de la halle, d'où arrivent les fils des plateaux.
Source : le poids des réserves. Fil -> tendeur -> secteur (25 dents, module 4) -> pignon 30 -> came d'escargot -> palpeur -> tambours ;
sur le même axe, roue 84 / pignon 20 -> tambour de témoin -> contrepoids dans la tour. Aucune conduite. L'eau : tambour soudé, pas de came."""
import sys, os, math; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from archi import *; from export import exporter
import meca, numpy as np
_texte = texte
def texte(*a, **k):
    o = _texte(*a, **k); o.data.resolution_u = 1; return o
demarrer('tableau_des_cours', 'structure')
rg = np.random.default_rng(417)
F = pan((0, 0, 0))                                        # façade rue
TAU = 2*math.pi

# ---------------- les dix marchandises
# (nom, centre x, z de ligne, chiffres affichés, virgule, hauteur du témoin (cm), tringle x, rang y)
XG, XD = -218., -5.
MARCH = [('HOUILLE', XG, 668, '15', True, 430), ('HUILE', XG, 578, '04', True, 130), ('GRAISSE', XG, 488, '08', True, 205),
         ('EAU', XG, 398, '01', True, 60), ('BOULONS', XG, 308, '10', True, 165),
         ('FER', XD, 623, '12', True, 295), ('CUIVRE', XD, 533, '26', True, 462), ('LAINE DE LAITIER', XD, 443, '45', True, 340),
         ('CLÉ DE 9', XD, 353, '30', True, 102), ('GENOU VII', XD, 263, '60', False, 495)]
XT = [152, 172, 194, 214, 236, 256, 278, 298, 320, 342]     # tringle de chaque témoin
YT = [16, 46, 16, 46, 16, 46, 16, 46, 16, 46]               # deux rangs
EAU = 3

# ================ 1. socle, colonnes, montants
S = Lot('Socle')
S.boite(-366, 366, -30, 4, 0, 46, 'pierre', col=False); S.boite(-368, 368, -32, 4, 46, 56, 'pierre')
for x0 in range(-366, 340, 98):                            # bossages
    x1 = min(x0+92, 366); S.bosse(x0+2, x1, 6, 40, 2.5, 'pierre', 2, -30)
S.boite(-366, 366, 100, 122, 0, 20, 'pierre')               # seuil arrière
S.boite(-365, -345, 4, 100, 0, 8, 'fer_noir'); S.boite(346, 365, 4, 100, 0, 8, 'fer_noir')
S.fin()
colonne((-350, 4, 0), h=736, r=13, mat='fonte', bras=2, l_bras=18, n=10)
colonne((356, 4, 0), h=850, r=14, mat='fonte', bras=0, n=10)
colonne((356, 103, 0), h=850, r=10, mat='fonte', bras=0, cannelee=False, n=8)
colonne((-350, 103, 0), h=736, r=10, mat='fonte', bras=0, cannelee=False, n=8)

M = Lot('Montants')
for x, h, y0 in ((-332, 748, -3), (108, 846, -3), (-332, 748, 96), (108, 846, 96)):
    M.boite(x-5, x+5, y0, y0+11, 0, h, 'fer_noir', '-z'); M.couture((x, y0-.4, 70), (x, y0-.4, h-20), 62, 1.3, 'bronze')
for z in (60, 232, 744):                                    # traverses avant et arrière
    M.boite(-340, 112, 0, 8, z-5, z+5, 'fer_noir'); M.boite(-340, 112, 96, 106, z-5, z+5, 'fer_noir')
for z in (232, 744):
    for x in (-332, 108): M.boite(x-4, x+4, 6, 98, z-4, z+4, 'fer_noir')
for x, z0, z1 in ((-332, 250, 735), (108, 250, 735)):       # croix de contreventement, envers
    M.barreau((x, 101, z0), (-112, 101, z1), 4, 2.5, 'fer_noir'); M.barreau((x, 102, z1), (-112, 102, z0), 4, 2.5, 'fer_noir')
M.boite(-117, -107, 96, 106, 56, 744, 'fer_noir')
# tour du nord : poutres et lisses
for z in (6, 40, 532, 790, 846):
    for y in (-4, 100): M.boite(108, 362, y, y+9, z-4, z+4, 'fer_noir'); M.couture((124, y-.5 if y < 0 else y+9.5, z), (348, y-.5 if y < 0 else y+9.5, z), 54, 1.2, 'bronze', n=(0, -1 if y < 0 else 1, 0))
    for x in (112, 354): M.boite(x-4, x+4, 0, 104, z-4, z+4, 'fer_noir')
M.boite(116, 352, 80, 96, 830, 838, 'fer_noir'); M.boite(116, 352, 10, 22, 830, 838, 'fer_noir'); M.boite(116, 352, 40, 52, 830, 838, 'fer_noir')
M.boite(116, 352, 86, 92, 788, 796, 'fer_noir')
for z0, z1 in ((540, 786), (798, 842)):
    M.barreau((112, 101, z0), (354, 101, z1), 4, 2, 'fer_noir'); M.barreau((112, 102, z1), (354, 102, z0), 4, 2, 'fer_noir')
M.barreau((112, -2, 798), (232, -2, 842), 3, 2, 'fer_noir'); M.barreau((232, -2, 798), (354, -2, 842), 3, 2, 'fer_noir')
M.fin()

# ================ 2. tableau de tôle à fenêtres (face rue)
def rect(x0, x1, z0, z1): return [(x0, z0), (x1, z0), (x1, z1), (x0, z1)]
trous = []
for nom, cx, cz, ch, virg, h in MARCH:
    trous.append(rect(cx-50, cx-18, cz-24, cz+8)); trous.append(rect(cx-10, cx+22, cz-24, cz+8))
contour_b = [(-328, 236), (104, 236), (104, 741), (-328, 741)]
plaque('Tole_tableau', [contour_b]+trous, 3., base3((0, 1.5, 0), UX, -UY), 'peinture_verte', .5)
B = Lot('Coutures_tableau')
for x in (-322, -117, 98): B.couture((x, -.4, 244), (x, -.4, 735), 26, 1.3, 'bronze')
for z in (242, 735): B.couture((-322, -.4, z), (98, -.4, z), 24, 1.3, 'bronze')
B.boite(-119, -112, -2, .5, 238, 740, 'fer_noir')
for k, (x, z, w, h) in enumerate(((-305, 440, 34, 40), (-120, 712, 56, 26), (60, 400, 30, 62), (-260, 262, 50, 22))):
    B.boite(x, x+w, -1.2, .3, z, z+h, 'tole_rouillee' if k % 2 else 'tole'); B.rivets([(x+3, -1.4, z+3), (x+w-3, -1.4, z+3), (x+3, -1.4, z+h-3), (x+w-3, -1.4, z+h-3)], (0, -1, 0), 1.1, 'acier', True)
B.fin()

# ---------------- chiffres en barres enroulées sur le tambour
SEG = dict(A=(-3.6, 3.6, 3.7, 5.6), G=(-3.6, 3.6, -.95, .95), D=(-3.6, 3.6, -5.6, -3.7), F=(-4.6, -2.6, .7, 4.8), B=(2.6, 4.6, .7, 4.8), E=(-4.6, -2.6, -4.8, -.7), C=(2.6, 4.6, -4.8, -.7))
CHIF = ['ABCDEF', 'BC', 'ABGED', 'ABGCD', 'FGBC', 'AFGCD', 'AFGECD', 'ABC', 'ABCDEFG', 'ABCDFG']
def chiffre(L, d, xc, yc, zc, th0, R, mat='email_blanc', ecaille=False):
    def pt(u, v, R_=None): th = th0+v/R; q = R_ or R; return (xc+u, yc-q*math.cos(th), zc+q*math.sin(th))
    u0, u1, v0, v1 = SEG[CHIF[d][0]]; L.add(mat, [pt((u0+u1)/2-.1, (v0+v1)/2), pt((u0+u1)/2+.1, (v0+v1)/2), pt((u0+u1)/2, (v0+v1)/2, R-1.2)], [(0, 1, 2)])   # ancrage dans la tôle du tambour
    for s in CHIF[d]:
        u0, u1, v0, v1 = SEG[s]; n = 2 if v1-v0 > 3 else 1
        for i in range(n):
            a, b = v0+(v1-v0)*i/n, v0+(v1-v0)*(i+1)/n
            L.add(mat, [pt(u0, a), pt(u1, a), pt(u1, b), pt(u0, b)], [(0, 1, 2, 3)])
    if ecaille and d in (1, 5):                             # émail écaillé sur les chiffres qui reviennent
        for k in range(2):
            u0, u1, v0, v1 = SEG[CHIF[d][k]]; u = rg.uniform(u0, u1-1); v = rg.uniform(v0, v1-1.2)
            L.add('tole_rouillee', [(q[0], q[1]+.05, q[2]) for q in (pt(u, v), pt(u+1.4, v+.2), pt(u+.6, v+1.4))], [(0, 1, 2)])

YD, RD = 14., 20.                                          # axe et rayon des tambours
TAMB = []                                                  # (pivot, ligne)
for i, (nom, cx, cz, ch, virg, h) in enumerate(MARCH):
    zc = cz-8
    A = Lot('Axe_tambours'); A.cyl((cx-64, YD, zc), (cx+40, YD, zc), 2.2, 'acier_poli', 8)
    for x in (cx-60, cx+36): A.boite(x-3, x+3, 3, YD+2, zc-4, zc+4, 'bronze')
    A.fin()
    for k, dx in enumerate((-34, 6)):
        x = cx+dx
        pv = pivot(f'tambour_{i}_{k}', (x, YD, zc), None, UX); d = int(ch[k])
        L = Lot(f'Tambour_{i}_{k}')
        L.rev([(RD-1.5, -15), (RD, -14), (RD, 14), (RD-1.5, 15)], (x, YD, zc), UX, 'peinture_noire', 16)
        for s in (-1, 1): L.rev([(RD*.45, -1), (RD*.45, 1)], (x+s*15.5, YD, zc), UX, 'laiton_mat', 10); L.boite(x+s*15-.8, x+s*15+.8, YD-RD*.8, YD+RD*.8, zc-1.2, zc+1.2, 'fer_noir')
        for j in (0, 1): chiffre(L, (d+j) % 10, x, YD, zc, j*math.radians(36), RD+.12, ecaille=False)
        with pris(pv): L.fin()
        TAMB.append((pv, i))
    # cadre de laiton autour des deux fenêtres + virgule + plaque gravée
    C = Lot('Cadre_ligne')
    for x in (cx-34, cx+6):
        for x0, x1, z0, z1 in ((-19, 19, 16, 20), (-19, 19, -20, -16), (-19, -16, -16, 16), (16, 19, -16, 16)):
            C.boite(x+x0, x+x1, -8, 1, zc+z0, zc+z1, 'laiton_mat')
        C.boite(x-17, x+17, -8, -6.4, zc+6.6, zc+17, 'laiton_mat'); C.boite(x-17, x+17, -8, -6.4, zc-17, zc-6.6, 'laiton_mat')   # caches : un seul chiffre lisible
        C.boite(x-19, x+19, -13, -7, zc+19, zc+21, 'tole')               # visière contre la neige
        C.rivets([(x+a*17, -8.0, zc+b*18) for a in (-1, 1) for b in (-1, 1)], (0, -1, 0), 1.2, 'bronze', True)
    if virg: C.boite(cx-16, cx-12, -4, 2, zc-13, zc-9, 'email_blanc')
    C.fin()
    lg = 150 if len(nom) > 8 else 120
    Mp = base3((cx-14, -1.3, cz+26), UX, -UY); P = Lot('Plaque_nom')
    P.boite(cx-14-lg/2, cx-14+lg/2, -2.4, .5, cz+15.5, cz+37, 'laiton_mat'); P.rivets([(cx-14+s*(lg/2-4), -2.6, cz+26) for s in (-1, 1)], (0, -1, 0), 1.5, 'fer_noir'); P.fin()
    texte(nom, base3((cx-14, -2.5, cz+26), UX, -UY), 14 if len(nom) <= 10 else 12.5, 'encre', .12)
    ancre('panneau', (cx-14, -2.7, cz+26), (0, -1, 0), id='cours_%d' % i, largeur=lg*.01)
    # voyant : bague de laiton, volet rouge tombé = vente arrêtée
    V = Lot('Voyant'); v = (cx+58, .6, zc)
    V.rev([(12, -1), (12, 4), (10, 5.5), (8.2, 4.5), (8.2, -1)], v, (0, -1, 0), 'laiton', 10, False)
    V.rev([(.1, 2.), (8.3, 2.)], v, (0, -1, 0), 'trou' if i == EAU else 'email_blanc', 10, False)
    if i == EAU: V.rev([(7.8, -.3), (7.2, 2.6), (.2, 3.4)], v, (0, -1, 0), 'peinture_rouge', 14)
    else: V.boite(v[0]-7, v[0]+7, -2.6, -1., zc+3.5, zc+6, 'peinture_rouge')
    V.rivets([(v[0]+9.8*math.cos(a), -5., zc+9.8*math.sin(a)) for a in (.8, 2.35, 3.9, 5.5)], (0, -1, 0), .9, 'fer_noir', True); V.fin()
    if i == EAU:                                            # soudure grossière autour des fenêtres
        W = Lot('Soudure_eau')
        for x in (cx-34, cx+6):
            pts = [(x+19.5*math.copysign(min(1, abs(math.cos(a))*1.3), math.cos(a))+rg.uniform(-.8, .8), -8.6, zc+19.5*math.copysign(min(1, abs(math.sin(a))*1.3), math.sin(a))+rg.uniform(-.8, .8)) for a in np.linspace(0, TAU, 19)]
            W.tube(pts, 1.5, 'acier', 5)
            W.barreau((x-17, -8.8, zc-17), (x+17, -8.8, zc+17), 3, 1.6, 'tole_rouillee', haut=(0, -1, 0))
        W.fin()

# ================ 3. envers : cames, secteurs, pignons, palpeurs, témoins
def profil_denture(m, z, phase=0., angles=None):
    """denture trapézoïdale : quatre points par dent ; angles=(a0, a1) : secteur seulement"""
    r = m*z/2; ra, rr = r+m, r-1.16*m; g = TAU/z; p = []
    for k in range(z):
        c = phase+g*k
        if angles:
            a = (c-angles[0]+math.pi) % TAU - math.pi
            if not 0 <= (c-angles[0]) % TAU <= (angles[1]-angles[0]): continue
        p += [(c-.38*g, rr), (c-.15*g, ra), (c+.15*g, ra)]
    if angles: p.sort(key=lambda t: (t[0]-angles[0]) % TAU)
    return [(rr_*math.cos(a), rr_*math.sin(a)) for a, rr_ in p]
def roue_fine(nom, Mx, pts, ri, ep, mat, ferme=True, rayons=0):
    """denture découpée : chant, face côté halle (+Z local), rayons ; pts en cotes locales, ri : rayon intérieur de la jante"""
    n = len(pts); I = [(ri*x/math.hypot(x, y), ri*y/math.hypot(x, y)) for x, y in pts]
    V = [(x, y, ep/2) for x, y in pts]+[(x, y, -ep/2) for x, y in pts]+[(x, y, ep/2) for x, y in I]
    K = range(n if ferme else n-1); J = lambda i: (i+1) % n
    L = Lot(nom, Mx); F_ = [(i, n+i, n+J(i), J(i)) for i in K]+[(2*n+i, i, J(i), 2*n+J(i)) for i in K]
    L.add(mat, V, F_)
    for k in range(rayons): L.barreau((0, 0, ep*.2), (math.cos(TAU*k/rayons)*(ri+.6), math.sin(TAU*k/rayons)*(ri+.6), ep*.2), 2.6, ep*.6, mat, haut=(0, 0, 1))
    if rayons: L.rev([(5.5, -ep/2), (5.5, ep/2+.6)], (0, 0, 0), UZ, mat, 8)
    return L.fin()[0]
def inscrire(o, m, z, ep, Mx): meca.ENGRENAGES.append(dict(o=o, m=m, z=z, ep=ep, tours=0., M=Mx.copy()))

MOD = .4
CAMES, SECT, TEM, POIDS = {}, {}, {}, {}
for i, (nom, cx, cz, ch, virg, h) in enumerate(MARCH):
    ax = cx-6                                               # axe de la came
    Cg = Lot('Cage')                                        # deux flasques à paliers
    for y in (38, 90):
        Cg.boite(ax-62, ax+52, y, y+3, cz-5, cz+5, 'fer_noir'); Cg.boite(ax-30, ax-22, y, y+3, cz-26, cz+4, 'fer_noir')
        Cg.rev([(5.5, -2.5), (5.5, 4)], (ax, y, cz), UY, 'bronze', 10); Cg.rivets([(ax+d, y+3.4 if y > 60 else y-.4, cz) for d in (-55, -38, 34, 46)], (0, 1 if y > 60 else -1, 0), 1.3, 'bronze', True)
    for x in (ax-58, ax+48): Cg.cyl((x, 4, cz), (x, 92, cz), 2, 'acier', 6)
    Cg.fin()
    if i == EAU:                                            # la came manque : axe nu, clavette, fil noué
        N = Lot('Came_absente'); N.cyl((ax, 36, cz), (ax, 92, cz), 2.8, 'tole_rouillee', 8); N.boite(ax-1, ax+1, 44, 56, cz+2.5, cz+4.4, 'acier')
        N.cyl((ax-26, 36, cz-2), (ax-26, 68, cz-2), 2.4, 'acier', 8)
        N.tube([(ax-26+6*math.cos(a)*(1+.08*a/6), 62+a*.35, cz-2+6*math.sin(a)) for a in np.linspace(0, 15, 34)], .45, 'acier', 4)
        N.tube([(ax-20, 66, cz-4), (ax-18, 70, cz-30), (ax-24, 70, cz-34)], .45, 'acier', 4); N.fin()
        CAMES[i] = SECT[i] = None
    else:
        pc = pivot(f'came_{i}', (ax, 70, cz), None, UY); CAMES[i] = pc
        # came d'escargot Ø 50, rayon croissant, un cran de rappel
        a0 = 35+i*27
        L = Lot('Came'); Mc = base3((ax, 68, cz), UX, UY)
        cont = []
        for k in range(30):
            t = k/29; a = math.radians(a0+300*t); r = 10+15*t
            if i in (1, 6) and .42 < t < .58: r -= 2.4        # bord limé par un tricheur
            cont.append((r*math.cos(a), r*math.sin(a)))
        L.prisme(cont, 4, 'bronze', Mc, True)
        L.rev([(6, -1), (6, 6)], (ax, 68, cz), UY, 'laiton_mat', 10)
        if i in (1, 6):                                       # poinçon de la Fonderie sur la limure
            a = math.radians(a0+150); q = (ax+17*math.cos(a), 72.4, cz-17*math.sin(a)); L.rev([(2.4, -.5), (2.4, .7), (1.6, 1)], q, UY, 'laiton', 8)
            L.rev([(1., 1), (.2, 1.3)], q, UY, 'encre', 4)
        L.cyl((ax, 36, cz), (ax, 93, cz), 2.8, 'acier_poli', 8)
        with pris(pc): L.fin()
        # pignon 30 dents et roue 84 sur le même axe
        Mp = base3((ax, 80, cz), UX, UY)
        o = roue_fine(f'Pignon30_{i}', Mp, profil_denture(MOD, 30), 2.4, 3., 'laiton')
        inscrire(o, MOD, 30, 3., Mp); attacher(o, pc)
        Mw = base3((ax, 56, cz), UX, UY)
        w = roue_fine(f'Roue84_{i}', Mw, profil_denture(MOD, 84), 13.6, 3., 'laiton_mat', rayons=5)
        inscrire(w, MOD, 84, 3., Mw); attacher(w, pc)
        # secteur 25 dents
        Bm, p2 = engrener(Mp, MOD, 30, 100, math.pi, 0.)
        ps = pivot(f'secteur_{i}', (ax-26, 80, cz), None, UY); SECT[i] = ps
        ar = profil_denture(MOD, 100, p2, (-math.pi/4, math.pi/4))
        o = roue_fine(f'Secteur25_{i}', Bm, ar, 13.8, 3., 'acier', ferme=False)
        B_ = Lot('Rayons_secteur', Bm)
        for t in (-.6, 0., .6): B_.barreau((0, 0, 0), (14.4*math.cos(t), 14.4*math.sin(t), 0), 3, 2., 'acier', haut=(0, 0, 1))
        attacher(B_.fin(), ps)
        inscrire(o, MOD, 100, 3., Bm); attacher(o, ps)
        S_ = Lot('Bras_secteur'); S_.cyl((ax-26, 74, cz), (ax-26, 88, cz), 2.4, 'acier_poli', 8)
        S_.barreau((ax-26, 80, cz), (ax-26, 80, cz-17), 4, 2.5, 'acier', haut=UY); S_.cyl((ax-26, 76, cz-16), (ax-26, 84, cz-16), 1.6, 'laiton', 6)
        with pris(ps): S_.fin()
        # palpeur à galet sur le haut de la came, tige vers le rochet des tambours
        P = Lot('Palpeur'); r_haut = 10+15*(((90-a0) % 360)/300 if (90-a0) % 360 <= 300 else .5)
        P.rev([(3.6, -2.2), (3.6, 2.2)], (ax, 70, cz+r_haut+3), UY, 'acier_poli', 10)
        P.barreau((ax, 70, cz+r_haut+3), (ax-12, 42, cz+28), 2.4, 2, 'acier', haut=UY)
        P.tube([(ax-12, 42, cz+28), (ax-12, 42, cz+32), (ax-12, 36, cz+32), (ax-12, 33, cz+2)], 1., 'acier', 5)
        P.boite(ax-18, ax-6, 30, 41, cz+28, cz+36, 'bronze')
        P.boite(ax-20, ax+4, 36, 43, cz+34, cz+38, 'fer_noir'); P.boite(ax-18, ax-14, 38, 41, cz+3, cz+34, 'fer_noir')
        P.tube([(ax-8, 44, cz+28+t*.5) if k % 2 == 0 else (ax-4, 44, cz+28+t*.5) for k, t in enumerate(range(-4, 16, 2))], .5, 'acier', 4)
        P.fin()
    # pignon 20 et tambour du témoin Ø 40 sur son axe
    px = ax+20.8
    pt = pivot(f'temoin_{i}', (px, 56, cz), None, UY); TEM[i] = pt
    Mq, p3 = engrener(base3((ax, 56, cz), UX, UY), MOD, 84, 20, 0., 0.)
    if i != EAU:
        o = roue_fine(f'Pignon20_{i}', Mq, profil_denture(MOD, 20, p3), 1.6, 3.6, 'acier')
        inscrire(o, MOD, 20, 3.6, Mq); attacher(o, pt)
    D = Lot('Tambour_temoin')
    D.cyl((px, 36, cz), (px, 92, cz), 1.8, 'acier_poli', 8)
    D.rev([(20, 0), (20, 1.6), (16.5, 2.4), (16.5, 8.6), (20, 9.4), (20, 11)], (px, 41, cz), UY, 'fonte', 12)
    D.rev([(7, -.2), (7, 1.2)], (px, 52, cz), UY, 'laiton_mat', 8)
    for a in (0, math.pi/2, math.pi, 3*math.pi/2): D.boite(px+11*math.cos(a)-2.6, px+11*math.cos(a)+2.6, 51.2, 52.4, cz+11*math.sin(a)-2.6, cz+11*math.sin(a)+2.6, 'trou')
    with pris(pt): D.fin()
    Bq = Lot('Palier_temoin')
    for y in (38, 90): Bq.rev([(4, -2), (4, 3.5)], (px, y, cz), UY, 'bronze', 8); Bq.boite(px-2.5, px+2.5, y, y+3, cz-2, cz+2, 'fer_noir'); Bq.boite(px, ax+48, y, y+3, cz-2.5, cz+2.5, 'fer_noir')
    Bq.fin()

# ---------------- témoins de fonte dans la tour, sur deux rangs de tringles
T_ = Lot('Tringles')
for i, (x, y) in enumerate(zip(XT, YT)):
    for s in (-1, 1):
        T_.cyl((x+s*8, y, 40), (x+s*8, y, 112), 1.3, 'tole_rouillee', 5, False); T_.cyl((x+s*8, y, 112), (x+s*8, y, 310), 1.3, 'acier_poli', 5, False); T_.cyl((x+s*8, y, 310), (x+s*8, y, 534), 1.3, 'tole_rouillee', 5, False)
    T_.boite(x-10, x+10, y-3, y+3, 39, 45, 'bronze')
T_.boite(120, 352, 12, 20, 40, 46, 'fer_noir'); T_.boite(120, 352, 42, 50, 40, 46, 'fer_noir')
T_.boite(120, 352, 12, 20, 529, 536, 'fer_noir'); T_.boite(120, 352, 42, 50, 529, 536, 'fer_noir')
for y in (16, 46):
    for x in (120, 350): T_.boite(x-3, x+3, y-2, y+2, 4, 44, 'fer_noir')
T_.fin()
for i, (nom, cx, cz, ch, virg, h) in enumerate(MARCH):
    x, y = XT[i], YT[i]; zc = max(h, 70)
    pp = pivot(f'poids_{i}', (x, y, zc)); POIDS[i] = pp
    W = Lot('Temoin')
    W.boite(x-9.6, x+9.6, y-6, y+6, zc-10, zc+10, 'fonte'); W.bosse(x-7, x+7, zc-7, zc+7, 1.5, 'fonte', 1, y-6)
    for s in (-1, 1): W.rev([(3.2, -12), (3.2, -9.5)], (x+s*8, y, zc), UZ, 'bronze', 8); W.rev([(3.2, 9.5), (3.2, 12)], (x+s*8, y, zc), UZ, 'bronze', 8)
    W.tube([(x-3, y, zc+9), (x-3, y, zc+15), (x+3, y, zc+15), (x+3, y, zc+9)], 1.1, 'fer_noir', 5)
    with pris(pp):
        W.fin(); texte(str(i+1), base3((x, y-7.6, zc), UX, -UY), 8, 'email_blanc', .12)
    if i == EAU:                                            # témoin de l'eau enchaîné et plombé
        E = Lot('Chaine_eau')
        for k in range(8): E.tube([(x-12+k*3.2, y-8+((k % 2)*1.5), zc-14+4*math.sin(k)+((k % 2)*1.2)), (x-9+k*3.2, y-8, zc-12+4*math.sin(k+.7))], 1.1, 'tole_rouillee', 4, bouts=True)
        E.boite(x-13, x-9, y-9, y-6, zc-20, zc-13, 'laiton_mat'); E.cyl((x-12, y-8, zc-14), (x-12, y-8, 44), .5, 'tole_rouillee', 4); E.fin()

# ---------------- fils : témoins (tambour -> poulies -> poids) et arrivées des plateaux
W = Lot('Fils_temoins')
def poulie(L, c, axe, r=6., chape=True):
    L.rev([(r*.3, -1.8), (r, -1.8), (r*.75, 0), (r, 1.8), (r*.3, 1.8)], c, axe, 'bronze', 8, False)
    L.rev([(r*.18, -3.6), (r*.18, 3.6)], c, axe, 'acier', 6)
    if chape: L.boite(c[0]-1.2, c[0]+1.2, c[1]-1.2, c[1]+1.2, c[2], c[2]+r+5, 'fer_noir') if abs(axe[2]) < .5 else None
for i, (nom, cx, cz, ch, virg, h) in enumerate(MARCH):
    ax = cx-6; px = ax+20.8; x, y = XT[i], YT[i]; zc = max(h, 70); zl = cz+19.6
    W.tube([(px, 46.5, zl), (112, 46.5, zl), (x, 62, zl), (x, 62, 826), (x, y, 834), (x, y, zc+12)], .55, 'acier', 4)
    poulie(W, (x-3, 62, zl-2.5), (0, 1, 0), 5.5, chape=False)
    W.boite(x-4.2, x-1.8, 62, 101, zl-3.7, zl-1.3, 'fer_noir')
    for yy, zz in ((62, 820), (y+1.5, 826)): poulie(W, (x, yy, zz), (1, 0, 0), 7)
W.fin()
A_ = Lot('Fils_plateaux')
givre = []
for i, (nom, cx, cz, ch, virg, h) in enumerate(MARCH):
    xj = 132+i*21.5; zh = 752+i*3.6; yj = 66 if i % 2 else 60; ax = cx-6; zs = cz-16
    pts = [(371, yj, zh), (xj+7, yj, zh), (xj+3, yj, zh-3), (xj+3, yj, 66), (xj, yj, 60), (xj-3, yj, 66), (xj-3, yj, zs-3), (xj-7, 80, zs), (ax-26 if i != EAU else ax-20, 80, zs)]
    A_.tube(pts if i != EAU else pts[:-1]+[(ax-24, 68, zs)], .6, 'acier', 4)
    poulie(A_, (xj, yj, zh-6), (0, 1, 0), 6, chape=False); A_.boite(xj-1, xj+1, yj-1, yj+1, zh-7, 796, 'fer_noir')
    poulie(A_, (xj, yj, 66), (0, 1, 0), 5, chape=False); A_.boite(xj-1, xj+1, yj-1, yj+1, 40, 66, 'fer_noir')
    # tendeur à vis : œil, corps hexagonal, volant de laiton, plomb numéroté
    zt = 130+(i % 3)*14
    A_.rev([(1.4, -14), (2.8, -12), (2.8, 12), (1.4, 14)], (xj+3, yj, zt), UZ, 'fer_noir', 6)
    A_.rev([(5.4, -1.2), (6.2, 0), (5.4, 1.2)], (xj+3, yj, zt), UZ, 'laiton', 10)
    A_.boite(xj+3-.8, xj+3+.8, yj-.8, yj+.8, zt-24, zt+24, 'acier')
    A_.boite(xj, xj+6, yj+3, yj+4.2, zt-28, zt-20, 'laiton_mat'); A_.cyl((xj+3, yj, zt-18), (xj+3, yj+3.6, zt-23), .35, 'acier', 4)
    for k in range(4 if i in (0, 2, 5, 8) else 1):          # givre en chapelet
        t = rg.uniform(.08, .92); givre.append((xj-3, yj, zs+(66-zs)*t) if k % 2 else (xj+7+(371-xj-7)*t, yj, zh))
A_.boite(124, 358, 52, 74, 796-4, 796, 'fer_noir'); A_.boite(124, 358, 52, 74, 36, 42, 'fer_noir')
for y in (52,):
    for x in (124, 356): A_.boite(x-2, x+2, 50, 102, 36, 40, 'fer_noir'); A_.boite(x-2, x+2, 50, 102, 792, 796, 'fer_noir')
for x, y, z in givre:
    A_.rev([(.2, -1.6), (rg.uniform(1., 1.8), 0), (.2, 1.6)], (x, y, z), UZ, 'porcelaine', 6)
A_.fin()
# guides : poulies de renvoi des deux montants (le fil traverse le montant nord)
G_ = Lot('Guides')
for i, (nom, cx, cz, ch, virg, h) in enumerate(MARCH):
    zs = cz-16; G_.boite(102, 116, 76, 84, zs-6, zs+6, 'bronze'); G_.boite(105, 111, 84, 100, zs-2, zs+2, 'fer_noir')
G_.boite(104, 112, 96, 104, 232, 744, 'fer_noir'); G_.fin()

# ---------------- la came de la houille en plus, pendue à son clou
K = Lot('Came_au_clou'); cx0, cz0 = XG-58, 618
K.cyl((cx0, 92, cz0+18), (cx0, 116, cz0+21), 1.1, 'acier', 6); K.boite(cx0-4, cx0+4, 88, 94, cz0+10, cz0+26, 'fer_noir'); K.boite(cx0-1, XG-62, 90, 93, cz0+14, cz0+18, 'fer_noir'); K.boite(-332, cx0, 94, 98, cz0+16, cz0+20, 'fer_noir')
K.prisme([(math.cos(a)*(13+7*t), math.sin(a)*(13+7*t)) for t, a in zip(np.linspace(0, 1, 28), np.radians(np.linspace(100, 400, 28)))], 3, 'tole_rouillee', base3((cx0, 108, cz0), UX, UY), True)
K.rev([(3, -2), (3, 4)], (cx0, 108, cz0), UY, 'laiton', 8); K.tube([(cx0, 111, cz0), (cx0-1.5, 114, cz0+10), (cx0, 114, cz0+21)], .5, 'fer_noir', 4); K.fin()

# ================ 4. fronton en pignon à gradins, toit de la tour, eaux
def pan_tole(pts, y0, y1, mat):
    L = Lot('Fronton'); L.prisme(pts, y1-y0, mat, base3((0, y1, 0), UX, -UY), True); L.fin()
FR = [(-362, 746), (108, 746), (108, 772), (58, 772), (58, 796), (8, 796), (-106, 884), (-222, 815), (-270, 815), (-270, 782), (-362, 782)]
pan_tole(FR, -10, -4, 'tole')
L = Lot('Corniche_fronton')
for x0, x1, z in ((-366, -270, 782), (-272, -222, 815), (8, 60, 796), (58, 112, 772)):
    L.boite(x0-3, x1+3, -18, 6, z, z+5, 'zinc'); L.boite(x0-1, x1+1, -14, 4, z-4, z, 'fer_noir')
    for x in np.linspace(x0+8, x1-8, max(2, int((x1-x0)/26))): L.boite(x-2, x+2, -16, -9, z-12, z-3, 'fonte')
for (x0, z0), (x1, z1) in (((-226, 813), (-106, 886)), ((-106, 886), (12, 795))):
    L.barreau((x0, -7, z0+2), (x1, -7, z1+2), 22, 6, 'zinc', haut=(x0-x1 and 0, 0, 1)); L.barreau((x0, -12, z0-6), (x1, -12, z1-6), 4, 5, 'fer_noir')
L.rev([(1.6, 0), (3.6, 4), (1., 8), (.2, 17)], (-106, -7, 885), UZ, 'laiton', 8)
L.boite(-362, 108, -16, 6, 742, 750, 'fer_noir'); L.couture((-355, -16.5, 746), (100, -16.5, 746), 22, 1.5, 'bronze')
for x in (-320, -260, -190, 18, 74): L.barreau((x, -10.5, 752), (x, -10.5, 778), 3, 1.5, 'fer_noir', haut=(0, -1, 0))
L.couture((-356, -10.4, 776), (-232, -10.4, 776), 18, 1.4, 'bronze'); L.couture((46, -10.4, 776), (102, -10.4, 776), 18, 1.4, 'bronze')
L.boite(-200, 14, -13, -9, 755, 778, 'laiton_mat'); L.rivets([(x, -13.4, z) for x in (-195, 9) for z in (759, 774)], (0, -1, 0), 1.6, 'fer_noir')
L.boite(-270, -235, -11.6, -9, 756, 770, 'tole_rouillee'); L.boite(-354, -330, -11.6, -9, 757, 776, 'tole_rouillee')
L.boite(-190, -60, -10.8, -9, 826, 831, 'tole_rouillee')
# contreforts du fronton sur l'envers
for x, zz in ((-330, 776), (-190, 832), (-94, 866), (30, 790)): L.barreau((x, 3, 746), (x, -4, zz), 4, 4, 'fer_noir'); L.barreau((x, 80, 746), (x, -4, zz-8), 3, 3, 'fer_noir')
L.boite(-336, 110, 76, 84, 742, 750, 'fer_noir'); L.fin()
texte('TABLEAU DES COURS', base3((-93, -13.1, 766), UX, -UY), 19, 'encre', .15)
affiche(F, -93, 792, 'rue_halle', 90, cadre='fonte', graine=4, y=-10.4)
# toit de la tour : bâtière à deux pans de zinc, faîte d'avant en arrière, deux grandes poulies qui le percent
R_ = Lot('Toit_tour')
for x0, z0, x1, z1 in ((106, 848, 238, 884), (238, 884, 370, 848)):
    R_.add('zinc', [(x0, -20, z0), (x1, -20, z1), (x1, 112, z1), (x0, 112, z0), (x0, -20, z0-3), (x1, -20, z1-3), (x1, 112, z1-3), (x0, 112, z0-3)], [(0, 1, 2, 3), (4, 7, 6, 5), (0, 4, 5, 1), (2, 6, 7, 3), (1, 5, 6, 2), (3, 7, 4, 0)])
    for k in range(5): y = -19+k*32.5; R_.barreau((x0, y, z0+1), (x1, y, z1+1), 2.6, 3, 'zinc')
    R_.barreau((x0, -20, z0-4), (x1, -20, z1-4), 4, 5, 'fer_noir'); R_.barreau((x0, 112, z0-4), (x1, 112, z1-4), 4, 5, 'fer_noir')
for y in (-2, 102): R_.boite(116, 124, y-4, y+4, 846, 853, 'fer_noir'); R_.boite(352, 360, y-4, y+4, 846, 853, 'fer_noir'); R_.boite(234, 242, y-4, y+4, 846, 882, 'fer_noir')
R_.boite(234, 242, -22, 114, 882, 888, 'tole')
R_.boite(238, 242, -30, 2, 872, 878, 'fer_noir'); R_.tube([(240, -28, 874), (240, -28, 832), (244, -28, 827), (248, -28, 832), (247, -28, 836)], 1., 'acier', 5)
for x, zc_, ra in ((170, 878, 17), (306, 872, 14)):
    poulie(R_, (x, 62, zc_-ra*.0), (0, 1, 0), ra, chape=False)
    for y in (57, 67): R_.barreau((x, y, 846), (x, y, zc_), 4, 2.5, 'fer_noir', haut=(0, 1, 0))
    R_.boite(x-6, x+6, 52, 74, 840, 848, 'fer_noir'); R_.tube([(x-ra, 62, zc_), (x-ra, 62, 800)], .6, 'acier', 4)
R_.boite(120, 352, 56, 68, 836, 842, 'fer_noir')
R_.fin()
# noue et descente : le toit de la tour et le fronton s'égouttent dans la cuvette du montant nord
E = Lot('Gouttieres')
E.tube([(106, -21, 844), (370, -21, 844)], 3.4, 'cuivre', 8, bouts=True)
E.tube([(-364, -17, 782), (-364, -17, 778)], 4, 'cuivre', 8)
for x, z in ((-364, 776), (-300, 778)): E.boite(x-3, x+3, -18, -8, z, z+5, 'fer_noir')
E.tube([(364, -20, 844), (366, -18, 830), (366, -16, 800)], 3., 'cuivre', 8)
for k in range(18):
    x = rg.uniform(112, 366); z = 842; E.rev([(rg.uniform(.6, 1.6), 0), (.05, -rg.uniform(5, 18))], (x, -21, z), UZ, 'verre', 5)
for k in range(9):
    x = rg.uniform(-222, -150) if k % 2 else rg.uniform(-36, 38); E.rev([(rg.uniform(.6, 1.2), 0), (.05, -rg.uniform(4, 11))], (x, -17, 812), UZ, 'verre', 5)
E.fin()
descente(F, 366, 0, 800, r=4.6, mat='zinc', y=-16, cuvette=True, dauphin=True, graine=5)

# ================ 5. hauteur d'oeil, face rue
H = Lot('Tablette')
H.boite(-326, 102, -30, 1, 108, 113, 'plaque_sol'); H.tube([(-326, -30, 112), (102, -30, 112)], 2.2, 'laiton', 8, bouts=True)
for x in (-300, -172, -46, 80):
    H.barreau((x, -2, 76), (x, -27, 108), 3.6, 3, 'fonte'); H.boite(x-2.5, x+2.5, -3, 2, 70, 108, 'fonte'); H.boulon((x, -3.4, 76), (0, -1, 0), 1.6)
# tôle basse sous la tablette, à lames d'aération
H.boite(-328, 104, -2, 3, 58, 231, 'tole')
for x0 in (-322, -200, -86, 30):
    for z in range(68, 100, 7): H.boite(x0+10, x0+80, -4, -2, z, z+3, 'fer_noir')
H.couture((-322, -2.4, 225), (100, -2.4, 225), 22, 1.4, 'bronze'); H.couture((-322, -2.4, 118), (100, -2.4, 118), 22, 1.4, 'bronze')
for x in (-328, -205, -92, 22, 104): H.boite(x-3, x+3, -5, 0, 56, 233, 'fer_noir'); H.couture((x, -5.1, 130), (x, -5.1, 220), 30, 1.3, 'acier')
H.fin()
auvent(F, -112, 231, l=232, sail=26, graine=4)
applique(F, -96, 208, 'col', puissance=55, portee=5, sail=20, graine=7)
N = Lot('Poids_etalon')
for x0, x1, z0, z1 in ((-64, 20, 176, 181), (-64, 20, 122, 127), (-64, -59, 127, 176), (15, 20, 127, 176)): N.boite(x0, x1, -16, -1, z0, z1, 'fonte')
N.boite(-59, 15, -3, -1, 127, 176, 'trou')
for k, (x, rr, h) in enumerate(((-44, 11, 26), (-18, 9, 20), (4, 6.5, 14))):
    N.rev([(rr, 0), (rr, h*.82), (rr*.7, h), (rr*.35, h+3), (rr*.35, h+6)], (x, -10, 126.6), UZ, 'laiton' if k < 2 else 'bronze', 12)
    N.rev([(rr*.5, -.8), (rr*.5, .8)], (x, -10, 126.6+h+7), UY, 'laiton_mat', 8)
for x in np.linspace(-55, 11, 6): N.cyl((x, -15.5, 127), (x, -15.5, 176), .7, 'acier', 5, False)
N.boite(-30, -16, -18, -15, 147, 158, 'laiton_mat'); N.cyl((-23, -17, 147), (-23, -17, 138), .35, 'acier', 4); N.rev([(3, -1.4), (3, 1)], (-23, -17, 136), (0, -1, 0), 'bronze', 8)
N.fin()
plaque_id((-22, -16.05, 178.5), (0, -1, 0), [('POIDS ÉTALON', 4.6)], 62, 8)
# ardoise aux prix de craie (la querelle d'avant), grattée, chaîne à craie
Q = Lot('Ardoise'); Q.boite(-314, -222, -6, -1, 128, 214, 'peinture_noire')
for x0, x1, z0, z1 in ((-318, -218, 214, 218), (-318, -218, 124, 128), (-318, -314, 128, 214), (-222, -218, 128, 214)): Q.boite(x0, x1, -8, -1, z0, z1, 'fonte')
for k, z in enumerate((200, 186, 172, 158, 144)):
    x = -308
    while x < -234:
        w = rg.uniform(4, 9); Q.barreau((x, -6.3, z+rg.uniform(-2, 2)), (x+w*.6, -6.3, z+rg.uniform(-4, 4)), 1.7, .5, 'email_blanc', haut=(0, -1, 0)); x += w
    if k % 2 == 0: Q.barreau((-310, -6.6, z-1), (-240, -6.6, z+2), 2.2, .5, 'porcelaine', haut=(0, -1, 0))
Q.tube([(-228, -7, 128), (-224, -13, 118), (-230, -12, 104), (-238, -20, 116)], .4, 'acier', 4); Q.cyl((-240, -20, 115), (-233, -20, 117), 1.1, 'porcelaine', 6); Q.fin()
affiche(F, -156, 148, 'tarif_seau', 74, cadre='fonte', graine=2, y=-.6)
affiche(F, -34, 190, 'cote_fleau', 40, cadre=None, graine=1, y=-.6)
# armoire à suif du graisseur, porte entrouverte, burette et pot
a = Lot('Armoire_suif'); a.boite(30, 98, -16, 1, 118, 196, 'tole_rouillee'); a.boite(34, 96, -15, -10, 122, 192, 'trou')
a.boite(30, 98, -20, 0, 196, 201, 'zinc'); a.boite(34, 96, -19, -10, 152, 155, 'fer_noir')
a.rev([(8, 0), (8, 15), (9, 16), (9, 18)], (48, -13, 122), UZ, 'fer_blanc', 10); a.rev([(7.4, 14), (.2, 17)], (48, -13, 122), UZ, 'porcelaine', 10)
a.rev([(7, 0), (6, 9), (2, 13), (1.6, 18)], (76, -13, 155), UZ, 'cuivre', 10); a.tube([(76, -13, 172), (80, -17, 180), (92, -18, 176)], .8, 'laiton', 5)
a.tube([(62, -18, 122), (62, -17, 148), (58, -18, 160)], 1., 'acier_poli', 5); a.boite(55, 62, -19, -15, 158, 168, 'tole')
for z in (132, 178): a.cyl((30, -17, z-5), (30, -17, z+5), 1.6, 'acier', 6)
a.boite(96, 98, -30, -16, 120, 194, 'tole'); a.boite(94, 100, -32, -29, 150, 164, 'laiton'); a.rivets([(97, -30.2, z) for z in (126, 188)], (1, 0, 0), 1.2, 'bronze', True)
a.fin()
# grille basse au pied de la tour, plombée
g = Lot('Grille_tour')
for x in np.linspace(122, 350, 14): g.cyl((x, -12, 8), (x, -12, 176), 1.2, 'fer_noir', 6, False)
for z in (10, 92, 176): g.boite(116, 354, -14, -9, z-2.5, z+2.5, 'fer_noir')
g.boite(116, 354, -16, -12, 178, 182, 'laiton_mat'); g.boite(226, 248, -18, -13, 80, 106, 'laiton'); g.rev([(3, 0), (3, 2)], (237, -18, 96), (0, -1, 0), 'trou', 8); g.cyl((237, -16, 80), (237, -16, 72), .4, 'acier', 4); g.rev([(3.4, -2), (3.4, 1)], (237, -16, 70), (0, -1, 0), 'bronze', 8)
g.boite(148, 210, -16, -12, 110, 132, 'email_blanc'); g.rivets([(x, -16.3, 121) for x in (152, 206)], (0, -1, 0), 1.2, 'fer_noir', True)
g.fin()
texte('MAIN PRISE, JOURNÉE PERDUE', base3((179, -16.08, 121), UX, -UY), 3.8, 'encre_rouge', .1)
plaque_id((306, -13.4, 100), (0, -1, 0), [('TAB-VI-0208', 5.2), ('PROPRIÉTÉ DE LA FONDERIE', 2.8)], 56, 18)
# échelle du graisseur sur la colonne sud (envers), et graisseurs sur les paliers
for s in (-1, 1): pass
e = Lot('Echelle')
for x in (-328, -294): e.boite(x-1.6, x+1.6, 111, 116, 0, 700, 'fer_noir', '-z'); [e.boite(x-1, x+1, 100, 113, z-2, z+2, 'fer_noir') for z in (60, 232, 744-60, 472)]
for z in range(30, 700, 29): e.cyl((-328, 113.5, z), (-294, 113.5, z), 1.3, 'acier', 6, False)
e.fin()
ancre('interaction', (-311, 130, 0), (0, 1, 0), action='echelle', sens='monter')
# dépôts de cendre et de neige, coulures de suif
depot(-364, 110, -30, -2, 56, 3.5, 'neige', 3); depot(-362, 104, -19, -8, 750, 4, 'neige', 8); depot(-270, -224, -12, 2, 820, 4, 'neige', 11)
d_ = Lot('Coulures')
for x, y, z0, z1, m in ((-196, -.7, 250, 300, 'bitume'), (-48, -.6, 560, 604, 'bitume'), (76, -.6, 246, 300, 'bitume'), (-286, -.6, 280, 300, 'bitume')):
    d_.add(m, [(x-2.2, y, z1), (x+2.2, y, z1), (x+.8, y, z0), (x-.8, y, z0)], [(0, 3, 2, 1)])
d_.fin()

# ---------------- envers, à hauteur d'oeil : le poste du graisseur
G2 = Lot('Poste_graisseur')
G2.boite(-326, 104, 4, 9, 58, 228, 'tole'); G2.couture((-320, 9.3, 64), (100, 9.3, 64), 26, 1.3, 'bronze', n=(0, 1, 0))
for x, z, w, h, m in ((-190, 62, 62, 34, 'tole_rouillee'), (-48, 66, 40, 46, 'peinture_verte'), (40, 92, 52, 30, 'tole_rouillee'), (-150, 204, 70, 20, 'zinc')):
    G2.boite(x, x+w, 9, 10.4, z, z+h, m); G2.rivets([(x+a, 10.6, z+b) for a in (3, w-3) for b in (3, h-3)], (0, 1, 0), 1.1, 'acier', True)
for x in (-205, -60): G2.boite(x-3, x+3, 8, 12, 58, 228, 'fer_noir'); G2.couture((x, 12.3, 70), (x, 12.3, 220), 30, 1.3, 'acier', n=(0, 1, 0))
for x in (-300, -222): G2.barreau((x, 10, 92), (x, 34, 112), 3, 3, 'fonte', haut=UX)
G2.boite(-318, -206, 8, 38, 112, 116, 'plaque_sol')
for x, rr, h, m in ((-300, 10, 22, 'fer_blanc'), (-274, 8, 16, 'cuivre'), (-252, 6, 26, 'tole_rouillee'), (-226, 9, 12, 'fer_blanc')):
    G2.rev([(rr, 0), (rr, h), (rr*1.08, h+1), (rr*1.08, h+3)], (x, 24, 116), UZ, m, 10)
    G2.rev([(rr*.95, h+1.5), (.2, h+4)], (x, 24, 116), UZ, 'porcelaine', 8)
G2.barreau((-252, 24, 144), (-240, 34, 160), 2, 1, 'acier', haut=UY)
# fil de rechange lové sur un clou
G2.cyl((-160, 8, 190), (-160, 18, 190), 1.6, 'acier', 6)
for k in range(3): G2.tube([(-160+17*math.cos(a)+k*.6, 13+k*1.2, 173+17*math.sin(a)) for a in np.linspace(0, TAU, 17)], .45, 'acier', 4)
# thermomètre : le gel raccourcit les fils, le tendeur se règle sur sa graduation
G2.boite(-112, -92, 8, 12, 116, 204, 'laiton_mat'); G2.cyl((-102, 12.6, 128), (-102, 12.6, 196), 1.2, 'verre', 6); G2.cyl((-102, 12.6, 128), (-102, 12.6, 160), .7, 'encre_rouge', 5); G2.rev([(3, -1), (3, 1)], (-102, 12.6, 126), UY, 'encre_rouge', 8)
for k in range(9): G2.boite(-99, -95 if k % 4 == 0 else -97, 12, 12.6, 132+k*8, 133+k*8, 'encre')
# tablette des tendeurs : dix crans de laiton repérés
G2.boite(-40, 90, 8, 13, 150, 196, 'fonte')
for k in range(10):
    x = -32+k*12.8; G2.rev([(4, 0), (4, 2), (2.5, 3)], (x, 13, 175), UY, 'laiton', 8); G2.barreau((x, 16, 175), (x+3*math.cos(k*1.9), 16, 175+3*math.sin(k*1.9)), 1, .6, 'encre', haut=UY)
G2.boite(-40, 90, 12, 18, 144, 148, 'laiton_mat')
G2.fin()
plaque_id((25, 9.05, 212), (0, 1, 0), [('TENDEURS : 16 MM AU GEL', 5)], 96, 9)
texte('SUIF MINÉRAL', base3((-262, 9.0, 102), -UX, UY), 7, 'email_blanc', .1)
ancre('interaction', (-260, 46, 122), (0, 1, 0), action='graisser')
# garde-corps devant les tringles, côté halle
garde_corps([(122, 114, 0), (348, 114, 0)], h=100, pas=75, col=False)

# ================ 6. lampes, ancres, collisions
for x in (-214, 16): applique(F, x, 741, 'col', puissance=90, portee=8, sail=22, graine=int(abs(x)), groupe='rue')
applique(F, 236, 760, 'abat', puissance=60, portee=7, sail=22, graine=9, groupe='rue')
applique(pan((0, 100, 0), (0, 1, 0)), 112, 190, 'col', puissance=45, portee=6, sail=14, graine=3, groupe='rue')
for x, z in ((300, 620), (-260, 260)): vapeur((x, 62, z), (0, 0, -1), .12, .05, .25, 'goutte', .25)
ancre('interaction', (-90, -36, 130), (0, -1, 0), action='lire_cours')
ancre('interaction', (-90, 126, 130), (0, 1, 0), action='lire_cours', cote='envers')
ancre('interaction', (170, 68, 140), (0, 1, 0), action='regler_tendeur')
ancre('poste', (230, 148, 0), (0, -1, 0), metier='graisseur')
for k in range(5): ancre('file', (-180-70*(k % 2)+40*k, -110-55*k, 0), (0, 1, 0), rang=k)
boite_col((0, -8, 28), (736, 48, 56))
boite_col((-112, 8, 450), (452, 24, 790))
boite_col((-112, 68, 450), (452, 90, 790))
boite_col((236, 45, 445), (262, 130, 890))
boite_col((-350, 56, 368), (28, 140, 736))
boite_col((-105, 0, 111), (430, 66, 14))

# ================ 7. cycles
def repos(t):
    for i in range(10):
        if i != EAU: placer(POIDS[i], dz=.9*onde(t, 1, i*.173)); tourner(TEM[i], z=2.6*onde(t, 1, i*.173))
def saut(t):
    for i in range(10):
        if i == EAU: continue
        k = i if i < EAU else i-1
        u = min(max((t*3.0-.15-k*.2)/.3, 0.), 1.); u = u*u*(3-2*u)          # un cran : 0,3 s
        for pv, j in TAMB:
            if j == i and pv.name.endswith('_1'): tourner(pv, z=36*u)
        a = 6*u; tourner(CAMES[i], z=a); tourner(SECT[i], z=-a*30/100.); tourner(TEM[i], z=-a*84/20.)
        v = max(t*3.0-.15-k*.2, 0.); env = math.exp(-v*2.4) if v > .3 else 1.
        placer(POIDS[i], dz=(-a*84/20./57.3*20)*u + (4.*math.sin(v*9.)*env*(1 if v > 0 else 0)*min(v/.3, 1)*(1 if t < .97 else 0)))
cycle('repos', 4.0, repos)
cycle('saut', 3.0, saut, boucle=False)

exporter(dict(titre='Tableau des cours', resume='Dix prix tirés par le poids des réserves : tambours, cames d\'escargot, contrepoids de fonte', fiche='docs/ville/interieurs/tableau-des-cours.md'), taille=(720, 160, 880))
