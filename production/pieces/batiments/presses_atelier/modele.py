"""Atelier à Bras des Presses (VIL-STRATE-PRE), 24 x 16 x 21,6 m, sur le plancher des Presses.
Masses : tour des volants à l'ouest (machine à vapeur au rez, arbre d'angle, volant maître de 5,4 m et potence sur le toit), trois planchers ouverts au centre (poutres en encorbellement
où l'on visse les Bras de poutre, chambre vitrée en saillie, sheds), annexe à pignon à l'est derrière une cour à escaliers, haute cheminée.
Énergie : Veine montante (à l'angle de la tour) -> détendeur -> machine à volant -> courroies -> arbres de renvoi -> volants des presses -> pignon, grande roue,
excentrique -> coulisseau. Rejet : colonne d'échappement sur le mur ouest, condenseur au dos, cheminée pour la forge de trempe. Eau : gouttières et descentes."""
import sys, os, math; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from archi import *; from machines import *; from machines import _jante, _palier, _roue_dentee, _rayons
from export import exporter
import meca, archi
demarrer('presses_atelier', 'batiment')
PI = math.pi; R1 = Matrix.Rotation; T1 = lambda x=0., y=0., z=0.: Matrix.Translation((x, y, z))
_n = [0]
def compte(nom):
    if not os.environ.get('COMPTE'): return
    dg = bpy.context.evaluated_depsgraph_get(); t = sum(sum(len(p.vertices)-2 for p in o.evaluated_get(dg).to_mesh().polygons) for o in bpy.context.scene.objects if o.type in ('MESH', 'CURVE', 'FONT') and o.get('col') != 2)
    print(f'{nom:24s} {t-_n[0]:6d}  total {t}'); _n[0] = t

BR = ('brique', .55); INT = ('brique', .85)
TG, TD = -1200., -680.                     # tour
CG, CD = -680., 520.                       # planchers ouverts
AG, AD = 520., 1200.                       # annexe et cour
P = 1540.; F1, F2, F3, TOIT = 415., 830., 1230., 1600.
AV = pan((0, 0, 0))
rg = np.random.default_rng(185)

def rail_bras(x, y0, z, long_=170., nom_=True):
    """poutre en encorbellement de y = y0 vers la rue : profilé en I, rail dessous, butoir, tirant. Le Bras de poutre s'y visse (ancre)."""
    L = Lot('Poutre_bras'); y1 = y0-long_
    L.boite(x-9, x+9, y1, y0+40, z, z+3, 'fer_noir'); L.boite(x-1.4, x+1.4, y1, y0+40, z+3, z+25, 'fer_noir'); L.boite(x-9, x+9, y1, y0+40, z+25, z+28, 'fer_noir')
    L.boite(x-4, x+4, y1+6, y0+10, z-7, z+1, 'acier_poli'); L.boite(x-8, x+8, y1, y1+7, z-16, z+1, 'peinture_rouge')
    for q in np.arange(y1+16, y0, 34): L.rivets([(x-9.2, q, z+1.5), (x+9.2, q, z+1.5)], (1, 0, 0), 1.6, 'laiton_mat', True)
    for q in (y0+8, y0+34): L.boite(x-10, x+10, q-4, q+4, z+26, z+48, 'fer_noir'); L.rivets([(x+u, q-3.8, z+36) for u in (-6, 6)], (0, -1, 0), 1.8, 'acier', True)
    L.fin()

# ================================================================ 1. MASSES : tour
def tour_volants():
    AVT = pan((-940, 0, 0))
    b_m = baie(0, 0, 430, 390, 'arc', 70, True); b_o = baie(-90, 880, 190, 250, 'cintre'); b_h = baie(120, 1420, 120, 150, 'cintre')
    mur(AVT, 520, 1650, [b_m, b_o, b_h], BR, 36, INT, chants='g')
    fenetre(AVT, b_o, (4, 6), allumee=.9, graine=3); fenetre(AVT, b_h, (2, 3), allumee=.7, graine=4)
    for z, s in ((390, 'pierre'), (860, 'pierre'), (1390, 'pierre')): bandeau(AVT, 520, z, s, 'larmier', (), 'g')
    for x in (-235, 235): pilastre(AVT, x, 0, 1586, 46, 16, BR, 'pierre')
    corniche(AVT, 520, 1586, 40, 74, 'brique', 'g', pas=104)
    soubassement(AVT, 520, 80, 8, 'pierre', [b_m], onglets='g')
    # flanc ouest (venelle) et flanc est, nord
    OU = pan((TG, 380, 0), (-1, 0, 0)); bw = [baie(x, z, 110, h, 'arc') for x, z, h in ((-200, 130, 190), (40, 130, 190), (-120, 540, 210), (150, 560, 170), (-60, 1010, 250), (190, 1280, 160), (-210, 1290, 170))]
    mur(OU, 760, 1650, bw, BR, 36, INT, chants='h')
    for i, b in enumerate(bw):
        if i == 3: fenetre_muree(OU, b, graine=2)
        else: fenetre(OU, b, (3, 4), allumee=.55, graine=20+i, usure=.2)
    corniche(OU, 760, 1586, 36, 74, 'brique', 'gd', pas=110); bandeau(OU, 760, 400, 'pierre', 'dents', bw, 'gd'); bandeau(OU, 760, 900, 'pierre', 'larmier', bw, 'gd')
    soubassement(OU, 760, 80, 8, 'pierre', onglets='g')
    ES = pan((TD, 380, 0), (1, 0, 0)); bp = [baie(150, 0, 190, 300, 'arc', 40, True), baie(-60, F1+40, 120, 210, 'arc'), baie(170, F2+40, 120, 230, 'arc'), baie(-160, 1290, 100, 200, 'cintre')]
    mur(ES, 760, 1650, bp, BR, 36, INT, chants='h')
    for i, b in enumerate(bp[1:]): fenetre(ES, b, (3, 4), allumee=.8, graine=40+i)
    NO = pan((-940, 760, 0), (0, 1, 0)); bn = [baie(0, 1180, 140, 230, 'cintre'), baie(-130, 960, 90, 130, 'arc')]
    mur(NO, 520, 1650, bn, BR, 36, None, chants='h'); [fenetre(NO, b, (3, 4), allumee=.5, graine=60+i) for i, b in enumerate(bn)]
    for M_ in (ES, NO): corniche(M_, 760 if M_ is ES else 520, 1586, 36, 74, 'brique', 'gd', pas=110)
    for z in (F1, F2): plancher(TG+36, TD-36, 36, 724, z, pas=(150, 180), graine=int(z))
    terrasse(TG, TD, 0, 760, 1650, 50, col=True)
tour_volants(); compte('tour')

# ================================================================ 2. planchers ouverts du centre
def sheds_atelier(x0, x1, y0, y1, z, n, h):
    """toiture en dents de scie : verrière vers la rue légèrement couchée, pan de zinc derrière, joues de brique"""
    p = (y1-y0)/n; inc = p*.16; g = np.random.default_rng(51); xs = np.linspace(x0, x1, 9)
    L = Lot('Sheds')
    for i in range(n):
        y = y0+i*p; L.boite(x0, x1, y-8, y+10, z-2, z+24, 'brique')
        for a, b in zip(xs, xs[1:]):
            for k in range(2):
                u0, u1 = k/2, (k+1)/2; Q = lambda x, u, e=0: (x, y+inc*u+e, z+24+(h-24)*u)
                L.add('tole_rouillee' if g.random() < .07 else 'vitre_sale', [Q(a, u0), Q(b, u0), Q(b, u1), Q(a, u1)], [(0, 1, 2, 3)])
                if g.random() < .72: L.add(('lueur', float(g.uniform(.08, .2))), [Q(a, u0, 6), Q(b, u0, 6), Q(b, u1, 6), Q(a, u1, 6)], [(0, 1, 2, 3)])
        for x in xs: L.barreau((x, y+1, z+22), (x, y+inc+1, z+h), 5, 9, 'fer_noir', UY)
        L.barreau((x0, y+inc*.5, z+24+(h-24)*.5), (x1, y+inc*.5, z+24+(h-24)*.5), 4, 6, 'fer_noir', UZ)
        L.boite(x0-6, x1+6, y+inc-10, y+inc+6, z+h-4, z+h+8, 'zinc')
        V = [(x0-4, y+inc, z+h+6), (x1+4, y+inc, z+h+6), (x1+4, y+p, z+24), (x0-4, y+p, z+24)]; L.add('zinc', V, [(0, 1, 2, 3)]); L.add('tole', [(a, b, c-3) for a, b, c in V], [(3, 2, 1, 0)])
        for x in np.linspace(x0+60, x1-60, 9): L.barreau((x, y+inc, z+h+8), (x, y+p-8, z+27), 3, 3, 'zinc')
        for x, f in ((x0, (0, 1, 2, 3)), (x1, (3, 2, 1, 0))): L.add('brique', [(x, y, z), (x, y+inc, z+h+4), (x, y+p, z+24), (x, y+p, z)], [f, f[::-1]])
    L.fin()
