"""Timbre du carrefour des Trois-Marteaux (VIL-STRATE-CEN-04, VIL-TRANS-RUE-05 et 06). Logé à l'angle rendu à la rue par la forge, sous la vigie.
Repère : axe du mât en (0,0) ; la rue est vers -Y, la chaussée de la Gueuse vers -X ; le mur de la forge tient x > 15 et y entre -80 et -44 jusqu'à 578.
Cinq réponses. Énergie : Capillaire à 4 bar, qui monte du sol par sa vanne. Transformation : turbine au pied, arbre vertical, vis sans fin et roue,
embrayage à crabots, pignon 18 -> roue 54, arbre à cames. Mouvement : deux marteaux, deux cloches (250 et 180 mm) ; la dalle annonciatrice tire la tringle du bras
et du gong. Rejets : vapeur détendue renvoyée au-dessus de l'abat-son, purge au caniveau. Entretien : crampons au dos du mât, graisseurs, vanne d'isolement.
Cycles : repos, travail (grave, grave, aigu), bras (le bras tombe, trois coups de gong)."""
import sys, os, math; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from archi import *; from machines import *; from export import exporter
import machines as mk
demarrer('timbre_carrefour', 'structure')
PI = math.pi; V = lambda *a: V3(a if len(a) > 1 else a[0]); R1 = Matrix.Rotation; T1 = Matrix.Translation
def liste(p): return [V3(q) for q in p]

# ================================================================ SOCLE : dé de brique, semelle de fonte à huit pans, caniveau de purge
K = Lot('Socle'); A8 = T1((0, 0, 0))@R1(PI/8, 4, 'Z')
K.rev([(44, -2), (44, 5), (38, 9), (38, 16), (30, 19)], (0, 0, 0), UZ, ('brique', .7), 8, True, A8)
K.rev([(32, 17), (32, 23), (24, 27), (21, 40), (17, 46), (16.5, 52)], (0, 0, 0), UZ, 'fonte', 8, True, A8)
for i in range(4):                                             # quatre tiges d'ancrage, écrous carrés
    a = PI/4+i*PI/2; p = (27*math.cos(a), 27*math.sin(a), 24); K.boulon(p, UZ, 3, 'acier'); K.cyl(p, (p[0], p[1], 32), 1.6, 'acier', 6)
for x, y, m in ((-40, -16, 'tole_rouillee'), (-14, 40, 'fonte'), (22, 34, 'brique')): K.boite(x-9, x+9, y-6, y+6, -1, 7 if m != 'fonte' else 4, m)
K.boite(-74, -46, -34, -10, -1, 1.4, 'fonte'); [K.boite(x, x+2.4, -32, -12, 1.2, 2.2, 'fer_noir') for x in range(-72, -48, 5)]   # grille du caniveau
K.col(-34, 34, -34, 34, 0, 46); K.fin()

# ================================================================ FÛT : colonne de fonte cannelée, frettes, cerce de réparation, crampons
K = Lot('Fut')
K.rev([(14.5, 50), (13.6, 66), (12.6, 200), (11.4, 300), (10.8, 352), (16, 358), (17, 366), (22, 368), (22, 374)], (0, 0, 0), UZ, 'fonte', 16)
for i in range(8):                                             # nervures de cannelure
    a = i*PI/4+PI/8; K.barreau((14*math.cos(a), 14*math.sin(a), 68), (11.2*math.cos(a), 11.2*math.sin(a), 350), 2.2, 2, 'fonte', V((-math.sin(a), math.cos(a), 0)))
for z, r in ((66, 16.5), (205, 14.4), (296, 13.2)):
    K.rev([(r-3, z-4), (r, z-3), (r, z+3), (r-3, z+4)], (0, 0, 0), UZ, 'fer_noir', 14, False); [K.boulon((r*math.cos(a), r*math.sin(a), z), (math.cos(a), math.sin(a), 0), 1.6, 'acier') for a in (-2.2, -.9, .9, 2.4)]
# fût fendu au gel : cerce en deux demi-coquilles, tirants vissés, plus claire que le fût
K.rev([(15, 104), (16, 106), (16, 131), (15, 133)], (0, 0, 0), UZ, 'tole_rouillee', 14, False)
for z in (110, 127):
    for s in (-1, 1): K.boite(-2.6, 2.6, s*15.4-2, s*15.4+2, z-4, z+4, 'fer_noir'); K.boulon((0, s*17.4, z), (0, s, 0), 1.8, 'acier')
for z in range(62, 352, 30):                                   # crampons d'aiguilleur au dos du mât
    K.tube([(-7, 9, z), (-7, 21, z), (7, 21, z), (7, 9, z)], 1.15, 'acier_poli' if z < 240 else 'fer_noir', 5)
for z in (128, 232): K.rev([(1.8, 0), (1.8, 3), (.8, 4)], (12.6, -2, z), UX, 'laiton', 8)
K.col(-15, 15, -15, 15, 46, 368); K.fin()

