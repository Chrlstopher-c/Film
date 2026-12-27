"""Rame du rail aérien (VIL-TRANS-RAIL, BES-ROUL-LOCO) : la Bouillotte « 212 » sans foyer et deux voitures suspendues. 26 m.
Repère : z = 0 au contact des galets (dessus de l'aile basse du rail), l'avant regarde -Y. Le rail occupe |x| < 17 entre z = -8 et 76 ;
sous les membrures et les gouttières de la travée, tout ce qui s'écarte du rail reste sous z = 40 ; demi-largeur 138.
Énergie : eau surchauffée à 16 bar dans la cuve couchée (achetée à l'Artère, trompe de proue) -> dôme de prise -> deux cylindres
-> bielle, vilebrequin, pignon z18 -> roue z45 module 8 sur l'essieu du galet -> bielle d'accouplement -> galets sur le rail.
Chaleur perdue : échappement dans la bâche (condensats), trop-plein en panache blanc, huile qui goutte des galets.
Entretien : trappes, graisseurs, levier de régulateur, soupapes plombées, sablière et frein à main à la queue.
Les voitures chauffent leurs bancs par la même eau ; elles pendent à des bogies porteurs par des axes d'équilibre.
La réserve de chauffe pend en ventre sous la première voiture. La plate-forme de fret est ouverte : poutre faîtière et tirants en A.
À bord : des Ouvrés assis ou tenus aux poignées devant la cloison de lampes ; sur la plate-forme, une jante de volant brute de coulée."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from archi import Lot; from export import exporter
demarrer('rame_aerienne', 'vehicule', tol=.45)
import base, meca
_txt = base.texte
def texte(t, Mx, h, mat='encre', ep=.02):
    o = _txt(t, Mx, h, mat, ep); o.data.resolution_u = 1; o.data.extrude = .03; return o
base.texte = meca.texte = texte
_vis = meca.vis
def vis(p, n, r=.3, mat='acier', tete='carree', rondelle=True): return _vis(p, n, r, mat, tete, False)
base.vis = meca.vis = vis
pi = math.pi; G = 'fer_noir'; BR = 'laiton_mat'; ROUG = 'peinture_rouge'; VERT = 'peinture_verte'; ZN = 'zinc'
rng = np.random.default_rng(212)


def coque(L, ring, y0, y1, mat, caps=True):
    """section (x, z) sens direct vue de face, extrudée en Y"""
    n = len(ring); V = [(x, y0, z) for x, z in ring]+[(x, y1, z) for x, z in ring]
    F = [(i, n+i, n+(i+1) % n, (i+1) % n) for i in range(n)]
    if caps: F += [tuple(range(n)), tuple(range(2*n-1, n-1, -1))]
    L.add(mat, V, F)


def bande_toit(prof, ep): return prof+[(x, z-ep) for x, z in prof[::-1]]


def tube(L, pts, r, mat, n=7, bouts=True): L.tube(coudes(pts, max(r*2.5, 6)), r, mat, n, bouts=bouts)


# ===================== 0. TOIT, SECTION DES VOITURES =====================
# deux voûtes de part et d'autre, gorge centrale sous le rail (les étriers passent dedans)
TOIT = [(136, -16), (131, -2), (116, 14), (93, 23), (68, 25), (49, 16), (37, -8), (31, -34), (-31, -34), (-37, -8), (-49, 16), (-68, 25), (-93, 23), (-116, 14), (-131, -2), (-136, -16)][::-1]   # de gauche à droite
FL = -200.  # plancher au niveau du quai (7 m au-dessus des Presses)


def ztoit(x):
    xs = [p[0] for p in TOIT]; zs = [p[1] for p in TOIT]; return float(np.interp(x, xs, zs))


# ===================== 1. BOGIES =====================
AXES = []   # pivots d'essieux


def galet(L, c):
    """galet de roulement r 18, bandage d'acier poli, voile à trous"""
    s = math.copysign(1, c[0])
    A = repere((c[0]-s*3, c[1], c[2]), (s, 0, 0))
    tour('Galet', [(4, 0), (15.5, 0), (18, .8), (18, 5.2), (15.5, 6), (4, 6)], A, 'acier', 10)
    tour('Moyeu', [(0, -1.5), (5.5, -1.5), (5.5, 8), (0, 8.5)], A, BR, 6)
    B = Lot('Voile', A)
    for i in range(3):
        a = 2*pi*i/3+.4; B.barreau((4*math.cos(a), 4*math.sin(a), 6.2), (15*math.cos(a), 15*math.sin(a), 6.2), 3, 1.2, G, haut=UZ)
    B.fin()


def bogie(nom, yc, moteur=0, suspente=True):
    """bogie à quatre galets à cheval sur l'aile basse ; moteur = +1/-1 : côté des engrenages"""
    L = Lot(nom)
    for s in (1, -1):
        # joue d'étrier : découpée, sous z = 34
        pts = [(yc-52, -20), (yc-52, 10), (yc-44, 26), (yc-24, 32), (yc-10, 16), (yc+10, 16), (yc+24, 32), (yc+44, 26), (yc+52, 10), (yc+52, -20), (yc+34, -34), (yc-34, -34)]
        trou = [(yc-12, -20), (yc+12, -20), (yc+6, 0), (yc-6, 0)]
        plaque(nom+'_joue', [pts, trou], 4, base3((s*21, 0, 0), UY, UX), 'fonte', .5)
        L.boulon((s*23.3, yc-42, 6), (s, 0, 0), 2.4, 'acier'); L.boulon((s*23.3, yc+42, 6), (s, 0, 0), 2.4, 'acier')
        L.rivets([(s*23.2, yc+d, z) for d in (-40, -26, 26, 40) for z in (-24,)], (s, 0, 0), 1.6, BR, True)
        for dy in (-24, 24):
            L.cyl((s*9, yc+dy, 18), (s*19.5, yc+dy, 18), 4.2, 'acier_poli', 8)
            L.cyl((s*23, yc+dy, 18), (s*24.6, yc+dy, 18), 5.5, 'bronze', 10); L.cyl((s*23, yc+dy+7, 24), (s*23, yc+dy+7, 31), 1.4, 'laiton', 6)
        # galet de guidage : empêche l'étrier de décrocher du rail
        for dy in (-34, 34):
            L.rev([(3.4, -4), (3.8, 0), (3.4, 4)], (s*19.6, yc+dy, -5), (0, 0, 1), 'acier', 10)
            L.boite(min(s*20, s*23), max(s*20, s*23), yc+dy-3, yc+dy+3, -12, -8, G)
    L.boite(-23, 23, yc-20, yc+20, -30, -12, G); L.boite(-23, 23, yc-23, yc-20, -24, -16, 'acier')
    L.rivets([(u, yc-20.2, -21) for u in (-17, -8, 8, 17)], (0, -1, 0), 1.6, 'acier', True)
    L.fin()
    for j, dy in enumerate((-24, 24)):
        P = pivot(f'{nom}_essieu_{j}', (0, yc+dy, 18)); AXES.append(P)
        with pris(P):
            for s in (1, -1): galet(None, (s*13, yc+dy, 18))


def suspente(yc, car):
    """axe d'équilibre sous le bogie et chape boulonnée au toit"""
    L = Lot('Suspente')
    L.cyl((0, yc-28, -23), (0, yc+28, -23), 5, 'acier', 10)
    for d in (-28, 28): L.rev([(8, -3), (8, 3)], (0, yc+d, -23), UY, 'bronze', 10)
    for d in (-12, 12):
        for s in (1, -1): L.boite(min(s*18, s*24), max(s*18, s*24), yc+d-4, yc+d+4, -40, -26, G)
        L.boite(-26, 26, yc+d-4, yc+d+4, -40, -34, G)
    L.boite(-30, 30, yc-22, yc+22, -38, -33, 'acier')
    L.rivets([(u, v, -33) for u in (-24, -8, 8, 24) for v in (yc-18, yc+18)], (0, 0, 1), 1.8, BR, True)
    L.fin(car)