def centre():
    XS = (-680, -290, 110, 520)
    for x in XS:
        xx = x+12 if x == -680 else x-12 if x == 520 else x
        for y, z0, z1 in ((40, 0, F1-14), (250, F1, F2-14), (40, F2, F3-30), (640, 0, F1-14), (640, F1, F2-14), (640, F2, F3-14)):
            if y == 40 and z0 == F2: continue
            colonne((xx, y, z0), z1-z0, 11 if z0 == 0 else 9.5, 'fonte', 2, 45, z0 == 0 and y < 100, True, 6 if y > 100 else 7)
    # poutres en I : longitudinales aux rives, transversales au-dessus des colonnes
    for z, y0 in ((F1, 0), (F2, 210), (F3, -44)):
        for x in XS:
            xx = x+12 if x == -680 else x-12 if x == 520 else x
            poutre_i((xx, y0, z-40), (xx, 1300, z-40), 28, 14, 'fer_noir', 180)
        for y in (y0+8, 640, 1262): poutre_i((CG, y, z-16), (CD, y, z-16), 14, 12, 'fer_noir', 200)
    # planchers : trémie pour la grande courroie au fond
    plancher(CG, CD, 0, 1300, F1, pas=(150, 220), trou=(-640, -560, 900, 1080), graine=1)
    plancher(CG, CD, 210, 1300, F2, pas=(150, 220), trou=(-640, -560, 900, 1080), graine=2)
    garde_corps([(CG+24, 6, F1), (CD-6, 6, F1)], 108, 260, genre='tube')
    garde_corps([(CG+24, 216, F2), (CD-6, 216, F2)], 108, 300, genre='tube')
    garde_corps([(CD-6, 200, F1), (CD-6, 1290, F1)], 108, 360)
    garde_corps([(CD-6, 330, F2), (CD-6, 1290, F2)], 108, 360)
    # poutres à Bras : deux au rez (sous F1), deux sous F2, la grande au-dessus de la cour de façade
    for x, y, z in ((-470, 0, F1-44), (330, 0, F1-44), (-150, 210, F2-44), (300, 210, F2-44)): rail_bras(x, y, z, 72 if y == 0 else 150)
    # chambre vitrée en encorbellement (sous les sheds)
    CH = pan((-80, -62, 0)); vit = [baie(x, F3+68, w, 250, 'droit', verre='verre') for x, w in ((-440, 260), (-130, 290), (225, 300), (492, 150))]
    mur_tole(CH, 1200, TOIT-F3, vit, z=F3, pas=190, mat='tole', usure=.45, graine=9, detail=0)
    for i, b in enumerate(vit): verriere(CH, b, (38, 46), graine=80+i, allumee=.85, usure=.22, forts=2)
    for x in (-620, -365, -145, 75, 330, 508): console(AV, x, F3-23, 66)
    L = Lot('Rive_chambre'); L.boite(CG-2, CD+2, -70, -34, F3-24, F3+4, 'fer_noir'); L.rivets([(x, -69.8, F3-10) for x in np.arange(CG+20, CD-20, 34)], (0, -1, 0), 1.8, 'laiton_mat', True); L.boite(CG, CD, -40, 1300, F3-4, F3, 'tole', ); L.col(CG, CD, -62, 1300, F3, TOIT); L.fin()
    # flancs de la chambre
    for x, d in ((CG+2, -1), (CD-2, 1)):
        M_ = pan((x, 620, 0), (d, 0, 0)); bc = [baie(u, F3+96, w, 180, 'droit', verre='verre') for u, w in (((-520, 110), (-150, 200), (380, 130)) if d < 0 else ((-300, 210), (100, 90), (470, 130)))]
        mur_tole(M_, 1340, TOIT-F3, bc, z=F3, pas=240, mat='tole_rouillee' if d > 0 else 'tole', usure=.5, graine=4+d, detail=0)
        for i, b in enumerate(bc): verriere(M_, b, (44, 50), graine=90+i+d, allumee=.8, usure=.3, forts=1)
    # fond des ateliers : brique, fenêtres allumées, fonds de machines
    FD = pan((-80, 1300, 0)); bf = [baie(x, z, w, h, g) for x, z, w, h, g in ((-460, 90, 160, 230, 'arc'), (-190, 90, 160, 230, 'arc'), (120, 60, 240, 290, 'cintre'), (420, 90, 130, 220, 'arc'), (-380, F1+70, 210, 290, 'arc'), (0, F1+70, 210, 290, 'arc'), (370, F1+70, 210, 290, 'arc'), (-430, F2+50, 250, 310, 'arc'), (-145, F2+50, 250, 310, 'arc'), (140, F2+50, 250, 310, 'arc'), (425, F2+50, 250, 310, 'arc'))]
    mur(FD, 1200, F3, bf, BR, 30, chants='', col=False)
    for i, b in enumerate(bf): fenetre(FD, b, (3, 3) if b['z'] > F1 else (2, 2), allumee=1. if b['z'] > F1 else .75, graine=100+i, usure=.08)
    boite_col((-80, 1315, F3/2), (1200, 30, F3))
    # toit : terrasse et sheds
    terrasse(CG, CD, -62, 420, TOIT, 40, sauf='ar')
    sheds_atelier(CG, CD, 420, P, TOIT-4, 3, 190)
centre(); compte('planchers')

# ================================================================ 3. fond (service), annexe, aile ouest
def fond():
    RE = pan((-80, P, 0), (0, 1, 0))
    r = motif_facade(RE, 1200, 4, 'FTFHF', 'fonderie', 11, hn=385, rdc=430, onglets='', tuyaux=False, arbre=False, allumee=.45, detail=0)
    print('nus arrière', r['nus'])
    mur(pan((CD, 1420, 0), (1, 0, 0)), 240, TOIT, [baie(0, 1150, 100, 210, 'arc')], BR, 30, chants='', col=True); fenetre(pan((CD, 1420, 0), (1, 0, 0)), baie(0, 1150, 100, 210, 'arc'), graine=7, allumee=.6)
    mur(pan((CG, 1420, 0), (-1, 0, 0)), 240, TOIT, [], BR, 30, chants='', col=True)
    terrasse(CG, CD, 1300, P, TOIT-4, 40, sauf='av')
fond(); compte('fond')

def annexe():
    H = 760.
    D = halle(pan((0, 600, 0)), 860, 680, P-600, H, 210, 'pignon', 0., 'da', True, 40, 'presses', True, .6, 5, 0)
    PG = pan((860, 600, 0)); bp = [baie_porte(-190, 'P4', imposte=60), baie(130, 110, 250, 250, 'arc', 40), baie(-170, F1+60, 130, 220, 'cintre'), baie(90, F1+60, 130, 220, 'cintre'), baie(270, F1+60, 80, 220, 'cintre')]
    mur(PG, 680, H, bp, BR, 36, INT, chants='gd')
    porte(PG, bp[0], 'fermee', 'peinture_verte', matricule='PA-7', graine=4, detail=1)
    for i, b in enumerate(bp[1:]): fenetre(PG, b, (3, 4), allumee=.7, graine=120+i)
    soubassement(PG, 680, 90, 8, 'pierre', bp, onglets='gd'); bandeau(PG, 680, F1, 'pierre', 'dents', bp, 'gd')
    for x in (-322, -40, 322): pilastre(PG, x, 0, H-20, 40, 14, BR)
    mur(pan((CD, 1100, 0), (-1, 0, 0)), 1000, H, [], BR, 30, chants='', col=True)
