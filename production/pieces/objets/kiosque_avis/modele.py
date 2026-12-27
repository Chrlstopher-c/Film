# Kiosque d'avis : colonne d'avis émaillés tournante, six panneaux, listes des quarante jours, croix de Malte au pied.
# Énergie : vapeur du Capillaire (petit cylindre). Transformation : bielle et manivelle, pignon 12 dents sur roue 24 dents, m 20 mm.
# Mouvement : un doigt porté par la roue pousse la croix à six fentes, un sixième de tour par face ; la came de verrouillage la bloque le reste du temps.
# Chaleur perdue : purge et échappement au sol. Entretien : graisseurs, robinet, plaque de propriété, clé pendue.
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
demarrer('kiosque_avis', 'objet')
pi, co, si = math.pi, math.cos, math.sin
D = V3((0, -34, 0))                     # arbre de la roue menante
C_, rd = 34.0, 17.0                     # entraxe croix / doigt
Rc = 29.0                               # rayon de la croix
AP = 45.0                               # apothème du tambour

def anneau(nom, r0, r1, z0, z1, mat, n=24, p=(0, 0, 0)):
    return tour(nom, [(r0, z0), (r1, z0), (r1, z1), (r0, z1), (r0, z0)], repere(p, UZ), mat, n)
def pol(r, a, z): return V3((r*co(a), r*si(a), z))
def boulon(p, n, r=.3, mat='acier'):          # tête à quatre pans, 12 triangles
    tour('Boulon', [(r*1.5, -r*.2), (r*1.0, r*.8), (0, r*1.15)], repere(p, n, (p[0]*7+p[2]*13) % 3.1), mat, 4)
def tige(nom, a, b, r, mat, n=6):
    a, b = V3(a), V3(b); return tour(nom, [(0, 0), (r, 0), (r, (b-a).length), (0, (b-a).length)], repere(a, b-a), mat, n)
def huileur(p, n, r=.8):
    tour('Huileur', [(r*.5, -r), (r*.5, r*.5), (r, r), (r*.8, r*2), (0, r*2.4)], repere(p, n), 'laiton', 4)
def net(o):                                   # sans chanfrein : moitié moins de triangles
    o.data.extrude += o.data.bevel_depth; o.data.bevel_depth = 0; return o

# ---------------------------------------------------------------- socle et pieds
tour('Socle', [(0, 0), (65, 0), (65, 4), (61, 6), (60, 10), (0, 10)], repere((0, 0, 0), UZ), 'fonte', 12)
for i in range(4): boulon(pol(62.6, i*pi/2+.5, 5.1), UZ, 1.5, 'acier' if i != 3 else 'bronze')
for a in (pi/2, 7*pi/6, 11*pi/6):
    p = pol(50, a, 0); Mx = base3(p, (-si(a), co(a), 0), (co(a), si(a), 0))
    plaque('Jambe', [[(-9, 9), (9, 9), (5, 24), (4, 56), (8, 69), (-8, 69), (-4, 56), (-5, 24)]], 5, Mx, 'fonte', 0)
    boulon(pol(52.6, a, 15), pol(1, a, 0), 1.5)
    # galet de roulement porté par la jambe
    tige('Axe_galet', pol(53, a, 68), pol(41, a, 68), 1.1, 'acier_poli', 4)
    tour('Galet', [(0, -2), (4.6, -2), (4.6, 2), (0, 2)], repere(pol(44, a, 68.6), (co(a), si(a), 0)), 'bronze', 8)

# mât fixe : porte la coupole à travers le tambour
tour('Mat', [(9, 9), (9, 14), (5.5, 17), (5.5, 262), (0, 262)], repere((0, 0, 0), UZ), 'fer_noir', 10)

# ---------------------------------------------------------------- mécanisme : roue menante, pignon, manivelle, cylindre
def palier(p, z1):
    tour('Palier', [(7, 9), (7, 12), (4, 14), (3.6, z1), (0, z1)], repere((p[0], p[1], 0), UZ), 'bronze', 8)
    if p[1] < -30: huileur((p[0]+3.2, p[1]-2.6, 14), (.5, -.8, .5))