# ================================================================ TURBINE sur Capillaire, volute couchée portée par une console du fût
XT, YT = -40., 30.
K = Lot('Turbine')
K.rev([(10, 80), (22, 82), (24, 86), (24, 102), (22, 106), (9, 108), (6, 112)], (XT, YT, 0), UZ, 'fonte', 18)
K.rev([(25, 92), (26.4, 93), (26.4, 96), (25, 97)], (XT, YT, 0), UZ, 'bronze', 18, False)
for i in range(6): a = i*2*PI/6; K.boulon((XT+18*math.cos(a), YT+18*math.sin(a), 106), UZ, 1.6, 'acier')
K.rev([(8, 112), (8, 114), (4, 118)], (XT, YT, 0), UZ, 'laiton', 12)
for z in (86, 100): K.barreau((XT+12, YT-14, z), (-6, 6, z), 5, 4, 'fonte')
K.barreau((XT, YT-8, 82), (-8, 6, 52), 4, 3, 'fonte', UY); K.fin()
# Capillaire : monte du sol, vanne d'isolement à volant rouge, manomètre, calorifuge cerclé
K = Lot('Capillaire'); P = coudes([(-66, 44, -1), (-66, 44, 62), (-66, YT, 62), (-66, YT, 94), (XT-22, YT, 94)], 9)
K.tube(P, 5.4, 'laine_laitier', 9)
for z in (12, 30, 48): K.rev([(5.6, z), (6.2, z+.6), (6.2, z+2.6), (5.6, z+3.2)], (-66, 44, 0), UZ, 'fer_blanc', 9, False)
mk._bride(K, (-66, 44, 4), UZ, 5.6); mk._bride(K, (XT-25, YT, 94), UX, 5.2); mk._vanne(K, (-66, YT, 74), UZ, -UY, 5.4, 11); mk._manometre(K, (-66, 22, 104), -UY, 8)
K.tube([(-66, YT, 94), (-66, 24, 98), (-66, 23, 104)], 1.2, 'cuivre', 6)
K.col(-72, -60, 25, 50, 0, 96); K.col(-66, -16, 6, 54, 80, 108); K.fin()
# purge : pot et bec, goutte au caniveau
K = Lot('Purge'); K.tube(coudes([(XT-6, YT-18, 84), (XT-6, YT-30, 84), (-58, -2, 70), (-60, -20, 40), (-60, -22, 10)], 6), 2.2, 'cuivre', 7)
K.rev([(3, 36), (6, 39), (6, 50), (3, 53)], (-60, -20.5, 0), UZ, 'bronze', 10); K.rev([(1.5, 0), (1.5, 5)], (-60, -25.6, 46), -UY, 'laiton', 8); K.fin()
vapeur((-60, -22, 8), (0, -.2, -1), .5, .04, .4, 'goutte'); vapeur((-60, -22, 6), (0, -.5, .5), .4, .08, .5, 'vapeur', .12)

# arbre vertical de la turbine à la vis, paliers sur consoles
K = Lot('Arbre_vertical'); K.cyl((XT, YT, 114), (XT, YT, 410), 2.6, 'acier_poli', 8); K.fin()
for z in (170, 262, 342):
    K = Lot('Palier_arbre'); mk._palier(K, (XT, YT, z), UZ, 2.7, 0); K.barreau((XT+4, YT-3, z), (-7, 8, z-2), 4, 3, 'fonte'); K.barreau((XT+2, YT-3, z-2), (-8, 8, z-22), 3, 2.4, 'fonte', UY); K.fin()
K = Lot('Acouplement'); K.rev([(5, -5), (5.5, -4), (5.5, 4), (5, 5)], (XT, YT, 126), UZ, 'fer_noir', 10); [K.boulon((XT+5.5*math.cos(a), YT+5.5*math.sin(a), 126), (math.cos(a), math.sin(a), 0), 1.4, 'laiton_mat') for a in np.arange(4)*PI/2+.4]; o = K.fin(); pa = pivot('accouplement', (XT, YT, 126)); attacher(o, pa); pa['libre'] = [1, .9, 0, 0]
# repère tournant visible sur l'arbre
t = tour('Repere_arbre', [(3.4, -3), (3.4, 3)], T1((XT, YT, 215)), 'laiton', 8); t1 = barre('Ergot', (XT+2, YT, 215), (XT+7, YT, 215), 1.1, 'laiton', n=6); pv = rotor(t, .9); attacher(t1, pv)

# ================================================================ PLATE-FORME du beffroi et consoles
K = Lot('Plateforme'); K.boite(-55, 48, -42, 44, 370, 375, 'fonte', '')
K.boite(-57, 50, -44, -40, 368, 378, 'fer_noir'); K.boite(-57, -53, -44, 44, 368, 378, 'fer_noir'); K.boite(46, 50, -40, 44, 368, 378, 'fer_noir')
for x in (-50, -36, -20, -4, 10): K.boulon((x, -44, 373), -UY, 1.8, 'acier')
for a, b in (((-10, 0, 320), (-50, 0, 369)), ((10, 0, 320), (44, 0, 369)), ((0, -10, 328), (0, -38, 369)), ((0, 10, 328), (0, 40, 369))):
    K.barreau(a, b, 4.5, 3.6, 'fer_noir', V((b[1]-a[1]+.01, -(b[0]-a[0]), 0)))
    K.tube([((a[0]+b[0])/2, (a[1]+b[1])/2, (a[2]+b[2])/2), (a[0]*.4, a[1]*.4, 362)], 1.6, 'fer_noir', 5)