annexe(); compte('annexe')

def aile_ouest():
    OU = pan((TG, 1150, 0), (-1, 0, 0)); bw = [baie(x, 120, 180, 420, 'cintre') for x in (-270, 30, 290)]+[baie(-270, 620, 120, 170, 'arc'), baie(290, 620, 120, 170, 'arc')]
    mur(OU, 780, 900, bw, BR, 36, chants='d'); [verriere(OU, b, graine=130+i, allumee=.7) if b['h'] > 300 else fenetre(OU, b, allumee=.6, graine=140+i) for i, b in enumerate(bw)]
    for x in (-370, -120, 170, 370): pilastre(OU, x, 0, 836, 40, 16, BR, 'pierre')
    corniche(OU, 780, 836, 32, 64, 'brique', 'g', pas=130); soubassement(OU, 780, 90, 8, 'pierre', onglets='g')
    NO = pan((-940, P, 0), (0, 1, 0)); bn = [baie(-110, 130, 170, 390, 'cintre'), baie(130, 130, 170, 390, 'cintre'), baie(0, 610, 110, 170, 'arc')]
    mur(NO, 520, 900, bn, BR, 36, chants='h'); [fenetre(NO, b, (3, 3), allumee=.55, graine=150+i) for i, b in enumerate(bn)]
    corniche(NO, 520, 836, 32, 64, 'brique', 'g', pas=110); soubassement(NO, 520, 90, 8, 'pierre', onglets='g')
    mur(pan((TD, 1150, 0), (1, 0, 0)), 780, 900, [], BR, 30, chants='', col=True)
    K = Lot('Sol_aile'); K.boite(TG+20, TD-20, 760, P-20, -2, 2, 'plaque_sol'); K.fin()
    verriere_halle(TG+14, TD-14, 790, P-30, 892, 160, 140, graine=8, detail=0)
aile_ouest(); compte('aile ouest')

# ================================================================ 4. machines
def presse(nom, x, y, z, s=1., v=.5, ph=0., plaque_=True, col=True, grave=True):
    """presse à col de cygne vue de face : bâti à deux montants, volant à l'arrière, pignon de 14 dents sur la grande roue de 40 (excentrique), bielle et coulisseau."""
    M = T1(x, y, z); L = Lot('Bati_presse', M); w = 62*s; hc = 190*s
    L.boite(-w-14, w+14, -34, 46, 0, 12*s, 'fonte')
    for u in (-w, w):
        L.boite(u-10*s, u+10*s, -16, 36, 12*s, hc+36*s, 'peinture_verte', '-z'); L.prisme([(0, 0), (30, 0), (0, 62*s)], 8, 'peinture_verte', base3((u-4, -16, 12*s), (0, -1, 0), (-1, 0, 0)), True)
        L.rivets([(u+a, -16.3, q) for q in np.arange(30*s, hc, 34*s) for a in (-6*s, 6*s)], (0, -1, 0), 1.3, 'acier', True)
    L.boite(-w-12*s, w+12*s, -20, 40, hc+4*s, hc+40*s, 'peinture_verte'); L.boite(-w-12.6*s, w+12.6*s, -20.6, -19, hc+9*s, hc+15*s, 'peinture_rouge', '+y'); L.boite(-w-4*s, w+4*s, -17, 36, hc+40*s, hc+50*s, 'fer_noir', '-z')
    L.boite(-w+10*s, w-10*s, -24, 20, 74*s, 90*s, 'acier'); L.boite(-w+14*s, w-14*s, -28, 22, 70*s, 74*s, 'fer_noir', '+z'); L.boite(-18*s, 18*s, -12, 8, 90*s, 96*s, 'acier_poli', '-z')
    for u in (-w+16*s, w-16*s): L.boite(u-3, u+3, -26, -20, 92*s, hc+6*s, 'acier_poli', '-z+z')
    L.boite(w+8*s, w+22*s, -26, -10, 96*s, 122*s, 'fonte'); L.rev([(2, 0), (2, 40*s)], (w+16*s, -30, 118*s), (0, -.4, 1), 'acier', 6); L.rev([(4.4, -5), (4.4, 5)], (w+16*s, -30-14.6*s, 154.5*s), UX, 'laiton', 8)
    L.fin()
    # transmission : grande roue (40 dents, module 2) sur l'arbre excentrique, pignon de 14 à 40 degrés, volant sur l'arbre du pignon
    zc = hc+22*s; m = 2.0; yr = -30.; ang = math.radians(42)
    _roue_dentee(nom+'_roue', M, (0, yr, zc), (0, -1, 0), m, 40, 7., 'bronze', v, 0., UX, bras=5)
    A = base3((0, yr, zc), UX, -UY); B, ph2 = meca.engrener(A, m, 40, 14, ang, 0.)
    pp = B.translation; vp = -v*40/14
    _roue_dentee(nom+'_pignon', M, (pp.x, yr, pp.z), (0, -1, 0), m, 14, 8., 'acier', vp, ph2, UX)
    Q = Lot('Arbre_presse', M); Q.cyl((pp.x, yr-4, pp.z), (pp.x, 66, pp.z), 3.4, 'acier_poli', 8); _palier(Q, (pp.x, -12, pp.z), UY, 3.4, 0); _palier(Q, (pp.x, 44, pp.z), UY, 3.4, 0); Q.boite(pp.x-7, pp.x+7, -18, -6, hc+40*s, pp.z, 'fonte'); Q.boite(pp.x-7, pp.x+7, 38, 50, hc+40*s, pp.z, 'fonte'); Q.cyl((0, yr-3, zc), (0, 24, zc), 3.6, 'acier_poli', 8); Q.fin()
    F = Lot('Volant_presse', M); o = (pp.x, 66, pp.z); rv = 58*s
    _jante(F, o, (0, 1, 0), rv, 14, 9*s+2, 'peinture_rouge', 20); F.rev([(rv-9*s-2, -2), (rv-9*s, 0), (rv-9*s-2, 2)], o, (0, 1, 0), 'laiton_mat', 20, False); _rayons(F, o, (0, 1, 0), 4, rv-9*s, 6, 6*s, 4, 'fonte'); F.rev([(7, -10), (8, -8), (8, 8), (7, 10)], o, (0, 1, 0), 'laiton', 12)
    anime(F.fin(), M, o, (0, 1, 0), 'tourne', vp if False else -vp, nom=nom+'_volant')
    C = Lot('Manivelle', M); C.rev([(13*s, -3), (14*s, -2), (14*s, 3), (13*s, 4)], (0, yr+9, zc), UY, 'acier', 14); C.rev([(3.4, -2), (3.4, 9)], (8*s, yr+6, zc), (0, -1, 0), 'laiton', 8)
    anime(C.fin(), M, (0, yr, zc), (0, -1, 0), 'tourne', v, nom=nom+'_manivelle')
    S = Lot('Coulisseau', M); S.boite(-w+18*s, w-18*s, -24, -12, 112*s, 138*s, 'acier'); S.boite(-10*s, 10*s, -24, -14, 100*s, 112*s, 'acier_poli', '+z'); S.barreau((0, -20, 136*s), (0, -20, zc-10*s), 7*s, 6, 'acier'); S.rev([(6, -5), (6, 5)], (0, -20, zc-8*s), UY, 'bronze', 10)
    anime(S.fin(), M, (0, -20, 125*s), (0, 0, 1), 'glisse', v, 8*s, .25, nom=nom+'_coulisseau')
    if plaque_:
        G = Lot('Plaque_cadence', M); G.boite(-42*s-6, 42*s+6, -36, -31, 46*s, 68*s, 'email_blanc'); G.boite(-42*s-8, 42*s+8, -33, -30, 44*s, 70*s, 'fer_noir', '-y'); G.rivets([(a*(42*s+3), -36.2, b) for a in (-1, 1) for b in (49*s, 65*s)], (0, -1, 0), 1.1, 'laiton', True); [G.barreau((a*(42*s+2), -32, 57*s), (a*w, -12, 57*s), 6, 4, 'fer_noir') for a in (-1, 1)]; G.fin()
        if grave:
            texte('155 À 185 COUPS', M@base3((0, -36.01, 61*s), UX, (0, -1, 0)), 10*s, 'encre')
            texte('INTERDIT', M@base3((0, -36.01, 51*s), UX, (0, -1, 0)), 10*s, 'encre_rouge')
        else: K2 = Lot('Traits', M); K2.boite(-34*s, 34*s, -36.6, -36, 60*s, 63*s, 'encre', '+y'); K2.boite(-18*s, 18*s, -36.6, -36, 50*s, 54*s, 'encre_rouge', '+y'); K2.fin()
    if col: boite_col((x, y+6, z+(hc+60*s)/2), (2*w+40, 90, hc+60*s))
    ancre('poste', (x-4, y-85, z), (0, 1, 0), metier='presseur'); ancre('interaction', (x, y-30, z+100*s), (0, -1, 0), action='examiner_presse')
    vapeur((x+w*.5, y-6, z+hc+56*s), (0, -.3, 1), .25, .12, .5, 'etincelles', v)
    return V3((x+pp.x, y+66, z+pp.z)), -vp

