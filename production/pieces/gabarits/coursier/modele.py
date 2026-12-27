"""Coursier, matricule COUR-6640, dit Sifflet. Fiche : docs/bestiaire/gabarits/coursiers.md
Forme : un compas qui court. Deux longues jambes repliées en Z, torse minuscule penché, bras unique à droite, tambour à plis rouge à l'épaule gauche,
carquois de tubes à cartouches qui dépasse dans le dos, tête profilée à trois vues (horizon, sol, tige arrière) sous une paupière mobile, train d'engrenages apparent sur la moitié gauche de la proue, trompe d'huissier, queue lestée d'une boule de fonte.
Énergie : accumulateur à vapeur couché sous les reins -> moteur et train du thorax -> huile vers les hanches ; lames d'acier au jarret ; batterie -> yeux.
Côté droit de la créature = x négatif. L'avant regarde -Y."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
import random
demarrer('coursier', 'creature', tol=.045)
rnd = random.Random(6640)
def art(p, axe, r, L, mat, n=None, gr=False, vr=None):
    p = V3(p); ax = V3(axe).normalized(); h = L/2
    tour('Moyeu', [(0, -h), (r*.66, -h), (r, -h*.72), (r, h*.72), (r*.66, h), (0, h)], repere(p, ax), mat, 6 if r < 2 else 10 if r < 4 else 12)
    for sg in (1, -1): tour('Chapeau', [(r*.34, -.1), (r*.34, .35), (0, .45)], repere(p+ax*sg*h, ax*sg), 'acier', 4)
    if gr: d = UZ if abs(ax.z) < .8 else -UY; graisseur(p+d*r*.84, d, max(.3, r*.13))
tourillon = art
_vis = vis
def vis(p, n, r=.3, mat='acier', tete='carree', rondelle=False): return _vis(p, n, r, mat, tete, rondelle)
def longeron(p, q, axe, r0, r1, ep, dec, mat, trous=2):
    p, q = V3(p), V3(q); L = (q-p).length; Mx = base3(p+V3(axe).normalized()*dec, q-p, axe); n0, n1 = 8, 8
    o = [(r0*math.cos(a), r0*math.sin(a)) for a in np.linspace(math.pi/2, 3*math.pi/2, n0)]+[(L+r1*math.cos(a), r1*math.sin(a)) for a in np.linspace(-math.pi/2, math.pi/2, n1)]
    lp = [o]; a, b = r0*1.3, L-r1*1.3; k = max(1, min(trous, 3)); st = (b-a)/k
    for i in range(k):
        x0 = a+st*i+st*.14; x1 = a+st*(i+1)-st*.14; ra = lambda x: (r0+(r1-r0)*x/L)*.5
        if x1 > x0+1: lp.append([(x0, -ra(x0)*.4), (x1, -ra(x1)), (x1, ra(x1)*.4)] if i % 2 else [(x0, -ra(x0)), (x1, -ra(x1)*.4), (x0, ra(x0)*.4)])
    return plaque('Longeron', lp, ep, Mx, mat, 0.0)
_flex = flexible
def flexible(pts, r=.38, mat='fer_noir', colliers=True, pas=None): return _flex(pts, r, mat, colliers, pas or r*9.0)
def av_(): return set(bpy.data.objects)
def neuf(a): return set(bpy.data.objects)-a

# ================= AXES (au repos)
BAS = V3((0, 10, 116))
def H(s): return V3((s*11.5, 12, 112))
def K(s): return V3((s*14.8, -15, 80))
def A(s): return V3((s*16.0, 23, 44))
def Q(s): return V3((s*17.0, -3, 9))          # cheville du sabot
bas = pivot('bassin', BAS)
tor = pivot('torse', (0, 9, 120), bas)
cou = pivot('cou', (0, -14, 163), tor)
tet = pivot('tete', (0, -22, 172), cou)

# ================= BASSIN : poutre, hanches, cuve couchée sous les reins, barillet, batterie
with pris(bas):
    barre('Axe_hanches', (-15.5, 12, 112), (15.5, 12, 112), 2.2, 'acier')
    for s in (1, -1):
        tourillon(H(s)+V3((s*-1.5, 0, 0)), UX, 4.6, 5, 'bronze' if s > 0 else 'laiton_mat')
        longeron((s*7, 14, 122), (s*7, 9, 104), UX, 4.2, 3.0, .8, 0, 'fer_noir', 1)
        rivets_ligne((s*7.6, 13.4, 119), (s*7.6, 10.6, 107), (s, 0, 0), 2.4, .5)
    boite('Traverse_bas', (0, 12, 119), (14.4, 9, 5), 'fonte', 1.2)
    boite('Traverse_queue', (0, 19, 115), (8, 9, 5), 'fer_noir', .8)
    # cuve a vapeur (3 kg d'eau) couchee, calorifugee, cerclee
    CU = V3((0, 17, 130)); F = repere(CU-UX*11, UX)
    tour('Cuve', arrondir([(0, -1.6), (4, -1.4), (6.6, 0), (7.6, 1.4), (7.6, 20.6), (6.6, 22), (4, 23.4), (0, 23.6)], .5), F, 'cuivre')
    tour('Calorifuge', [(7.6, 4.2), (8.3, 4.6), (8.3, 17.4), (7.6, 17.8)], F, 'toile', 16)
    for z in (3.2, 9, 13, 18.8): tour('Frette', [(7.5, z-.55), (8.55, z-.4), (8.55, z+.4), (7.5, z+.55)], F, 'laiton', 14)
    for x in (-9, 9): [vis(CU+UX*(x*1.32)+V3((0, 3*math.cos(a), 3*math.sin(a))), UX*(1 if x > 0 else -1), .5) for a in np.arange(5)*1.2566]
    for s in (1, -1): longeron((s*7.5, 12, 119), (s*7.5, 17, 130), UX, 2.6, 3.4, .7, 0, 'fer_noir', 1)
    cadran(repere((-12.0, 16, 130), -UX), 3.6, 24, 18, 14, animer=(.04, 3))
    barre('Pipe_cadran', (-10.6, 16, 130), (-14.0, 16, 130), 1.0, 'laiton', n=6)
    # prise de vapeur (poste) sous la cuve, flanc droit
    conduite([(-7, 17, 123), (-10, 18, 117), (-15, 18, 117)], 1.1, 'cuivre', coude=1.6); bride((-14.8, 18, 117), -UX, 1.1)
    tour('Prise', [(1.2, 0), (2.2, .2), (2.2, 2.2), (1.8, 2.4), (1.8, 3.4), (0, 3.4)], repere((-15, 18, 117), -UX), 'laiton', 8)
    ancre('prise_vapeur', (-18.6, 18, 117), -UX)
    # barillet K-E13 et son remontage a cle carree de 9, flanc gauche, roue a rochet et pignon
    BA = V3((12.6, 9, 120))
    Mb = base3(BA, UY, UX)
    tour('Barillet', arrondir([(0, -2.6), (5.2, -2.6), (5.8, -1.8), (5.8, 1.2), (5.2, 2.0), (0, 2.2)], .3), Mb, 'tole')
    roue('Rochet', .2, 16, .9, Mb@Matrix.Translation((0, 0, 2.7)), 'laiton', trou=.7, bras=0)
    B2, ph2 = engrener(Mb@Matrix.Translation((0, 0, 2.7)), .2, 16, 12, math.radians(65))
    roue('Pignon_remontoir', .2, 12, 1.0, B2@Matrix.Rotation(ph2, 4, 'Z'), 'acier', trou=.3)
    barre('Carre_cle', Mb@V3((0, 0, 2)), Mb@V3((0, 0, 5.2)), .55, 'acier_poli', n=4)
    barre('Axe_remontoir', B2@V3((0, 0, -3)), B2@V3((0, 0, 1.2)), .5, 'acier_poli')
    [vis(Mb@V3((4.3*math.cos(a), 4.3*math.sin(a), 2.1)), Mb.to_3x3()@UZ, .4, 'bronze') for a in np.arange(5)*1.2566]
    # batterie 150 Wh a l'avant du bassin, bornes de porcelaine
    boite('Batterie', (0, 2.5, 117), (13, 8, 11), 'peinture_noire', .9)
    for x in (-4.5, 0, 4.5): boite('Sangle_batt', (x, 2.5, 117), (1.2, 8.6, 11.6), 'fer_noir', .2)
    for x in (-4, 4): tour('Borne', [(1.5, 0), (1.3, .5), (.9, 1.3), (1.1, 1.8), (0, 2.2)], repere((x, 2.5, 122.4), UZ), 'porcelaine', 10)
    plaque_id((0, -1.55, 116.4), -UY, [('150 WH', 1.8)], 10, 4.4)
    # purge : pot sous la cuve, bec tourne vers l'arriere
    tuyau('Purge', [(5.5, 17, 123.4), (6, 20, 116), (6, 25, 110)], .65, 'cuivre')
    boite('Pot_purge', (6, 25.3, 108.8), (3, 3, 3.6), 'laiton', .8); vapeur((6, 25.8, 107), (0, .2, -1), .1, .015, .3, 'goutte', .35, parent=bas)
    # loupe des lames, pendue a une chainette sous la traverse
    chaine([(-9, 6, 111), (-9.4, 3, 106), (-9.2, 3, 101)], pas=1.7, w=.6, ferme=False)
    tour('Loupe', [(3.0, -.5), (3.3, 0), (3.0, .5), (2.3, .3), (2.3, -.3), (3.0, -.5)], repere((-9.2, 2.6, 97.8), (0, 1, 0)), 'laiton', 12)
    tour('Verre_loupe', [(2.35, -.12), (0, .35)], repere((-9.2, 2.6, 97.8), (0, -1, 0)), 'verre', 12)
    barre('Manche_loupe', (-9.2, 2.8, 97.8+3), (-9.2, 3, 101.2), .55, 'fer_noir')

# ================= JAMBES
lames = []
def jambe(s):
    cu = pivot('cuisse', H(s), bas); ti = pivot('tibia', K(s), cu); me = pivot('metatarse', A(s), ti); sa = pivot('sabot', Q(s), me)
    h, k, a, q = H(s), K(s), A(s), Q(s)
    peint = 'fer_noir'
    with pris(cu):
        for d in (2.4, -2.4): longeron(h, k, UX, 5.0, 3.6, .8, d, peint, 3)
        tourillon(k, UX, 3.6, 7.2, 'laiton' if s < 0 else 'bronze')
        barre('Entretoise', h.lerp(k, .55)+UX*-3.2, h.lerp(k, .55)+UX*3.2, .9, 'acier')
        boite('Chape_verin', tuple(h.lerp(k, .62)+V3((0, 2.6, 0))), (3.4, 3.2, 4), 'fonte', .6)
        # plaque rapportee boulonnee, mal assortie
        M_ = base3(h.lerp(k, .5)+UX*s*3.1, (k-h), UX*s)
        plaque('Rapiece' , [rectangle(13 if s > 0 else 10, 5.4, 1.2)], .45, M_, 'tole_rouillee' if s > 0 else 'peinture_verte', .1)
        for x in (-4.5, 4.5) if s > 0 else (-3.5, 3.5):
            for y in (-1.6, 1.6): vis(M_@V3((x, y, .2)), UX*s, .32, tete='fendue')
    # carenages anti-gravillons, sur les faces avant : laiton bosselé, depareillés d'une jambe a l'autre
    def carenage(par, p0, p1, ecart, larg, mat, creux):
        d = (p1-p0).normalized(); n = V3((0, -abs(d.z), -abs(d.y) if par is ti else abs(d.y))).normalized()
        with pris(par):
            P = [p0+n*ecart*.55, p0.lerp(p1, .18)+n*ecart, p0.lerp(p1, .5)+n*(ecart+creux), p0.lerp(p1, .82)+n*ecart, p1+n*ecart*.55]
            sec = [(-larg/2, -.9), (-larg*.28, .25), (0, .55), (larg*.28, .25), (larg/2, -.9), (larg*.27, -.35), (0, -.05), (-larg*.27, -.35)]
            balayage('Carenage', lissage(P, 7), sec, mat, haut=n)
            for u in (.22, .78):
                o_ = p0.lerp(p1, u); c = o_+n*(ecart+creux*.45); vis(c+n*.35, n, .55, 'bronze')
                barre('Entretoise_car', o_+UX*-2.8, o_+UX*2.8, .5, 'fer_noir', n=4); barre('Patte_carenage', o_, c, .6, 'fer_noir', n=4)
    carenage(cu, h.lerp(k, .14), h.lerp(k, .9), 4.6, 7.4 if s < 0 else 6.8, 'laiton' if s < 0 else 'peinture_rouge', 1.3)
    carenage(ti, k.lerp(a, .1), k.lerp(a, .86), 3.4, 5.6 if s < 0 else 5.0, 'laiton' if s < 0 else 'laiton_mat', .9)
    # verin de la cuisse (huile), sur la face arriere
    verin((s*11.5, 21.5, 118), tuple(h.lerp(k, .62)+V3((0, 3.6, 0))), D=3.4, tige=1.4, sortie=.42, mat='peinture_noire', prises=False, pivots=(bas, cu))
    with pris(bas): boite('Chape_bassin', (s*11.5, 19.3, 117.4), (3.8, 4.8, 4), 'fonte', .6)
    with pris(ti):
        for d in (1.9, -1.9): longeron(k, a, UX, 3.6, 2.8, .75, d, peint, 4)
        for u in (.25, .72): barre('Entretoise', k.lerp(a, u)+UX*-2.3, k.lerp(a, u)+UX*2.3, .75, 'acier')
        tourillon(a, UX, 3.0, 6.0, 'laiton_mat')
        for u in (.12, .85): collier(k.lerp(a, u), (a-k), 1.2, 'laiton')
    with pris(me):
        for d in (1.6, -1.6): longeron(a, q, UX, 2.8, 2.6, .7, d, 'laiton_mat', 3)
        for u in (.22, .78): collier(a.lerp(q, u), (q-a), 2.0, 'fer_noir')
        barre('Entretoise', a.lerp(q, .5)+UX*-2, a.lerp(q, .5)+UX*2, .7, 'acier')
        # talon : eperon qui tire les lames
        dm = (a-q).normalized(); talon = a+V3((0, 7.0, 3.2))
        longeron(a, talon, UX, 2.2, 1.3, .7, 0, 'acier', 1)
        barre('Axe_talon', talon+UX*-2.4, talon+UX*2.4, .75, 'acier_poli')
    tal = a+V3((0, 7.0, 3.2))
    # lames de jarret : 5 lames d'acier a ressort rivees au tibia, en arc, tirees par le talon
    haut = k.lerp(a, .09)+V3((0, 3.4, 2.4)); mid = k.lerp(a, .52)+V3((0, 9.5, 8.0))
    with pris(ti):
        boite('Bride_lames', tuple(haut+V3((0, -1.2, -.4))), (6.6, 5.6, 4.6), 'fonte', .7)
        for x in (-1.8, 1.8): vis(haut+V3((x, 1.3, 1.6)), (0, .5, .8), .55)
        for i in range(5):
            u1 = 1.0-i*.17; P = [haut+V3((0, i*-.55, i*-.45)), haut.lerp(mid, .5*u1)+V3((0, 2.4*u1-i*.55, 2.2*u1-i*.45)), haut.lerp(mid, u1)+V3((0, -i*.55, -i*.45))]
            m = ('acier_poli' if i in (0, 2) else 'acier') if not (s > 0 and i == 2) else 'cuivre'
            balayage(f'Lame_haut', lissage(P, 9), rectangle(5.2 if i < 4 else 4.6, .5), m, haut=UY)
        C_ = lissage([haut, haut.lerp(mid, .5)+V3((0, 2.4, 2.2)), mid], 9)
        for k_ in (1, 3): p = C_[k_]+V3((0, .1, .2)); rivets([p+UX*1.3, p+UX*-1.3], [(0, .7, .7)]*2, .4, 'bronze')
        boite('Etrier_mi', tuple(mid+V3((0, -1.0, -.8))), (5.6, 3.4, 2.6), 'fer_noir', .4)
    av = av_()
    d = tal-mid; L = d.length
    for i in range(3):
        P = [mid+V3((0, -i*.55, -i*.45)), mid.lerp(tal, .5*(1-i*.17))+V3((0, 2.6-i*.6, 1.2-i*.5)), mid.lerp(tal, 1-i*.2)+V3((0, -i*.3, -i*.3))]
        balayage('Lame_bas', lissage(P, 9), rectangle(5.2, .5), 'acier' if i else 'acier_poli', haut=UY)
    boite('Oeil_lame', tuple(tal), (5.6, 2.2, 2.2), 'acier', .5)
    bas_l = neuf(av); viser(bas_l, ti, mid, me, tal)
    # tirant du talon et gaine a huile
    with pris(cu):
        flexible([tuple(h+V3((-s*3, 4.6, 1))), tuple(h.lerp(k, .35)+V3((-s*4.6, 5.6, 2))), tuple(h.lerp(k, .75)+V3((-s*4.4, 3, 0))), tuple(k+V3((-s*3.6, 1.6, .5)))], .6)
    with pris(ti):
        flexible([tuple(k+V3((-s*3.6, 1.6, -.5))), tuple(k.lerp(a, .35)+V3((-s*4.2, -2.4, -.8))), tuple(k.lerp(a, .8)+V3((-s*3.2, -.8, 0))), tuple(a+V3((-s*3, .4, .6)))], .42)
    # sabot : semelle cambree, trois griffes acier trempe, vis sans fin et roue d = 15
    with pris(sa):
        tourillon(q, UX, 2.3, 4.6, 'bronze', gr=False)
        for d in (1.9, -1.9): longeron(q, q+V3((0, -6.5, -3.8)), UX, 2.3, 1.7, .6, d, 'fer_noir', 1)
        prof = [(-7.5, 2.8), (-9.0, 4.0), (-4.5, 6.6), (4.0, 6.4), (7.6, 4.0), (6.8, 2.8)]
        M_ = Matrix(((0, 0, 1, q.x), (1, 0, 0, q.y-4), (0, 1, 0, 0), (0, 0, 0, 1)))
        plaque('Sabot', [prof[::-1]], 9.0, M_, 'fer_noir', .9)
        plaque('Fer_sabot', [[(-8.6, 2.4), (-7.0, 3.4), (7.6, 3.4), (7.0, 2.4)]], 10.0, M_, 'acier', .35)
        for y in (-5.5, 4.5):
            for sx in (-1, 1): vis(V3((q.x+sx*5.0, q.y-4+y, 3.0)), UX*sx, .38, tete='fendue')
        for x, y in ((-3.0, -10.5), (0.3, -12.0), (3.4, -10.0)):
            p0 = V3((q.x+x*.9, q.y-4+y+4.4, 3.0)); p1 = V3((q.x+x*1.15, q.y-4+y+1.2, 1.9)); p2 = V3((q.x+x*1.3, q.y-4+y, 0.0))
            tuyau('Griffe', [p0, p1, p2], .8, 'acier_poli', rayons=[1.0, .85, .12], n=4)
        tuyau('Griffe', [(q.x, q.y+2.4, 3.0), (q.x, q.y+5.0, 2.2), (q.x, q.y+5.8, 0)], .8, 'acier_poli', rayons=[1.0, .8, .12], n=4)
        # vis sans fin et roue (30 dents) sur le flanc exterieur
        px = q.x+s*5.2; R_ = V3((px, q.y-2.5, 6.4))
        tour('Roue_vis', [(.0, -.45), (1.5, -.45), (1.5, .45), (0, .45)], repere(R_, UX*s), 'bronze', 22, mod=lambda a, k: .22*np.cos(a*22)*np.ones_like(k))
        tuyau('Vis_sans_fin', [(px+s*.1+.62*math.cos(t), R_.y-2+4*t/(8*math.pi), R_.z+1.95+.62*math.sin(t)) for t in np.linspace(0, 8*math.pi, 24)], .2, 'laiton', lisse=False, n=4)
        barre('Arbre_vis', (px+s*.1, R_.y-2.6, R_.z+1.95), (px+s*.1, R_.y+3.0, R_.z+1.95), .35, 'acier')
        boite('Palier_vis', (px-s*.6, R_.y+2.7, R_.z+1.5), (2.2, 1, 2.2), 'fonte', .3)
        boite('Moteur_griffe', (q.x+s*3.0, R_.y+3.7, R_.z+1.6), (3.8, 2.4, 3.0), 'laiton_mat', .7)
    ancre('accroche', (q.x, q.y-12, 0), UY, parent=sa, usage='crampon')
    return cu, ti, me, sa
J = {s: jambe(s) for s in (1, -1)}

# ================= TORSE : colonne penchee, cage ouverte, proue de poitrine
ep_droite = V3((-13.5, -9, 154))
with pris(tor):
    col = [(0, 11, 122), (0, 10, 134), (0, 3, 146), (0, -7, 156), (0, -13, 163)]
    for x in (-3.2, 3.2): tuyau('Echine', [V3(p)+V3((x, 3.5, 0)) for p in col], 1.25, 'fer_noir', n=5)
    for p, r in zip(lissage([V3(p)+V3((0, 3.5, 0)) for p in col], 8), [1]*8):
        boite('Vertebre', tuple(p), (9, 2.6, 2.2), 'laiton_mat', .6)
    boite('Reins', (0, 10, 123), (9, 8, 6), 'fonte', 1.2)
    # cotes : cerceaux plats ouverts devant, rives rivetees
    for i, (yc, z, rx, ry) in enumerate(((5.2, 133, 10.5, 8.5), (0.6, 141, 12, 9.2), (-4.6, 149, 12.4, 9.6), (-9, 156.5, 10.5, 8.4))):
        pts = [(rx*math.sin(t), yc-ry*math.cos(t)*.9, z+3.0*math.cos(t)-1.5) for t in np.linspace(math.radians(38), math.radians(322), 19)]
        balayage('Cote', pts, rectangle(.55, 1.8), 'laiton' if i % 2 == 0 else 'fer_noir', haut=UZ)
        for t in (math.radians(38), math.radians(322)):
            p = V3((rx*math.sin(t), yc-ry*math.cos(t)*.9, z+3.0*math.cos(t)-1.5)); vis(p, (math.sin(t), -math.cos(t), 0), .55)
    for x in (-9.2, 9.2): barre('Montant', (x, 1, 130), (x*1.02, -10, 158), .8, 'acier')
    # plaques d'epaule et barre d'epaules
    barre('Barre_epaules', (-13.5, -9, 154), (16, -7, 153), 2.0, 'acier')
    boite('Collet', (0, -12, 160.5), (10, 9, 5), 'fonte', 1.6)
    # moteur a huile et pompe au ventre, train 14/40/12/32 visible par l'ouverture
    boite('Carter_moteur', (-1.0, 3.6, 137), (12, 4.0, 13), 'fonte', 1.0)
    Mg = repere((5.0, -20.4, 143.6), -UY)
    axes, w = train('Train', Mg, [(.4, 12, 24, math.radians(92 if Mg.to_3x3().col[1].z > 0 else -92)), (.4, 12, 20, math.radians(100 if Mg.to_3x3().col[1].z > 0 else -100))], 1.1, ep=.9)
    for i_, a_ in enumerate(axes):
        p = a_.translation; q_ = V3((p.x, -20.4, p.z))
        barre('Palier', (q_.x, -19.0, q_.z), (q_.x, -13.0, q_.z), 1.1, 'bronze', n=6); barre('Moyeu_train', q_-UY*2.6, q_+UY*2.0, .8, 'acier_poli', n=6)
        tour('Chapeau_train', [(1.7, -.3), (1.5, .5), (.7, 1.0), (0, 1.1)], repere(q_-UY*(2.6 if i_ else 1.6), -UY), 'laiton', 10)
    barre('Traverse_train', (5.0, -16.6, 143.6), (-.3, -16.6, 143.8), .7, 'fer_noir', n=5)
    # bride en col de cygne qui tient les bouts d'arbres
    balayage('Bride_train', lissage([(10.6, -15.0, 141.6), (7.6, -22.6, 143.0), (3.8, -23.4, 151.0), (4.4, -22.6, 158.0), (10.4, -14.6, 161.0)], 16), rectangle(1.5, .55), 'fer_noir', haut=-UY)
    for x, z in ((-6.4, 131.4), (4.6, 143.6), (4.4, 131.2), (-6.0, 142.6)): vis((x, 1.55, z), -UY, .5)
    barre('Cylindre_moteur', (5.4, 1.0, 131), (5.4, 1.0, 141), 2.4, 'laiton', .6); barre('Chapeau_cyl', (5.4, 1.0, 141), (5.4, 1.0, 143), 1.4, 'acier', .3)
    for z in (133, 136, 139): tour('Ailette', [(2.3, -.2), (3.2, -.15), (3.2, .15), (2.3, .2)], repere((5.4, 1.0, z), UZ), 'fer_noir', 14)
    conduite([(-6, 15, 132), (-8.6, 10, 134), (-8.6, 2.6, 139.6), (-6, 2.6, 139.6)], .8, 'cuivre', coude=2.0)
    robinet((-8.6, 8.2, 135.2), (0, -.8, .5), -UX, .75, 'laiton')
    flexible([(5.4, 1.5, 131), (8.2, 8, 126), (6, 17, 122)], .7)
    # echappement : tuyere courte sous le tambour, bouffees
    conduite([(4.0, 7.0, 143), (6, 14, 148), (8.5, 19, 156), (8.5, 21, 164)], 1.25, 'tole_rouillee', coude=2.6)
    cheminee((8.5, 21, 163.6), 6.5, 1.7, mat='fer_noir', brides=1)
    # proue de poitrine : deux tôles en V, plaque de matricule
    for s in (1, -1):
        Mp = base3((s*3.6, -16.8, 151.5), (s*.93, .38, 0), (s*.4, -.91, .12))
        plaque('Proue', [[(-4.0, -7.5), (4.4, -5.6), (4.6, 4.8), (-3.6, 7.2)] if s > 0 else [(-4.4, -5.6), (4.0, -7.5), (3.6, 7.2), (-4.6, 4.8)]], .65, Mp, 'laiton' if s < 0 else 'tole', .18)
        for y in (-4.2, -1.2, 1.8, 4.4): vis(Mp@V3((s*3.2, y, .4)), Mp.to_3x3()@UZ, .38, tete='fendue')
    barre('Arete', (0, -18.2, 143.2), (0, -17.0, 159), .9, 'fer_noir')
    barre('Liaison_proue', (0, -16.8, 156), (0, -12, 159), .9, 'acier')
    barre('Liaison_cote', (0, -17.0, 156), (0, -13.5, 159), .8, 'acier')
    barre('Liaison_basse', (0, -17.8, 144), (0, 2.4, 141.5), .8, 'acier')
    plaque_id((-5.0, -18.4, 151.0), (-.4, -.91, .1), [('COUR', 2.2), ('6640', 3.0)], 8.6, 7.4, mat='email_blanc')
    plaque_id((-4.6, -17.9, 144.6), (-.4, -.91, .1), [('FONDERIE', 1.2)], 7.4, 2.6)
    FL = repere((0, -18.6, 144.0), (.1, -1, -.35))
    tour('Culot_fanal', [(0, -.6), (1.7, -.4), (1.7, 1.0), (1.3, 1.4)], FL, 'laiton', 8); tour('Ampoule', [(1.5, 1.1), (1.3, 2.4), (0, 3.4)], FL, 'lampe', 8)
    for a_ in (0, 2.1, 4.2): tuyau('Grille_fanal', [FL@V3((1.6*math.cos(a_), 1.6*math.sin(a_), 1.0)), FL@V3((1.5*math.cos(a_), 1.5*math.sin(a_), 3.0)), FL@V3((0, 0, 3.9))], .14, 'fer_noir', n=3)
    lampe(FL@V3((0, 0, 3.0)), 25, (1., .62, .26), 4, parent=tor)
    # barre du carquois sur le dos
    for z, y in ((143, 12.0), (158, 4.5)):
        boite('Bride_carquois', (0, y, z), (19, 2.4, 2.2), 'fer_noir', .5); barre('Appui', (0, y-1, z), (0, y-6.5, z-1.5), .9, 'acier')

# tubes a cartouches : trois tubes de hauteurs differentes, inclines vers l'arriere, a gauche du dos
with pris(tor):
    for x, y0, z0, L, m in ((-7.2, 12.6, 134, 55, 'laiton'), (-0.6, 13.6, 131, 63, 'cuivre'), (6.4, 12.8, 138, 46, 'laiton_mat')):
        d = V3((x*.01, .20, .98)).normalized(); p = V3((x, y0, z0)); R_ = 3.1
        F = repere(p, d)
        tour('Tube_cart', arrondir([(0, 0), (R_*.8, 0), (R_, 1.4), (R_, L-4), (R_*1.18, L-3.6), (R_*1.18, L-.8), (R_*.9, L), (0, L+.2)], .3), F, m, 10)
        for u in (.22, .7): tour('Cercle', [(R_-.15, L*u-.7), (R_+.55, L*u-.45), (R_+.55, L*u+.45), (R_-.15, L*u+.7)], F, 'fer_noir', 12)
        e = p+d*(L-.1); tour('Calotte', [(2.6, -.3), (2.4, .9), (1.3, 1.9), (0, 2.2)], repere(e, d), 'acier', 12)
        barre('Ergot', e+d*.8+UX*-3.2, e+d*.8+UX*3.2, .45, 'acier_poli', n=6)
        for u in (.5,):
            c = F@V3((0, -R_-.1, L*u)); tour('Regard', [(.9, -.1), (1.2, .2), (.9, .55), (0, .35)], repere(c, d.cross(UX)*-1), 'verre_ambre', 8)
    for z, y in ((143, 14.6), (158, 17.4)):
        balayage('Cerclage_carquois', [(-11, y-1.5, z), (-8, y+3.6, z), (0, y+4.6, z), (8, y+3.4, z), (11, y-2.0, z)], rectangle(.5, 1.8), 'fer_noir')
    for x in (-10.6, 10.6): barre('Jambe_carquois', (x, 13.2, 143), (x, 4.8, 141), .8, 'acier')

# ================= TAMBOUR A PLIS (epaule gauche)
TB = V3((21.5, -3, 152))
tam = pivot('tambour', TB, tor, UY)     # axe Y : tourne d'un sixieme
with pris(tor):
    for y in (-18.4, 14.4):
        longeron((14.5, -7.5 if y < 0 else 2, 153), (21.5, y*.97, 152), UY, 3.0, 3.4, .9, 0, 'fer_noir', 1)
        barre('Palier_tambour', (21.5, y-1.2 if y < 0 else y-.4, 152), (21.5, y+.4 if y < 0 else y+1.2, 152), 2.2, 'bronze')
    barre('Arbre_tambour', (21.5, -19.8, 152), (21.5, 16.2, 152), 1.0, 'acier_poli')
    barre('Rail_tambour', (14.5, -7.5, 153), (14.5, 2, 153), 1.0, 'acier')
    graisseur((21.5, -19.6, 154.4), UZ, .5)
with pris(tam):
    F = base3((21.5, -15.5, 152), UX, UY)          # Z local vers +Y : face avant en z=0
    r = 11.0; L = 27
    tour('Tambour', arrondir([(0, .4), (r*.9, .4), (r, 1.6), (r, L-1.6), (r*.9, L-.4), (0, L-.4)], .5), F, 'peinture_rouge', 20)
    for z in (1.2, 8.2, 18.8, L-1.2): tour('Jonc', [(r-.1, z-.8), (r+.55, z-.55), (r+.55, z+.55), (r-.1, z+.8)], F, 'laiton' if z in (1.2, L-1.2) else 'fer_noir', 16)
    for i in range(6):
        a = math.radians(i*60); c = F@V3((math.cos(a)*7.0, math.sin(a)*7.0, .3))
        tour('Levre', [(2.0, 0), (3.1, -.1), (3.1, -.9), (2.6, -1.3), (2.2, -.8)], repere(c, UY), 'laiton' if i != 4 else 'acier', 12)
        tour('Trou_alv', [(2.3, -.55), (0, -.55)], repere(c, UY), 'trou', 14)
        sr = F@V3((math.cos(a+.5)*9.2, math.sin(a+.5)*9.2, 0)); boite('Serrure', tuple(sr+V3((0, -.2, 0))), (2.0, 1.4, 1.6), 'bronze', .3)
        barre('Lame_serrure', sr+V3((0, -.9, 0)), c.lerp(sr, .35)+V3((0, -1.1, 0)), .3, 'acier_poli', n=4)
        rivets([F@V3((math.cos(a+.25)*10.9, math.sin(a+.25)*10.9, z)) for z in (5, 22)], [(F.to_3x3()@V3((math.cos(a+.25), math.sin(a+.25), 0)))]*2, .55, 'bronze')
    tour('Moyeu_alv', [(3.2, -.2), (3.0, -1.4), (1.5, -2.2), (0, -2.4)], base3((21.5, -15.5, 152), UX, UY), 'laiton_mat', 14)
    # matricules de clients : plaques grattees et repeintes
    for i, (a, t, m) in enumerate(((20, '7283', 'email_blanc'), (80, '0908', 'tole'), (145, '1137', 'peinture_creme'))):
        a = math.radians(a); n = F.to_3x3()@V3((math.cos(a), math.sin(a), 0)); p = F@V3((math.cos(a)*10.75, math.sin(a)*10.75, 13.5))
        Mt = base3(p+n*.2, n.cross(UY), n); plaque('Etiquette', [rectangle(7.4, 4.2, .5)], .45, Mt, m, .1)
        if i < 2: texte(t, Mt@Matrix.Translation((0, 0, .3)), 2.6, 'encre')
    for a in (math.radians(250), math.radians(300)):
        for z in (6, 21):
            p = F@V3((math.cos(a)*11.1, math.sin(a)*11.1, z)); n = F.to_3x3()@V3((math.cos(a), math.sin(a), 0))
            boite('Griffure', (0, 0, 0), (3.4, .12, .2), 'tole', .02, base3(p, UY, n) @ Matrix.Rotation(rnd.uniform(-.5, .5), 4, 'Z'))

# ================= TETE : casque profile, trois vues, trompe d'huissier
TC = V3((0, -26, 175))
PT = V3((0, -20, 171))
SCALE_T = Matrix.Translation(PT)@Matrix.Scale(1.2, 4)@Matrix.Translation(-PT)
TETE_S = lambda p: SCALE_T@V3(p)
def casque(u, v):
    # v : 0 nuque, 1 museau ; u : angle
    a = u*2*np.pi; y = 12.0-v*25.0
    w = np.interp(v, [0, .08, .28, .55, .78, .92, 1.0], [2.5, 6.0, 8.3, 8.0, 5.6, 3.2, .8])
    ht = np.interp(v, [0, .08, .28, .55, .78, .92, 1.0], [2.0, 6.4, 9.3, 8.7, 6.1, 3.3, .7])
    hb = np.interp(v, [0, .08, .28, .55, .78, .92, 1.0], [2.0, 4.2, 6.4, 6.6, 5.4, 3.2, .7])
    zc = np.interp(v, [0, .5, 1.0], [2.0, 0, -2.6])
    c, sn = np.cos(a), np.sin(a)
    x = w*np.sign(c)*np.abs(c)**.85; z = zc+np.where(sn > 0, ht, hb)*np.sign(sn)*np.abs(sn)**.85
    return np.stack([x, TC.y+y, TC.z+z], 1)
E1 = V3((0, -36.6, 176.2))        # oeil horizon (devant)
E2 = V3((-4.4, -33.0, 171.0))     # oeil vers le sol, bas droit
with pris(tet):
    P, N, T = surface(casque, 56, 40)
    f = np.full(len(P), 4.0)
    for c, r in ((E1, 4.9), (E2, 3.6)): f = np.minimum(f, np.linalg.norm(P-np.array(c), axis=1)-r)
    for i in range(3):   # ouies sur les flancs
        for sx in (-1, 1):
            d = np.sqrt(((P[:, 1]-(-19+i*3.2-(P[:, 2]-175)*.45))*2.4)**2+((P[:, 2]-175)*.55)**2+((P[:, 0]-sx*8.0)*.6)**2); f = np.minimum(f, d-2.0)
    f = np.minimum(f, (P[:, 1]-(TC.y-12.4)))
    tole('Casque', P, N, T, f, 'laiton', base=.1, ep=.45, r=.35, riv=(.8, 7.5, .34), graine=12, bosse=.05)
    boite('Ame', (0, -23, 175), (9, 14, 10), 'trou', 2.5)
    boite('Support_yeux', (0, -31, 175.5), (6.0, 8, 5.0), 'fer_noir', 1.2)
    # crete et ailerons profiles
    plaque('Crete', [[(-9, 0), (-4, 2.4), (3, 3.0), (13, 4.6), (10, 1.0), (6, -.8)]], .8, Matrix(((0, 0, 1, 0), (1, 0, 0, -25), (0, 1, 0, 183.2), (0, 0, 0, 1))), 'fer_noir', .18)
    for s in (1, -1):
        M_ = base3((s*8.4, -21, 177.5), (s*.12, .99, .1), (s, 0, .05))
        for i in range(3):
            plaque('Aileron', [[(-3.0, -.8), (10.5-i*2.6, -.2+i*.2), (11.5-i*2.6, .8), (-2.4, .9)]], .35, M_@Matrix.Translation((0, -i*2.0, -i*.45)), 'fer_noir' if i % 2 else 'laiton_mat', .08)
        vis((s*8.9, -23.4, 176.8), UX*s, .9, tete='fendue')
    # piqures de gravillons
    for i in range(22):
        v = rnd.uniform(.4, .93); u = rnd.choice((rnd.uniform(-.1, .1), rnd.uniform(.4, .6)))
        p = casque(np.array([u % 1]), np.array([v]))[0]; q = casque(np.array([(u+.004) % 1]), np.array([v]))[0]; o = casque(np.array([u % 1]), np.array([v+.004]))[0]
        n = V3(q-p).cross(V3(o-p)).normalized(); n = n if n.x*(p[0]) > 0 else -n
        tour('Piqure', [(rnd.uniform(.14, .32), .02), (0, .0)], repere(V3(p)+n*.62, n), 'trou', 6)
    # museau : nez d'acier et lame de coupe-vent
    tour('Bec', [(1.8, 0), (1.5, 1.6), (.7, 3.6), (0, 4.8)], repere((0, -37.6, 172.6), (0, -1, -.16)), 'acier', 10)

def oeil(c, d, r, lum=True, gueule=True):
    d = V3(d).normalized(); F = repere(c, d)
    tour('Orbite', [(r*.85, -2.6), (r*1.25, -2.2), (r*1.35, -.4), (r*1.2, .35), (r*.98, .45), (r*.85, -.1)], F, 'acier', 16)
    tour('Bague_oeil', [(r*1.2, .15), (r*1.32, .5), (r*1.18, .9), (r*.96, .7)], F, 'laiton', 16)
    tour('Iris', [(r*.86, -.9), (r*.52, -.3)], F, 'verre_ambre', 16); tour('Prunelle', [(r*.6, -.5), (r*.52, -.28), (r*.28, -.18), (0, -.16)], F, 'lueur' if lum else 'verre', 12)
    tour('Pupille', [(r*.28, -.12), (0, .1)], F, 'trou', 10)
    tour('Verre_oeil', [(r*.98, .35), (r*.7, .85), (r*.3, 1.15), (0, 1.22)], F, 'verre', 14)
    for a_ in range(4): vis(F@V3((r*1.22*math.cos(a_*1.571+.785), r*1.22*math.sin(a_*1.571+.785), .55)), d, max(.2, r*.12), 'bronze', 'carree')
with pris(tet):
    oeil(E1+V3((0, -.6, 0)), (0, -1, 0), 4.15)
    oeil(E2+V3((-1.4, -2.0, -1.0)), (-.35, -.75, -.58), 3.0)
    # treillis du hublot horizon
    # deux barreaux seulement devant le hublot : la prunelle reste lisible
    for x in (-1.9, 1.9): tuyau('Treillis', [(x, -37.6, 181.0), (x, -40.6, 176.2), (x, -37.6, 171.4)], .2, 'fer_noir', n=4)
    ancre('regard', TETE_S((0, -38.8, 176.2)), -UY, parent=tet)
    lampe(TETE_S((0, -40.6, 176)), 14, (1., .66, .3), 3, d=(0, -1, -.1), angle=70, parent=tet, groupe='signal')
    # tige de l'oeil arriere
    tige = [(2.0, -18, 183), (3.6, -12, 192), (4.8, -4, 198.6), (5.4, 5, 200.5)]
    tuyau('Tige_oeil', tige, .9, 'acier', n=6)
    flexible([(3.0, -18, 182.2), (5.6, -11.6, 190.4), (6.4, -4, 197), (6.2, 4, 199.4)], .4)
    for p in (tige[1], tige[2]): tourillon(p, UX, 1.4, 2.6, 'bronze', gr=False)
    tour('Boitier_arriere', arrondir([(0, -3.0), (2.2, -2.8), (3.0, -1.2), (3.0, .6), (2.4, 1.4)], .3), repere((5.4, 7.4, 200.6), (0, 1, -.1)), 'laiton_mat', 14)
    oeil((5.4, 9.0, 200.45), (0, 1, -.1), 2.3)
    barre('Visiere_arr', (2.4, 8.8, 203.2), (8.4, 8.8, 203.2), .5, 'fer_noir', n=6)
    tuyau('Cache_arr', [(2.6, 8.4, 202.6), (3.0, 9.8, 203.6), (5.4, 10.4, 204.4), (7.8, 9.8, 203.6), (8.2, 8.4, 202.6)], .35, 'fer_noir', n=5)
    # trompe d'huissier : grosse, disproportionnee, sur le flanc droit, pavillon devant
    tr = [(-7.6, -19, 171.5), (-12.0, -16.5, 169.4), (-15.4, -23, 167.0), (-15.2, -30, 168.6), (-13.4, -34, 171.0)]
    tuyau('Trompe', tr, 1.0, 'laiton', rayons=[.8, .9, 1.0, 1.15, 1.4], n=10)
    tour('Pavillon_trompe', [(1.4, -.5), (1.9, 2.0), (3.0, 4.4), (5.0, 6.4), (5.8, 7.2), (5.2, 7.3), (2.8, 5.0), (1.3, 2.2), (0, 1.8)], repere((-13.5, -33.6, 170.8), (-.22, -1, .2)), 'laiton', 18)
    tour('Levre_pav', [(5.4, 6.9), (6.1, 7.15), (5.5, 7.7), (5.1, 7.3)], repere((-13.5, -33.6, 170.8), (-.22, -1, .2)), 'laiton_mat', 18)
    barre('Patte_trompe', (-14.4, -27, 168), (-6.4, -25, 172), .6, 'fer_noir'); barre('Patte_trompe', (-13.0, -18, 169), (-6.4, -19, 172), .6, 'fer_noir')
    boite('Boite_anche', (-8.2, -18, 171.3), (3.4, 4.6, 3.8), 'bronze', .9)

# paupiere-visiere : coquille de tole qui descend sur l'oeil horizon (froid, fatigue) ou se releve (peur)
EC = E1+V3((0, -.6, 0))
pau = pivot('paupiere', TETE_S(EC), tet)
with pris(pau):
    nu, nv = 14, 4; V_ = []; F_ = []
    for r_ in (6.1, 5.55):
        for j in range(nv+1):
            el = math.radians(30+44*j/nv)
            for i in range(nu+1):
                az = math.radians(-78+156*i/nu); V_.append((EC.x+r_*math.cos(el)*math.sin(az), EC.y-r_*math.cos(el)*math.cos(az)*.92, EC.z+r_*math.sin(el)))
    W_ = nu+1; O_ = W_*(nv+1)
    for j in range(nv):
        for i in range(nu):
            a_ = j*W_+i; F_ += [[a_, a_+1, a_+W_+1, a_+W_], [O_+a_+W_, O_+a_+W_+1, O_+a_+1, O_+a_]]
    for i in range(nu): F_ += [[i+1, i, O_+i, O_+i+1], [nv*W_+i, nv*W_+i+1, O_+nv*W_+i+1, O_+nv*W_+i]]
    for j in range(nv): F_ += [[j*W_, (j+1)*W_, O_+(j+1)*W_, O_+j*W_], [(j+1)*W_+nu, j*W_+nu, O_+j*W_+nu, O_+(j+1)*W_+nu]]
    maillage('Paupiere', np.array(V_), F_, 'fer_noir')
    tuyau('Ourlet_paupiere', [V_[i] for i in range(0, W_, 2)], .42, 'laiton', n=5)
    for sx in (-1, 1): barre('Axe_paupiere', (EC.x+sx*4.2, EC.y-1.0, EC.z), (EC.x+sx*7.4, EC.y-1.0, EC.z), .6, 'acier', n=6); tourillon((EC.x+sx*6.9, EC.y-1.0, EC.z), UX, 1.5, 1.2, 'laiton', n=4, gr=False)
    for sx in (-1, 1): barre('Joue_paupiere', (EC.x+sx*6.6, EC.y-1.0, EC.z), (EC.x+sx*4.6, EC.y-1.6, EC.z+3.0), .5, 'fer_noir', n=5)

# machoire de parole (anche) sous le bec
mac = pivot('machoire', (0, -22, 169), tet)
with pris(mac):
    for i, (w_, z) in enumerate(((5.6, 169.4), (4.6, 168.0), (3.6, 166.6))):
        balayage('Lamelle', lissage([(-w_, -24, z+.4), (-w_*.7, -31+i, z), (0, -34.5+i*1.5, z-.3), (w_*.7, -31+i, z), (w_, -24, z+.4)], 10), rectangle(1.6, .45, .1), 'fer_noir' if i % 2 else 'laiton_mat', haut=UZ)
    for s in (1, -1): longeron((s*5.6, -22.5, 170), (s*3.4, -28, 166.6), UX, 1.5, .9, .5, 0, 'fer_noir', 1); tourillon((s*5.8, -22.4, 169.8), UX, 1.2, 1.6, 'acier', n=4, gr=False)
# tete grossie d'un bloc autour du haut du col : le visage porte a dix metres
bpy.context.view_layer.update()
for o in list(bpy.data.objects):
    if o.type == 'MESH' and o.parent in (tet, mac, pau):
        W_ = o.matrix_world.copy(); o.data.transform(W_.inverted()@SCALE_T@W_)
with pris(cou):
    tuyau('Col', [(0, -12, 160), (0, -17, 166), (0, -21, 171)], 2.6, 'fer_noir', n=10)
    for t in (.2, .5, .8):
        p = V3((0, -12, 160)).lerp(V3((0, -21, 171)), t); tour('Anneau_col', [(2.3, -.7), (3.9, -.45), (3.9, .45), (2.3, .7)], repere(p, (0, -.63, .77)), 'laiton', 14)
    flexible([(-3.5, -11, 159), (-5.6, -16, 167), (-3.4, -20, 172)], .55)

# ================= BRAS UNIQUE (droit)
SH = V3((-16.5, -9, 154)); EL = V3((-21, -2, 125.5)); WR = V3((-21, -17, 101.5))
L1 = (EL-SH).length; L2 = (WR-EL).length
ep = pivot('epaule', SH, tor); co = pivot('coude', EL, ep); po = pivot('poignet', WR, co)
with pris(tor):
    tourillon((-13.6, -9, 154), UX, 4.2, 4.6, 'laiton')
    boite('Chape_epaule', (-11.5, -9, 154), (3, 6.4, 6.4), 'fonte', 1.2)
with pris(ep):
    tourillon(SH, UX, 3.6, 3.4, 'bronze', gr=False)
    for d in (1.6, -1.6): longeron(SH, EL, UX, 3.3, 2.4, .65, d, 'acier', 3)
    tourillon(EL, UX, 2.6, 5.0, 'laiton_mat')
    plaque('Epauliere', [[(-6.5, -2), (-3, 5.2), (3.4, 5.4), (6.8, -1), (2.6, -.4), (-2.4, -.8)]], .55, Matrix(((0, 0, -1, -18.3), (1, 0, 0, -8.4), (0, 1, 0, 154), (0, 0, 0, 1))), 'peinture_rouge', .14)
    for y in (-4, 0, 4): vis((-18.5, -8.4+y, 156.4), -UX, .4, tete='fendue')
    ressort(SH+V3((0, 4.2, -5)), EL+V3((0, 3.6, 4)), 1.2, .28, 9, 'acier')
    for u, z_ in ((.18, 0), (.85, 0)): barre('Ergot_ressort', SH.lerp(EL, u)+V3((-1.8, 3.6, 0)), SH.lerp(EL, u)+V3((1.8, 3.6, 0)), .4, 'acier_poli')
    tuyau('Cable', [SH+V3((2.6, -1, -1)), SH.lerp(EL, .5)+V3((2.8, -2.4, 0)), EL+V3((2.6, -1, 1))], .28, 'fer_noir', n=5)
with pris(co):
    tuyau('Cubitus', [EL, EL.lerp(WR, .5)+V3((0, -.4, .4)), WR], 1.5, 'acier', n=8)
    for d in (2.2, -2.2): longeron(EL, WR, UX, 2.4, 1.8, .5, d, 'laiton', 3)
    tuyau('Cable', [EL+V3((0, -3.0, 0)), EL.lerp(WR, .5)+V3((0, -3.2, .8)), WR+V3((0, -2.4, 1.2))], .3, 'fer_noir', n=5)
    for u in (.5,): collier(EL.lerp(WR, u), (WR-EL), 1.7, 'fer_noir')
    tour('Manchette', [(2.5, -3), (3.3, -2.4), (3.0, 1.4), (2.2, 2)], repere(EL.lerp(WR, .86), WR-EL), 'tole_rouillee', 16)
    tourillon(WR, UX, 1.9, 5.6, 'bronze', gr=False)
# main a trois doigts (paume vers l'interieur) ; les doigts polis par les heurtoirs
doigts = []
with pris(po):
    boite('Paume', (-21, -19.6, 97.6), (4.6, 4.6, 6.2), 'fonte', 1.0)
    for x in (-22.6, -19.4): vis((x*.99, -21.8, 99), -UY, .35)
    longeron(WR, V3((-21, -19, 99)), UX, 1.9, 2.0, 4.0, 0, 'fer_noir', 1)
    ancre('main', (-21, -23, 91), -UY, parent=po, cote='droite')
for i, (x, y, dirx, dy) in enumerate(((-22.8, -20.6, -.4, -.7), (-19.2, -20.6, .4, -.7), (-21, -17.6, 0, .9))):
    f0 = V3((x, y, 94.8)); p = pivot('doigt', f0, po, UX); doigts.append((p, -dy))
    f1 = f0+V3((dirx*1.6, dy*3.2, -3.6)); f2 = f0+V3((dirx*1.0, dy*1.6 if i == 2 else dy*3.0, -8.2))
    with pris(p):
        tourillon(f0, UX, .9, 1.8, 'acier', n=3, gr=False)
        barre('Phalange', f0, f1, .75, 'acier'); tour('Noeud', [(0, -1), (1.0, -.4), (1.0, .4), (0, 1)], repere(f1, UX), 'laiton_mat', 8)
        tuyau('Phalange2', [f1, f1.lerp(f2, .5)+V3((0, dy*.6, -.2)), f2], .65, 'acier_poli', rayons=[1.0, .85, .35], n=6)
# pli scelle : cartouche dans la main
pli = pivot('pli', (-21, -22.4, 90), po)
with pris(pli):
    F = repere((-21, -16.6, 90.4), -UY)
    tour('Cartouche', arrondir([(0, 0), (1.9, 0), (2.25, .5), (2.25, 1.6), (1.9, 1.9), (1.9, 10.4), (2.25, 10.7), (2.25, 11.8), (1.9, 12.2), (0, 12.4)], .15), F, 'laiton', 10)
    for z in (3.6, 8.6): tour('Cran', [(1.7, z-.35), (2.3, z), (1.7, z+.35)], F, 'encre_rouge', 14)
    tour('Sceau', [(1.4, 11.9), (1.2, 13.2), (0, 13.4)], F, 'peinture_rouge', 10)

# ================= QUEUE : balancier de cuivre, boule de fonte bosselee
QB = V3((0, 24, 115)); QE = V3((3, 102, 138))
que = pivot('queue', QB, bas)
with pris(bas): tourillon(QB, UX, 3.6, 8.4, 'laiton')
with pris(que):
    d = (QE-QB).normalized()
    tuyau('Balancier', [QB, QB.lerp(QE, .35)+V3((0, 0, -1.5)), QB.lerp(QE, .7)+V3((0, 0, -.6)), QE], 1.8, 'cuivre', rayons=[1.1, .92, .78, .65], n=8)
    for u in (.08, .3, .55, .8): tour('Manchon', [(1.9-u*.8, -1.4), (2.6-u*.9, -.9), (2.6-u*.9, .9), (1.9-u*.8, 1.4)], repere(QB.lerp(QE, u)+V3((0, 0, -1.2*math.sin(u*math.pi))), d), 'fer_noir' if u != .55 else 'tole_rouillee', 12)
    barre('Levier_queue', QB+V3((0, 3, 2)), QB+V3((0, 9, 10)), .9, 'acier'); barre('Tirant_queue', QB+V3((0, 9, 10)), QB.lerp(QE, .34)+V3((0, 0, .2)), .45, 'acier_poli')
    def bosse(a, k): return -.55*np.clip(np.cos(a*1.0-1.1), 0, 1)**6*np.where((k > 2) & (k < 6), 1, 0)-.4*np.clip(np.cos(a-3.9), 0, 1)**8*np.where((k > 4) & (k < 8), 1, 0)
    pr = [(5.0*math.sin(t), -5.0*math.cos(t)) for t in np.linspace(0.03, math.pi-.03, 11)]
    tour('Boule', pr, repere(QE+d*4.4, d), 'fonte', 18, mod=bosse)
    tour('Col_boule', [(1.6, -1.2), (2.6, -.4), (2.4, 1.0)], repere(QE, d), 'laiton_mat', 14)
    tour('Ceinture_boule', [(4.6, -.55), (5.45, 0), (4.6, .55)], repere(QE+d*4.4, d), 'fer_noir', 18)
    [vis(repere(QE+d*9.25, d)@V3((1.6*math.cos(a), 1.6*math.sin(a), 0)), d, .45) for a in (0, 2.1, 4.2)]
verin((0, 24.6, 127), tuple(QB.lerp(QE, .2)+V3((0, 0, 1.4))), D=2.8, tige=1.2, sortie=.45, mat='laiton_mat', prises=False, pivots=(bas, que))
with pris(bas): boite('Chape_queue', (0, 22.6, 125.6), (4, 4.6, 3.6), 'fonte', .6)

# ================= MOUVEMENT
bpy.context.view_layer.update()
W0 = bas.matrix_world.copy()
def corps(dx=0, dy=0, dz=0, rx=0, ry=0, rz=0): placer(bas, dx, dy, dz, rx, ry, rz); bpy.context.view_layer.update()
def monde(p): return bas.matrix_world@W0.inverted()@V3(p)
L_cu = (K(1)-H(1)).length; L_ti = (A(1)-K(1)).length
def plante(s, y=0.0, z=0.0, meta=0.0, pied=0.0):
    """sabot à (repos + y, z) ; meta : repli en degrés du métatarse (positif : talon vers l'arrière, patte pliée) ; pied : inclinaison du sabot"""
    cu, ti, me, sa = J[s]
    h1 = monde(H(s)); q1 = Q(s)+V3((0, y, z))
    th = -meta; a1 = q1+Matrix.Rotation(math.radians(th), 3, 'X')@(A(s)-Q(s))
    # raccourci : le metatarse se redresse si la patte n'atteint pas le sol
    L = (a1-h1).length; m = (L_cu+L_ti)*.996
    if L > m:
        for i in range(60):
            meta2 = th+(i+1)*(1.5 if a1.y > h1.y else -1.5); a2 = q1+Matrix.Rotation(math.radians(meta2), 3, 'X')@(A(s)-Q(s))
            if (a2-h1).length <= m: a1 = a2; break
    k1 = cinematique2(h1, a1, L_cu, L_ti, (0, -1, 0))
    orienter(cu, H(s), K(s), h1, k1); orienter(ti, K(s), A(s), k1, a1); orienter(me, A(s), Q(s), a1, q1)
    W = _repos_monde_(sa); sa.matrix_world = Matrix.Translation(q1-Q(s))@Matrix.Translation(Q(s))@Matrix.Rotation(math.radians(pied), 4, 'X')@Matrix.Translation(-Q(s))@W
    bpy.context.view_layer.update()
def _repos_monde_(p):
    W = Matrix([list(r) for r in p['repos']]); q = p.parent
    while q is not None: W = (Matrix([list(r) for r in q['repos']]) if 'repos' in q else q.matrix_local)@W; q = q.parent
    return W
lis = lambda x: max(0., min(1., x))**2*(3-2*max(0., min(1., x)))
def rampe(t, *cles):
    for (a, x), (b, y) in zip(cles, cles[1:]):
        if t <= b: return x+(y-x)*lis((t-a)/max(b-a, 1e-6))
    return cles[-1][1]
def bras(t1, t2, p=0.0, o=0.0):
    """main visée en monde : t1 position du poignet, t2 pli du coude ; p : flexion du poignet ; o : ouverture des doigts"""
    bpy.context.view_layer.update()
    s1 = tor.matrix_world@tor_inv0@SH
    but = V3(t1); e1 = cinematique2(s1, but, L1, L2, t2); orienter(ep, SH, EL, s1, e1); orienter(co, EL, WR, e1, but)
    tourner(po, x=p)
    for d, sg in doigts: tourner(d, x=o*sg)
tor_inv0 = tor.matrix_world.inverted()
po_inv0 = po.matrix_world.inverted(); pli0 = pli.matrix_world.copy()
def poignet_repos(dx=0, dy=0, dz=0):
    return tor.matrix_world@tor_inv0@(WR+V3((dx, dy, dz)))
def repos_bras(dx=0, dy=0, dz=0, p=0, o=0):
    bpy.context.view_layer.update(); bras(poignet_repos(dx, dy, dz), (0, 1, 0), p, o)
def tete_(lac=0, tan=0, rou=0, mach=0): tourner(cou, z=lac*.45, x=tan*.4); tourner(tet, z=lac*.55, x=tan*.6, y=rou); tourner(mac, x=mach)
def base_(): neutre()
def paupiere(a): tourner(pau, x=a)

def repos(t):
    base_()
    # il pietine : transferts de poids, petits coups de sabot alternes
    p1 = max(0, math.sin(math.pi*((t*3) % 1))) if (t*3) % 2 < 1 else 0
    pa = lis(1-abs((t-.18)/.12)); pb = lis(1-abs((t-.62)/.12))
    sh = 2.6*(math.sin(2*math.pi*t*2))
    corps(sh*.55, .6*onde(t, 2, .1), -1.6+1.1*math.cos(4*math.pi*t*2), 1.2*onde(t, 1), 1.6*onde(t, 2), 1.2*onde(t, 1, .2))
    plante(1, -4*pa, 8*pa, 12*pa, -14*pa); plante(-1, 3*pb, 8*pb, 12*pb, -14*pb)
    tourner(tor, x=1.5*onde(t, 2, .2), y=-1.0*onde(t, 2))
    tourner(que, x=3*onde(t, 2, .35), z=9*onde(t, 1, .1))
    repos_bras(0, 1.5*onde(t, 1, .3), 1.2*onde(t, 2), p=4*onde(t, 2), o=2+3*onde(t, 3))
    paupiere(rampe(t, (0, 0), (.47, 0), (.5, 42), (.53, 0), (.86, 0), (.92, 16), (1, 0)))
    tete_(rampe(t, (0, 0), (.14, 0), (.24, -32), (.44, -32), (.56, 26), (.78, 26), (.9, 0), (1, 0)), 3*onde(t, 2, .15)-2, 3*onde(t, 1), 0)

APPUI = .27; T_M = .833; AVANCE = 3.33
def marche(t):
    base_()
    # deux appuis par cycle, chacun en APPUI, avec vol entre les deux : la masse tombe sur la lame puis repart
    def comp(u): return math.sin(math.pi*u/APPUI) if u < APPUI else 0.
    u1 = t % 1; u2 = (t+.5) % 1
    c = max(comp(u1), comp(u2))
    vol = 0.
    for u in (u1, u2):
        if APPUI <= u < .5: vol = math.sin(math.pi*(u-APPUI)/(.5-APPUI))
    dz = -9*c+6*vol-2
    corps(1.6*math.sin(2*math.pi*t), -1.5*c, dz, -5-1.5*c, -3*math.sin(2*math.pi*t), 4*math.sin(2*math.pi*t))
    stride = AVANCE*100*APPUI
    for s, u in ((1, u1), (-1, u2)):
        if u < APPUI:
            a = u/APPUI; y = stride*(a-.5)+2; z = 0
            meta = 4+14*comp(u)-12*lis((a-.6)/.4); pied = 16*lis((a-.7)/.3); z = 11.5*math.sin(math.radians(pied))
        else:
            w = (u-APPUI)/(1-APPUI); y = stride*(.5-lis(w))+2+10*math.sin(2*math.pi*w)*(1 if w < .5 else .2)
            meta = rampe(w, (0, -8), (.38, 40), (.66, 14), (1.0, 4))
            pied = rampe(w, (0, 16), (.3, 46), (.75, -12), (1.0, 0))
            z = 30*math.sin(math.pi*w)**.9+11.5*math.sin(math.radians(16))*(1-w)
        plante(s, y, z, meta, pied)
    tourner(tor, x=-6+2*c, z=-5*math.sin(2*math.pi*t))
    tourner(que, x=8-6*c+3*vol, z=-22*math.sin(2*math.pi*(t+.06)))
    bpy.context.view_layer.update()
    s_ = math.sin(2*math.pi*(t+.0))   # le bras part à l'opposé de la jambe gauche
    bras(poignet_repos(-2, -4+24*s_, 10+7*abs(s_)), (0, 1, .2), p=-10*s_, o=-6)
    paupiere(14+4*c)
    tete_(-3*math.sin(2*math.pi*t), 6+2*c, 0, 0)

tam0_inv = None
def _mix(A, B, u):
    ta, qa, _ = A.decompose(); tb, qb, _ = B.decompose(); return Matrix.Translation(ta.lerp(tb, u))@qa.slerp(qb, u).to_matrix().to_4x4()
CART_B = V3((-21, -16.6, 90.4))          # culot de la cartouche au repos
ALV = V3((14.5, 0, 152))                 # alveole interieure du tambour (repere de repos du torse)
def travail(t):
    base_()
    global tam0_inv
    bpy.context.view_layer.update()
    if tam0_inv is None: tam0_inv = tam.matrix_world.inverted()
    d = rampe(t, (0, 0), (.08, 0), (.28, 1), (.46, 1), (.54, .72), (.66, .72), (.72, 1), (.8, 1), (.98, 0), (1, 0))
    prise = rampe(t, (0, 0), (.3, 0), (.42, 1), (.45, 1), (.53, .25), (.68, .25), (.73, 1), (.75, 1), (.86, 0), (1, 0))   # enfoncement de la main
    tg = rampe(t, (0, 0), (.5, 0), (.64, 1), (.86, 1), (.97, 0), (1, 0))          # le tambour avance d'un sixieme
    corps(-1.6*d, -2*d, -5*d, 3*d, 2*d, 3*d)
    plante(1, -3*d, 0, -3*d, 0); plante(-1, 4*d, 0, 4*d, 0)
    tourner(tor, x=2*d, z=8*d, y=4*d)
    tourner(que, x=-4*d, z=10*d)
    bpy.context.view_layer.update()
    tourner(tam, z=60*tg)
    tete_(24*d, 14*d, -6*d, 0); paupiere(20*d)
    bpy.context.view_layer.update()
    MT = tor.matrix_world@tor_inv0
    base_y = -17.5+15.5*prise           # culot : devant la face, puis au fond de l'alveole
    via = MT@V3((-10, -36, 128)); w0 = poignet_repos(0, 0, 0)
    # poignet devant la face, sous la trompe et en avant des engrenages (y < -28) ; les doigts poussent, les lames de serrure avalent le pli
    pw = MT@V3((5.0, -33+7*prise, 146))
    pos = w0.lerp(via, d/.55) if d < .55 else via.lerp(pw, (d-.55)/.45)
    bras(pos, (-.3, -1, -.45), p=-48*d, o=20*lis((t-.44)/.04)*lis((.74-t)/.04))
    main = pli.matrix_world.copy()
    T_ = Matrix.Translation(V3((ALV.x, base_y, ALV.z))-CART_B)
    pose_alv = MT@T_@pli0
    if t < .45:
        k_ = lis((t-.2)/.12); pli.matrix_world = _mix(main, pose_alv, k_)
    elif t < .665:
        # lachee : le tambour l'emporte
        pli.matrix_world = tam.matrix_world@tam0_inv@Matrix.Translation(V3((ALV.x, -2.0, ALV.z))-CART_B)@pli0
    elif t < .75:
        # pli suivant, au fond de l'alveole qui vient de se presenter : la main le saisit
        pli.matrix_world = pose_alv
    else:
        pli.matrix_world = _mix(pose_alv, main, lis((t-.75)/.09))
    bpy.context.view_layer.update()

def parle(t):
    base_()
    b = max(0, math.sin(2*math.pi*t*4))**.6*(1 if t < .72 else 0)
    corps(.6*onde(t, 1), 0, -1+.8*onde(t, 4), 1*onde(t, 2), 1.4*onde(t, 1), 0)
    plante(1); plante(-1)
    tourner(tor, x=-3*lis(t*6)*lis((1-t)*6), z=3*onde(t, 1))
    tourner(que, x=10*b, z=6*onde(t, 2))
    bpy.context.view_layer.update()
    g = rampe(t, (0, 0), (.15, 1), (.7, 1), (.9, 0), (1, 0))
    bras(poignet_repos(-3*g, -12*g, 20*g+5*onde(t, 3)*g), (0, 1, -.2), p=-25*g, o=10*g*(1+onde(t, 6)))
    paupiere(-12*g+40*rampe(t, (0, 0), (.4, 0), (.44, 1), (.5, 0), (1, 0)))
    tete_(-14*g+8*onde(t, 2)*g, -6*g, 8*onde(t, 1)*g, 22*b)

def froid(t):
    base_()
    r = onde(t)
    corps(0, 8, -40+1.2*r, 4, 2.5, 0)
    plante(1, -4, 0, 32, 0); plante(-1, 3, 0, 35, 0)
    tourner(tor, x=24+2*r, y=-3); tourner(que, x=-44+2*r, z=16)
    bpy.context.view_layer.update()
    bras(poignet_repos(8, -4, 14+r), (0, 1, 0), p=20, o=-18)
    paupiere(34+6*r)
    tete_(10+3*onde(t, 1, .3), 34+2*r, 8, 3*max(0, onde(t, 6))*(1 if t < .3 else 0))

def peur(t):
    base_()
    q = lis(t*5)*lis((1-t)*5)
    tr_ = .6*onde(t, 17)
    corps(tr_*q, 3*q, -28*q+tr_*q*.4, 2*q, 0, 0)
    plante(1, -10*q, 0, 22*q, 0); plante(-1, 8*q, 0, 25*q, 0)
    tourner(tor, x=8*q); tourner(que, x=30*q)
    bpy.context.view_layer.update()
    bras(poignet_repos(6*q, -16*q, 28*q), (0, 1, -.4), p=-20*q, o=-18*q)
    paupiere(-22*q)
    tete_(40*rampe(t, (0, 0), (.3, 1), (.55, -1), (.8, .5), (1, 0))*q, -6*q, 0, 4*q)

cycle('repos', 4.6, repos); cycle('marche', T_M, marche, avance=AVANCE); cycle('travail', 3.4, travail); cycle('parle', 2.4, parle); cycle('froid', 5.0, froid); cycle('peur', 3.0, peur)

# ================= ancres, vapeur, export
ancre('prise_courant', (0, -2.2, 122), -UY, parent=bas)
ancre('interaction', (0, -26, 150), -UY, parent=tor, action='remettre_pli')
ancre('interaction', (21.5, -24, 152), -UY, parent=tor, action='ouvrir_tambour')
ancre('assise', (0, 30, 40), UY)
vapeur((8.5, 21.4, 171), (0, .5, 1), .45, .05, 1.8, rythme=.9, parent=tor)
vapeur((0, 17, 139), (0, .3, 1), .12, .1, .2, 'chaleur', parent=bas)
for s in (1, -1): vapeur((s*14, 33, 62), (0, .2, 1), .08, .08, .15, 'chaleur', parent=J[s][1])

exporter(dict(titre='Coursier', espece='Gabarit coursier', metier='Coursier à plis scellés', matricule='COUR-6640', surnom='Sifflet', resume='Deux longues jambes à lames, un bras, un tambour à plis rouge et une queue lestée : il repart ou il s\'affaisse.', fiche='docs/bestiaire/gabarits/coursiers.md', masse_kg=68, voix='trompe à anche, deux notes'), taille=(0, 0, 205), tolerer=('Texte', 'Piqure', 'Trou_alv', 'Pupille', 'Iris', 'Graduation'))