K.fin()
# poteaux du timbre et traverse des cloches
YB = -30.
K = Lot('Beffroi')
for x, y in ((-52, -36), (-52, 36), (46, -30), (46, 36)): K.boite(x-2.4, x+2.4, y-2.4, y+2.4, 374, 486, 'fer_noir'); K.boite(x-5, x+5, y-5, y+5, 374, 377, 'fonte'); K.boulon((x, y-2.4, 480), -UY, 1.6, 'laiton_mat')
K.boite(-54, 48, -33, -27, 486, 493, 'fonte'); K.boite(-54, 48, 33, 39, 486, 493, 'fonte'); K.boite(-55, -49, -33, 39, 486, 492, 'fonte'); K.boite(43, 49, -30, 39, 486, 492, 'fonte')
K.barreau((-52, -36, 390), (-52, 36, 470), 2, 2.4, 'fer_noir', UX); K.barreau((-52, 36, 390), (-52, -36, 470), 2, 2.4, 'fer_noir', UX); K.barreau((-52, 36, 390), (46, 36, 470), 2.4, 2, 'fer_noir'); K.barreau((46, 36, 390), (-52, 36, 470), 2.4, 2, 'fer_noir')
K.col(-55, 48, -42, 44, 368, 378); K.fin()
# abat-son de zinc au dos et sur le côté du carrefour : lames inclinées
K = Lot('Abat_son')
for i in range(5):
    z = 396+i*17; K.boite(-54, 48, 37, 46, z, z+2.2, 'zinc' if i != 2 else 'tole_rouillee', T=T1((0, 41, z))@R1(-.45, 4, 'X')@T1((0, -41, -z)))
    K.boite(-60, -52, -20, 36, z, z+2.2, 'zinc', T=T1((-56, 0, z))@R1(-.45, 4, 'Y')@T1((56, 0, -z)))
K.fin()
# toit : deux pans dissymétriques, le long pan côté chaussée, chéneau et épi ; feuilles de zinc dépareillées
K = Lot('Toit')
def pan_(x0, z0, x1, z1, mat, y0=-43., y1=46.):
    d = V((x1-x0, 0, z1-z0)); K.boite(0, d.length, y0, y1, 0, 2.2, mat, T=base3((x0, 0, z0), d, UZ))
pan_(-72, 481, -12, 512, 'zinc'); pan_(-12, 512, 52, 497, 'zinc')
for x0, x1, m in ((-50, -36, 'cuivre'), (16, 34, 'tole_rouillee')):
    za = lambda x: 481+(x+72)*31/60 if x < -12 else 512-(x+12)*15/64
    d = V((x1-x0, 0, za(x1)-za(x0))); K.boite(0, d.length, -44, -18, 2, 3.4, m, T=base3((x0, 0, za(x0)), d, UZ))
for x0, z0, x1, z1 in ((-72, 481, -12, 512), (-12, 512, 52, 497)):
    for y in (-43, -14, 16, 46):
        K.barreau((x0, y, z0+3), (x1, y, z1+3), 2, 2.4, 'zinc', UZ)
K.cyl((-12, -45, 514), (-12, 47, 514), 2.8, 'zinc', 8); K.boite(-75, -70, -43, 46, 476, 482, 'cuivre')
for y in (-43, 46): K.add('tole', [(-52, y, 486), (-12, y, 511), (46, y, 493), (46, y, 486)], [(3, 2, 1, 0) if y < 0 else (0, 1, 2, 3)])
K.rev([(5, 513), (6.5, 515), (2, 517), (3.4, 519), (.3, 520)], (-12, 0, 0), UZ, 'laiton_mat', 9)
K.rivets([(x, -43.2, 481+(x+72)*31/60+2) for x in range(-68, -14, 9)], -UY, 1.1, 'bronze')
K.fin()

# ================================================================ TIMBRE : deux cloches, marteaux, cames
def cloche(nom, x, D, zb, mat='bronze'):
    r = D/2; H = D*1.0; zt = zb+H
    prof = [(r*1.02, zb), (r, zb+H*.05), (r*.84, zb+H*.16), (r*.66, zb+H*.4), (r*.58, zb+H*.7), (r*.52, zb+H*.86), (r*.3, zb+H*.98), (r*.08, zt), (r*.06, zt-H*.05), (r*.42, zt-H*.14), (r*.5, zb+H*.5), (r*.78, zb+H*.15), (r*.9, zb+H*.02)]
    K = Lot(nom); K.rev(prof, (x, YB, 0), UZ, mat, 18, False)
    for u in (.1, .17, .82):
        w = float(np.interp(u, [p_[1]/H-zb/H for p_ in prof[:7]], [p_[0] for p_ in prof[:7]])); K.rev([(w-.3, zb+H*u-.6), (w+.6, zb+H*u), (w-.3, zb+H*u+.6)], (x, YB, 0), UZ, 'laiton_mat', 18, False)
    K.cyl((x, YB, zb+H*.9), (x, YB, 488), 2.1, 'fer_noir', 8); K.boite(x-4, x+4, YB-4, YB+4, 484, 488, 'fer_noir'); K.boulon((x, YB-4, 486), -UY, 1.6, 'acier')
    K.cyl((x, YB, zt-H*.1), (x, YB, zb+4), .8, 'fer_noir', 5); K.rev([(.6, 0), (2.4, 1.5), (2, 5), (.3, 6)], (x, YB, zb-2), UZ, 'fer_noir', 8)
    K.rivets([(x+r*.95*math.cos(a), YB+r*.95*math.sin(a), zb+H*.07) for a in (-1.9, -1.2)], -UY, .7, 'acier_poli')
    K.fin()