# ===================== 2. VOITURES =====================
def baies_fen(y0, y1, larg, ecart, z0=-138, z1=-62, arc=True):
    """contours de fenêtres (plan y,z), arrondies en tête"""
    out = []; n = max(1, int((y1-y0+ecart)//(larg+ecart))); pas = (y1-y0+ecart)/n; w = pas-ecart
    for i in range(n):
        a = y0+i*pas; b = a+w; m = (a+b)/2; r = w/2
        c = [(a, z0), (b, z0), (b, z1-(r*.55 if arc else 0))]
        if arc: c += [(m+r*math.cos(t), z1-r*.55+r*.55*math.sin(t)) for t in np.linspace(0.25, pi-.25, 6)]
        c += [(a, z1-(r*.55 if arc else 0))]
        out.append((a, b, z0, z1, c))
    return out


def fenetre_habillee(L, Lv, s, a, b, z0, z1, cont, k):
    """encadrement de laiton, croisillon, vitre (ambrée, sale, ou tôle de remplacement)"""
    x = s*134.4
    pts = [(x, p[0], p[1]) for p in cont]; pts += [pts[0]]
    L.tube(pts, 2.0, BR, 5, ferme=False)
    m = (a+b)/2
    L.boite(x-.9, x+.9, m-1.2, m+1.2, z0, z1-10, BR)
    L.boite(x-.9, x+.9, a+2, b-2, z0+(z1-z0)*.62, z0+(z1-z0)*.62+2.2, BR)
    L.boite(min(x-s*1, x+s*5), max(x-s*1, x+s*5), a-3, b+3, z0-5, z0-.5, 'acier')   # appui de fenêtre usé
    for q in (a+4, b-4): L.rivets([(x+s*2.2, q, z0+4), (x+s*2.2, q, z1-24)], (s, 0, 0), 1.3, BR, True)
    xv = s*131.0
    if k % 7 == 3:       # carreau remplacé par de la tôle vissée
        Lv.boite(xv-.6, xv+.6, a, b, z0, z1-6, 'tole_rouillee')
        for q in ((a+6, z0+6), (b-6, z0+6), (a+6, z1-20), (b-6, z1-20)): L.boulon((x-s*1.2, q[0], q[1]), (s, 0, 0), 2, 'acier')
    elif k % 5 == 2:
        Lv.boite(xv-.4, xv+.4, a, m-1, z0, z1-6, 'verre')  # un vantail ouvert
    else:
        Lv.boite(xv-.4, xv+.4, a, b, z0+(z1-z0)*.62, z1-6, 'verre')
        if k % 3 == 1: Lv.boite(xv-.4, xv+.4, a, m, z0, z0+(z1-z0)*.62, 'verre')
    if k % 4 == 0:        # store à lames à moitié baissé
        Lv.boite(s*130.3-.8, s*130.3+.8, a-2, b+2, z1-14, z1-6, 'fer_blanc')


def flanc(nom, s, y0, y1, fens, porte, coul):
    """paroi percée : bas peint, haut de tôle, ceinture de laiton"""
    holes = [f[4] for f in fens]
    if porte: py0, py1 = porte; holes.append([(py0, FL), (py1, FL), (py1, -30), (py0, -30)])
    # bas de caisse et pan haut : deux tôles séparées par la ceinture
    bas = [(y0, -212), (y1, -212), (y1, -142), (y0, -142)]
    if porte:
        py0, py1 = porte
        for a, b in ((y0, py0), (py1, y1)):
            if b-a > 2: plaque(nom+'_bas', [[(a, -212), (b, -212), (b, -142), (a, -142)]], 4.5, base3((s*132, 0, 0), UY, UX), coul, .5)
    else: plaque(nom+'_bas', [bas], 4.5, base3((s*132, 0, 0), UY, UX), coul, .5)
    out = [(y0, -142), (y1, -142), (y1, -14), (y0, -14)]
    if porte:
        py0, py1 = porte
        morc = [(y0, py0), (py1, y1)]
    else: morc = [(y0, y1)]
    for a, b in morc:
        if b-a < 3: continue
        hh = [f[4] for f in fens if f[0] >= a and f[1] <= b]
        plaque(nom+'_haut', [[(a, -142), (b, -142), (b, -14), (a, -14)]]+hh, 3.6, base3((s*132, 0, 0), UY, UX), 'tole', .5)
    if porte: plaque(nom+'_imposte', [[(porte[0], -30), (porte[1], -30), (porte[1], -14), (porte[0], -14)]], 3.6, base3((s*132, 0, 0), UY, UX), 'tole', .4)
    L = Lot(nom+'_ceinture')
    for a, b in morc:
        x = s*135.5
        L.boite(min(x, s*132), max(x, s*132), a, b, -147, -138, BR)
        L.boite(min(s*134, s*132), max(s*134, s*132), a, b, -214, -206, G)
        L.boite(min(s*134, s*132), max(s*134, s*132), a, b, -22, -13, G)
        L.couture((s*134.6, a+8, -132), (s*134.6, b-8, -132), 24, 1.6, BR, (s, 0, 0), True)
        L.couture((s*134.4, a+8, -205), (s*134.4, b-8, -205), 30, 1.8, 'bronze', (s, 0, 0), True)
        L.couture((s*133.9, a+8, -20), (s*133.9, b-8, -20), 28, 1.5, G, (s, 0, 0), True)
        # montants rivetés tous les 90 : ossature visible
        for q in np.arange(a+6, b-3, 118):
            L.boite(min(s*134, s*132), max(s*134, s*132), q-2, q+2, -210, -148, G)
            L.rivets([(s*134.3, q, z) for z in (-196, -180, -164)], (s, 0, 0), 1.5, G, True)
    L.fin()
    Lf = Lot(nom+'_fen'); Lv = Lot(nom+'_vitres')
    for k, f in enumerate(fens): fenetre_habillee(Lf, Lv, s, f[0], f[1], f[2], f[3], f[4], k+int(y0/97)+(3 if s > 0 else 0))
    Lf.fin(); Lv.fin()


def habillage_flanc(s, spans, portes):
    """sous la ceinture : la conduite chaude passe dehors, sur colliers ; à chaque porte un fanal grillagé"""
    L = Lot('Habillage')
    for a, b in spans:
        if b-a < 40: continue
        L.cyl((s*136.6, a+10, -206), (s*136.6, b-10, -206), 3.4, 'cuivre', 7)
        for q in np.arange(a+22, b-14, 74):
            L.boite(min(s*133, s*140), max(s*133, s*140), q-2.5, q+2.5, -211, -201, G)
        for q in (a+10, b-10):
            L.cyl((s*136.6, q, -206), (s*133, q, -206), 3.4, 'cuivre', 7); L.cyl((s*136.6, q, -206), (s*136.6, q, -194), 1.2, BR, 5)
            L.boite(min(s*135.5, s*138), max(s*135.5, s*138), q-6, q+6, -194, -192, ROUG)
    for a, b in portes:
        for q in (a-11, b+11):
            L.boite(min(s*133, s*139.5), max(s*133, s*139.5), q-5, q+5, -78, -52, ('lueur', 1.6))
            L.boite(min(s*133, s*140), max(s*133, s*140), q-7, q+7, -52, -47, G); L.boite(min(s*133, s*140), max(s*133, s*140), q-7, q+7, -83, -78, BR)
    L.fin()


def porte_coulissante(s, y0, y1, coul, nom, parent):
    L = Lot(nom)
    x = s*136.5
    plaque(nom+'_vantail', [[(y0-4, FL+1), (y1+4, FL+1), (y1+4, -34), (y0-4, -34)], rectangle((y1-y0)-30, 66, 14, (y0+y1)/2, -84)], 3.2, base3((x, 0, 0), UY, UX), coul, .4)
    L.boite(s*137-.5, s*137+.5, y0+9, y1-9, -116, -52, 'vitre_sale')
    L.tube([(s*138, (y0+y1)/2-(y1-y0)/2+16, -116), (s*138, y0+16, -52)], 1.6, BR, 5)
    L.boite(min(x, s*139), max(x, s*139), y0-18, y1+18, -30, -23, G)                               # rail de porte
    for q in (y0+12, y1-12):
        L.cyl((s*137.5, q, -27), (s*139.5, q, -27), 5.5, 'acier', 10); L.boite(min(s*136, s*138.5), max(s*136, s*138.5), q-2.5, q+2.5, -46, -28, 'fonte')
    hy = y0+9 if s > 0 else y1-9
    L.tube([(s*137, hy, -132), (s*138.4, hy, -132), (s*138.4, hy, -96), (s*137, hy, -96)], 1.8, 'laiton', 6)   # poignée
    for z in (-190, -172, -154): L.boite(min(x, s*138.6), max(x, s*138.6), y0+2, y1-2, z, z+3, 'acier')            # lames anti-choc
    L.couture((s*138.2, y0+6, -40), (s*138.2, y1-6, -40), 16, 1.3, BR, (s, 0, 0), True)
    L.boite(min(s*133, s*137), max(s*133, s*137), y0-2, y1+2, FL-12, FL-6, 'acier_poli')              # seuil poli par les pieds
    L.fin(parent)


def toit_voiture(y0, y1, nom, rust=0):
    L = Lot(nom+'_toit'); coque(L, bande_toit(TOIT, 5), y0, y1, ZN);
    pas = 100
    for i, y in enumerate(np.arange(y0+6, y1-4, pas)):
        coque(L, bande_toit([(x, z+1.3) for x, z in TOIT], 2.6), y, y+5, G if i % 3 else 'tole_rouillee', False)
    # gouttières de rive, cuivre
    for s in (1, -1):
        L.cyl((s*135.4, y0, -18), (s*135.4, y1, -18), 3.4, 'cuivre', 7)
        for y in np.arange(y0+25, y1, 140):
            L.boite(min(s*134, s*139), max(s*134, s*139), y-2, y+2, -23, -17, G)
    L.fin()


def rustine_toit(x0, x1, y0, y1, mat, nom):
    L = Lot(nom); xs = np.linspace(x0, x1, 5); prof = [(x, ztoit(x)+2.2) for x in xs]; coque(L, bande_toit(prof, 1.4), y0, y1, mat)
    for x, z in prof[::2]:
        for y in (y0+4, y1-4): L.rivets([(x, y, z+.2)], (0, 0, 1), 1.8, 'acier', True)
    L.fin()


def champignon(p, r=11, mat=BR):
    x, y = p; z = ztoit(x); L = Lot('Aerateur')
    L.cyl((x, y, z-3), (x, y, z+6), r*.45, 'tole', 8); L.rev([(r, 0), (r*.8, 3), (.5, 6.5)], (x, y, z+5), UZ, mat, 10); L.fin()


def affiche(p, n, lignes, w, h):
    F = base3(p, UZ.cross(V3(n)), n); plaque('Plaque_id', [rectangle(w, h, 4)], 1.2, F, 'peinture_noire', .3)
    k = len(lignes)
    for i, (t, sz) in enumerate(lignes): texte(t, F@Matrix.Translation((0, h*(.5-(i+.5)/k)*.9, .58)), sz, 'email_blanc').data.extrude = .12
    for sx in (-1, 1): vis(F@V3((sx*(w/2-4), 0, .7)), n, 1.6, BR)


def pignon_bout(y, s_av, nom, portes=True):
    """paroi d'extrémité (plan x, z) suivant la section du toit ; s_av = -1 : regarde l'avant"""
    cont = [(-134, -212), (134, -212), (134, -16)]+[(x, z-4) for x, z in TOIT[::-1] if -128 < x < 128]+[(-134, -16)]
    holes = [rectangle(52, 62, 12, s*84, -92) for s in (1, -1)]+[rectangle(44, 190, 8, 0, -135)]
    plaque(nom, [cont]+holes, 4.5, base3((0, y, 0), UX, -UY), VERT, .6)
    L = Lot(nom+'_cadres')
    for s in (1, -1):
        L.tube([(s*84-26, y+s_av*3, -123), (s*84+26, y+s_av*3, -123), (s*84+26, y+s_av*3, -61), (s*84-26, y+s_av*3, -61), (s*84-26, y+s_av*3, -123)], 2, BR, 5)
        L.boite(s*84-24, s*84+24, y-.5, y+.5, -119, -63, 'vitre_sale')
    L.boite(-26, 26, y+s_av*2.4-1.4, y+s_av*2.4+1.4, -40, -34, G)
    for x in (-24, 24): L.boite(x-2, x+2, y+s_av*2.4-1, y+s_av*2.4+1, FL, -40, G)
    L.couture((-126, y+s_av*2.6, -206), (126, y+s_av*2.6, -206), 24, 1.6, BR, (0, s_av, 0), True)
    L.couture((-126, y+s_av*2.6, -24), (-40, y+s_av*2.6, -24), 20, 1.5, BR, (0, s_av, 0), True)
    L.couture((40, y+s_av*2.6, -24), (126, y+s_av*2.6, -24), 20, 1.5, BR, (0, s_av, 0), True)
    L.fin()


def interieur(y0, y1, parent):
    """plancher, banc dos à dos sur la conduite chaude, barres, poignées, lampes"""
    L = Lot('Interieur')
    L.boite(-130, 130, y0, y1, -212, -200, 'plaque_sol')
    for y in np.arange(y0+20, y1, 130):
        coque(L, bande_toit([(x, z-5.2) for x, z in TOIT[1:-1]], 4), y, y+5, BR, False)
    # banc central à deux faces
    for s in (1, -1):
        L.boite(min(s*6, s*34), max(s*6, s*34), y0+40, y1-40, -157, -150, 'fer_blanc'); L.boite(min(s*6, s*13), max(s*6, s*13), y0+40, y1-40, -154, -90, 'peinture_creme')
        for y in np.arange(y0+52, y1-40, 82): L.boite(min(s*8, s*30), max(s*8, s*30), y, y+4, -201, -156, G)
        L.cyl((s*14, y0+40, -172), (s*14, y1-40, -172), 6, 'cuivre', 8)        # conduite chaude sous l'assise
        L.boite(s*34-.8, s*34+.8, y0+40, y1-40, -155, -152, 'acier_poli')
    for y in np.arange(y0+60, y1-20, 190):
        for x in (-42, 42):
            L.cyl((x, y, FL), (x, y, -34), 2.2, 'laiton', 6)
        for x in (-92, 92):
            z = ztoit(x)-3
            L.cyl((x, y+40, z), (x, y+40, z-36), .9, 'mailles', 5); L.rev([(7, -1.5), (7, 1.5)], (x, y+40, z-42), UY, BR, 8, False)
    for x in (-70, 70):
        L.boite(x-6, x+6, y0+20, y1-20, ztoit(x)-9, ztoit(x)-6.5, ('lueur', 1.3))   # réglette ambre sous la voûte
    for y in np.arange(y0+110, y1-40, 190):
        for x in (-104, 104):
            z = ztoit(x)-6
            L.cyl((x, y, z), (x, y, z-10), 1.2, 'laiton', 6); L.rev([(2, 0), (7, -6), (6, -12), (1, -15)], (x, y, z-9), UZ, 'lampe', 8)
    L.fin(parent)


def usager(L, x, y, assis, k, voir):
    """un Ouvré transporté : buste en trapèze, palier d'épaules, cou mince, tête selon le métier, yeux allumés vers la vitre"""
    corps = ('fer_noir', 'peinture_noire', 'tole_rouillee', 'fer_noir', 'peinture_rouge', 'bronze')[k % 6]
    zb = -148. if assis else -146.
    h = 34+6*(k % 3); zs = zb+h
    larg = 26+3*(k % 3)
    coque(L, [(x-11, zb), (x+11, zb), (x+15, zs), (x-15, zs)], y-larg*.75, y+larg*.75, corps)
    L.boite(x-8, x+8, y-larg, y+larg, zs-7, zs+1, BR if k % 3 == 0 else G)
    L.cyl((x, y, zs), (x, y, zs+9), 3.5, 'acier_poli', 5)
    zt = zs+8
    if k % 3 == 0:      # tête-cloche
        L.rev([(13, 0), (14, 9), (10, 19), (2, 24)], (x, y, zt), UZ, BR if k % 2 == 0 else 'tole', 8); rt = 13.6
    elif k % 3 == 1:    # tête-chaudron couchée
        L.cyl((x-12, y, zt+12), (x+12, y, zt+12), 13, 'cuivre', 9); rt = 12.2
    else:               # tête-lanterne carrée
        L.boite(x-11, x+11, y-13, y+13, zt, zt+21, corps); L.boite(x-13, x+13, y-15, y+15, zt+21, zt+25, BR); rt = 11.2
    for dy in (-5.5, 5.5):
        xe = x+voir*rt; L.boite(xe-.8, xe+.8, y+dy-3, y+dy+3, zt+9, zt+14, ('lueur', 2.6))
    for s_ in (1, -1):   # bras : sur les genoux, ou levé vers la barre
        bout = (x+voir*13, y+s_*10, zb+6) if (assis or s_ > 0 or k % 2) else (x, y+s_*(larg+6), -60)
        L.cyl((x, y+s_*(larg-2), zs-4), bout, 3.2, 'acier', 5)


def voyageurs(y0, y1, parent, graine, trous=()):
    L = Lot('Voyageurs'); R_ = np.random.default_rng(graine); k = graine
    for s in (1, -1):
        y = y0+34
        while y < y1-30:
            k += 1
            if not any(a-24 < y < b+24 for a, b in trous.get(s, ()) if trous):
                assis = R_.random() < .12
                usager(L, s*(26 if assis else float(R_.integers(96, 112))), y, assis, k, s)
            y += float(R_.integers(60, 92))
        # cloison de lampes au-dessus du dossier : les silhouettes se découpent dessus
        y = y0+44
        while y < y1-70:
            w = float(R_.integers(46, 78)); w = min(w, y1-44-y)
            L.boite(min(s*.5, s*4), max(s*.5, s*4), y, y+w, -94, -48, ('lueur', float(R_.choice((.35, .6, .85)))))
            L.boite(min(s*.5, s*6), max(s*.5, s*6), y-3, y, -112, -40, BR)
            y += w+9
    L.fin(parent)


def bas_de_caisse(y0, y1, parent, graine, libre=None):
    """châssis, caisses, réservoirs, timonerie, vue d'en bas"""
    L = Lot('Chassis')
    for s in (1, -1):
        L.boite(min(s*104, s*116), max(s*104, s*116), y0+10, y1-10, -228, -212, G)
        L.couture((s*116.1, y0+20, -220), (s*116.1, y1-20, -220), 32, 1.8, BR, (s, 0, 0), True)
    for y in np.arange(y0+30, y1-20, 120):
        L.boite(-116, 116, y-5, y+5, -224, -212, G)
    # tirants en tôle larmée et barres
    L.boite(-6, 6, y0, y1, -230, -224, 'acier')
    L.fin(parent)
    R_ = np.random.default_rng(graine); L = Lot('Caisses_basses')
    y = y0+80
    while y < y1-90:
        k = int(R_.integers(0, 3)); s = R_.choice((-1, 1)); w = 60+R_.integers(0, 30)
        if libre and y+w > libre[0] and y < libre[1]: y = libre[1]; continue
        if k == 0:
            L.rev([(12, 0), (26, 8), (28, 14), (28, w), (26, w+6), (12, w+14)], (s*58, y, -250), UY, 'tole', 12)
            for d in (20, w-6): L.rev([(29, -3), (29, 3)], (s*58, y+d, -250), UY, BR, 12, False); L.boite(s*58-30, s*58+30, y+d-3, y+d+3, -230, -224, G)
        elif k == 1:
            L.boite(s*62-30, s*62+30, y, y+w, -256, -226, 'tole_rouillee'); L.boite(s*62-33, s*62+33, y+4, y+w-4, -260, -256, G)
            for d in (10, w-10): L.boite(s*(62+30)-1.5, s*(62+30)+1.5, y+d-3, y+d+3, -252, -230, 'acier')
        else:
            L.cyl((s*40, y, -238), (s*40, y+w, -238), 5, 'laine_laitier', 9); L.cyl((s*55, y, -240), (s*55, y+w, -240), 3.2, 'cuivre', 7)
            L.cyl((s*40, y+w*.5, -238), (s*40, y+w*.5, -258), 3, 'laiton', 7); L.rev([(8, -1.5), (8, 1.5)], (s*40, y+w*.5, -258), UZ, ROUG, 8)
        if k != 0:
            xs = s*62 if k == 1 else s*47
            for d in (8, w-8): L.boite(xs-12, xs+12, y+d-2, y+d+2, -240, -212, G)
        y += w+50+int(R_.integers(0, 40))
    tube(L, [(-84, y0+2, -226), (-84, y1-2, -226)], 3, 'cuivre', 6)
    tube(L, [(84, y0+2, -222), (84, y1*.5+y0*.5, -222), (84, y1*.5+y0*.5, -240), (84, y1-2, -240)], 2.2, 'acier', 6)
    L.fin(parent)


def ballon(y0, y1):
    """réserve d'eau chaude des bancs : pendue en ventre, sanglée aux longerons"""
    L = Lot('Ballon'); r = 42.; zc = -266.
    L.rev([(10, -20), (30, -12), (r, 0), (r, y1-y0), (30, y1-y0+12), (10, y1-y0+20)], (0, y0, zc), UY, 'cuivre', 18)
    for y in np.linspace(y0+16, y1-16, 4):
        L.rev([(r+2.6, -6), (r+2.6, 6)], (0, y, zc), UY, G, 18, False)
        for s in (1, -1):
            L.boite(min(s*(r+1), s*(r+7)), max(s*(r+1), s*(r+7)), y-5, y+5, zc, -222, G); L.boite(min(s*(r+1), s*108), max(s*(r+1), s*108), y-5, y+5, -228, -222, G)
            L.boulon((s*(r+7), y, zc+4), (s, 0, 0), 3, BR)
    for s in (1, -1):
        L.tube([(s*r, y0+50, zc), (s*66, y0+50, zc), (s*66, y0+50, -230), (s*84, y0+50, -226)], 3.6, 'laiton', 7)
        L.cyl((s*66, y0+50, zc), (s*80, y0+50, zc), 1.4, BR, 5); L.rev([(8, -1.5), (8, 1.5)], (s*80, y0+50, zc), UX, ROUG, 9)
    L.fin()


def voiture(nom, y0, y1, portes, coul, coul_porte, ybogies, car):
    with pris(car):
        for s, (py0, py1) in zip((1, -1), portes):
            fens = []
            for a, b in ((y0+22, py0-26), (py1+26, y1-22)):
                if b-a > 50: fens += baies_fen(a, b, 62, 16)
            flanc(f'{nom}_{"d" if s > 0 else "g"}', s, y0, y1, fens, (py0, py1), coul)
            porte_coulissante(s, py0, py1, coul_porte, f'{nom}_porte_{s}', None)
            habillage_flanc(s, ((y0, py0-20), (py1+20, y1)), ((py0, py1),))
        pignon_bout(y0+3, -1, nom+'_av'); pignon_bout(y1-3, 1, nom+'_ar')
        toit_voiture(y0-6, y1+6, nom)
        interieur(y0+6, y1-6, None); voyageurs(y0+6, y1-6, None, 7, {1: (portes[0],), -1: (portes[1],)}); bas_de_caisse(y0, y1, None, int(y0) % 977, (-140, 270)); ballon(-110, 230)
        for yb in ybogies: suspente(yb, None)
    for yb in ybogies: bogie(f'{nom}_bogie{int(yb)}', yb)


CAI1 = pivot('caisse1', (0, 50, -23)); CAI2 = pivot('caisse2', (0, 720, -23))

# --- voiture 1 : la relève (longue, portes décalées)
voiture('V1', -340, 450, ((-300, -200), (290, 390)), VERT, 'peinture_bleue', (-150, 270), CAI1)
with pris(CAI1):
    rustine_toit(58, 122, -60, 40, 'tole_rouillee', 'Rustine1'); rustine_toit(-118, -70, 170, 260, 'cuivre', 'Rustine2')
    for p in ((70, -270), (-70, -100), (70, 90), (-70, 330), (70, 380)): champignon(p)
    champignon((-84, 40), 15, 'tole')
    L = Lot('Lanterneau')
    for x in (-86, 86):
        z = ztoit(x); L.boite(x-18, x+18, -40, 130, z-4, z+7, 'tole'); L.boite(x-21, x+21, -44, 134, z+7, z+10, ZN)
        for y in np.arange(-32, 126, 16): L.boite(x+math.copysign(18.4, x)-.6, x+math.copysign(18.4, x)+.6, y, y+10, z-.5, z+4.5, 'lueur' if False else 'verre_ambre')
    L.fin()
    affiche((134.8, 45, -171), (1, 0, 0), [('PAYEZ OU', 16), ('DESCENDEZ', 16), ('0,3 TH', 11)], 140, 50)
    affiche((-134.8, 130, -171), (-1, 0, 0), [('LE PLUS FROID', 17), ('AU MILIEU', 17)], 148, 46)
    plaque_id((-134.2, -250, -176), (-1, 0, 0), [('FONDERIE', 4), ('VOITURE 14', 8)], 62, 28, BR)
    for y in (-200, 80, 330): lampe((0, y, -62), 45, (1., .58, .22), 4.6, parent=CAI1, groupe='logis')
    ancre('poignee', (139, -291, -114), (1, 0, 0), parent=CAI1)

for y_, s_, l_, car_ in ((-250, 1, 100, CAI1), (340, -1, 100, CAI1), (567, 1, 95, CAI2), (837, -1, 95, CAI2)):
    ancre('porte', (s_*138, y_, FL), (s_, 0, 0), parent=car_, classe='P3', largeur=l_, vers='interieur')

# --- voiture 2 : moitié close (hublots), moitié à claire-voie pour les pièces brutes
Y2a, Y2m, Y2b = 490, 940, 1262
with pris(CAI2):
    for s in (1, -1):
        py0, py1 = (520, 615) if s > 0 else (790, 885)
        fens = []
        for a, b in ((Y2a+18, py0-24), (py1+24, Y2m-18)):
            if b-a > 60:
                n = int((b-a)//82); pas = (b-a)/n
                for i in range(n):
                    cy = a+pas*(i+.5); r = min(33, pas*.42); cont = [(cy+r*math.cos(t), -92+r*math.sin(t)) for t in np.linspace(0, 2*pi, 17)[:-1]]
                    fens.append((cy-r, cy+r, -92-r, -92+r, cont))
        # hublots : encadrement riveté, pas de croisillon
        holes = [f[4] for f in fens]
        for a, b in ((Y2a, py0), (py1, Y2m)):
            hh = [f[4] for f in fens if f[0] >= a and f[1] <= b]
            plaque('V2_haut', [[(a, -142), (b, -142), (b, -14), (a, -14)]]+hh, 3.6, base3((s*132, 0, 0), UY, UX), VERT if a == Y2a else 'tole_rouillee', .5)
            plaque('V2_bas', [[(a, -212), (b, -212), (b, -142), (a, -142)]], 4.5, base3((s*132, 0, 0), UY, UX), 'tole', .5)
        plaque('V2_imposte', [[(py0, -30), (py1, -30), (py1, -14), (py0, -14)]], 3.6, base3((s*132, 0, 0), UY, UX), 'tole', .4)
        L = Lot('V2_ceinture')
        for a, b in ((Y2a, py0), (py1, Y2m)):
            L.boite(min(s*135.5, s*132), max(s*135.5, s*132), a, b, -147, -138, BR)
            L.boite(min(s*134, s*132), max(s*134, s*132), a, b, -214, -206, G); L.boite(min(s*134, s*132), max(s*134, s*132), a, b, -22, -13, G)
            L.couture((s*134.4, a+8, -205), (s*134.4, b-8, -205), 24, 1.8, BR, (s, 0, 0), True); L.couture((s*134.4, a+8, -132), (s*134.4, b-8, -132), 24, 1.6, BR, (s, 0, 0), True)
        Lv = Lot('V2_hublots')
        for k, f in enumerate(fens):
            cy = (f[0]+f[1])/2; r = (f[1]-f[0])/2
            L.tube([(s*135, p[0], p[1]) for p in f[4]+[f[4][0]]], 3.4, BR, 6)
            L.rivets([(s*134.6, cy+(r+8)*math.cos(t), -92+(r+8)*math.sin(t)) for t in np.linspace(0, 2*pi, 11)[:-1]], (s, 0, 0), 1.6, 'bronze', True)
            Lv.boite(s*131-.4, s*131+.4, cy-r, cy+r, -92-r, -92+r, 'verre_ambre' if k % 3 else 'vitre_sale')
            L.boite(s*134.8-.8, s*134.8+.8, cy-1, cy+1, -92-r+2, -92+r-2, G)
        L.fin(); Lv.fin()
        porte_coulissante(s, py0, py1, ROUG, f'V2_porte_{s}', None)
        habillage_flanc(s, ((Y2a, py0-20), (py1+20, Y2m)), ((py0, py1),))
    pignon_bout(Y2a+3, -1, 'V2_av'); pignon_bout(Y2m-3, 1, 'V2_ar')
    toit_voiture(Y2a-6, Y2m+4, 'V2')
    interieur(Y2a+6, Y2m-6, None)
    voyageurs(Y2a+6, Y2m-6, None, 31, {1: ((520, 615),), -1: ((790, 885),)})
    rustine_toit(-124, -66, 640, 750, 'tole_rouillee', 'Rustine3'); rustine_toit(50, 90, 800, 850, 'cuivre', 'Rustine4')
    for p in ((76, 560), (-76, 700), (76, 880)): champignon(p, 12)
    for y in (610, 830): lampe((0, y, -62), 40, (1., .55, .2), 4.2, parent=CAI2, groupe='logis')
    affiche((134.8, 700, -171), (1, 0, 0), [('COLIS TOMBÉ,', 17), ('VOUS PAYEZ', 17)], 140, 46)

    # --- plate-forme de fret à claire-voie
    L = Lot('Fret')
    L.boite(-132, 132, Y2m, Y2b+12, -212, -200, 'plaque_sol')
    for s in (1, -1):
        L.boite(min(s*124, s*136), max(s*124, s*136), Y2m, Y2b+12, -224, -204, G)
        for y in (Y2m+28, 1030, 1150, Y2b-14):
            L.boite(min(s*128, s*135), max(s*128, s*135), y, y+8, FL, -122, G)
        L.tube([(s*132, Y2m+4, -122), (s*132, Y2b-6, -122)], 3.4, BR, 7)
        L.tube([(s*132, Y2m+4, -162), (s*132, Y2b-6, -162)], 2.4, G, 6)
        L.couture((s*136.4, Y2m+20, -214), (s*136.4, Y2b-10, -214), 34, 2, BR, (s, 0, 0), True)
    # poutre faîtière accrochée aux bogies, tirants en A jusqu'aux longerons : on voit l'effort descendre
    L.boite(-13, 13, Y2m, Y2b-20, -40, -24, 'fonte')
    L.rivets([(u, y, -23.5) for u in (-8, 8) for y in np.arange(Y2m+20, Y2b-30, 44)], (0, 0, 1), 1.8, BR, True)
    for yt, ya, yb_ in ((Y2m+20, Y2m+14, Y2m+40), (1180, 1112, Y2b-20)):
        for s in (1, -1):
            for yp in (ya, yb_):
                L.barreau((s*11, yt, -34), (s*128, yp, -200), 7, 7, G, UY)
            L.barreau((s*66, yt+(ya+yb_-2*yt)*.24, -112), (s*11, yt, -112), 4, 4, 'tole_rouillee', UY)
            L.boite(min(s*118, s*136), max(s*118, s*136), ya-8, ya+8, -206, -192, 'fonte')
            L.boulon((s*128, ya, -192), (0, 0, 1), 3.4, BR)
        L.boite(-18, 18, yt-10, yt+10, -46, -22, 'acier')
    # bâche d'amiante roulée, pendue sous la poutre par deux sangles
    L.cyl((-30, Y2m+40, -54), (-30, 1130, -54), 13, 'laine_laitier', 10)
    for y in (Y2m+70, 1060, 1110): L.rev([(14.4, -3), (14.4, 3)], (-30, y, -54), UY, 'mailles', 10, False); L.boite(-32, -10, y-2.5, y+2.5, -43, -39, 'mailles')
    # gueuses empilées, caisses à sangles, bras de rechange
    def gueuse(x, y, z, a):
        T = Matrix.Translation((x, y, z))@Matrix.Rotation(a, 4, 'Z')
        L.add('fonte', [(-34, -11, 0), (34, -11, 0), (34, 11, 0), (-34, 11, 0), (-28, -7, 14), (28, -7, 14), (28, 7, 14), (-28, 7, 14)], [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], T=T)
    for k, (x, y, z) in enumerate(((-64, 992, FL), (-64, 1018, FL), (-64, 1044, FL), (-60, 1005, FL+14), (-60, 1031, FL+14), (-58, 1018, FL+28), (88, 990, FL), (88, 1180, FL), (88, 1204, FL))):
        gueuse(x, y, z, .06 if k % 2 else -.05)
    for x, y, w, h in ((-52, 1122, 70, 58), (-50, 1130, 48, 40), (-58, 1190, 78, 46)):
        z = FL if h != 40 else FL+58
        L.boite(x-w/2, x+w/2, y-w/2*.7, y+w/2*.7, z, z+h, 'tole_rouillee' if h == 46 else 'tole')
        for dx in (-w/3, w/3): L.boite(x+dx-3, x+dx+3, y-w*.36, y+w*.36, z-.4, z+h+1, 'mailles')
        L.rivets([(x+a_*w*.4, y-w*.35-.2, z+b_) for a_ in (-1, 1) for b_ in (8, h-8)], (0, -1, 0), 2, BR, True)
    # bras de rechange sanglé (une pièce du Magasin)
    L.cyl((-88, 1080, -152), (-20, 1140, -150), 10, 'acier', 10); L.cyl((-20, 1140, -150), (-60, 1214, -176), 8, BR, 10)
    for p in ((-88, 1080, -152), (-20, 1140, -150), (-60, 1214, -176)): L.rev([(13, -9), (13, 9)], p, UX, 'fonte', 10)
    for k in (-1, 0, 1): L.cyl((-60+k*6, 1214, -176), (-60+k*11, 1236, -186), 2.4, 'acier_poli', 6)
    L.cyl((-88, 1080, -152), (-88, 1080, FL), 3, G, 6); L.cyl((-20, 1140, -160), (-20, 1140, FL), 3, G, 6)
    # jante de volant brute de coulée, debout dans deux cales et enchaînée : la pièce que la rame porte d'un atelier à l'autre
    cx, cy, cz, R = 48., 1088., -108., 90.
    L.tube([(cx, cy+(R-9)*math.cos(t), cz+(R-9)*math.sin(t)) for t in np.linspace(0, 2*pi, 25)[:-1]], 9.5, 'tole_rouillee', 8, ferme=True)
    L.tube([(cx, cy+(R-20)*math.cos(t), cz+(R-20)*math.sin(t)) for t in np.linspace(0, 2*pi, 21)[:-1]], 2.4, 'acier_poli', 5, ferme=True)
    L.rev([(10, -13), (19, -11), (19, 11), (10, 13)], (cx, cy, cz), UX, 'fonte', 12)
    L.rev([(10, -13), (10, 13)], (cx, cy, cz), UX, 'peinture_noire', 10)
    for i in range(5):
        a = 2*pi*i/5+.3; L.barreau((cx, cy+17*math.cos(a), cz+17*math.sin(a)), (cx, cy+(R-15)*math.cos(a+.16), cz+(R-15)*math.sin(a+.16)), 9, 8, 'fonte', UX)
    for a in (.5, 2.3): L.cyl((cx, cy+(R-2)*math.cos(a), cz+(R-2)*math.sin(a)), (cx, cy+(R+9)*math.cos(a), cz+(R+9)*math.sin(a)), 6, 'tole_rouillee', 7)   # jets de coulée pas encore sciés
    for d in (-58, 58): L.boite(cx-16, cx+16, cy+d-14, cy+d+14, FL, FL+24, G); L.boulon((cx, cy+d, FL+24), (0, 0, 1), 3, BR)
    for d in (-1, 1): L.tube([(cx+11, cy+d*92, FL+2), (cx+12, cy+d*52, cz+44), (cx+11, cy+d*12, cz+R+2), (cx-12, cy+d*12, cz+R+2), (cx-13, cy+d*52, cz+44), (cx-13, cy+d*92, FL+2)], 2.2, 'mailles', 5)
    plaque_id((cx+9.4, cy-2, cz-R+9), (1, 0, 0), [('NEF II', 11)], 56, 17, 'email_blanc')
    L.fin()
    # --- queue : garde-corps, lanterne rouge, sablière, frein à main à engrenages
    L = Lot('Queue')
    for x in (-124, -62, 62, 124): L.cyl((x, Y2b+10, FL), (x, Y2b+10, FL+108), 3, G, 8)
    for z in (FL+56, FL+108): L.tube([(-124, Y2b+10, z), (124, Y2b+10, z)], 2.6, BR if z > FL+80 else G, 7)
    for s in (1, -1): L.tube([(s*124, Y2b+10, FL+108), (s*132, Y2b-14, FL+108)], 2.6, BR, 7)
    # tampons
    for x in (-76, 76):
        L.cyl((x, Y2b+8, -220), (x, Y2b+30, -220), 8, 'acier', 10); L.rev([(17, -4), (19, 0), (17, 4)], (x, Y2b+31, -220), UY, 'fonte', 12)
    L.boite(-110, 110, Y2b+2, Y2b+12, -232, -208, G); L.couture((-104, Y2b+12.4, -220), (104, Y2b+12.4, -220), 26, 2, BR, (0, 1, 0), True)
    # sablière : coffre incliné et tube vers le rail
    L.boite(82, 118, Y2b-52, Y2b-6, FL, FL+50, 'peinture_noire'); L.boite(80, 120, Y2b-54, Y2b-4, FL+50, FL+55, 'fonte'); L.cyl((100, Y2b-29, FL+55), (100, Y2b-29, FL+60), 6, BR, 8)
    tube(L, [(96, Y2b-20, FL+2), (96, Y2b-20, -238), (36, Y2b-20, -238), (36, Y2b-20, -42), (21, Y2b-20, -42), (21, Y2b-60, -42)], 2.4, 'acier', 6)
    # feu de queue
    L.cyl((-112, Y2b+10, FL+108), (-112, Y2b+10, FL+130), 2.6, G, 7)
    L.rev([(9, 0), (11, 3), (11, 22), (8, 26), (3, 30)], (-112, Y2b+10, FL+128), UZ, 'fonte', 10)
    L.rev([(10.6, 5), (11.8, 9), (11.8, 19), (10.6, 21)], (-112, Y2b+10, FL+128), UZ, 'signal_rouge', 10, False)
    L.fin()
    lampe((-112, Y2b+32, FL+142), 30, (1, .08, .03), 6, parent=CAI2, groupe='signal')
    # frein à main : volant, pignon z12 -> roue z30 module 4, vis sans fin vers la timonerie
    W = base3((-60, Y2b-6, -118), UX, -UY)
    roue('Frein_roue', .4, 24, 2.4, W, BR, bras=5)
    A2, ph = engrener(W, .4, 24, 12, pi/2.2, 0.)
    roue('Frein_pignon', .4, 12, 3.0, A2@Matrix.Rotation(ph, 4, 'Z'), 'acier')
    L = Lot('Frein_bati')
    q = A2.translation; c = W.translation
    for p in (c, q): L.cyl((p.x, p.y+10, p.z), (p.x, p.y-13, p.z), 1.6, 'acier_poli', 8)
    L.boite(c.x-16, c.x+16, c.y+2.4, c.y+6, c.z-18, q.z+9, G)
    L.cyl((c.x, c.y+5, c.z-18), (c.x, c.y+5, FL), 3.2, G, 8); L.boite(c.x-8, c.x+8, c.y-3, c.y+9, FL-1, FL+5, G)
    L.fin()
    volant((q.x, q.y-10, q.z), (0, -1, 0), 14, ROUG, bras=5)
    cadran(repere((60, Y2b+6, -120), (0, 1, 0)), 11, 10, 8, 3.5)
    tube(Q_ := Lot('Tube_cadran'), [(60, Y2b+6, -120), (60, Y2b-10, -120), (60, Y2b-10, FL-6)], 1.8, 'cuivre', 6); Q_.fin()
    plaque_id((-60, Y2b+13.6, -218), (0, 1, 0), [('FREIN : 4 TH', 7)], 64, 16, 'email_blanc')
    ancre('interaction', (-60, Y2b+20, -112), (0, 1, 0), parent=CAI2, action='serrer_frein')
    ancre('assise', (100, Y2b-29, FL+56), (0, -1, 0), parent=CAI2)
for yb in (600, 850, 1154): bogie(f'V2_bogie{yb}', yb)
with pris(CAI2):
    for yb in (600, 850, 1154): suspente(yb, None)
    bas_de_caisse(Y2a, Y2b, None, 55)

# ===================== 3. SOUFFLET ENTRE VOITURES ET ATTELAGES =====================
L = Lot('Soufflet')
prof_s = [(-112, -212), (112, -212), (114, -30)]+[(x*.88, z-9) for x, z in TOIT[::-1] if -110 < x*.88 < 110]+[(-114, -30)]
for i, y in enumerate(np.linspace(452, 486, 9)):
    k = 1. if i % 2 else .92
    ring = [(x*k, -120+(z+120)*k) for x, z in prof_s]
    ring_in = [(x*k*.93, -120+(z+120)*k*.93) for x, z in prof_s]
    n = len(ring)
    # anneau plissé : couronne creuse
    for j in range(n):
        a, b = ring[j], ring[(j+1) % n]; c, d = ring_in[(j+1) % n], ring_in[j]
        coque(L, [a, b, c, d] if (b[0]-a[0])*(d[1]-a[1])-(b[1]-a[1])*(d[0]-a[0]) > 0 else [a, d, c, b], y-2.4, y+2.4, 'mailles' if i % 2 else G)
L.boite(-30, 30, 448, 494, -224, -216, 'acier'); L.fin()
L = Lot('Attelages')
# motrice -> voiture 1 : timon à chape, deux tampons, flexibles de chauffe
L.cyl((0, -378, -218), (0, -336, -218), 7, 'acier', 10); L.rev([(10, -9), (10, 9)], (0, -357, -218), UZ, 'fonte', 10); L.boulon((0, -357, -209), (0, 0, 1), 4, BR)
for x in (-80, 80):
    L.cyl((x, -376, -218), (x, -340, -218), 6, 'acier', 8); L.rev([(14, -3), (16, 0), (14, 3)], (x, -374, -218), UY, 'fonte', 10)
L.fin()
for x, z, m in ((-46, -112, 'mailles'), (46, -178, 'mailles'), (-20, -232, G)):
    flexible([(x, -376, z), (x*1.1, -360, z-18), (x, -337, z)], 3.6, m)
for x, z in ((-84, -226), (84, -222)): flexible([(x, 446, z), (x*.9, 470, z-16), (x, 494, z)], 3.4, 'mailles')

# ===================== 4. LA BOUILLOTTE « 212 » =====================
ZC = -150.; R0 = 102.; YAV = -1250.; YAR = -610.
# cuve couchée : fond avant bombé greffé (rouge, d'une autre lignée), virole noire, fond arrière
tour('Fond_greffe', [(0, 0), (42, 3), (70, 12), (90, 26), (101, 44), (R0, 62)], repere((0, YAV, ZC), UY), ROUG, 32)
tour('Cuve', [(R0, 62), (R0, 330), (R0+1.5, 334), (R0+1.5, 342), (R0, 346), (R0, 706), (101, 720), (86, 734), (50, 746), (0, 750)], repere((0, YAV, ZC), UY), VERT, 32)
L = Lot('Cercles')
for y, m in ((YAV+62, BR), (YAV+162, G), (YAV+334, BR), (YAV+470, G), (YAV+600, BR), (YAV+700, G)):
    L.rev([(R0+2.4, -7), (R0+4.2, -5), (R0+4.2, 5), (R0+2.4, 7)], (0, y, ZC), UY, m, 32, False)
    for t in np.linspace(0, 2*pi, 33)[:-1]: L.rivets([((R0+4)*math.sin(t), y, ZC+(R0+4)*math.cos(t))], (math.sin(t), 0, math.cos(t)), 1.8, 'bronze' if m == G else 'acier', True)
# bande lustrée et tiède, au tiers arrière (les dos s'y posent)
for s in (1, -1):
    pts = (YAV+370, YAV+560)
    A = [(s*(R0+1.2)*math.cos(t), ZC+(R0+1.2)*math.sin(t)) for t in np.linspace(-.55, .5, 9)]
    B = [(s*(R0-1)*math.cos(t), ZC+(R0-1)*math.sin(t)) for t in np.linspace(.5, -.55, 9)]
    ring = A+B
    if s < 0: ring = ring[::-1]
    coque(L, ring, pts[0], pts[1], 'cuivre')
    for y in (pts[0]+4, pts[1]-4):
        L.rivets([(s*(R0+1.4)*math.cos(t), y, ZC+(R0+1.4)*math.sin(t)) for t in np.linspace(-.5, .45, 6)], (s, 0, 0), 1.6, BR, True)
L.fin()

# longerons et berceaux qui portent la cuve
L = Lot('Berceaux')
for s in (1, -1):
    L.boite(min(s*52, s*66), max(s*52, s*66), YAV+40, -360, -262, -248, G)
    L.couture((s*66.4, YAV+50, -255), (s*66.4, -370, -255), 30, 2, BR, (s, 0, 0), True)
for y in (YAV+105, YAV+395, YAV+535, YAV+660):
    ring = [(x, z) for x, z in ([(-116, -168), (-80, -240), (-55, -262), (55, -262), (80, -240), (116, -168)]+[(R0*.99*math.cos(t), ZC+R0*.99*math.sin(t)) for t in np.linspace(-.17, -pi+.17, 12)])]
    coque(L, ring, y-9, y+9, 'fonte')
L.fin()

# montants de suspension : du bogie à la cuve (effort visible)
def pylone(yc):
    L = Lot('Pylone')
    for s in (1, -1):
        L.barreau((s*14, yc-18, -28), (s*52, yc-32, -82), 9, 12, G, UY)
        L.barreau((s*14, yc+18, -28), (s*52, yc+32, -82), 9, 12, G, UY)
        L.boite(min(s*46, s*62), max(s*46, s*62), yc-38, yc+38, -88, -76, 'fonte')
        L.boulon((s*54, yc-32, -76), (0, 0, 1), 3, BR); L.boulon((s*54, yc+32, -76), (0, 0, 1), 3, BR)
    L.boite(-22, 22, yc-24, yc+24, -38, -28, 'acier')
    L.fin()


YB_AV, YB_AR = -1090., -700.
for yb, cote in ((YB_AV, -1), (YB_AR, 1)):
    bogie(f'M_bogie{int(-yb)}', yb, cote); pylone(yb)

# ------- transmission : roue z45 sur l'essieu arrière, pignon z18 dessous, bielle motrice, cylindre
AXM = []
for yb, s in ((YB_AV, -1), (YB_AR, 1)):
    axav, axar = AXES[[a.name for a in AXES].index(f'M_bogie{int(-yb)}_essieu_0')], AXES[[a.name for a in AXES].index(f'M_bogie{int(-yb)}_essieu_1')]
    cr = (0, yb+24, 18); cp = (0, yb+24, 18-25.2)
    W = base3((s*29, cr[1], cr[2]), UY, UX)
    with pris(axar):
        roue(f'Roue_traction_{int(-yb)}', .8, 45, 3.6, W, BR, bras=5, trou=5)
        L = Lot('Moyeu_roue'); L.cyl((s*19, cr[1], 18), (s*33, cr[1], 18), 4.6, 'acier_poli', 8); L.cyl((s*30, cr[1], 18), (s*35, cr[1], 18), 7, 'fonte', 8); L.fin()
    A2, ph = engrener(W, .8, 45, 18, -pi/2, 0.)
    PIG = pivot(f'pignon_{int(-yb)}', (s*29, cp[1], cp[2]))
    with pris(PIG):
        roue(f'Pignon_{int(-yb)}', .8, 18, 4.6, A2@Matrix.Rotation(ph, 4, 'Z'), 'acier', trou=2)
        L = Lot('Vilebrequin'); L.cyl((s*19, cp[1], cp[2]), (s*45, cp[1], cp[2]), 3.8, 'acier_poli', 8)
        L.rev([(3, -3), (16, -2), (16, 2), (3, 3)], (s*39, cp[1], cp[2]), (1, 0, 0), 'fonte', 18)
        L.boite(s*39-2.4, s*39+2.4, cp[1]-3.6, cp[1]+3.6, cp[2], cp[2]+12, 'acier')
        L.cyl((s*38, cp[1], cp[2]+12), (s*48, cp[1], cp[2]+12), 2.6, 'acier_poli', 8); L.fin()
    # tête d'attache de la bielle d'accouplement sur les deux galets (manetons à r = 8)
    for ax, dy in ((axav, -24), (axar, 24)):
        with pris(ax):
            L = Lot('Maneton'); L.cyl((s*19, yb+dy, 18), (s*38, yb+dy, 18), 3.4, 'acier', 8); L.boite(s*36-2, s*36+2, yb+dy-3, yb+dy+3, 18, 28, 'fonte')
            L.cyl((s*35, yb+dy, 26), (s*44, yb+dy, 26), 2.2, 'acier_poli', 8); L.fin()
    COU = pivot(f'accouplement_{int(-yb)}', (s*42, yb, 26))
    with pris(COU):
        bielle((s*42, yb-24, 26), (s*42, yb+24, 26), (1, 0, 0), 5.5, 5.5, 3.4, 'acier')
    # cylindre fixe, en avant
    zc = cp[2]; xc = s*44; R = 12.; LB = 46.
    y_pin0 = cp[1]; y_ch0 = y_pin0-math.sqrt(LB**2-R**2)
    CH = pivot(f'crosse_{int(-yb)}', (xc, y_ch0, zc))
    with pris(CH):
        L = Lot('Crosse'); L.boite(xc-4, xc+4, y_ch0-6, y_ch0+6, zc-5, zc+5, 'fonte'); L.cyl((xc-6, y_ch0, zc), (xc+6, y_ch0, zc), 3, 'laiton', 8)
        L.cyl((xc, y_ch0-4, zc), (xc, y_ch0-44, zc), 2.6, 'acier_poli', 8); L.fin()
    bielle((s*47, cp[1], zc+12), (s*47, y_ch0, zc), (1, 0, 0), 4.6, 4.6, 3.2, 'acier', pivots=(PIG, CH))
    L = Lot('Cylindre')
    yc0 = y_ch0-86
    L.rev([(7, 0), (12, 2), (12, 40), (7, 42)], (xc, yc0, zc), UY, 'fonte', 14)
    for d in (4, 34): L.rev([(12.6, -3), (12.6, 3)], (xc, yc0+d, zc), UY, BR, 14, False)
    L.rev([(4, 42), (4.6, 48), (3, 50)], (xc, yc0, zc), UY, 'laiton', 8)
    L.boite(xc-6, xc+6, yc0+4, yc0+36, zc+10, zc+20, 'bronze')                     # boîte à tiroir
    for q in (yc0+8, yc0+32):
        L.boite(min(xc-3, s*20), max(xc+3, s*20), q-4, q+4, zc-16, zc-10, G)
        L.barreau((xc, q, zc-13), (s*56, q, -84), 7, 8, G, UY)
    L.boite(xc-7, xc+7, y_ch0-30, y_ch0+18, zc-9, zc-7, 'acier_poli')              # glissière
    for q in (y_ch0-28, y_ch0+16): L.barreau((xc, q, zc-8), (xc, q, -90), 4, 4, G, UY)
    L.fin()
    # admission : du dôme au tiroir, calorifugée
    tube(Lt := Lot('Admission'), [(s*34, -988, -50), (s*44, -988, -20), (s*44, yc0+20, -10), (xc, yc0+20, zc+19)], 4.2, 'laine_laitier', 8)
    tube(Lt, [(s*44, -988, -20), (s*56, yc0+8, -52), (xc, yc0+6, zc-11)], 0.9, 'cuivre', 5)
    Lt.fin()
    # échappement : vers la bâche, sous la cuve
    tube(Le := Lot('Echappement'), [(xc, yc0+3, zc-7), (s*70, yc0+3, zc-24), (s*106, yc0+3, -92), (s*116, yc0+3, -190), (s*100, yc0+3, -272), (s*62, yc0+3, -288)], 5.4, 'tole', 8)
    for x_, z in ((110, -130), (113.6, -166)): Le.rev([(5.8, -3), (5.8, 3)], (s*x_, yc0+3, z), UZ, BR, 8, False)
    Le.fin()
    vapeur((s*50, y_ch0-84, zc-8), (s*.5, 0, -1), .35, .08, 1.4, rythme=1.2)
    AXM.append((axav, axar, PIG, COU, CH, y_pin0, y_ch0, R, LB))

# ------- bâche de condensation suspendue par quatre sangles
L = Lot('Bache', Matrix.Translation((0, 0, 13)))
coque(L, [(-72, -322), (72, -322), (86, -306), (86, -282), (70, -270), (-70, -270), (-86, -282), (-86, -306)], -1010, -700, ZN)
for y in (-985, -910, -800, -725):
    for s in (1, -1):
        L.boite(min(s*87, s*91), max(s*87, s*91), y-5, y+5, -308, -262, G); L.boite(min(s*56, s*91), max(s*56, s*91), y-5, y+5, -266, -260, G)
        L.rivets([(s*91.4, y, z) for z in (-300, -288, -276)], (s, 0, 0), 2, BR, True)
    L.boite(-91, 91, y-5, y+5, -326, -322, G)
L.boite(-26, 26, -1013, -1008, -312, -282, 'fonte'); L.cyl((0, -1013, -297), (0, -1018, -297), 9, BR, 12)     # trappe de 400
for t in np.linspace(0, 2*pi, 9)[:-1]: L.boulon((math.cos(t)*20, -1013, -297+math.sin(t)*12), (0, -1, 0), 1.8, 'acier')
tube(L, [(0, -700, -296), (0, -674, -296), (52, -674, -296), (52, -674, -262), (70, -640, -240)], 4.5, 'cuivre', 8)
L.rev([(9, -2), (9, 2)], (0, -700, -296), UY, ROUG, 10)
L.fin()
cadran(repere((-85, -860, -279), (-1, 0, 0)), 12, 10, 8, 4, animer=None)
vapeur((70, -638, -225), (.8, .2, .4), 1.0, .18, 1.6, rythme=.35)
vapeur((0, -1016, -297), (0, 0, -1), .15, .02, .5, 'goutte', .5)

# ------- dôme de prise, soupapes et détendeur (épaule droite) ; sifflet à trois tons (épaule gauche)
def normal_cuve(phi): return V3((math.sin(phi), 0, math.cos(phi)))
def sur_cuve(phi, y, d=0): return V3((0, y, ZC))+normal_cuve(phi)*(R0+d)
phi = .66; o = sur_cuve(phi, -988, -2); n = normal_cuve(phi); D = repere(o, n)
tour('Dome', [(30, 0), (29, 6), (25, 18), (18, 27), (8, 31), (0, 32)], D, BR, 18)
tour('Dome_col', [(33, -1), (34, 1), (33, 4), (30, 4)], D, G, 18)
couronne_vis(D, 32, 10, 1.6, 3, 'acier')
L = Lot('Soupapes')
for yy, k in ((-1006, 0), (-970, 1)):
    q = sur_cuve(phi, yy, 24); q2 = q+n*16
    L.cyl(q-n*16, q, 4.5, 'fonte', 8); L.cyl(q, q2, 2.6, 'laiton', 8); L.rev([(5, 0), (3, 4)], q2, n, 'laiton', 8)
L.fin()
S1 = pivot('levier_soupape', tuple(sur_cuve(phi, -1006, 40)), x=None)
L = Lot('Levier_soupape'); q = sur_cuve(phi, -1006, 40)
L.barreau(q, q+V3((-12, -36, 3)), 3.4, 2, 'acier', UZ); L.rev([(6, -5), (6, 5)], q+V3((-12, -36, 3)), UY, 'fonte', 10); L.cyl(q-n*3, q+n*2, 2.2, BR, 8)
L.fin(S1)
vapeur(tuple(sur_cuve(phi, -970, 46)), tuple(n), .7, .06, 2.2, rythme=.2)
# sifflet : trois tubes de longueurs différentes sur leur collecteur
phi2 = -.72; base_s = sur_cuve(phi2, -1030, -2); ns = normal_cuve(phi2)
L = Lot('Sifflet'); L.cyl(base_s, base_s+ns*18, 7, 'fonte', 10)
q0 = base_s+ns*18
L.cyl(q0+V3((0, -18, 0)), q0+V3((0, 18, 0)), 5, BR, 10)
for k, (dy, h) in enumerate(((-12, 26), (0, 20), (12, 14))):
    a = q0+V3((0, dy, 0)); b = a+ns*h; L.cyl(a, b, 3.6-k*.3, 'laiton', 10); L.rev([(4.6, 0), (4.6, 3), (1, 6)], b, ns, BR, 8); L.cyl(a+ns*4, a+ns*6, 4.6, 'bronze', 8)
L.fin()
vapeur(tuple(q0+ns*30), tuple(ns), .5, .06, 2., rythme=.05)
# régulateur : tringle du dôme à l'arrière, avec levier et secteur cranté
L = Lot('Regulateur')
a = sur_cuve(.8, -985, 14); b = sur_cuve(.8, -640, 16)
L.tube([tuple(a), tuple(b)], 2.4, 'acier', 6)
for y in (-900, -790, -690): q = sur_cuve(.8, y, 4); L.cyl(q, sur_cuve(.8, y, 16), 3.2, 'bronze', 8)
L.cyl(b, b+V3((14, 20, 18)), 2.6, 'acier', 8); L.cyl(b+V3((14, 20, 18)), b+V3((18, 26, 24)), 4, 'laiton', 10)
L.fin()

# ------- conduites calorifugées latérales et trappes de visite
L = Lot('Flancs')
for s in (1, -1):
    tube(L, [(s*90, -1170, -174), (s*107, -1140, -176), (s*107, -640, -176), (s*92, -610, -170)], 6.5, 'laine_laitier', 9)
    for y in np.arange(-1110, -650, 110): L.rev([(6.8, -3), (6.8, 3)], (s*107, y, -176), UY, BR, 9, False); L.boite(min(s*94, s*105), max(s*94, s*105), y-2, y+2, -181, -177, G)
    robinet((s*107, -780, -176), UY, (s, 0, 0), 6, BR)
    # trappe de visite ovale sur le flanc
    q = sur_cuve(s*1.55, -900); c = base3(q, UY, (s, 0, 0))
    L.rev([(24, 0), (24, 2.5), (19, 4), (4, 6)], (q.x, q.y, q.z), (s, 0, 0), 'fonte', 16)
    for t in np.linspace(0, 2*pi, 9)[:-1]: L.boulon((q.x+s*2.6, q.y+21*math.cos(t), q.z+21*math.sin(t)), (s, 0, 0), 2.2, 'acier')
L.fin()

# ------- plaques : matricule limé puis reposé à l'envers
plaque_id((-103, -1040, -128), (-1, 0, 0), [('212', 18)], 52, 30, BR, haut=(0, 0, -1))
plaque_id((103, -1040, -128), (1, 0, 0), [('212', 18)], 52, 30, BR)
plaque_id((99.4, -780, -112), (1, 0, 0), [('25 BAR', 9), ('BRIDER : 260 TH', 6)], 70, 28, 'email_blanc')

# ------- pièces rapportées : rien n'est neuf sur la 212
L = Lot('Reprises_cuve')
def piece_cuve(s, phi0, phi1, y0, y1, mat, ep=1.8, riv='acier'):
    ts = np.linspace(phi0, phi1, 6)
    A = [(s*(R0+ep)*math.sin(t), ZC+(R0+ep)*math.cos(t)) for t in ts]; B = [(s*(R0-1.2)*math.sin(t), ZC+(R0-1.2)*math.cos(t)) for t in ts[::-1]]
    ring = A+B
    if s > 0: ring = ring[::-1]
    coque(L, ring, y0, y1, mat)
    for y in (y0+3.5, y1-3.5): L.rivets([(s*(R0+ep+.3)*math.sin(t), y, ZC+(R0+ep+.3)*math.cos(t)) for t in ts], (s*math.sin((phi0+phi1)/2), 0, math.cos((phi0+phi1)/2)), 1.7, riv, True)
piece_cuve(-1, .72, 1.5, -1180, -1105, 'tole_rouillee'); piece_cuve(-1, 1.7, 2.25, -905, -830, 'fer_blanc', 2.4, BR)
piece_cuve(1, 1.05, 1.62, -940, -885, 'tole', 2.2, BR); piece_cuve(1, 1.9, 2.4, -1165, -1095, 'cuivre')
# niveau à verre et robinets de jauge sur le flanc gauche
for z in (-126, -172):
    q = math.sqrt(R0**2-(z-ZC)**2); L.cyl((-q+3, -700, z), (-q-9, -700, z), 3.2, 'laiton', 8)
    L.rev([(5, -2), (5, 2)], (-q-9, -700, z), UZ, 'bronze', 8)
L.cyl((-R0-8.6, -700, -174), (-R0-8.6, -700, -124), 2, 'verre_ambre', 8)
for d in (-5.5, 5.5): L.cyl((-R0-8.6, -700+d, -176), (-R0-8.6, -700+d, -122), .9, BR, 5)
# robinets de vidange sous la cuve
for y in (-1150, -1000, -860):
    L.cyl((-20, y, ZC-R0+3), (-20, y, ZC-R0-16), 3.4, 'laiton', 8); L.cyl((-28, y, ZC-R0-10), (-12, y, ZC-R0-10), 1.2, ROUG, 6); L.rev([(4.6, 0), (3, 4)], (-20, y, ZC-R0-20), UZ, 'bronze', 8)
# chaîne de sécurité pendante avec crochet de remorque sous la proue
for k in range(5): L.rev([(3.8, -1.1), (3.8, 1.1)], (-72, -1180, -262-k*6.2), UX if k % 2 else UY, 'acier', 7, False)
L.boite(-78, -66, -1185, -1175, -264, -256, G)
L.fin()

Lpl = Lot('Cales_plaques')
for s_ in (1, -1): Lpl.boite(min(s_*98.6, s_*103), max(s_*98.6, s_*103), -1058, -1022, -137, -119, G)
Lpl.boite(96.5, 99.4, -800, -760, -120, -104, G)
Lpl.fin()

# ------- banquettes à bascule : latte usée en trois creux, fléau, aiguille
L = Lot('Banquettes')
for s in (1, -1):
    for y0_ in (-858,):
        L.boite(min(s*104, s*134), max(s*104, s*134), y0_, y0_+180, -224, -219, 'fer_blanc')
        for k in range(3):
            yy = y0_+30+k*60
            L.boite(min(s*106, s*132), max(s*106, s*132), yy-19, yy+19, -219.4, -218, 'acier_poli')
            L.boite(min(s*108, s*133), max(s*108, s*133), yy-22, yy-19, -219, -214, 'tole')
            L.cyl((s*118, yy, -224), (s*70, yy, -252), 3, G, 6)
        L.cyl((s*134, y0_+4, -222), (s*134, y0_+176, -222), 2.6, BR, 8)
        for y in (y0_+4, y0_+90, y0_+176): L.cyl((s*134, y, -222), (s*134, y, -262), 2, G, 6); L.boite(min(s*130, s*137), max(s*130, s*137), y-9, y+9, -266, -262, 'acier')
        L.cyl((s*118, y0_+90, -224), (s*108, y0_+90, -262), 2.2, 'acier', 6)
        ancre('assise', (s*120, y0_+90, -218), (s, 0, 0))
L.fin()
Pl = Lot('Platine_balance'); Pl.cyl((106, -670, -168), (118.5, -670, -168), 14, G, 10); Pl.fin()
cadran(repere((117.5, -670, -168), (1, 0, 0)), 13, 10, 8, 2.4, animer=(.04, .5))
Q = Lot('Tige_balance'); tube(Q, [(117.5, -670, -168), (104, -670, -168), (100, -670, -220), (90, -690, -240)], 1.8, 'acier', 6); Q.fin()

# ------- visage
YF = YAV - 2.
OEIL = []
for s in (1, -1):
    ex, ez = s*46, -112
    yo = YAV+14
    Ax = repere((ex, yo+4, ez), (0, -1, 0))
    tour('Lanterne_oeil', [(18, 0), (27, 4), (29, 16), (25, 24), (23, 26), (21, 22)], Ax, BR if s > 0 else 'bronze', 22)
    tour('Cerclage_oeil', [(24, 24), (27.5, 25), (27.5, 29), (24, 30)], Ax, G, 22)
    tour('Verre_oeil', [(21.8, 20), (18, 27), (8, 30), (0, 30.6)], Ax, 'verre_ambre', 20)
    tour('Flamme', [(9, 0), (9, 6), (4, 14), (0, 16)], repere((ex, yo+4-6, ez-3), (0, -1, 0)), 'lampe', 10)
    for i in range(3):
        L = Lot('Barreau_oeil'); L.tube([(ex-24, yo-25, ez-14+14*i), (ex, yo-34, ez-14+14*i), (ex+24, yo-25, ez-14+14*i)], 1.4, G, 5); L.fin()
    couronne_vis(Ax, 26, 9, 1.8, 29.5, 'acier')
    # paupière : volet à charnière
    PA = pivot(f'volet_{"d" if s > 0 else "g"}', (ex, yo-30, ez+27), x=None)
    L = Lot('Volet'); pts = [(ex+27*math.cos(t), ez+27+52*math.sin(t)) for t in np.linspace(pi, 2*pi, 11)]
    coque(L, pts, yo-32, yo-29.6, 'tole')
    for dx in (-13, 0, 13): L.rivets([(ex+dx, yo-32.2, ez+4)], (0, -1, 0), 1.8, BR, True)
    L.fin(PA)
    L = Lot('Charniere'); L.cyl((ex-28, yo-28, ez+27), (ex+28, yo-28, ez+27), 2.8, G, 8)
    for d in (-28, 28): L.boite(ex+d-3, ex+d+3, yo-28, yo+8, ez+22, ez+32, 'fonte')
    L.fin()
    OEIL.append(PA)
    # arcade sourcilière
    L = Lot('Sourcil')
    pts = [(ex+36*math.cos(t), ez+38*math.sin(t)+2) for t in np.linspace(.35, pi-.35, 7)]
    if s > 0: pts = [(ex+36*math.cos(t), ez+44*math.sin(t)-4) for t in np.linspace(.2, pi-.5, 7)]
    L.tube([(x, yo-12, z) for x, z in pts], 6.2, ROUG if s < 0 else 'tole_rouillee', 8, bouts=True)
    for x, z in pts[1:-1]: L.rivets([(x, yo-18, z)], (0, -1, 0), 2, BR, True); L.cyl((x, yo-12, z), (x, yo+24, z-3), 2.4, G, 6)
    L.fin()
lampe((-46, YAV-46, -112), 220, (1., .62, .24), 14, d=(0, -1, -.15), angle=70)
lampe((46, YAV-46, -112), 140, (1., .55, .2), 12, d=(0, -1, -.15), angle=70)
# nez : manomètre
cadran(repere((0, YAV-6, -136), (0, -1, 0)), 14, 16, 13, 9, animer=(.03, .8))
Ln = Lot('Nez_support'); Ln.cyl((0, YAV+12, -136), (0, YAV-7, -136), 15.4, G, 12); Ln.cyl((0, YAV-1, -136), (0, YAV-4, -136), 17, BR, 14); Ln.fin()
# bouche : trompe d'injection télescopique, collerette polie, douze vis carrées
YM = -189.
tour('Trompe_fourreau', [(22, 0), (23, 6), (20, 14), (20, 46)], repere((0, YAV+22, YM), (0, -1, 0)), 'acier', 24)
tour('Trompe', [(15, 40), (15, 70), (14, 72)], repere((0, YAV+22, YM), (0, -1, 0)), 'acier_poli', 20)
tour('Collerette', [(14, 66), (26, 68), (30, 74), (26, 80), (12, 80), (12, 70)], repere((0, YAV+22, YM), (0, -1, 0)), 'bronze', 24)
couronne_vis(repere((0, YAV+22, YM), (0, -1, 0)), 22, 12, 2.6, 80, 'acier')
tour('Gueule', [(0, 0), (12, 0), (12, 6), (0, 6)], repere((0, YAV+22-72, YM), (0, -1, 0)), 'peinture_noire', 16)
tour('Bride_fond', [(20, 0), (38, 2), (38, 8), (20, 10)], repere((0, YAV+20, YM), (0, -1, 0)), 'fonte', 24)
couronne_vis(repere((0, YAV+20, YM), (0, -1, 0)), 33, 12, 2.6, 9, G)
# mâchoire de garde : lames courbes, et moustaches de cuivre
L = Lot('Machoire')
for x in np.linspace(-56, 56, 9):
    y = YAV+34-((56**2-x*x)/56**2)*34
    L.tube([(x, y+14, -218), (x, y-3, -236), (x*.9, y+2, -256)], 3.2, G if int(x) % 3 else 'tole', 6)
L.tube([(-64, YAV+44, -220), (-30, YAV+12, -228), (0, YAV+6, -230), (30, YAV+12, -228), (64, YAV+44, -220)], 4.6, 'fonte', 8)
L.fin()
for s in (1, -1):
    conduite([(s*14, YAV-26, -189), (s*40, YAV-22, -170), (s*66, YAV+2, -174), (s*86, YAV+30, -164)], 3.8, 'cuivre')
L = Lot('Joues')
for s in (1, -1):
    for x, z in ((s*84, -138), (s*88, -160), (s*78, -180)):
        L.boulon((x, YAV+30+(abs(x)-84)*.8, z), (s*.5, -.87, 0), 3, BR)
L.fin()
ancre('prise_vapeur', (0, YAV-62, -189), (0, -1, 0)); ancre('interaction', (0, YAV-72, -189), (0, -1, 0), action='injecter_vapeur')
ancre('regard', (0, YAV-30, -112), (0, -1, 0))
# fanaux de proue rabattables, au-dessus des sourcils, sur potence
L = Lot('Fanaux')
for s in (1, -1):
    x, y = s*88, YAV+52
    L.cyl((s*58, YAV+54, -92), (x, y, -60), 3, G, 7); L.boite(x-9, x+9, y-9, y+9, -61, -57, G)
    for dx in (-7, 7):
        for dy in (-7, 7): L.cyl((x+dx, y+dy, -57), (x+dx, y+dy, -30), 1.2, BR, 5)
    L.boite(x-8, x+8, y-8, y+8, -55, -32, 'verre_ambre'); L.rev([(13, 0), (8, 6), (2, 12)], (x, y, -30), UZ, 'tole', 8)
L.fin()

# ------- plaque de flanc et bâti arrière : lisses de l'embarquement
L = Lot('Plateau_arriere')
L.boite(-128, 128, -470, -368, -222, -216, 'plaque_sol'); L.boite(-128, 128, -470, -464, -240, -216, G); L.boite(-128, 128, -374, -368, -240, -216, G)
for s in (1, -1):
    L.boite(min(s*66, s*78), max(s*66, s*78), -614, -368, -252, -240, G)
    for y in (-464, -420, -374): L.cyl((s*124, y, -216), (s*124, y, -116), 2.8, G, 8)
    L.tube([(s*124, -468, -116), (s*124, -372, -116)], 3, BR, 8); L.tube([(s*124, -468, -162), (s*124, -372, -162)], 2.2, G, 7)
L.tube([(-124, -372, -116), (-40, -372, -116)], 3, BR, 8)
L.couture((-122, -470.4, -219), (122, -470.4, -219), 22, 2, BR, (0, -1, 0), True)
# armoire à levier et graisseurs
L.boite(40, 100, -452, -418, -216, -130, 'peinture_noire'); L.boite(38, 102, -454, -416, -130, -124, 'fonte')
L.boite(54, 86, -418.5, -415, -196, -150, BR)
for x in (54, 70, 86): L.cyl((x, -435, -124), (x, -435, -108), 3.8, 'laiton', 8); L.rev([(2.4, 0), (4.6, 3), (.5, 6)], (x, -435, -108), UZ, 'laiton', 8)
L.cyl((-60, -430, -216), (-60, -430, -148), 3, 'acier', 8); L.cyl((-60, -430, -148), (-78, -430, -118), 2.4, 'acier', 8); L.cyl((-78, -430, -118), (-82, -430, -112), 4.6, 'laiton', 10)
L.boite(-72, -48, -440, -420, -218, -206, 'fonte')
L.fin()
ancre('interaction', (-82, -432, -112), (-1, 0, 0), action='levier_regulateur')
cadran(repere((70, -418, -140), (0, 1, 0)), 8, 10, 8, 5)

# collecteur arrière : cache la jonction cuve / plateau
L = Lot('Collecteur')
tube(L, [(-56, -598, -166), (-56, -560, -140), (-56, -470, -135), (-56, -430, -150)], 6, 'laine_laitier', 9)
L.fin()
bride((-56, -470, -135.5), (0, 1, 0), 6, 'fonte', n=8)

# ===================== 5. FUITES, ÉTINCELLES, COLLISIONS =====================
for y, s in ((-1066, -13), (-676, 13), (-126, 13), (624, -13), (1134, 13)):
    vapeur((s, y, -1), (0, 0, -1), .08, .015, .4, 'goutte', .25)
vapeur((13, -720, 1), (0, 1, .5), .3, .02, 2.5, 'etincelles', 1.1)
collision(boite('Col_motrice', (0, -925, -180), (210, 700, 165), 'fer_noir'), True)
for c, l in ((55, 790), (715, 450), (1100, 340)): collision(boite('Col_voiture', (0, c, -113), (268, l, 212), 'fer_noir'), True)

# ===================== 6. CYCLES =====================
AXES_TOUS = list(AXES)


def pose_marche(t):
    th = 2*2*pi*t           # deux tours de galet
    for ax in AXES_TOUS: tourner(ax, x=math.degrees(th))
    for axav, axar, PIG, COU, CH, ypin, ych, R, LB in AXM:
        tourner(PIG, x=-math.degrees(2.5*th))
        placer(COU, dy=8*(math.cos(pi/2+th)-math.cos(pi/2)), dz=8*(math.sin(pi/2+th)-1))
        a = pi/2-2.5*th
        ypt = ypin+R*math.cos(a); zpt = R*math.sin(a)
        placer(CH, dy=ypt-math.sqrt(LB**2-zpt**2)-ych)
    tourner(CAI1, y=.5*math.sin(2*pi*t)); tourner(CAI2, y=.55*math.sin(2*pi*t-1.3))
    for P in OEIL: tourner(P, x=-108.)


def pose_repos(t):
    for ax in AXES_TOUS: tourner(ax, x=0.)
    k = math.exp(-((t-.55)/.035)**2)        # la Bouillotte cligne
    for P in OEIL: tourner(P, x=-108.*(1-k))
    tourner(S1, x=1.6*math.sin(2*pi*9*t))
    tourner(CAI1, y=.16*math.sin(2*pi*t)); tourner(CAI2, y=.12*math.sin(2*pi*t+2.))


cycle('repos', 6., pose_repos)
cycle('marche', 4., pose_marche, avance=2*2*pi*18/100)

exporter(dict(titre='Rame du rail aérien, la 212', espece='Bouillotte', resume='Motrice sans foyer à visage et deux voitures suspendues aux galets du rail aérien', fiche='docs/ville/transports/lignes-de-rail-aerien.md', vitesse_nominale=4.8),
         au_sol=False, taille=(280, 2600, 0), tolerer=('Graduation',))