palier(D, 19)
ANG = math.radians(30.0)
A = repere((D.x, D.y, 22.0), UZ)
B, ph2 = engrener(A, 2.0, 24, 12, ANG, 0.0)
P = B.translation.copy(); palier(P, 19)
pr = pivot('roue_menante', (D.x, D.y, 22), None)
pp = pivot('pignon', (P.x, P.y, 22), None)
with pris(pr):
    net(roue('Roue_24', 2.0, 24, 4.0, A, 'laiton', trou=3.0, bras=4, moyeu=6.5, k=2))
    tige('Arbre_menant', (D.x, D.y, 17), (D.x, D.y, 57), 2.6, 'acier_poli')
    tour('Moyeu', [(0, 24), (5.2, 24), (4.4, 29), (0, 29)], repere((D.x, D.y, 0), UZ), 'laiton_mat', 10)
    # bras porte-doigt : le doigt au repos regarde le passant (-Y)
    plaque('Bras_doigt', [capsule(rd, 6.0, 4.2)], 3.4, base3((D.x, D.y, 46.6), (0, -1, 0), UZ), 'acier', 0)
    tige('Doigt', (D.x, D.y-rd, 45), (D.x, D.y-rd, 56), 2.3, 'acier_poli', 8)
    anneau('Galet_doigt', 1.0, 2.7, 50.4, 54.4, 'bronze', 12, (D.x, D.y-rd, 0))
    boulon((D.x, D.y-rd, 56), UZ, 1.4, 'laiton')
    # came de verrouillage : disque échancré face au doigt ; la croix s'y appuie tant que le doigt est dehors
    pts = []
    for i in range(30):
        psi = 2*pi*i/30; r = 13.8; s = C_*si(psi)
        if co(psi) > 0 and abs(s) < Rc+.8: r = min(r, C_*co(psi)-math.sqrt((Rc+.8)**2-s*s))
        a = -pi/2+psi; pts.append((r*co(a), r*si(a)))
    plaque('Came', [pts], 4.6, repere((D.x, D.y, 52.4), UZ), 'laiton', 0)
    boulon((D.x, D.y, 57.2), UZ, 2.0, 'acier')
with pris(pp):
    net(roue('Pignon_12', 2.0, 12, 4.6, B@Matrix.Rotation(ph2, 4, 'Z'), 'acier', trou=2.2, k=2))
    tige('Arbre_pignon', (P.x, P.y, 17), (P.x, P.y, 31), 2.0, 'acier_poli')
    plaque('Maneton', [capsule(5.0, 3.8, 2.4)], 2.0, base3((P.x, P.y, 26.5), (0, -1, 0), UZ), 'fer_noir', 0)
    tige('Bouton', (P.x, P.y-5, 26), (P.x, P.y-5, 32), 1.2, 'acier_poli')
Lb = 14.0
def manivelle(rot):                      # position du bouton et de la crosse pour un angle du pignon
    q = V3((P.x+5*co(-pi/2+rot), P.y+5*si(-pi/2+rot), 30.0))
    return q, V3((P.x, q.y+math.sqrt(Lb*Lb-(q.x-P.x)**2), 30.0))
q0, c0 = manivelle(0)
pb = pivot('bielle', q0, None); pc = pivot('crosse', c0, None)
with pris(pb):
    plaque('Bielle', [capsule(Lb, 2.6, 2.2)], 1.8, base3(q0, c0-q0, UZ), 'acier', 0)
    boulon(q0+V3((0, 0, .9)), UZ, .9, 'laiton')
with pris(pc):
    boite('Crosse', c0+V3((0, 1, 0)), (5.5, 5, 4.6), 'bronze', .5)
    tige('Tige', c0, c0+V3((0, 23, 0)), 1.2, 'acier_poli')