XG, XA = 9., 36.
cloche('Cloche_grave', XG, 25., 440.); cloche('Cloche_aigue', XA, 18., 448.)
# arbres
P1 = V((-8, 14, 392)); A = repere(P1, UX); cible = V((-8, 14-.55*28.8, 392+.835*28.8)); d_ = A.inverted()@cible; ang = math.atan2(d_.y, d_.x)
B, ph = engrener(A, .8, 18, 54, ang, 0.); P2 = B.translation.copy()
sortie = pivot('sortie_embrayage', P1); cames = pivot('arbre_cames', P2)
o = roue('Pignon_18', .8, 18, 2.6, A, 'acier', trou=2.2); attacher(o, sortie)
o = roue('Roue_cames_54', .8, 54, 2.2, B@R1(ph, 4, 'Z'), 'laiton', trou=2.6, bras=5, moyeu=5.5); attacher(o, cames)
K = Lot('Arbre_sortie'); K.cyl((-22, P1.y, P1.z), (-3, P1.y, P1.z), 2.1, 'acier_poli', 8); K.rev([(4.6, 0), (4.6, 4), (3, 5)], (-20, P1.y, P1.z), UX, 'bronze', 10)
for i in range(3): a = i*2*PI/3; K.boite(-22.4, -19.4, -1.6, 1.6, 3, 7, 'acier', T=T1((0, P1.y, P1.z))@R1(a, 4, 'X'))
K.fin(sortie)
K = Lot('Arbre_cames_axe'); K.cyl((-13, P2.y, P2.z), (44, P2.y, P2.z), 2.2, 'acier_poli', 8); K.rev([(4, 0), (4, 3.4), (2.6, 4)], (40, P2.y, P2.z), UX, 'bronze', 10); K.fin(cames)
def came(x, lobes, r0=7.6, r1=11.6, mat='laiton'):
    pts = []
    for k in range(48):
        a = k*2*PI/48; r = r0
        for c in lobes:
            da = (a-c+PI) % (2*PI)-PI                        # le bec : montée douce, chute droite
            if -1.0 < da <= .05: r = max(r, r0+(r1-r0)*min(1, (da+1.0)/.85))
        pts.append((r*math.cos(a), r*math.sin(a)))
    F = base3((x, P2.y, P2.z), UY, UX); o = plaque('Came', [pts, cercle(0, 0, 2.4)], 3.4, F, mat, .25); attacher(o, cames); return o
T_G, T_A = (.20, .45), (.70,)
lob = lambda t: PI/2-2*PI*(t-.03)
came(XG, [lob(t) for t in T_G]); came(XA, [lob(t) for t in T_A], mat='laiton_mat')
# paliers des deux arbres sur flasques de fonte
for x in (-30., -1.5, 44.):
    K = Lot('Flasque'); zs = P2.z if x > -20 else P1.z
    ys = P2.y if x > -20 else P1.y
    if x > -20 and x < 30: K.boite(x-1.8, x+1.8, -8, 20, 375, P1.z, 'fonte'); K.barreau((x, P1.y, P1.z), (x, P2.y, P2.z), 7, 3.6, 'fonte', UX)
    else: K.boite(x-1.8, x+1.8, ys-6, ys+6, 375, zs, 'fonte')
    mk._palier(K, (x, ys, zs), UX, 2.3, 0)
    if -20 < x < 30: mk._palier(K, (x, P2.y, P2.z), UX, 2.3, 0)
    K.fin()