# rez-de-chaussée : grande presse et deux petites
presses = []
presses.append(presse('P1', -440, 330, 2, 1.22, .42))
presses.append(presse('P2', -100, 560, 2, .95, .55, grave=False))
presses.append(presse('P3', 300, 420, 2, 1.05, .46, grave=False))
presses.append(presse('P4', -250, 380, F1, .85, .60, grave=False))
presses.append(presse('P5', 280, 640, F1, .85, .52, grave=False))
presses.append(presse('P6', -60, 420, F2, .8, .58, grave=False))
compte('presses')

# arbres de renvoi sous chaque plancher (axe Y, visibles de face) et courroies vers les volants des presses
def renvoi(z, xs, presses_, tours=.9, nom='renvoi'):
    for i, (o, vf) in enumerate(presses_):
        X, Y, Z = o; L = Lot('Chaise_renvoi'); zr = z-44
        L.boite(X-6, X+6, Y-30, Y+30, zr+12, zr+40, 'fonte'); [L.boite(X-4, X+4, q-4, q+4, zr, zr+14, 'fonte', '+z') for q in (Y-22, Y+22)]
        L.boite(X-3, X+3, Y-3, Y+3, zr+39, z+2, 'fer_noir'); L.boite(X-12, X+12, Y-12, Y+12, z-7, z+1, 'fer_noir')
        L.fin()
        A = Lot('Arbre_renvoi'); A.cyl((X, Y-40, zr), (X, Y+40, zr), 3.6, 'acier_poli', 8)
        rc = 26.; v_c = vf*58/rc
        for dy in (0,): _jante(A, (X, Y+dy, zr), (0, 1, 0), rc, 12, 5, 'fonte', 14); _rayons(A, (X, Y+dy, zr), (0, 1, 0), 3, rc-4, 4, 5, 3, 'fonte')
        anime(A.fin(), Matrix(), (X, Y, zr), (0, 1, 0), 'tourne', v_c, nom=f'{nom}{i}')
        RZ = T1()@R1(PI/2, 4, 'Z'); courroie(RZ, Y, (-X, zr), rc, (-X, Z), 58)
renvoi(F1, None, presses[:3], nom='renvoi_r')
renvoi(F2, None, presses[3:5], nom='renvoi_a')
renvoi(F3, None, presses[5:], nom='renvoi_b')
compte('courroies')

# la machine à vapeur au pied de la tour : elle donne le coup de tout l'atelier
m1 = machine_a_volant(pan((-1030, 0, 0)), 0, 0, 115, 150, tours=.45, cote=1, detail=1)
compte('machine')

# ================================================================ 5. escaliers extérieurs et cour
def escaliers():
    for k, z0 in enumerate((0., F1)):
        h = (F1 if k == 0 else F2-F1)/2; n = 12
        escalier(pan((602, 90, z0), (0, -1, 0)), 108, n, (h/n, 27), gc='g', genre='tube')
        plancher(548, 780, 414, 540, z0+h, pas=(120, 130), graine=9+k)
        escalier(pan((724, 414, z0+h), (0, 1, 0)), 108, n, (h/n, 27), gc='g', genre='tube')
        plancher(518, 782, -60, 90, z0+2*h, pas=(130, 150), graine=19+k)
        garde_corps([(548, 418, z0+h), (548, 534, z0+h), (778, 534, z0+h), (778, 418, z0+h)], 108, 130)
        garde_corps([(782, 88, z0+2*h), (782, -56, z0+2*h), (524, -56, z0+2*h)], 108, 130)
        if k == 1:
            plancher(518, 664, 90, 330, F2, pas=(150, 120), graine=31)
            garde_corps([(660, 92, F2), (660, 326, F2), (522, 326, F2)], 108, 150); garde_corps([(523, 92, F2), (523, 208, F2)], 108, 120)
    for x in (540, 786):
        for y in (-52, 532):
            poteau((x, y, 0), F2 if y < 0 else F2-207, 14, 'fer_noir', 0, False, True, False)
    for z, ya, yb in ((F1, 40, 100), (F2, 270, 270)): ancre('chemin', (590, ya, z), (0, 0, 1), UY, id=f'esc{int(z)}', liens=f'atel{int(z)}', charge=600); ancre('chemin', (300, yb, z), (0, 0, 1), UY, id=f'atel{int(z)}', liens=f'esc{int(z)}', charge=600)
escaliers(); compte('escaliers')