# cylindre et glissières
xc = P.x
tour('Cylindre', [(0, 0), (6.6, 0), (6.6, 2.5), (5.4, 3), (5.4, 22), (6.6, 22.5), (6.6, 25), (0, 25)], repere((xc, 9, 30), UY), 'fonte', 8)
for u, w in ((-3.6, 0), (3.6, 0), (0, 3.6), (0, -3.6)): boulon((xc+u, 34, 30+w), UY, .8)
anneau('Presse_etoupe', 1.2, 3.0, 0, 2.4, 'laiton', 10).matrix_world = repere((xc, 6.8, 30), UY)
for z in (26.4, 33.6): tige('Glissiere', (xc-.2, -9, z), (xc-.2, 10, z), .8, 'acier')
boite('Entretoise', (xc, -9, 30), (4, 2, 9), 'fer_noir', .4)
boite('Equerre', (xc, -9, 18), (3.5, 2.4, 17), 'fer_noir', .4)
for y in (14, 28): boite('Chaise', (xc, y, 17), (9, 4, 16), 'fonte', 0)
huileur((xc, 20, 35.8), UZ, 1.1)
# vapeur : arrivée du Capillaire par le sol à l'arrière, robinet à portée, échappement et purge
tuyau('Vapeur', coudes([(16, 46, 9), (16, 46, 46), (xc, 30, 46), (xc, 30, 35)], 3), 2.0, 'cuivre', lisse=False, n=5)
n_ = V3((.9, -.3, 0)).normalized(); c_ = V3((16, 46, 27))
tour('Boisseau', [(0, -4), (3.4, -3), (3.4, 3), (0, 4)], repere(c_, UZ), 'laiton', 8)
tige('Tige_vanne', c_, c_+n_*8, .8, 'acier_poli', 4)
tour('Volant', [(4.2, -.7), (5.4, 0), (4.2, .7), (4.2, -.7)], repere(c_+n_*7.6, n_), 'peinture_rouge', 8)
e_ = n_.cross(UZ)
for d_ in (e_, UZ): tige('Rayon', c_+n_*7.6-d_*4.4, c_+n_*7.6+d_*4.4, .6, 'peinture_rouge', 4)
tuyau('Echappement', coudes([(xc+4, 13, 30), (43, 13, 30), (43, 13, 9)], 4), 1.5, 'tole', lisse=False, n=4)
tour('Pot_purge', [(0, 10), (4.4, 10), (4.4, 15), (2.5, 17), (0, 17)], repere((43, 13, 0), UZ), 'bronze', 10)
vapeur((46, 9, 14), (.7, -.6, .2), .5, .08, .8, rythme=.17)
vapeur((xc, 7, 31), (0, -1, .5), .25, .05, .4, 'goutte', .3)

# ---------------------------------------------------------------- tambour tournant
pd = pivot('tambour', (0, 0, 74), None)
with pris(pd):
    # croix de Malte : six fentes à 30° des axes, six joues creuses entre elles
    pts = []
    for k in range(6):
        t = -pi/2+k*pi/3
        al = math.acos((C_**2+Rc**2-14.4**2)/(2*C_*Rc))
        for i in range(4):               # joue creuse (arc centré sur l'arbre menant)
            a = t-al+2*al*i/3; u = co(a-t); v = C_*u-math.sqrt(max(14.4**2-(C_*si(a-t))**2, 0))
            pts.append((v*co(a), v*si(a)))
        s = t+pi/6; d = V3((co(s), si(s), 0)); n = V3((-si(s), co(s), 0)); w = 2.9
        for r, c in ((Rc, -1), (C_-rd-2.6, -1), (C_-rd-2.6, 1), (Rc, 1)):
            q = d*r+n*w*c; pts.append((q.x, q.y))
    plaque('Croix', [pts, cercle(0, 0, 8.0, 12)], 4.6, repere((0, 0, 52.4), UZ), 'acier', 0)
    anneau('Fourreau', 6.2, 10.5, 53, 76, 'fonte', 12)
    
    anneau('Plateau_bas', 6.2, 54, 73, 80, 'fonte', 12)
    anneau('Jonc', 51, 56, 74.5, 77.5, 'laiton_mat', 12)
    # corps : prisme à six pans (listes en bas, avis en haut)
    Rh = AP/co(pi/6)
    tour('Fut_bas', [(Rh-3.5, 80), (Rh-3.5, 128)], repere((0, 0, 0), UZ), 'fer_noir', 6)
    anneau('Ceinture', 40, 55.5, 128, 135, 'laiton', 6)
    tour('Fut_haut', [(Rh-1.5, 134), (Rh-1.5, 236)], repere((0, 0, 0), UZ), 'peinture_verte', 6)
    anneau('Couronne', 6.2, 55.5, 235, 244, 'fonte', 6)
    for k in range(6):
        a = k*pi/3
        tige('Montant', pol(Rh-.9, a, 79), pol(Rh-.9, a, 236), 2.0, 'fonte', 3)
        for z in (239.5,):
            if k % 2 == 0: boulon(pol(55.2 if z < 200 else 55.2, a, z), pol(1, a, 0), 1.3, 'laiton' if (k, z) != (4, 131.5) else 'acier')