# réducteur : vis sans fin sur l'arbre de la turbine, roue de bronze sur l'arbre d'embrayage
wc = V((XT, P1.y, P1.z))
K = Lot('Vis_sans_fin'); K.cyl((XT, YT, P1.z-14), (XT, YT, P1.z+14), 3.4, 'acier', 10)
th = np.linspace(0, 5*2*PI, 52); K.tube([(XT+4.3*math.cos(a), YT+4.3*math.sin(a), P1.z-11+22*a/th[-1]) for a in th], 1.25, 'acier', 5, False, True)
for z in (P1.z-14, P1.z+12.4): K.rev([(5.4, 0), (5.4, 2)], (XT, YT, z), UZ, 'bronze', 10)
o = K.fin(); pa = pivot('vis_sans_fin', (XT, YT, P1.z)); attacher(o, pa); pa['libre'] = [1, .9, 0, 0]
K = Lot('Roue_tangente', T1(wc)); K.rev([(9.4, -2.6), (11.2, -2), (11.2, 2), (9.4, 2.6)], (0, 0, 0), UX, 'bronze', 20, True); K.rev([(3.4, -4), (3.4, 4)], (0, 0, 0), UX, 'fer_noir', 10)
for i in range(26): a = i*2*PI/26; K.boite(-2.4, 2.4, -1.15, 1.15, 10.8, 13.8, 'bronze', T=R1(a, 4, 'X')@R1(.14, 4, 'Z'))
for i in range(5): a = i*2*PI/5; K.cyl((2.4, 6.4*math.cos(a), 6.4*math.sin(a)), (2.75, 6.4*math.cos(a), 6.4*math.sin(a)), 2.0, 'trou', 8)
o = K.fin(); pv = pivot('roue_tangente', wc, None, UX); [attacher(q, pv) for q in o]
K = Lot('Arbre_entree'); K.cyl((XT-7, P1.y, P1.z), (-22.4, P1.y, P1.z), 2.1, 'acier_poli', 8); K.fin()
pv['libre'] = [1, .9/26, 0, 0]
K = Lot('Carter_ouvert'); K.boite(XT-9, XT-6, P1.y-9, YT+9, 375, P1.z+6, 'fonte'); mk._palier(K, (XT-7.5, P1.y, P1.z), UX, 2.3, 0); K.boite(XT-9, XT+8, YT+6, YT+9, 375, P1.z+16, 'fonte'); K.boite(XT-9, XT+8, YT-3, YT+9, P1.z+14, P1.z+17, 'fonte')
K.boite(XT-9, XT+9, P1.y-9, YT+9, 375, 379, 'fonte'); [K.boulon((XT-9, y, z), -UX, 1.5, 'laiton_mat') for y in (P1.y-6, YT+5) for z in (382, 396)]; K.rev([(2, 0), (2, 5), (4.2, 6), (4.2, 11), (.4, 13)], (XT, YT, P1.z+17), UZ, 'laiton', 9); K.fin()
# renvoi d'embrayage : fourchette à levier, contrepoids
K = Lot('Embrayage'); K.barreau((-21.5, P1.y, P1.z+3), (-21.5, P1.y+2, P1.z+30), 2.6, 1.8, 'fer_noir', UY); K.barreau((-21.5, P1.y+2, P1.z+30), (-24, -16, P1.z+28), 2.4, 1.6, 'fer_noir', UX); K.rev([(3, -3), (4.4, -2), (4.4, 2), (3, 3)], (-24, -16, P1.z+28), UY, 'fonte', 10); K.barreau((-21.5, P1.y+2, P1.z+30), (-18, 40, 376), 2.4, 1.8, 'fonte', UX); K.fin()
# marteaux : pivot horizontal, queue sur la came, tête contre la cloche, ressort de frappe
def marteau(nom, x, D, ym, masse):
    pvm = pivot(nom, (x, -10, 432))
    K = Lot(nom); K.barreau((x, -10, 432), (x, P2.y+1, P2.z+12.5), 3.2, 2.4, 'acier', UZ); K.barreau((x, -10, 432), (x, ym+2.2, 455), 2.6, 2.2, 'acier', UX)
    K.rev([(masse, 0), (masse+.5, 1), (masse+.5, 3.4), (masse*.7, 4.4)], (x, ym+4.4, 455), -UY, 'fer_noir', 9); K.rev([(masse*.62, 0), (masse*.45, 1.4)], (x, ym, 455), -UY, 'acier_poli', 9)
    K.rev([(4, -3), (4.6, -2), (4.6, 2), (4, 3)], (x, -10, 432), UX, 'bronze', 10); K.fin(pvm)
    K = Lot(nom+'_support'); K.cyl((x-5, -10, 432), (x+5, -10, 432), 1.3, 'acier', 7); [K.boite(x+s*5-1, x+s*5+1, -13, -7, 375, 435, 'fonte') for s in (-1, 1)]; K.tube([(x+math.cos(a)*2.4, -10+math.sin(a)*2.4+.3*i/4, 420+i*.9) for i, a in enumerate(np.linspace(0, 12*PI, 36))], .55, 'acier', 4); K.fin()
    return pvm
mg = marteau('marteau_grave', XG, 25, YB+12.5+2.0, 4.4); ma = marteau('marteau_aigu', XA, 18, YB+9+1.8, 3.2)
# lampe de signal sous le toit et lampe de la plaque
lampe_ampoule((-28, -28, 476), (0, .2, -1), 2.4, False, 'laiton', 45., (1., .6, .22), 6.)
tour('Reflecteur', [(.9, 5.5), (3.4, 3), (8, -1), (7.4, -1.4), (2.2, 2.6)], T1((-28, -28, 472)), 'fer_noir', 10)
barre('Tige_lampe', (-28, -28, 475), (-28, -30, 489), 1.1, 'fer_noir', n=6)