# ================================================================ 6. sommet : chevalement, potence, poulie
def sommet():
    ZT = 1650.; cx, cy = -940., 300.; top = 2040.
    zc, R_ = 1950., 270.
    L = Lot('Chevalement')
    for y in (cy-75, cy+75):
        for sx in (-1, 1):
            a = V3((cx+sx*190, y, ZT)); b = V3((cx+sx*26, y, zc-14))
            L.barreau(a, b, 20, 20, 'fer_noir', UY); L.boite(a.x-22, a.x+22, y-22, y+22, ZT-2, ZT+16, 'fonte'); L.rivets([(a.x+u, y-22.2, ZT+8) for u in (-12, 12)], (0, -1, 0), 3, 'acier', True)
            L.couture(a.lerp(b, .08)+V3((0, -10.4, 0)), a.lerp(b, .9)+V3((0, -10.4, 0)), 70, 2.6, 'laiton_mat', (0, -1, 0), True)
        for t in (.34, .66): q = 190-164*t; L.barreau((cx-q, y, ZT+(zc-ZT)*t), (cx+q, y, ZT+(zc-ZT)*t), 10, 10, 'fer_noir')
        L.boite(cx-40, cx+40, y-20, y+20, zc-34, zc-10, 'fonte'); _palier(L, (cx, y, zc), UY, 13, 30)
    for x in (cx-190, cx+190): L.boite(x-10, x+10, cy-90, cy+90, ZT+10, ZT+26, 'fer_noir')
    L.cyl((cx, cy-112, zc), (cx, cy+104, zc), 11, 'acier_poli', 10); L.col(cx-200, cx+200, cy-95, cy+95, ZT, ZT+80)
    # potence : la grande poutre du Bras, portée par la tour et tenue par deux tirants
    zj = 1800.; yj = 60.
    for y in (yj-26, yj+26):
        L.boite(TD-260, 170, y-7, y+7, zj, zj+6, 'fer_noir'); L.boite(TD-260, 170, y-2, y+2, zj+6, zj+40, 'fer_noir'); L.boite(TD-260, 170, y-7, y+7, zj+40, zj+46, 'fer_noir')
        L.couture((TD-240, y-7.4, zj+3), (160, y-7.4, zj+3), 80, 2, 'laiton_mat', (0, -1, 0), True)
    for x in np.arange(TD-220, 170, 120): L.boite(x-5, x+5, yj-26, yj+26, zj+38, zj+46, 'fer_noir')
    for x in (-640, -300, 40): L.boite(x-6, x+6, yj-34, yj+34, zj-12, zj, 'fer_noir')
    for y in (yj-20, yj+20):
        L.boite(-640-8, -640+8, y-8, y+8, TOIT, zj, 'fer_noir', '-z'); L.barreau((-640, y, TOIT+10), (-520, y, zj), 8, 8, 'fer_noir')
        L.cyl((cx, cy-88, zc+14), (-60, y, zj+46), 4.5, 'acier', 6); L.cyl((cx, cy-88, zc+14), (-420, y, zj+46), 3.6, 'acier', 6)
    L.boite(160, 184, yj-34, yj+34, zj-16, zj+52, 'peinture_rouge'); L.boite(-660, 160, yj-5, yj+5, zj-8, zj, 'acier_poli')
    L.fin()
    W = Lot('Volant_maitre'); o = (cx, cy, zc); _jante(W, o, (0, 1, 0), R_, 34, 34, 'fonte', 40)
    W.rev([(R_-9, -19), (R_-2, -18), (R_-2, -17)], o, (0, 1, 0), 'laiton', 40, False); W.rev([(R_-40, -15), (R_-33, -18), (R_-30, -15)], o, (0, 1, 0), 'peinture_rouge', 40, False)
    _rayons(W, o, (0, 1, 0), 8, R_-30, 22, 14, 10, 'fonte'); W.rev([(32, -24), (36, -20), (36, 20), (32, 24)], o, (0, 1, 0), 'laiton', 16); W.rev([(12, -30), (8, -36), (0, -37)], o, (0, 1, 0), 'acier_poli', 10, False)
    for k in range(8):
        t = 2*PI*(k+.5)/8; W.boulon((cx+(R_-17)*math.cos(t), cy-17, zc+(R_-17)*math.sin(t)), (0, -1, 0), 5, 'acier')
    anime(W.fin(), Matrix(), o, (0, 1, 0), 'tourne', .12, nom='volant_maitre')
    # prise de force : la machine du pied monte par l'arbre d'angle, renvoi sur le toit, courroie au moyeu
    xa, ya, zl = -1180., -52., 1732.
    B = Lot('Prise_force')
    B.boite(xa-22, xa+62, -26, 4, 392, 482, 'fonte'); B.boite(xa-15, xa+15, ya-14, -22, 478, 508, 'fonte'); B.rivets([(xa+u, -26.3, v) for u in (-14, 54) for v in (402, 468)], (0, -1, 0), 3, 'acier', True)
    for z in (640, 900, 1110, 1440): B.boite(xa-12, xa+12, ya-12, 4, z-9, z+9, 'bronze'); B.boite(xa-18, xa+18, -12, 4, z-14, z+14, 'fer_noir')
    B.boite(xa-24, xa+24, ya-22, 30, zl-44, zl-24, 'fer_noir'); B.boite(xa-19, xa+19, ya-19, ya+19, zl-25, zl+22, 'fonte'); B.rev([(12, 0), (10, 8), (0, 9)], (xa, ya-18, zl), (0, -1, 0), 'laiton', 10, False)
    for y in (80., 210.): _palier(B, (xa, y, zl), UY, 7, zl-ZT)
    B.fin()
    A = Lot('Arbre_montant'); A.cyl((xa, ya, 506), (xa, ya, zl-22), 7, 'acier_poli', 8)
    for z in (560, 1040, 1540): A.cyl((xa, ya, z-12), (xa, ya, z+12), 12, 'laiton', 10); [A.boite(xa-3, xa+3, ya-15, ya+15, z+q-3, z+q+3, 'fer_noir') for q in (-6, 6)]
    anime(A.fin(), Matrix(), (xa, ya, 1000), (0, 0, 1), 'tourne', .9, nom='arbre_montant')
    H = Lot('Renvoi_toit'); H.cyl((xa, ya+18, zl), (xa, cy-30, zl), 6, 'acier_poli', 8); _jante(H, (xa, cy-45, zl), (0, 1, 0), 34, 22, 9, 'fonte', 16); _rayons(H, (xa, cy-45, zl), (0, 1, 0), 4, 28, 6, 6, 4, 'fonte')
    anime(H.fin(), Matrix(), (xa, cy-45, zl), (0, 1, 0), 'tourne', .9, nom='renvoi_toit')
    J = Lot('Poulie_moyeu'); _jante(J, (cx, cy-45, zc), (0, 1, 0), 68, 22, 14, 'fonte', 20); _rayons(J, (cx, cy-45, zc), (0, 1, 0), 4, 58, 10, 9, 5, 'fonte')
    anime(J.fin(), Matrix(), (cx, cy-45, zc), (0, 1, 0), 'tourne', .45, nom='poulie_moyeu')
    K = Lot('Courroie_maitresse'); c0 = V3((xa, cy-45, zl)); c1 = V3((cx, cy-45, zc)); d = (c1-c0).normalized(); nv = V3((-d.z, 0, d.x))
    for sg in (-1, 1): K.barreau(c0+nv*sg*35, c1+nv*sg*69, 20, 3.4, 'mailles', UY)
    K.fin()
    # pignons visibles de la boite de pied
    Ag = base3((xa+38, -30, 420), UX, -UY); Bg, ph_ = meca.engrener(Ag, 2., 40, 14, math.radians(135), 0.)
    _roue_dentee('pied_roue', Matrix(), (xa+38, -30, 420), (0, -1, 0), 2., 40, 8., 'bronze', .3, 0., UX, bras=5)
    pp_ = Bg.translation; _roue_dentee('pied_pignon', Matrix(), (pp_.x, -30, pp_.z), (0, -1, 0), 2., 14, 9., 'acier', -.3*40/14, ph_, UX)
    R = Lot('Cable_potence'); R.cyl((cx+82, cy, top+52), (-200, yj, zj+70), 2.2, 'acier', 6); R.rev([(14, -7), (16, 0), (14, 7)], (-200, yj, zj+56), (0, 1, 0), 'fonte', 14); R.boite(-207, -193, yj-9, yj+9, zj+40, zj+62, 'fer_noir'); R.cyl((-186, yj-10, zj+56), (-186, yj-10, zj-90), 1.6, 'acier', 6); R.fin()
    C = Lot('Charge'); C.boite(-226, -146, yj-30, yj+10, zj-230, zj-110, 'tole'); C.boite(-226, -146, yj-32, yj+12, zj-190, zj-178, 'fer_noir'); C.barreau((-186, yj-10, zj-90), (-224, yj-10, zj-112), 2.4, 2.4, 'acier'); C.barreau((-186, yj-10, zj-90), (-148, yj-10, zj-112), 2.4, 2.4, 'acier'); C.rivets([(x, yj-30.4, z) for x in (-216, -186, -156) for z in (zj-220, zj-130)], (0, -1, 0), 2.4, 'acier', True)
    anime(C.fin(), Matrix(), (-186, yj-10, zj-90), (1, 0, 0), 'bat', math.radians(2), .18, nom='charge')
    # citerne et ventilateur
    citerne((-1110, 640, ZT), 62, 100, 60, graine=5); ventilateur((-760, 640, ZT), 34, 100)
sommet(); compte('sommet')

haute_cheminee((1050, 1430, 0), 2060, 92, 60, 230, 14, False, graine=3, detail=0); compte('cheminee')