# repère de face k : u vers la droite de qui regarde, z, d = saillie devant le pan
def fm(k, u, z, d):
    t = -pi/2+k*pi/3; n = V3((co(t), si(t), 0)); tg = V3((-si(t), co(t), 0))
    return base3(n*(AP+d)+tg*u+V3((0, 0, z)), tg, n), n
def plat(nom, k, pts, d, ep, mat, z=0.0, u=0.0, trous=(), bv=0.0):
    return plaque(nom, [pts]+list(trous), ep, fm(k, u, z, d)[0], mat, bv)
def encre(k, u, z, w, h, d=-1.45, mat='encre'):
    V = [fm(k, u+a*w/2, z+b*h/2, d)[0].translation for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; maillage('Encre', V, [(0, 1, 2, 3)], mat)
def peint(nom, k, pts, d, mat, z=0.0, u=0.0):      # décor à fleur : une seule facette
    V = [fm(k, u+x, z+y, d)[0].translation for x, y in pts]; maillage(nom, V, [tuple(range(len(V)))], mat, lisse=10)
def rect(w, h, x=0.0, y=0.0): return [(x-w/2, y-h/2), (x+w/2, y-h/2), (x+w/2, y+h/2), (x-w/2, y+h/2)]
def rond(r, x=0.0, y=0.0, n=10): return [(x+r*co(2*pi*i/n), y+r*si(2*pi*i/n)) for i in range(n)]
def trait(x0, y0, x1, y1, w):
    d = V3((x1-x0, y1-y0, 0)).normalized()*w/2
    return [(x0+d.y, y0-d.x), (x1+d.y, y1-d.x), (x1-d.y, y1+d.x), (x0-d.y, y0+d.x)]

AVIS = ['aff_quarante', 'aff_jour', 'aff_trois_coups', 'aff_neuf_dos', 'aff_cle', 'aff_nuit']
FOND = ['email_blanc', 'peinture_noire', 'email_blanc', 'email_blanc', 'email_blanc', 'peinture_noire']
CHAMP = ['email_bleu', 'encre_rouge', 'email_bleu', 'email_bleu', 'encre_rouge', 'email_bleu']
with pris(pd):
    for k in range(6):
        # plaque émaillée : tôle bombée aux quatre œillets
        plat('Email', k, [(-23, -49), (23, -49), (23, 49), (-23, 49)], 0.2, 1.6, FOND[k], 184)
        for u, z in ((-19.5, 228.5), (19.5, 139.5)):
            if True:
                M, n = fm(k, u, z, 1.0)
                boulon(M.translation, n, 1.1, 'fer_noir' if (k, u > 0, z > 200) != (2, True, True) else 'laiton')
        # champ de l'image
        peint('Champ', k, rect(38, 38), 1.05, CHAMP[k], 205)
        z, d = 205, 1.45
        def F(pts, mat='email_blanc', dd=0.0, trous=()):
            if not trous: peint('Image', k, pts, d-.2+dd, mat, z); return
            t, m = trous[0], len(pts)                  # couronne : une facette par côté
            V = [fm(k, x, z+y, d-.2+dd)[0].translation for x, y in list(pts)+list(t)]
            maillage('Image', V, [(i, (i+1) % m, m+(i+1) % m, m+i) for i in range(m)], mat, lisse=10)
        if k == 0:     # tringle à jetons : une douille reste vide
            F(trait(-17, 4, 17, 4, 1.6), 'laiton', .15)
            for i in range(5):
                x = -13+6.5*i
                if i != 3: F(rond(3.0, x, -2, 7)); F(trait(x, 1, x, 4, 1.0))
                else: F(rond(3.6, x, -2, 8), 'signal_rouge', 0, [rond(2.3, x, -2, 8)])
        elif k == 1:   # ligne de trous interrompue
            for i in range(6):
                x = -15+6*i
                if i != 4: F(rond(2.3, x, 2, 6), 'email_blanc')
                else: F(trait(x-2.6, -2.6, x+2.6, 6.6, 1.3), 'signal_rouge'); F(trait(x-2.6, 6.6, x+2.6, -2.6, 1.3), 'signal_rouge', .1)
            F(rect(34, 1.2, 0, -9), 'laiton')
        elif k == 2:   # marteau, tuyau, trois traits
            F(rect(34, 5, 0, -11)); F(trait(-12, 12, 3, -4, 2.2), 'laiton'); F(trait(-1, -9, 9, 0, 6.5), 'encre', .15)
            for i in range(3): F(trait(8+3.4*i, -6+2.0*i, 11+3.8*i, 3+4.0*i, 1.4), 'signal_rouge')
        elif k == 3:   # neuf dos, le neuvième en rouge
            for i in range(9):
                x = -13+6.5*(i % 5)+(3.2 if i >= 5 else 0); y = 6 if i < 5 else -9
                F([(x-2.6, y-5), (x+2.6, y-5), (x+2.9, y+2), (x+1.4, y+4.5), (x-1.4, y+4.5), (x-2.9, y+2)], 'signal_rouge' if i == 8 else 'encre')
        elif k == 4:   # clé carrée dans son étui fermé
            F(rect(30, 15), 'email_blanc', 0, [rect(26, 11)]); F(rond(5.2, -6, 0, 12), 'encre', .1, [rond(2.6, -6, 0, 12)]); F(rect(15, 2.6, 5, 0), 'encre', .1)
            F(rect(2.2, 4, 10, -2.6), 'encre', .15); F(rect(3, 17, 12, 0), 'laiton', .3)
        else:          # silhouette ambre dans la coupe d'un miroir
            F(rond(16, 0, 0, 12), 'laiton', 0, [rond(13.6, 0, 0, 12)])
            F([(-5, -12), (-2, -12), (0, -5), (2, -12), (5, -12), (4, 2), (7, -3), (8.5, -1), (4, 7), (-4, 7), (-8.5, -1), (-7, -3), (-4, 2)], 'braise', .1)
            F(rond(3.3, 0, 10.4, 7), 'braise', .1)
        M, n = fm(k, 0, 162, 1.2)
        panneau(AVIS[k], M.translation, n, 42.0, parent=pd)
    # --- listes des quarante jours : une réglette par éteint
    rg = np.random.default_rng(417)
    for k in range(6):
        plat('Ardoise', k, rect(46, 44), -2.6, 1.4, 'peinture_noire', 104)
        for u in (-23.5, 23.5): peint('Rive', k, rect(2.2, 45), -1.1, 'laiton_mat', 104, u)
        for i in range(6):
            z = 121-6.6*i; du = float(rg.uniform(-.8, .8))
            if (k, i) in ((0, 3), (3, 1)): continue      # réglette retirée : quelqu'un a payé
            peint('Reglette', k, rect(42, 5.4), -1.6, 'email_blanc' if (k+i) % 7 else 'peinture_creme', z, du)
            encre(k, du-7, z, float(rg.uniform(13, 19)), 2.6)
            encre(k, du+13, z, float(rg.uniform(5, 9)), 1.2)
    peint('Raye', 1, trait(-18, 1.6, 17, -1.0, .8), -1.35, 'encre_rouge', 107.8)
    # plaque « rayure » vissée sur la liste (SOC-LOI-AFF-20)
    plat('Plaque_rayure', 2, rect(33, 17), -1.0, 1.8, 'fonte', 112)
    for u in (-14.5, 14.5): M, n = fm(2, u, 112, -.1); boulon(M.translation, n, 1.0, 'acier')
    M, n = fm(2, 0, 112, 0.0); panneau('aff_rayure', M.translation, n, 26.0, parent=pd)
    # usure : émail en coquille aux œillets, coulures sous les vis, pièce rapportée
    def eclat(k, u, z, r, ph, d=1.12, mat='tole_rouillee'):
        peint('Eclat', k, [(r*(1+.45*si(ph+i*2.3))*co(2*pi*i/7), r*(.8+.35*si(ph+i*3.7))*si(2*pi*i/7)) for i in range(7)], d, mat, z, u)
    for k, u, z, r in ((0, -19.5, 228.5, 2.6), (0, 19.5, 139.5, 2.1), (1, 19.5, 228.5, 1.9), (3, -19.5, 139.5, 3.0), (5, -19.5, 228.5, 2.3), (4, 22.0, 141, 2.0)):
        eclat(k, u, z, r, k+u)
        peint('Coulure', k, [(-.9, 0), (.9, 0), (.35, -5), (.1, -11-r*2), (-.4, -6)], 1.1, 'tole_rouillee', z-1.2, u+.2)
    plat('Rapiece', 3, [(-9, -5), (8, -6), (9.5, 5), (-8, 6)], 1.45, 1.0, 'tole', 143, 9)
    for u, z in ((2.5, 140), (15.5, 145.5)): M, n = fm(3, u, z, 2.1); boulon(M.translation, n, .9, 'bronze')

# ---------------------------------------------------------------- coupole, lanterne, lampes
anneau('Ceinture_coupole', 40, 62, 248, 254, 'fonte', 12)
anneau('Larmier', 56, 65, 251.5, 255, 'zinc', 12)
for i in range(3):                       # bras de coupole au moyeu du mât
    a = i*2*pi/3+pi/6; tige('Croisillon', (0, 0, 251), pol(42, a, 251), 1.8, 'fer_noir', 4)
def dome(a, k):
    return np.zeros(1)
tour('Coupole', [(61, 254), (58.5, 263), (50, 275), (37, 284), (22, 290), (13, 291.5), (0, 291.5)], repere((0, 0, 0), UZ), 'cuivre', 12)
prof = [(61.3, 254.5), (58.8, 263.3), (50.3, 275.4), (37.2, 284.5), (22, 290.6), (13, 292)]
for i in range(8):
    a = i*pi/4+pi/8
    n_ = V3((-si(a), co(a), 0))*1.4; V = [pol(r+.6, a, z+.5)+n_*w for r, z in prof for w in (-1, 1)]
    maillage('Cote', V, [(2*j, 2*j+1, 2*j+3, 2*j+2) for j in range(len(prof)-1)], 'laiton_mat')
    if i % 4 == 1: boulon(pol(63.5, a, 255), UZ, 1.1, 'bronze')
# tôle de zinc rapportée sur le cuivre, de travers
Vd = [pol(r+.5, a, z+.4) for r, z, a in ((58.6, 263.5, -1.95), (58.6, 263.5, -1.52), (50.4, 275.6, -1.57), (50.4, 275.6, -1.93))]
maillage('Piece_zinc', Vd, [(0, 1, 2, 3)], 'zinc')
for q in Vd[:1]: boulon(q, (q.x, q.y, 40), .8, 'acier')
# lanterne de faîte
anneau('Embase_lanterne', 1.2, 17, 290.5, 294, 'laiton', 8)
for i in range(4):
    a = i*pi/2; tige('Montant_lanterne', pol(13, a, 293), pol(13, a, 309), 1.1, 'laiton', 4)
tour('Verre', [(12, 294), (12, 308)], repere((0, 0, 0), UZ), 'verre_ambre', 6)
tour('Toit_lanterne', [(0, 307.5), (17, 307.5), (17, 309), (6, 315), (2.2, 316), (2.2, 318), (3.2, 319), (0, 320)], repere((0, 0, 0), UZ), 'cuivre', 8)
tour('Ampoule', [(1.6, 293), (1.6, 297), (3.6, 301), (2.6, 305), (0, 306)], repere((0, 0, 0), UZ), 'lampe', 6)
lampe((0, 0, 302), 130.0, portee=11.0)
# réflecteurs sous le larmier : éclairent les avis de face et de côté
for a in (-pi/2,):
    tige('Potence', pol(50, a, 252), pol(62, a, 246), .9, 'laiton_mat', 4)
    tour('Abat', [(1.6, 3), (5.2, -3), (4.6, -3), (1.2, 2)], repere(pol(62, a, 245), pol(-.5, a, .86)), 'peinture_verte', 10)
    tour('Ampoule', [(0, -3.4), (2.0, -2), (1.4, 1), (0, 1.5)], repere(pol(62, a, 245), UZ), 'lampe', 8)
    lampe(pol(61, a, 242), 45.0, portee=5.0, d=pol(-.5, a, -1), angle=110.0)

# ---------------------------------------------------------------- détails du pied
plaque_id((0, -64.9, 2.4), -UY, [('4-0031', 2.6)], 16, 4.4)
boite('Trappe_graissage', (0, 0, 0), (9, 1.6, 8), 'laiton_mat', .3, base3(pol(52.4, 11*pi/6, 46), pol(1, 11*pi/6+pi/2, 0), UZ))
# clé carrée pendue à sa chaînette sur la jambe gauche (usée, polie à la poignée)
h = pol(54, 7*pi/6, 52)
tige('Crochet', pol(50, 7*pi/6, 52), h, .6, 'fer_noir')
tige('Lien', h, h+V3((-.6, -.4, -10)), .4, 'fer_noir', 4)
e = h+V3((-.6, -.4, -10))
tige('Cle_tige', e, e+V3((0, 0, -14)), .7, 'acier'); tige('Cle_poignee', e+V3((-3.5, 0, 0)), e+V3((3.5, 0, 0)), .9, 'acier_poli')
boite('Cle_carre', e+V3((0, 0, -14)), (2.2, 2.2, 3), 'acier', .3)
# traînée d'huile du doigt et chiure de limaille devant la came
for x, y, r in ((5, -54, 5.5), (-7, -50, 3.0)):
    tour('Huile', [(r, 9.9), (r*.7, 10.15), (0, 10.2)], repere((x, y, 0), UZ), 'bitume', 6)

# ---------------------------------------------------------------- mouvement : six faces par tour, quatre secondes d'arrêt chacune
def pose(t):
    u = 6*t; k = math.floor(u+1e-9); f = u-k; dphi = 2*pi*u
    tourner(pr, z=-math.degrees(dphi)); rot = 2*dphi
    tourner(pp, z=math.degrees(rot))
    q, c = manivelle(rot)
    placer(pc, 0, c.y-c0.y, 0)
    a0 = math.atan2(c0.y-q0.y, c0.x-q0.x); a1 = math.atan2(c.y-q.y, c.x-q.x)
    placer(pb, q.x-q0.x, q.y-q0.y, 0, rz=math.degrees(a1-a0))
    if f < 1/3: s = 0.0
    elif f > 2/3: s = 60.0
    else:
        p = math.radians(360*f-180); s = math.degrees(math.atan2(.5*si(p), 1-.5*co(p)))+30
    tourner(pd, z=60*k+s)
cycle('repos', 36.0, pose)

boite_col((0, 0, 40), (100, 100, 80)); boite_col((0, 0, 165), (98, 98, 180))
ancre('interaction', (0, -48, 140), (0, -1, 0), action='lire_avis')
ancre('interaction', pol(56, 7*pi/6, 40), pol(1, 7*pi/6, 0), action='remonter')
ancre('file', (0, -120, 0), (0, 1, 0), rang=0)
from collections import Counter
_dg=bpy.context.evaluated_depsgraph_get(); _c=Counter(); _n=Counter()
for o in bpy.context.scene.objects:
    if o.type in ('MESH','CURVE','FONT') and not o.get('col'):
        m=o.evaluated_get(_dg).to_mesh(); _c[o.name.split('.')[0]]+=sum(len(p.vertices)-2 for p in m.polygons); _n[o.name.split('.')[0]]+=1
open('/tmp/claude-0/s/438679989165/scratchpad/tri.txt','w').write('\n'.join(f'{k} {v} {_n[k]}' for k,v in _c.most_common(45))+f'\nTOTAL {sum(_c.values())}')
exporter(dict(titre="Kiosque d'avis", resume="Colonne tournante de six avis émaillés et de listes d'éteints, menée au pied par un doigt et une croix à six fentes.",
              fiche='docs/societe/lois-et-propagande/affiches-emaillees-et-slogans.md'), taille=(130, 130, 320),
         tolerer=('Champ', 'Image', 'Reglette', 'Encre', 'Rive', 'Eclat', 'Coulure', 'Raye', 'Cote'))   # peints ou émaillés à 0,5 mm du support