# ================================================================ BRAS de priorité sur potence, tringle de la dalle
XP, ZP = -62., 318.
K = Lot('Potence'); K.barreau((-10, -10, 326), (XP, -17, 326), 6, 5, 'fer_noir'); K.barreau((-8, -10, 270), (XP+8, -16, 324), 4, 3.4, 'fer_noir', UY); K.barreau((-10, -8, 310), (XP, -10, 308), 3, 2.6, 'fer_noir'); K.rev([(16, 318), (16, 332), (13.6, 334)], (0, 0, 0), UZ, 'fer_noir', 12, False)
for x in (-24, -44): K.boulon((x, -17-3*(x < -30), 329), UZ, 1.6, 'acier')
for y in (-20.4, -10): K.boite(XP-4, XP+4, y-1.8, y+1.8, ZP-6, ZP+14, 'fonte')
K.cyl((XP, -26, ZP), (XP, -5, ZP), 2, 'acier', 8); K.rev([(3.6, 0), (3.6, 2), (.4, 4)], (XP, -26, ZP), -UY, 'laiton', 8); K.fin()
bras = pivot('bras_priorite', (XP, -20, ZP))
dr = V((-math.cos(math.radians(70)), 0, math.sin(math.radians(70)))); no = V((dr.z, 0, -dr.x)); O = V((XP, -23.5, ZP))
K = Lot('Bras_emaille', base3(O, dr, no))
K.boite(14, 128, -1.2, 1.2, -9, 9, 'email_blanc'); K.boite(128, 158, -1.4, 1.4, -12, 12, 'encre_rouge')
for x in (40, 76, 112): K.boite(x-5, x+5, -1.6, -1.1, -9, 9, 'encre_rouge')
K.boite(56, 63, -1.8, -1.2, 3, 8, 'tole_rouillee'); K.boite(98, 106, -1.8, -1.2, -8, -3, 'tole_rouillee')
K.barreau((4, -2, 0), (142, -2, 0), 3, 2, 'fer_noir'); K.boite(-30, 16, -2.4, 2.4, -3, 3, 'fer_noir'); K.boite(-38, -24, -5, 5, -9, 9, 'fonte'); K.boite(-36, -26, -6, -5, -6, 6, 'laiton_mat')
K.rivets([(x, -2.2, z) for x in (20, 66, 90, 124, 136, 152) for z in (-7, 7)], (0, -1, 0), 1, 'bronze'); K.cyl((0, -3.4, 0), (0, 3.4, 0), 4.4, 'bronze', 12); K.fin(bras)
# tringle : deux moitiés renversées par un balancier, sous fourreau ; manivelle vers le bras et le gong
K = Lot('Tringle')
K.cyl((-18, -18, -1), (-18, -18, 68), 4.4, 'fonte', 9); K.cyl((-18, -18, 66), (-18, -18, 74), 5.2, 'fer_noir', 9)
K.cyl((-18, -18, 68), (-18, -18, 112), 1.5, 'acier', 7); K.cyl((-28, -5, 116), (-28, -5, 298), 1.5, 'acier', 7)
K.barreau((-30, -5, 114), (-16, -18, 114), 5, 3, 'laiton_mat', UY); K.cyl((-23, -20, 114), (-23, -4, 114), 1.4, 'acier', 7); K.barreau((-23, -6, 114), (-11, -4, 114), 4, 3, 'fonte'); K.rev([(2.6, 0), (1, 2.5)], (-23, -20, 114), -UY, 'laiton', 8)
K.barreau((-28, -5, 298), (-48, -22, 306), 2.6, 2, 'fer_noir', UY); K.barreau((-48, -22, 306), (XP+6, -22, ZP-3), 2.6, 2, 'fer_noir', UY)
for z in (160, 240): K.boite(-31, -25, -7, -3, z-2, z+2, 'fer_noir'); K.barreau((-27, -5, z), (-9, -7, z), 3, 2.4, 'fer_noir')
K.col(-32, -12, -22, -3, 0, 200); K.fin()

# ================================================================ GONG : disque martelé pendu à la potence, maillet tiré par la manivelle
GX, GY, GZ = -52., -36., 262.
K = Lot('Gong_potence'); K.barreau((-9, -10, 300), (GX, GY, 300), 4, 3.4, 'fer_noir'); K.barreau((-9, -10, 270), (GX+12, GY+8, 298), 3, 2.6, 'fer_noir', UY)
for x in (GX-13, GX+13): K.cyl((x, GY, 299), (x, GY, GZ+19), .7, 'acier', 4); K.boulon((x, GY, 299), UZ, 1.3, 'acier')
K.barreau((GX-15, GY, 301), (GX+15, GY, 301), 2.4, 2.4, 'fer_noir'); K.fin()
K = Lot('Gong'); F = [(.3, -1), (8, -1.4), (10, .6), (17, -.6), (21, .4), (23.5, -3.4), (24.5, -2.4), (22.4, 2), (12, 2.2), (.3, 1.6)]
K.rev([(r, z) for r, z in F], (GX, GY, GZ), -UY, 'bronze', 24, False)
K.rev([(5.2, -1.0), (4, -2.0), (.3, -2.0)], (GX, GY, GZ), -UY, 'acier_poli', 14, False)   # point d'impact évasé
K.rev([(14.4, -.9), (15.4, .3), (16.4, -.9)], (GX, GY, GZ), -UY, 'laiton_mat', 22, False)
for a in (PI/2+.55, PI/2-.55): K.boulon((GX+20*math.cos(a), GY-2.5, GZ+20*math.sin(a)), -UY, 1.6, 'fer_noir')
K.boite(GX-20, GX-6, GY-3.6, GY-2.4, GZ-16, GZ-12, 'fer_noir'); K.rivets([(GX-18, GY-3.8, GZ-14), (GX-8, GY-3.8, GZ-14)], -UY, 1, 'bronze')   # fêlure agrafée
K.fin()
maillet = pivot('maillet_gong', (GX+32, GY-9, GZ+28))
K = Lot('Maillet'); K.barreau((GX+32, GY-9, GZ+28), (GX+3, GY-9, GZ+2), 2.4, 1.8, 'fer_noir', UY); K.rev([(5, -4), (5.6, -3), (5.6, 3), (5, 4)], (GX+1.5, GY-9, GZ+.5), UY, 'fonte', 10); K.rev([(3.2, 0), (2.2, 2)], (GX+1.5, GY-5, GZ+.5), UY, 'acier_poli', 8); K.fin(maillet)
K = Lot('Maillet_support'); K.cyl((GX+32, GY-13, GZ+28), (GX+32, GY+9, GZ+28), 1.3, 'acier', 7); K.barreau((GX+32, GY+6, GZ+28), (-10, -6, GZ+36), 3.4, 3, 'fer_noir'); K.rev([(2.4, 0), (.4, 3)], (GX+32, GY-13, GZ+28), -UY, 'laiton', 8); K.fin()