# ================================================================ 7. tuyauterie : Veine, échappement, condensat
def tuyaux():
    L = Lot('Veine'); pts = [(-690, -22, 0), (-690, -22, 470), (-1010, -22, 470), (-1010, 150, 470), (-1010, 150, 190)]
    L.tube(coudes(pts, 26), 13, 'laine_laitier', 9)
    for p, d in (((-690, -22, 60), UZ), ((-690, -22, 250), UZ), ((-850, -22, 470), UX), ((-1010, 60, 470), UY)): _bride_(L, p, d, 13)
    L.boite(-690, -648, -29, -26, 186, 194, 'fer_noir'); L.boite(-672, -648, -31, -28, 178, 202, 'fonte')
    for z in (150, 320): L.boite(-700, -680, -22, 2, z-4, z+4, 'fer_noir')
    L.fin()
    volant((-690, -46, 128), (0, -1, 0), 17, 'peinture_rouge', 5, 14); cadran(base3((-660, -30, 190), UX, -UY), 12, 10, 8.5, 6.5, 30, (.06, 1.4)); tuyau('Manometre', [(-690, -22, 176), (-665, -24, 180), (-660, -33, 190)], 1.4, 'cuivre', False)
    purge(AV, -712, 62, 40, graine=2, debit=.5)
    echappement(pan((TG, 120, 0), (-1, 0, 0)), 0, 40, 2030, 17, 30, True, .1, detail=1)
    R = Lot('Echap_bras', T1()); R.tube(coudes([(-950, 150, 190), (-950, 250, 190), (-1180, 250, 190), (-1180, 120, 190), (-1230, 120, 190)], 20), 12, 'tole', 9); R.fin()
    descente(pan((TD, 380, 0), (1, 0, 0)), 360, 0, 830, 5.5, 'zinc') if False else None
    descente(AV, -684, F3-40, TOIT-10, 5.5, 'zinc', y=-66, cuvette=True, dauphin=False, graine=4)
    descente(AV, 512, 0, TOIT-10, 5.5, 'zinc', y=-66, graine=7)
    descente(pan((860, 600, 0)), -334, 0, 744, 5.5, 'zinc', graine=9)
    descente(pan((TG, 1150, 0), (-1, 0, 0)), -374, 0, 826, 5.5, 'zinc', graine=11)
def _bride_(L, p, d, r): L.rev([(r+4, -4), (r+4, -.8), (r+1, 0), (r+4, .8), (r+4, 4)], p, d, 'fonte', 10); [L.boulon(V3(p)+repere(p, d).to_3x3()@V3(((r+2.6)*math.cos(t), (r+2.6)*math.sin(t), 4)), d, 1.2, 'acier') for t in np.arange(6)*PI/3]
tuyaux(); compte('tuyaux')

# ================================================================ 8. à hauteur d'yeux, enseigne et lampes
def habillage():
    # sol de l'atelier : tôle larmée et rigole à limaille
    S = Lot('Sol_atelier'); g = np.random.default_rng(3)
    for i in range(8):
        for j in range(8):
            x0 = CG+i*150; y0 = 10+j*161; S.boite(x0+.6, x0+149.4, y0+.6, y0+160.4, -1, 2+g.uniform(-.3, .3), 'tole_rouillee' if g.random() < .09 else 'plaque_sol', '-z')
    S.boite(CG, CD, 0, 10, -1, 3, 'fer_noir', '-z'); S.col(CG, CD, 0, 1300, -12, 2)
    S.boite(548, 1200, 90, 600, -1, 1.6, 'pave', '-z'); S.fin()
    # tiroirs à limaille pesés à la collecte, tonneaux d'huile, caisses, établi, banc, cuvette d'huile
    L = Lot('Mobilier')
    for x, y in ((-640, 12), (-610+150, 12), (60, 16)):
        L.boite(x, x+90, y, y+46, 2, 34, 'tole', '-z'); L.boite(x+4, x+86, y+4, y+42, 34, 36, 'trou', '-z'); L.boite(x+30, x+60, y-4, y, 24, 28, 'laiton'); L.rivets([(x+u, y-.3, 8) for u in (8, 82)], (0, -1, 0), 1.6, 'acier', True); L.col(x, x+90, y, y+46, 0, 36)
    for x, y, r in ((470, 1190, 34), (400, 1220, 34), (460, 1110, 30), (880, 480, 32), (950, 520, 30), (-620, 1200, 34)):
        L.rev([(r*.94, 0), (r, 4), (r*1.06, 46), (r, 90), (r*.94, 94)], (x, y, 2), UZ, 'tole' if x < 0 or x > 450 else 'peinture_verte', 12); [L.rev([(r+2, q-3), (r+3, q), (r+2, q+3)], (x, y, 2), UZ, 'fer_noir', 12, False) for q in (20, 72)]; L.rev([(r*.9, 92), (r*.2, 93)], (x, y, 2), UZ, 'fonte', 12, False); L.col(x-r, x+r, y-r, y+r, 0, 96)
    # établi à étau sous la fenêtre du fond
    L.boite(-640, -340, 1220, 1290, 82, 90, 'acier'); [L.boite(x, x+10, 1226, 1286, 2, 82, 'fonte', '-z') for x in (-636, -480, -352)]; L.boite(-636, -346, 1228, 1280, 30, 34, 'tole'); L.col(-640, -340, 1220, 1290, 0, 90)
    L.boite(-560, -520, 1200, 1240, 90, 110, 'fonte'); L.boite(-562, -518, 1196, 1204, 92, 116, 'acier'); L.cyl((-540, 1180, 100), (-540, 1204, 100), 2.2, 'acier_poli', 8); L.cyl((-560, 1180, 100), (-520, 1180, 100), 1.6, 'acier', 6)
    for i, x in enumerate(np.arange(-500, -350, 26)): L.cyl((x, 1250, 91.6), (x+rg.uniform(-10, 10), 1220, 91.6), 2, 'acier' if i % 2 else 'laiton_mat', 6)
    for x in (-440, -360): L.rev([(8, 0), (9, 2), (9, 22), (4, 30), (4, 34)], (x, 1270, 90), UZ, 'laiton' if x < -400 else 'tole', 10)
    L.rev([(36, 0), (38, 3), (34, 4), (32, 2.2), (0, 2.2)], (-160, 150, 2), UZ, 'cuivre', 16); L.rev([(31, 2.18), (0, 2.22)], (-160, 150, 2), UZ, 'bitume', 16, False)   # cuvette d'huile : ses rides avertissent
    # caisses à l'étage, pièces embouties empilées
    for x, y, z, l in ((420, 80, F1, 80), (424, 90, F1+62, 60), (-600, 1100, F1, 90), (430, 1180, F2, 90), (-580, 320, F2, 70)):
        L.boite(x, x+l, y, y+60, z+1, z+60, 'tole_rouillee' if y < 200 else 'tole'); [L.boite(x-1, x+l+1, y-1, y+61, z+q, z+q+5, 'fer_noir') for q in (8, 46)]; L.rivets([(x+u, y-1.3, z+q) for u in (6, l-6) for q in (10, 48)], (0, -1, 0), 1.6, 'acier', True); L.col(x, x+l, y, y+60, z, z+60)
    for k in range(7): L.rev([(22, 0), (24, 2.4), (10, 5), (0, 4)], (640+(k % 2)*4, 520, 2+k*5.4), UZ, 'acier' if k % 3 else 'tole', 12); L.col(614, 668, 494, 546, 0, 40)
    L.fin()
    for z, x, y in ((F1, -600, 40), (F1, 440, 1260), (F2, -600, 260)):
        rayonnage(pan((x, y+1240 if y == 40 else y, z), (0, -1, 0)), 0, 150, 200, 4, 40, True, graine=int(x)) if False else None
    rayonnage(pan((-80, 1297, F1-2)), -500, 170, 210, 3, 40, True, 3); rayonnage(pan((-80, 1290, 2)), 440, 160, 230, 4, 42, True, 8); rayonnage(pan((-80, 1297, F2-2)), -30, 150, 180, 2, 40, True, 12)
    banc_veine(pan((860, 600, 0)), 300, 150, True, 3) if False else None
    banc_veine(pan((TG, 1150, 0), (-1, 0, 0)), -230, 200, True, 5)
    # plaques sur la façade
    boite_livrets(pan((860, 600, 0)), -90, 128, graine=2); compteur(pan((TG, 380, 0), (-1, 0, 0)), -310, 130, .7, graine=4); compteur(pan((860, 600, 0)), 306, 130, .3, 'courant', graine=8)
    affiche(pan((860, 600, 0)), 308, 196, 'tarif_journee', 52); affiche(pan((TD, 380, 0), (1, 0, 0)), -325, F1+150, 'cons_plancher', 40, graine=3); affiche(pan((-940, 0, 0)), -222, 160, 'cons_capot', 46, graine=5); affiche(pan((860, 600, 0)), -92, 190, 'cons_pince_prise', 40, graine=7); affiche(AV, -660, 40, 'prop_colonie', 36, graine=9) if False else None
    affiche(pan((TG, 380, 0), (-1, 0, 0)), 270, 150, 'rec_on_demande', 90, graine=11); affiche(pan((TG, 380, 0), (-1, 0, 0)), -92, 340, 'rec_pendus', 80, graine=13)
    # grande plaque de cadence sur la tour : se lit depuis le belvédère
    M = T1(-940, 0, 0); G = Lot('Grande_plaque', M); G.boite(-216, 216, -22, -14, 1180, 1340, 'email_blanc'); G.suit([(-216, 1180), (216, 1180), (216, 1340), (-216, 1340)], [(0, -8), (10, -8), (12, -2), (8, 3)], 'fer_noir', True, y=-14)
    G.rivets([(x, -23.4, z) for x in (-222, -110, 0, 110, 222) for z in (1176, 1344)], (0, -1, 0), 4, 'laiton', True); [G.boite(x-6, x+6, -16, 2, z-6, z+6, 'fer_noir') for x in (-190, 190) for z in (1200, 1320)]
    G.boite(-196, 196, -22.6, -21.8, 1249, 1253, 'encre_rouge'); G.fin()
    texte('155 À 185 COUPS', M@base3((0, -22.4, 1292), UX, (0, -1, 0)), 46, 'encre')
    texte('INTERDIT', M@base3((0, -22.01, 1212), UX, (0, -1, 0)), 54, 'encre_rouge')
    # trous de poinçon : un frais a changé le 8 en 6
    def larg(t_):
        o = texte(t_, M, 46); bpy.context.view_layer.update(); w_ = o.dimensions.x; bpy.data.objects.remove(o); return w_
    x8 = -larg('155 À 185 COUPS')/2+larg('155 À 18')-larg('8')/2
    L = Lot('Poincon', M); L.rev([(19, 0), (19, 1.4), (0, 1.4)], (x8, -21.8, 1292), (0, -1, 0), 'acier_poli', 12) if False else L.boite(x8-13.5, x8+13.5, -23.2, -21.8, 1270, 1316, 'email_blanc'); L.rivets([(x8+u, -23.3, v) for u in (-10, 10) for v in (1272, 1314)], (0, -1, 0), 1.8, 'tole_rouillee', True); L.fin()
    texte('6', M@base3((x8, -23.21, 1292), UX, (0, -1, 0)), 40, 'encre')
    # lampes
    for p, z, ch, pu in (((-350, 200), F1-2, 108, 130), ((180, 700), F1-2, 118, 110), ((-200, 700), F2-2, 128, 110), ((250, 400), F2-2, 118, 110), ((0, 300), F3-3, 127, 110)):
        suspension((p[0], p[1], z), ch, pu, 9., 'atelier')
    suspension((-940, 360, F1-2), 103, 130, 8., 'forge', 'peinture_noire', False)
    applique(pan((-940, 0, 0)), -228, 300, 'col', 90); applique(pan((860, 600, 0)), -325, 300, 'gaz', 70); applique(pan((TG, 380, 0), (-1, 0, 0)), -320, 280, 'col', 60)
    applique(pan((-80, P+19, 0), (0, 1, 0)), -360, 300, 'gaz', 70)
    lanterne((560, -40, F1-4), 60, 80, 8.) ; lanterne((-668, -52, F3-22), 70, 60, 7.)
    bouche_purge(pan((860, 600, 0)), 215, 24, 'mur', 1.0, .08)
    # ancres : Bras de poutre, assises, portes, chemins
    for p in ((-470, -120, F1-53), (330, -120, F1-53), (-150, 90, F2-53), (300, 90, F2-53), (40, 60, 1788), (-450, 60, 1788)):
        ancre('poste', p, (0, -1, 0), metier='bras_de_poutre')
    ancre('assise', (-160, 1230, 48), (0, -1, 0)); ancre('accroche', (-668, -52, F3-22), (0, -1, 0), sorte='lanterne')
    ancre('file', (660, -90, 0), (0, 1, 0), rang=0); ancre('file', (660, -180, 0), (0, 1, 0), rang=1)
    for i, (x, y) in enumerate(((-260, -80), (-260, 250), (40, 800), (400, 800), (620, 40))):
        ancre('chemin', (x, y, 0), (0, 0, 1), UY, id=f'rdc{i}', liens=','.join(f'rdc{j}' for j in (i-1, i+1) if 0 <= j < 5), charge=600)
habillage(); compte('habillage')

def cadence():
    """tringle de cadence (VIL-STRATE-PRE-03) : arbre sous la rive du premier plancher, cames de laiton et lanternes à volet, poids moteur contre la tour."""
    z = 340.; y = -14.; x0, x1 = -650., 500.
    L = Lot('Tringle_paliers')
    for x in (-668., -290., 110., 508.):
        L.boite(x-5, x+5, y-8, 40, z+9, z+15, 'fer_noir'); L.boite(x-5, x+5, y-8, y+8, z-9, z+9, 'bronze'); L.cyl((x, y, z+9), (x, y, z+19), 2.2, 'laiton', 6)
    L.fin()
    A = Lot('Tringle_arbre'); A.cyl((-672, y, z), (512, y, z), 3.2, 'acier_poli', 8)
    for i, x in enumerate((-560., -200., 190., 430.)):
        t = i*PI/2; A.cyl((x-4, y, z), (x+4, y, z), 8, 'laiton', 12); A.boite(x-3, x+3, y-4, y+4, z, z+17, 'laiton', Mx=Matrix.Translation((0, y, z))@R1(t, 4, 'X')@Matrix.Translation((0, -y, -z))) if False else A.barreau((x, y, z), (x, y+17*math.sin(t), z+17*math.cos(t)), 6, 6, 'laiton')
    anime(A.fin(), Matrix(), (0, y, z), (1, 0, 0), 'tourne', 1.0, nom='tringle')
    V = Lot('Lanternes_cadence')
    for i, x in enumerate((-560., -200., 190., 430.)):
        V.cyl((x, y, z-4), (x, y, z-34), 1.4, 'fer_noir', 6); V.boite(x-12, x+12, y-11, y+11, z-66, z-34, 'fer_noir'); V.boite(x-8, x+8, y-12, y-11, z-62, z-38, ('lueur', .9 if i % 2 == 0 else .12))
        V.boite(x-10, x+10, y-14, y-12, z-50 if i % 2 else z-40, z-36, 'laiton_mat'); V.boite(x-14, x+14, y-13, y+13, z-34, z-31, 'laiton_mat')
    V.fin()
    W = Lot('Poids_cadence'); W.cyl((-668, y, z), (-668, y-4, 250), 1.2, 'acier', 6); W.rev([(10, 0), (13, 3), (13, 44), (10, 47), (3, 50)], (-668, y-4, 200), UZ, 'fonte', 10); W.fin()
cadence(); compte('cadence')

def platines():
    """où l'on visse le Bras : chariot à galets sur le rail, bride à quatre goujons, flexible de vapeur (celle du repos est poinçonnée sur son livret)."""
    L = Lot('Platine')
    for i, (x, y, z) in enumerate(((-470, -42, F1-44), (330, -42, F1-44), (-150, 100, F2-44), (300, 100, F2-44))):
        L.boite(x-11, x+11, y-14, y+14, z-13, z-6, 'fonte'); L.rev([(17, -20), (19, -18), (19, -14), (14, -12)], (x, y, z), UZ, 'fer_noir', 10)
        for a in (-1, 1):
            for b in (-1, 1): L.boite(x+a*10-1.6, x+a*10+1.6, y+b*10-1.6, y+b*10+1.6, z-24, z-19, 'laiton_mat')
        L.tube([(x+8, y+10, z-10), (x+22, y+22, z-30), (x+20, y+36, z-4), (x+10, y+38, z+14)], 2.6, 'mailles', 6); L.boite(x+4, x+16, y+33, y+43, z+8, z+29, 'laiton')
        L.boite(x-5, x+5, y-1, y+1, z-42, z-20, 'email_blanc') if False else None
    L.fin()