# ================================================================ ancienne came pendue à un fil, et son crochet
CX, CY = -74., -6.
K = Lot('Crochet'); K.barreau((-8, -6, 232), (CX, CY, 232), 3, 3, 'fer_noir'); K.barreau((-8, -6, 208), (CX+28, CY, 231), 2.4, 2, 'fer_noir', UY); K.tube([(CX, CY, 232), (CX, CY, 236), (CX-4, CY, 235), (CX-4, CY, 229)], 1, 'acier', 5); K.fin()
K = Lot('Came_ancienne'); K.cyl((CX-4, CY, 237), (CX-3.4, CY, 160), .55, 'acier', 4)
pts = [( (11 if k % 16 in (0, 1, 2) else 8.4)*math.cos(k*2*PI/48+.4), (11 if k % 16 in (0, 1, 2) else 8.4)*math.sin(k*2*PI/48+.4)) for k in range(48)]
o = K.fin(); c = plaque('Came_vieille', [pts, cercle(0, 0, 2.2)], 2.6, base3((CX-3.4, CY, 154), UX, -UY), 'bronze', .2)
pl = plaque('Etiquette', [rectangle(12, 6, 1)], .5, base3((CX-3.4, CY-1.0, 143), UX, -UY), 'fer_blanc', .1); barre('Fil_etiquette', (CX-3.4, CY-1.0, 149), (CX-3.4, CY-1.0, 143), .5, 'acier', n=4)
pv = pivot('came_pendue', (CX-4, CY, 229), None, UY); attacher(o+[c, pl], pv); attacher([q for q in bpy.data.objects if q.name.startswith('Fil_etiquette')], pv); pv['libre'] = [3, .31, .05, .2]

# ================================================================ PLAQUE de priorité, essuyée à hauteur d'oeil
n = V((-.72, -.69, 0)).normalized(); M = pan((-24, -23, 165), n)
K = Lot('Plaque_priorite', M); K.boite(-31, 31, 0, 1.8, -21, 21, 'email_blanc'); K.boite(-32.4, 32.4, .6, 2.6, -22.4, 22.4, 'tole_rouillee')
K.rivets([(x, -.2, z) for x in (-28.2, 28.2) for z in (-18, 18)], (0, -1, 0), 1.6, 'acier')
K.boite(22, 31, -.25, 0, -21, -16, 'encre'); K.boite(-31, -26, -.25, 0, 15, 21, 'tole_rouillee'); K.fin()
panneau('qtm_priorite', M@V3((0, -.3, 0)), n, 60)
K = Lot('Bride_plaque'); [K.barreau((-9*n.x*0, -7, z), M@V3((0, 2, z-165)), 4, 3, 'fer_noir') for z in (152, 180)]; K.fin()
M2 = pan((-13.5, -5.6, 206), V((-.8, -.6, 0)))
plaque_id(M2@V3((0, -1.4, 0)), M2.to_3x3()@V3((0, -1, 0)), [('TIMBRE GUEUSE', 2.0), ('PROPRIÉTÉ DE LA FONDERIE', 1.1)], 18, 8)
K = Lot('Coffre_frappeur'); K.boite(-9, 11, -27, -12, 92, 132, 'peinture_verte'); K.boite(-10, 12, -28.5, -12, 132, 135, 'zinc'); K.boite(-7, 9, -28, -26.6, 96, 128, 'tole')
K.boite(-7, 9, -28.6, -28, 118, 121, 'fer_noir'); K.boite(4, 7, -30.4, -28, 108, 113, 'laiton'); K.rivets([(x, -28.2, z) for x in (-5, 7) for z in (99, 126)], (0, -1, 0), 1, 'bronze')
for z in (102, 122): K.cyl((-7.4, -28, z-4), (-7.4, -28, z+4), 1, 'acier', 6)
K.boite(-6, 2, -29.3, -27.8, 99, 104, 'tole_rouillee'); K.col(-10, 12, -29, -12, 92, 135); K.fin()
# strapontin du frappeur, rabattu contre le socle : assise polie, équerre
K = Lot('Strapontin'); K.boite(-4, 25, -37, -20, 50, 53, 'tole'); K.boite(0, 21, -36, -24, 52.6, 53.8, 'acier_poli'); K.barreau((2, -34, 50), (2, -15, 30), 3, 2.4, 'fer_noir', UX); K.barreau((19, -34, 50), (14, -15, 30), 3, 2.4, 'fer_noir', UX)
K.barreau((9, -23, 51), (4, -13, 51), 4, 3, 'fer_noir'); K.rivets([(x, -37.2, 51.5) for x in (-1, 10, 22)], (0, -1, 0), 1, 'bronze'); K.col(-4, 25, -37, -20, 44, 54); K.fin()
ancre('assise', (10, -28, 54), (0, -1, 0))
K = Lot('Burette_crochet'); K.tube([(7, -8, 188), (21, -12, 188), (23, -12, 183), (21, -12, 180)], .8, 'acier', 5); K.rev([(5, 162), (5, 171), (1.8, 176), (1.4, 179)], (21.6, -12, 0), UZ, 'cuivre', 9); K.tube([(21.6, -12, 178), (21.6, -12, 182)], .6, 'laiton', 5); K.tube([(21.6, -14, 171), (21.6, -22, 180)], .6, 'laiton', 5); K.fin()
K = Lot('Bague_alerte'); K.rev([(13, 149), (14.2, 150), (14.2, 160), (13, 161)], (0, 0, 0), UZ, 'peinture_rouge', 14, False); K.fin()
# coulures de suie et graisse au pied, chiffon de mailles oublié
K = Lot('Traces'); K.boite(14.6, 15.4, -4, 5, 100, 160, 'encre'); K.boite(-4, 5, -15.6, -14.4, 40, 74, 'encre'); K.fin()