platines(); compte('platines')

def dos():
    """cour de service : coursive de chargement sur consoles, échelle à crinoline depuis le trottoir, potence de levage et caisse pendue."""
    B = pan((-80, P, 0), (0, 1, 0)); z = F2
    for x in (-330, -120, 90): console(B, x, z-3, 66)
    plancher(-350, 120, -68, 2, z, pas=(150, 80), Mx=B, graine=4, solives=False)
    garde_corps([(-346, -64, z), (116, -64, z)], 108, 150, genre='tube', Mx=B) if False else garde_corps([B@V3((-346, -64, z)), B@V3((116, -64, z))], 108, 150, genre='tube')
    E = Lot('Echelle_dos', B)
    for u in (-372, -334): E.cyl((u, -14, 0), (u, -14, F2+110), 2.4, 'fer_noir', 6)
    for q in np.arange(34, F2+100, 34): E.cyl((-372, -14, q), (-334, -14, q), 1.3, 'acier', 5)
    for q in (30, 270, 520, F2-6): E.boite(-376, -330, -14, 2, q-3, q+3, 'fer_noir')
    for q in (300, 420, 540, 660): E.tube([(-353+30*math.cos(t), -14-34*math.sin(t), q) for t in np.linspace(0, PI, 7)], 1.2, 'fer_noir', 4)
    E.boite(-30, -18, -74, 4, F3-90, F3-74, 'fer_noir'); E.barreau((-24, 0, F3-170), (-24, -66, F3-90), 7, 7, 'fer_noir'); E.rev([(10, -3), (12, 0), (10, 3)], (-24, -68, F3-100), UX, 'fonte', 10)
    E.cyl((-24, -68, F3-100), (-24, -68, F2+190), 1.1, 'acier', 5); E.cyl((-24, -68, F2+192), (-24, -68, F2+176), 3, 'fer_noir', 6)
    E.barreau((-24, -68, F2+180), (-60, -68, F2+150), 1.6, 1.6, 'acier'); E.barreau((-24, -68, F2+180), (12, -68, F2+150), 1.6, 1.6, 'acier')
    E.boite(-64, 16, -82, -32, F2+80, F2+152, 'tole_rouillee'); E.boite(-66, 18, -84, -30, F2+108, F2+116, 'fer_noir')
    for x, l in ((-290, 70), (-200, 56)): E.boite(x, x+l, -56, -6, F2-1, F2+l*.8, 'tole')
    E.fin()
    porte(B, baie_porte(-120, 'P3'), 'fermee', 'tole', matricule='PA-7 bis', graine=9, detail=0) if False else None
dos(); compte('dos')

def encours():
    """en-cours des étages : bacs de pièces embouties à l'aplomb des presses, fûts d'huile, chariot de limaille."""
    g = np.random.default_rng(77); L = Lot('Encours')
    for x, y, z, n in ((-150, 400, F1, 3), (-345, 330, F1, 2), (385, 610, F1, 3), (60, 900, F1, 2), (-520, 700, F1, 1), (-170, 440, F2, 3), (60, 380, F2, 2), (330, 900, F2, 2), (-420, 760, F2, 1)):
        for k in range(n):
            u, v = g.uniform(-6, 6, 2); q = z+k*30
            L.boite(x+u-32, x+u+32, y+v-22, y+v+22, q-1 if k == 0 else q-2, q+29, ('tole', 'tole_rouillee', 'peinture_verte')[int(g.integers(3))])
        L.boite(x-24, x+24, y-16, y+16, z+n*30-3, z+n*30+5, 'acier'); L.col(x-34, x+34, y-24, y+24, z, z+n*30)
    for x, y, z in ((200, 1100, F1), (262, 1130, F1), (-480, 1050, F2), (450, 500, F2)):
        L.rev([(27, -1), (30, 30), (28, 82), (0, 83)], (x, y, z), UZ, 'tole_rouillee', 9); L.col(x-30, x+30, y-30, y+30, z, z+82)
    L.fin()
encours(); compte('encours')

def traces():
    """usure née des gestes : huile sous les presses, tas de limaille balayés, témoins de laiton sur les fissures des rives, traînées aux pas."""
    g = np.random.default_rng(29); L = Lot('Traces')
    def tache(x, y, z, r, mat):
        V = [(x+r*g.uniform(.6, 1.3)*math.cos(t), y+r*g.uniform(.5, 1.)*math.sin(t), z) for t in np.arange(9)*2*PI/9]; L.add(mat, V, [tuple(range(9))])
    for x, y, z in ((-440, 290, 2), (-100, 525, 2), (300, 385, 2), (-250, 345, F1), (280, 605, F1), (-60, 385, F2)):
        tache(x+10, y, z+2.6, 62, 'bitume'); tache(x+70, y-60, z+2.8, 20, 'bitume'); tache(x-75, y+30, z+1.6, 26, 'tole_rouillee')
    for x, y, z, r in ((-520, 250, 2, 30), (-30, 500, 2, 24), (390, 350, 2, 34), (420, 372, 2, 18), (-320, 330, F1, 26), (20, 390, F2, 22)):
        L.rev([(r, 0), (r*.6, r*.22), (r*.15, r*.4), (0, r*.42)], (x, y, z+1), UZ, 'acier', 9)
        for i in range(7): L.boite(x+g.uniform(-r*2, r*2), x+g.uniform(-r*2, r*2)+5, y-r-g.uniform(0, 30), y-r-g.uniform(0, 30)+1.4, z+1.5, z+2.6, 'acier_poli') if False else tache(x+g.uniform(-r*1.8, r*1.8), y+g.uniform(-r*1.8, r*1.8), z+2.4, 3, 'acier')
    for x, z in ((-520, F1-32), (60, F1-32), (250, F2-32), (-430, F3-32)):
        y = -7.6 if z < F2 else (202.4 if z < F3-40 else -51.6)
        L.boite(x-22, x+22, y-1, y+1, z, z+14, 'laiton'); L.rivets([(x+u, y-1.2, z+v) for u in (-17, 17) for v in (3, 11)], (0, -1, 0), 1.5, 'acier', True)
    for i in range(14): tache(-330+g.uniform(-40, 40)+i*4, -40+i*26, 3.4, 9, 'cendre')
    L.fin()
traces(); compte('traces')

if os.environ.get('BB'):
    bpy.context.view_layer.update(); E_ = []
    for o in bpy.context.scene.objects:
        if o.type in ('MESH', 'CURVE', 'FONT') and o.get('col') != 2:
            P_ = [o.matrix_world@V3(c) for c in o.bound_box]; E_.append((min(p.y for p in P_), max(p.y for p in P_), min(p.x for p in P_), max(p.x for p in P_), max(p.z for p in P_), o.name))
    for k, f in ((0, min), (1, max), (2, min), (3, max), (4, max)): v = f(e[k] for e in E_); print('BB', k, v, [e[5] for e in E_ if abs(e[k]-v) < 40][:6])
    dg = bpy.context.evaluated_depsgraph_get(); T_ = {}
    for o in bpy.context.scene.objects:
        if o.type in ('MESH', 'CURVE', 'FONT') and o.get('col') != 2: n = o.name.split('.')[0]; T_[n] = T_.get(n, 0)+sum(len(p.vertices)-2 for p in o.evaluated_get(dg).to_mesh().polygons)
    print('TRI', sorted(T_.items(), key=lambda a: -a[1])[:45])
exporter(tolerer=('Fenetre_lueur', 'Fenetre_trou', 'Grille_laiton_mat', 'Grille_bronze', 'Graduation'), fiche=dict(titre='Atelier à Bras des Presses', resume="Trois planchers ouverts, une tour à machine à vapeur, des presses à volant et la grande potence du Bras de poutre",
              fiche='docs/ville/strates/presses.md'), taille=(2400, 1600, 2160))