# ================================================================ cycles
def frappe(t, temps):
    """angle du marteau : la came lève la queue, le ressort jette la tête, rebond"""
    a = 0.
    for tk in temps:
        u = t-tk
        if -.16 <= u < -.03: a = -17*lisse01(-.16, -.03, u)
        elif -.03 <= u < 0: a = -17+(17+4.6)*lisse01(-.03, 0, u)
        elif 0 <= u < .09: a = 4.6*(1-lisse01(0, .035, u))-2.2*math.sin(PI*min(1, u/.09))*lisse01(0, .035, u)
    return a
def repos(t):
    tourner(mg, x=0); tourner(ma, x=0); tourner(maillet, y=.6*math.sin(2*PI*t)); tourner(bras, y=.5*math.sin(2*PI*t))
def travail(t):
    tourner(mg, x=frappe(t, T_G)); tourner(ma, x=frappe(t, T_A)); tourner(cames, x=360*t); tourner(sortie, x=-360*t*54/18)
def tombe(t):
    f = lisse01(0, .28, t); f = f+.06*math.sin(PI*max(0, min(1, (t-.28)/.14)))*(t > .28)
    tourner(bras, y=-70*f)
    a = 0.
    for tk in (.4, .6, .8):
        u = t-tk
        if -.1 <= u < -.025: a = -18*lisse01(-.1, -.025, u)
        elif -.025 <= u < 0: a = -18+(18+4)*lisse01(-.025, 0, u)
        elif 0 <= u < .08: a = 4*(1-lisse01(0, .05, u))
    tourner(maillet, y=a)
cycle('repos', 4., repos); cycle('travail', 4., travail); cycle('bras', 3.6, tombe, boucle=False)

# ================================================================ émetteurs et ancres
K = Lot('Echappement'); Pe = coudes([(XT+2, YT+10, 108), (XT+2, YT+18, 120), (XT+2, YT+18, 360), (-52, 48, 372), (-52, 48, 505), (-60, 48, 515)], 10)
K.tube(Pe, 3.6, 'cuivre', 8); K.rev([(3.8, 0), (6, 5), (6, 6)], (-60, 48, 515), V((-.7, 0, .7)), 'fer_noir', 10)
for z in (180, 268): K.barreau((XT+2, YT+18, z), (-7, 9, z), 2.6, 2, 'fer_noir')
mk._bride(K, (XT+2, YT+18, 200), UZ, 3.8); K.fin()
vapeur((-62, 48, 517), (-.4, 0, 1), .9, .14, 1.2, 'vapeur', .05)
ancre('interaction', (-66, 19, 74), (0, -1, 0), action='vanne_timbre')
ancre('interaction', M@V3((0, -12, 0)), n, action='lire_priorite')
ancre('poste', (-95, -55, 0), (.75, .66, 0), metier='frappeur de timbre')
ancre('accroche', (-57, 46, 430), (0, 1, 0), sorte='lanterne')
ancre('accroche', (-74, CY, 232), (-1, 0, 0), sorte='came')
exporter(dict(titre='Timbre du carrefour', resume='Deux cloches, un arbre à cames et le bras qui tombe avant le convoi.', fiche='docs/ville/strates/etage-de-cendre.md'), au_sol=True, taille=(0, 0, 520), tolerer=('Ampoule', 'Filament'))
