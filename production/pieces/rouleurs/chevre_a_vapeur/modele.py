"""Chèvre à vapeur (BES-ROUL-CHEV). Engin de levage de rue : chariot noir sur six roues pleines, flèche en treillis couchée
sur le dos dont le crochet pend devant les optiques, soute à houille en contrepoids, chaudière debout à gauche.
Parti : silhouette longue et basse barrée par la flèche, cheminée haute à gauche, soute carrée derrière ; flèche à droite de
l'axe ; énergie houille -> vis -> foyer -> vapeur -> deux cylindres à 90 degrés -> pignon z14 / roue z84 (module 8) -> tambour
de 400 ; arbre central et renvois coniques -> chaînes -> roues ; geste : elle balance son crochet devant ses optiques.
Aucun joint tournant de vapeur : chaudière, treuil et soute sont sur la tourelle (couronne z120 / pignon z14)."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
import base, meca, anim
demarrer('chevre_a_vapeur', 'vehicule', tol=.66)
V = V3

# ------------------------------------------------ visserie allégée
def rivets(P, N, r, mat='bronze', h=.7, nom='Rivets'):
    a = np.arange(4)*np.pi/2; B = np.r_[np.c_[r*np.cos(a), r*np.sin(a), 0*a-.5], np.c_[.55*r*np.cos(a), .55*r*np.sin(a), 0*a+h*r]]; Vv = []; Ff = []
    for i, (p, d) in enumerate(zip(P, N)):
        Q = np.array(V3(d).to_track_quat('Z', 'Y').to_matrix()); Vv.append(B@Q.T+np.array(p)); k = 8*i; Ff += [[k+j, k+(j+1) % 4, k+4+(j+1) % 4, k+4+j] for j in range(4)]+[[k+4+j for j in range(4)]]
    return maillage(nom, np.concatenate(Vv), Ff, mat, lisse=40.)
def vis(p, n, r=.3, mat='acier', tete='carree', rondelle=True): return rivets([V3(p)], [V3(n)], r*1.35, mat, .9, 'Vis')
def couronne_vis(Mx, R0, n, r, z=0., mat='acier', tete='carree', a0=0.):
    d = Mx.to_3x3()@UZ; a = a0+np.arange(n)*2*np.pi/n; return rivets([Mx@V3((R0*math.cos(q), R0*math.sin(q), z)) for q in a], [d]*n, r*1.35, mat, .8, 'Vis_couronne')
def graisseur(p, n, r=.9): return tour('Graisseur', [(r*.5,-r*.6), (r*.5,r*.6), (r,r*.8), (0,r*2.4)], repere(p, n), 'laiton', 6)
_txt = base.texte
def texte(t, Mx, h, mat='encre', ep=.02): o = _txt(t, Mx, h, mat, ep); o.data.resolution_u = 1; o.data.extrude = .04; return o
base.texte = meca.texte = texte
meca.couronne_vis, meca.graisseur, meca.vis, meca.rivets = couronne_vis, graisseur, vis, rivets
def disque(nom, c, axe, r, ep, mat, bv=.5, n=None):
    return tour(nom, [(0,-ep/2), (r-bv,-ep/2), (r,-ep/2+bv), (r,ep/2-bv), (r-bv,ep/2), (0,ep/2)], repere(V(c), axe), mat, n)
def anneau(nom, c, axe, r0, r1, ep, mat, bv=.4, n=None):
    return tour(nom, [(r0,-ep/2), (r1-bv,-ep/2), (r1,-ep/2+bv), (r1,ep/2-bv), (r1-bv,ep/2), (r0,ep/2), (r0,-ep/2)], repere(V(c), axe), mat, n)
def tige(a, b, r, mat='fer_noir', nom='Tige', n=8): a, b = V(a), V(b); l = (b-a).length; return tour(nom, [(0,0), (r,0), (r,l), (0,l)], repere(a, b-a), mat, n)
def fer(pts, w, h, mat='fer_noir', nom='Fer', haut=UZ): return balayage(nom, [V(p) for p in pts], [(-w/2,-h/2), (w/2,-h/2), (w/2,h/2), (-w/2,h/2)], mat, haut=haut)
def tetes(pts, n, r=.9, mat='fer_noir'): return rivets([V(p) for p in pts], [V(n)]*len(pts), r, mat)
def ligne(a, b, n, pas=8., r=.9, mat='fer_noir'):
    a, b = V(a), V(b); k = max(1, int((b-a).length/(pas*2.3))); return tetes([a.lerp(b, i/k) for i in range(k+1)], n, r, mat)
def tube(pts, r, mat='cuivre', c=6., n=8, nom='Tube'):
    return tuyau(nom, coudes([V(p) for p in pts], c), r, mat, lisse=False, n=n)

# ------------------------------------------------ cotes maîtresses
RR = 40.; YR = (-150., 60., 175.); W = 1./(2*math.pi*RR*.01)          # roues de 800 à 1 m/s
AXE_T = V((0, 70, 96))                                                  # pivot de tourelle
PF = V((28, 120, 250))                                                  # axe de flèche
S_BEC, S_EXT, EL = 385., 398., 56.
D0 = 66.                                                                # brin pendant, au repos
def sans_chanfrein(nom, ep):
    o = [o for o in bpy.data.objects if o.name.startswith(nom)][-1]; o.data.bevel_depth = 0.; o.data.extrude = ep/2
CAISSE = pivot('caisse', (0, 60, 60))
TOUR = pivot('tourelle', AXE_T, CAISSE)

# ================================================ six roues pleines
def roue_route(y, s, neuve=False):
    c = V((s*70, y, RR)); F = repere(c, V((s, 0, 0)))
    base.R['tol'] = .35                      # 24 pans : un sommet exactement au sol
    j = tour('Bandage', [(34,-6.5), (38.4,-7), (RR,-5.4), (RR,5.4), (38.4,7), (34,6.5), (34,-6.5)], F, 'acier', 24); base.R['tol'] = .66
    r = rotor(j, W*s)          # l'axe local pointe vers l'extérieur : le signe suit le côté
    with pris(r):
        tour('Voile', [(0,-4), (9,-4), (13,-2.2), (34.5,-2.6), (34.5,3), (31,4.6), (29,2.6), (15,3.4), (10,6.5), (0,6.5)], F, 'tole_rouillee' if neuve else 'peinture_noire', 24)
        anneau('Cercle_voile', c+V((s*2.9, 0, 0)), UX, 21.5, 24.5, 1.4, 'peinture_rouge', n=24)
        tour('Moyeu', [(9,4), (9,10.5), (7.4,11.6), (6,11.6), (6,13), (0,13)], F, 'fonte', 14)
        tour('Chapeau', [(3.8,12.6), (3.8,14), (0,15)], F, 'laiton', 8)
        couronne_vis(F, 7.4, 6, 1.0, 11.6)
        tetes([F@V((31.5*math.cos(a), 31.5*math.sin(a), 4.2)) for a in np.arange(14)*2*math.pi/14], (s,0,0), 1.3, 'bronze' if neuve else 'fer_noir')
        for i in range(2):                               # trous de levage
            a = i*math.pi+.5
            disque('Lumiere', F@V((17.5*math.cos(a), 17.5*math.sin(a), 3.2)), (1,0,0), 3.4, .8, 'trou', .1, 8)
for y in YR:
    for s in (1,-1): roue_route(y, s, neuve=(y == YR[1] and s == -1))

# ================================================ châssis
with pris(CAISSE):
    for y in YR: tige((-72, y, RR), (72, y, RR), 4.2, 'acier_poli', 'Essieu', 10)
    for s in (1,-1):
        fer([(s*40, y, z) for y, z in ((-212,66), (-196,67), (-100,67), (100,67), (240,67), (254,66))], 6, 18, 'peinture_noire', 'Longeron')
        for z in (60, 74): ligne((s*43, -200, z), (s*43, 248, z), (s,0,0), 11, 1.0)
        for y in YR:
            boite('Palier', (s*40, y, 47), (9, 20, 24), 'fonte', 2.5); graisseur((s*44.5, y, 44), (s,0,0), 1.3)
            couronne_vis(repere((s*44.5, y, 52), V((s,0,0))), 6.5, 4, 1.0, a0=.78)
            for i in range(4):
                L = 52-i*9
                fer([(s*44.6, y+t*L/2, 79-i*1.9-5*(t*L/52)**2 - 4) for t in (-1,-.5,0,.5,1)], 5.5, 1.7, 'acier', 'Lame')
    for y in (-208, -168, -96, -8, 40, 100, 150, 205, 250): tige((-40, y, 63), (40, y, 63), 3.4, 'fer_noir', 'Traverse')
    # tampon avant
    boite('Tampon_av', (0, -214, 68), (124, 8, 24), 'peinture_noire', 1.6)
    for x in np.linspace(-54, 54, 7): boite('Chevron', (x, -218.4, 68), (7, 1, 24), 'peinture_creme', .3)
    for z in (59, 77): ligne((-58, -218.6, z), (58, -218.6, z), (0,-1,0), 9.7, 1.1)
    plaque_id((-33, -219.2, 68), (0,-1,0), [('FONDERIE', 4.4), ('N° 0586', 4.2)], 26, 12)
    boite('Attache_ar', (0, 253, 66), (30, 6, 14), 'fonte', 2); anneau('Anneau_remorque', (0, 258, 64), UX, 4, 7, 3.4, 'acier', n=12)
    # caisse à eau : tablier riveté à l'avant et ventre entre les longerons
    boite('Bache_dessus', (0, -88, 88), (102, 148, 27), 'tole', 3)
    boite('Bache_ventre', (0, -66, 54), (68, 88, 34), 'tole', 6)
    for y in (-160, -112, -64, -16):
        boite('Frette_bache', (0, y, 88.5), (104, 3, 28), 'fer_noir', .5)
        ligne((-47, y, 102.6), (47, y, 102.6), (0,0,1), 9, .9)
    for s in (1,-1):
        ligne((s*51.2, -158, 80), (s*51.2, -18, 80), (s,0,0), 7, .8); ligne((s*51.2, -158, 97), (s*51.2, -18, 97), (s,0,0), 7, .8)
    tour('Goulotte', [(9,0), (9,7), (11,8), (11,11), (0,12.5)], repere((-24, -140, 101), UZ), 'laiton', 14); couronne_vis(repere((-24,-140,101.4), UZ), 12, 6, .9)
    disque('Clapet', (-24,-133,113), UZ, 3, 2, 'laiton_mat', .4, 8)
    boite('Plaque_rapportee', (22, -52, 102), (34, 40, 1.2), 'tole_rouillee', .3, sans='-z'); tetes([(x, y, 102.8) for x in (7.5, 36.5) for y in (-69, -52, -35)], (0,0,1), 1.1, 'acier')
    tige((-51, -130, 82), (-58, -130, 82), 2.6, 'laiton'); tige((-58,-130,66), (-58,-130,100), 1.6, 'verre', 'Niveau_eau'); tige((-58,-130,66), (-58,-130,86), 1.0, 'email_bleu', 'Eau')
    for z in (66, 100): tige((-50, -130, z), (-58.5, -130, z), 1.7, 'laiton')
    # aspiration : bâche -> pivot central -> tourelle (l'eau seule passe par l'axe)
    flexible([(-22, -14, 92), (-24, 14, 80), (-8, 50, 66), (-7, 66, 76)], 3.2, 'fer_noir')
    # marchepied de l'élingueur, à gauche, et sa tôle d'ordres
    fer([(-42,-44,62), (-66,-44,60), (-72,-44,37)], 3, 4, 'fer_noir', 'Etrier'); fer([(-42,6,62), (-66,6,60), (-72,6,37)], 3, 4, 'fer_noir', 'Etrier')
    boite('Marchepied', (-73, -19, 35), (20, 62, 3), 'plaque_sol', .5)
    for y in np.arange(-44, 10, 9): tige((-82, y, 36.8), (-64, y, 36.8), .7, 'acier_poli', 'Barrette', 6)
    plaque('Tole_ordres', [rectangle(30, 17, 2)], 1.4, base3((-52.6, -24, 89), V((0,-1,0)), V((-1,0,0))), 'acier', .4)
    for i, (dy, dz) in enumerate(((0,0), (5,2), (-4,-3), (8,-1), (-7,3))): disque('Coup', (-53.4, -24+dy, 89+dz), UX, 1.6, .5, 'fer_noir', .1, 6)
    tetes([(-53.4, -24+y, 89+z) for y in (-13, 13) for z in (-6, 6)], (-1,0,0), 1.1, 'bronze')
    # marteau pendu à sa chaîne
    tige((-52.5, -46, 98), (-56, -46, 92), .9, 'acier'); tige((-56,-46,92), (-57,-45,72), 1.3, 'fer_noir', 'Manche'); boite('Marteau', (-57, -45, 70), (5, 12, 6), 'acier', 1)

    # plate-forme de couronne et couronne z120
    boite('Plateau_couronne', (0, 70, 78), (78, 96, 6), 'fer_noir', 1.2)
    MC = repere((0, 70, 85), UZ)
    roue('Couronne_z120', .8, 120, 7., MC, 'fonte', bras=6, trou=3.8, moyeu=11)
    sans_chanfrein('Couronne_z120', 7.)
    anneau('Chemin', (0,70,90), UZ, 36, 43, 4.4, 'acier_poli', n=40)
    couronne_vis(repere((0,70,88.5), UZ), 33, 12, 1.2)
    # arbre central, renvois coniques, arbre longitudinal et contre-arbre
    tige((0, 70, 46), (0, 70, 97), 4, 'acier_poli', 'Arbre_central', 12)
    def conique(c, axe, r0, r1, L, z):
        F = repere(c, axe)
        tour('Conique', [(0,0), (r0,0), (r1,L), (0,L)], F, 'bronze', z*4, mod=lambda a, k: np.where((k == 1) | (k == 2), 1.4*np.sign(np.sin(z*a)), 0.))
        couronne_vis(F, r1*.6, 4, .8, L+.2)
    conique((0,70,62), (0,0,-1), 13, 7, 8, 14)
    tige((0, 76, 50), (0, 113, 50), 3, 'acier', 'Arbre_long'); conique((0, 78, 50), (0,1,0), 11, 6, 7, 12)
    conique((0, 108, 50), (0,1,0), 6, 9, 6, 12); conique((-13, 117, 50), (1,0,0), 13, 7, 8, 16)
    tige((-58, 117, 50), (58, 117, 50), 3.2, 'acier_poli', 'Contre_arbre', 10)
    for x in (-30, 30): boite('Chaise', (x, 117, 56), (7, 11, 18), 'fonte', 1.5); graisseur((x, 111.5, 56), (0,-1,0), 1.1)
    boite('Palier_central', (0, 70, 72), (15, 15, 7), 'bronze', 1.2)
# chaînes de route : une par côté
def chaine_route(x, ya, za, yb, zb, ra, rb, tours):
    for y, z, r in ((ya, za, ra), (yb, zb, rb)):
        with pris(CAISSE):
            o, _ = pignon_chaine((x, y, z), (1,0,0), int(round(math.pi/math.asin(4./r))), pas=8., ep=3., mat='acier', tours=tours)
            disque('Moyeu_pignon', (x, y, z), UX, 6, 6, 'fonte', 1, 10)
    with pris(CAISSE):
        d = math.atan2(zb-za, yb-ya); pts = []
        for c, r, a0 in (((ya, za), ra, d+math.pi/2), ((yb, zb), rb, d-math.pi/2)):
            for i in range(7):
                a = a0+math.pi*i/6; pts.append(V((x, c[0]+r*math.cos(a), c[1]+r*math.sin(a))))
        chaine(pts, pas=8., w=3.8)
chaine_route(49, 117, 50, 175, RR, 9.5, 14, W)
chaine_route(-49, 60, RR, 117, 50, 14, 9.5, W)

with pris(CAISSE):
    # rouleau d'élingue de rechange
    for i, r in enumerate((19, 16.5, 14, 17.5)):
        tuyau('Elingue', [V((-24+r*math.cos(t), -108+r*math.sin(t), 103+i*2.1+.6*math.sin(2*t+i))) for t in np.linspace(0, 2*math.pi, 17)], 1.5, 'acier', lisse=False, n=4, bouts=False)
    for a_ in (.6, 2.7, 4.8): boite('Lien_elingue', (-24+17*math.cos(a_), -108+17*math.sin(a_), 106), (7, 3, 11), 'mailles', .8, Mx=None)
    # coffre à manilles, broches de rechange, pot à graisse
    boite('Coffre', (26, -122, 111), (32, 48, 19), 'peinture_rouge', 2.5); boite('Couvercle', (26, -122, 122), (34, 50, 3.4), 'fer_noir', .8)
    for y in (-138, -106): boite('Ferrure', (26, y, 112), (33.4, 3, 21), 'fer_noir', .4)
    boite('Moraillon', (43, -122, 118), (2, 6, 8), 'laiton', .4)
    for x in (16, 36): anneau('Manille_rechange', (x, -122, 125), UX, 3.4, 6, 2.4, 'acier', n=10)
    tour('Pot_graisse', [(8,0), (9,2), (9,17), (9.8,18), (9.8,19.5), (0,20.5)], repere((34, -72, 101), UZ), 'laiton_mat', 14); tige((34,-72,118), (40,-68,140), .9, 'acier', 'Spatule')
    for i in range(3): tige((-44+i*8, -82, 104), (-40+i*8, -46, 104), 2.6, 'acier_poli' if i else 'tole_rouillee', 'Broche_rechange', 8); disque('Tete_rechange', (-44+i*8, -82, 104), (4,36,0), 4.2, 3, 'fonte', .6, 8)
    for x in (-42, -22): boite('Tasseau', (x, -62, 102), (5, 8, 3), 'fer_noir', .4)

# ================================================ avant : fourche de repos, tête à optiques
with pris(CAISSE):
    for x in (6, 50):
        fer([(x, -188, 76), (x, -188, 180), (x+(-3 if x < 28 else 3), -188, 236)], 6, 8, 'fer_noir', 'Montant', haut=UY)
        fer([(x, -150, 100), (x, -186, 180)], 4, 4, 'fer_noir', 'Jambe_de_force', haut=UX)
        ligne((x, -192.4, 108), (x, -192.4, 172), (0,-1,0), 12, 1.0, 'bronze')
    fer([(2, -188, 221), (54, -188, 221)], 9, 5, 'fonte', 'Sellette')
    boite('Patin_fourche', (28, -188, 224), (44, 12, 2), 'bronze', .5)
    tige((6, -188, 120), (50, -188, 180), 1.6); tige((50, -188, 120), (6, -188, 180), 1.6)
    plaque_id((28, -191.5, 208), (0,-1,0), [('3 t À 4 m', 4.6), ('4 CALES', 4)], 34, 14, 'email_blanc')
    fer([(6, -188, 208), (50, -188, 208)], 4, 5, 'fer_noir', 'Entretoise')
    tour('Col', [(9,0), (9,4), (5.5,6), (5.5,14), (0,14)], repere((28, -200, 104), UZ), 'fonte', 14)
    fer([(8, -188, 98), (28, -202, 104), (48, -188, 98)], 7, 6, 'fer_noir', 'Console_tete')
TETE = pivot('tete', (28, -202, 140), CAISSE)
with pris(TETE):
    tour('Tourillon_tete', [(0,0), (8,0), (8,4), (4,4), (4,11), (0,11)], repere((28,-202,134), UZ), 'laiton', 14)
    # boîtier : masque découpé, deux optiques de tailles inégales
    masque = [(-52,-18), (-40,-26), (22,-26), (40,-12), (40,10), (30,19), (-4,12), (-15,30), (-41,30), (-52,17)]
    Mt = base3((28, -206, 162), UX, V((0,-1,0)))
    plaque('Boitier_tete', [masque], 13, Mt, 'fonte', 2.2)
    plaque('Facade_tete', [[(x*.93, y*.92) for x, y in masque], cercle(-27, 4, 15, 20), cercle(27, -5, 10, 16)], 2.4, base3((28, -213.4, 162), UX, V((0,-1,0))), 'laiton_mat', .7)
    for x, y in ((-44,-14), (-44,13), (-9,8), (0,9), (10,10), (35,8), (34,-14), (8,-21), (-6,-21)): vis((28+x, -215, 162+y), (0,-1,0), 1.3, 'acier')
    def optique(c, r, ambre):
        c = V(c); F = repere(c, V((0,-1,0)))
        tour('Fut_optique', [(r*.8,-1), (r*1.18,-1), (r*1.18,r*.55), (r*1.06,r*.68), (r*.92,r*.68), (r*.84,r*.45), (r*.84,.5)], F, 'laiton', 22)
        tour('Fond', [(r*.86,.6), (0,.6)], F, 'trou', 22)
        anneau('Diaphragme', c+V((0,-1.6,0)), (0,1,0), r*.34, r*.87, .6, 'fer_noir', .1, 16)
        disque('Oeil', c+V((0,-1.2,0)), (0,1,0), r*.4, .8, 'lueur', .2, 12)
        tour('Lentille', [(r*.86,r*.3), (r*.6,r*.46), (r*.3,r*.55), (0,r*.58)], F, ambre, 22)
        couronne_vis(F, r*1.04, 8 if r > 8 else 5, r*.06, r*.68)
    optique((1, -214, 166), 16., 'verre_ambre'); optique((55, -214, 157), 10.5, 'verre')
    ancre('regard', (1, -224, 166), (0,-1,0), parent=TETE)
    # petit sourcil de laiton sur la seconde optique, et porte-voix a fentes
    fer([(41, -226, 168), (52, -227, 173), (68, -226, 167)], 2.4, 4.5, 'bronze', 'Sourcil', haut=UY)
    for x in (41, 68): tige((x, -214, 167.5), (x, -226.5, 167.5), 1.1, 'acier', 'Tenon_sourcil', 6)
    boite('Porte_voix', (30, -215, 144), (26, 3, 11), 'fer_noir', 1)
    for x in (21, 27, 33, 39): boite('Lame_voix', (x, -217, 144), (2.6, 2, 9), 'laiton', .4)
    tige((-20, -206, 162), (-25, -206, 162), 3.4, 'laiton'); tige((68, -206, 162), (72, -206, 162), 3.4, 'laiton')
    tube([(-23,-206,162), (-20,-196,142), (14,-196,128)], 1.1, 'cuivre', 4, 6)
# mise au point : couronne z54 autour de la grande optique, menee par un pignon z14 (module 8)
MF = repere((1, -216.4, 166), V((0,-1,0)))
dr = MF.to_3x3().inverted()@V((-.64, 0, -.77))
MP, phP = engrener(MF, .8, 54, 14, math.atan2(dr.y, dr.x))
MISE = pivot('mise_au_point', (1, -216.4, 166), TETE)
with pris(MISE):
    roue('Couronne_optique', .8, 54, 2.8, MF, 'laiton', trou=19., moyeu=0)
    sans_chanfrein('Couronne_optique', 2.8)
PMISE = pivot('pignon_mise', MP.translation, TETE)
with pris(PMISE):
    roue('Pignon_mise', .8, 14, 3.4, MP@Matrix.Rotation(phP, 4, 'Z'), 'acier', trou=1.2)
    disque('Bouton_mise', MP.translation+V((0,-2,0)), UY, 2.4, 2.4, 'laiton', .5, 8)
with pris(TETE):
    tige(MP.translation+V((0,4,0)), MP.translation+V((0,-1,0)), 1.4, 'acier_poli', 'Axe_mise', 8)
# paupiere de tole
VOLET = pivot('volet', (1, -215, 189), TETE)
with pris(VOLET):
    arc_ = [(23*math.cos(a), 23*math.sin(a)) for a in np.linspace(math.radians(22), math.radians(158), 9)]
    plaque('Paupiere', [arc_+[(-15,6), (15,6)]], 1.6, base3((1, -225.5, 166), UX, V((0,-1,0))), 'peinture_noire', .4)
    tetes([(1+x, -226.6, 166+y) for x, y in ((-14,13), (0,20), (14,13))], (0,-1,0), 1.2, 'bronze')
    for x in (-14, 16): fer([(x, -225, 179), (x, -215, 189)], 2, 2, 'fer_noir', 'Charniere_volet', haut=UX)
    tige((-15, -215, 189), (17, -215, 189), 1.2, 'acier')
with pris(TETE):
    for x in (-14, 16): boite('Palier_volet', (x, -213, 189), (4, 6, 5), 'fonte', .8)

M_ = TETE.matrix_local.copy(); M_.translation.z -= 18.; TETE.matrix_local = M_; TETE['repos'] = [list(l) for l in M_]; bpy.context.view_layer.update()
# ================================================ quatre bras d'appui, vis et patins
BRAS = []; PATINS = []
def bras(s, yh, sens, tampon=False):
    """s : côté, yh : broche, sens : +1 replié vers l'arrière, -1 vers l'avant"""
    H = V((s*60, yh, 89))
    with pris(CAISSE):
        fer([(s*42, yh, 75), (s*60, yh, 77)], 16, 5, 'fonte', 'Console_bras', haut=UZ)
        boite('Joue_bras', (s*47, yh, 80), (10, 16, 10), 'fonte', 1.5)
        tige(H+V((0,0,-13)), H+V((0,0,9)), 3.2, 'acier_poli', 'Broche', 10); disque('Tete_broche', H+V((0,0,10)), UZ, 4.6, 2.4, 'acier_poli', .6, 10)
        tige(H+V((0,0,11)), H+V((s*4, 0, 13)), .7, 'fer_noir', 'Goupille')
    B = pivot('bras%d' % len(BRAS), H, CAISSE); BRAS.append((B, s, sens, H))
    E = H+V((0, sens*88, 0))
    with pris(B):
        disque('Oeil_bras', H, UZ, 8, 11, 'fer_noir', 1, 14)
        boite('Poutre', H+V((0, sens*45, 0)), (10, 76, 10.5), 'peinture_noire', 1.4)
        boite('Fourreau', H+V((0, sens*19, 0)), (12.4, 14, 12), 'tole', 1)
        for k in (24, 46, 68): boite('Bande', H+V((0, sens*k, 0)), (10.8, 3, 11.3), 'peinture_creme', .3)
        ligne(H+V((s*5.4, sens*14, 3)), H+V((s*5.4, sens*78, 3)), (s,0,0), 8, .9)
        disque('Ecrou', E, UZ, 9, 15, 'fonte', 1.6, 12); graisseur(E+V((s*8.5, 0, 0)), (s,0,0), 1.3)
    P = pivot('patin%d' % len(PATINS), E, B); PATINS.append(P)
    with pris(P):
        tige(V((E.x, E.y, 52)), V((E.x, E.y, 108)), 3.0, 'acier', 'Vis_carree', 8)
        tuyau('Filet', [V((E.x+3.2*math.cos(t), E.y+3.2*math.sin(t), 56+t*1.12)) for t in np.linspace(0, 7*math.pi, 28)], .8, 'acier_poli', lisse=False, n=4)
        tige(V((E.x-9, E.y, 108)), V((E.x+9, E.y, 108)), 1.3, 'fer_noir', 'Barre_manoeuvre')
        for dx in (-9, 9): disque('Boule', (E.x+dx, E.y, 108), UX, 2.3, 3, 'laiton', .8, 8)
        if tampon:     # patin refait dans un tampon de wagon
            tour('Patin_tampon', [(0,47), (15,47), (18.5,49.5), (18.5,51.5), (11,53), (7,59), (2.5,59)], repere((E.x, E.y, 0), UZ), 'tole_rouillee', 18)
            couronne_vis(repere((E.x, E.y, 51.6), UZ), 14, 4, 1.9, mat='acier')
        else:
            tour('Patin', [(0,46), (16,46), (17.5,47.5), (17.5,50), (10,52), (6,57), (2.5,57)], repere((E.x, E.y, 0), UZ), 'fonte', 18)
            couronne_vis(repere((E.x, E.y, 51), UZ), 12.5, 6, 1.2)
for s in (1,-1): bras(s, -128, 1)
for s in (1,-1): bras(s, 230, -1, tampon=(s == -1))

# ================================================ quatre cales de fonte au bout de leurs chaînes
CALES = []
def echantillon(pts, n):
    P = [V(p) for p in pts]; d = [0]
    for a, b in zip(P, P[1:]): d.append(d[-1]+(b-a).length)
    out = []
    for t in np.linspace(0, d[-1], n+1):
        i = max(0, min(len(P)-2, int(np.searchsorted(d, t, 'right'))-1)); out.append(P[i].lerp(P[i+1], (t-d[i])/max(d[i+1]-d[i], 1e-6)))
    return out
def cale(s, y, yp, dy_boucle):
    C0 = V((s*73, y, 32)); A = V((s*64, y-4, 74)); C1 = V((s*148, yp, 6))
    repos = echantillon([A, (s*70, y+dy_boucle*.6, 44), (s*74, y+dy_boucle, 24), (s*75, y+dy_boucle*.8, 30), (s*73, y, 52)], 9)
    vers = (V((s*64, y, 6))-C1); vers.z = 0; vers.normalize(); h1 = C1+vers*20+V((0,0,2))
    sol = echantillon([A, A.lerp(h1, .32)+V((0,0,-52)), A.lerp(h1, .66)+V((0,0,-36)), h1], 9)
    with pris(CAISSE):
        fer([(s*42, y-4, 72), (s*65, y-4, 75)], 5, 4, 'fer_noir', 'Potence_chaine')
        anneau('Manille', A, (0,1,0), 1.8, 3.4, 1.8, 'acier', .3, 10)
    segs = []
    for k in range(9):
        a, b = repos[k], repos[k+1]; p = pivot('chaine', a, CAISSE); segs.append((p, a, b, sol[k], sol[k+1]))
        u = (b-a).normalized(); L = (b-a).length; n1 = u.orthogonal().normalized(); n2 = u.cross(n1)
        with pris(p):
            for j, (t0, nn) in enumerate(((.25, n1), (.75, n2))):
                c = a+u*(L*t0)
                tuyau('Maillon', [c+u*(L*.36*math.cos(q))+nn*(3.3*math.sin(q)) for q in np.linspace(0, 2*math.pi, 5)], 1.2, 'acier' if (k+j) % 7 else 'tole_rouillee', lisse=False, n=4, bouts=False)
            tige(a, b, .8, 'fer_noir', 'Ame_chaine', 4)
    C = pivot('cale', C0, CAISSE)
    with pris(C):
        F = base3(C0, UY, V((s,0,0)))          # plan local : (le long, haut), épaisseur vers l'extérieur
        coins = [(-17.5,-14), (-14,-17.5), (15,-17.5), (17.5,-15), (17.5,13), (13,17.5), (-17.5,17.5)]
        plaque('Cale', [coins, cercle(0, 0, 13.5, 16)], 9, F@Matrix.Translation((0,0,1.5)), 'fonte', 1.4)
        plaque('Fond_cale', [coins], 4.5, F@Matrix.Translation((0,0,-3.8)), 'fonte', 1)
        tour('Cuvette', [(0,-1.5), (9,-1.3), (13,1), (14.5,5.8), (16,6)], F, 'acier', 16)
        tuyau('Poignee_coulee', [F@V((x, z, -2)) for x, z in ((-7,17), (-6,22), (0,23.5), (6,22), (7,17))], 1.7, 'fonte', lisse=False, n=6)
        tetes([F@V((x, z, 6.2)) for x in (-13.5,13.5) for z in (-13.5,13.5)], (s,0,0), 1.5, 'fer_noir')
    CALES.append((C, C0, C1, s, segs))
for s in (1,-1): cale(s, -80, -128, 26)
for s in (1,-1): cale(s, 240, 228, 12)

# ================================================ tourelle : tablier, pignon de couronne, galets
with pris(TOUR):
    secteur = lambda a0, a1: [(q*math.cos(math.radians(a)), 70+q*math.sin(math.radians(a))) for q, A in ((55, np.linspace(a0, a1, 6)), (40, np.linspace(a1, a0, 5))) for a in A]
    plaque('Tablier_tourelle', [[(-24,8), (64,8), (80,28), (80,158), (68,170), (-74,170), (-80,150), (-80,80), (-64,36)], cercle(0, 70, 6, 12), secteur(-40, -5), secteur(192, 236)], 8, repere((0,0,100), UZ), 'plaque_sol', 1.6)
    # bord de giration peint en bandes, et main courante de laiton : le tablier deborde en tournant
    for y in np.arange(36, 150, 18): boite('Bande_giration', (75.5, y, 104.2), (8, 9, 1), 'peinture_creme', .3)
    for y in (34, 92, 150): tige((77, y, 103), (77, y, 120), 1.0, 'fer_noir', 'Potelet', 6)
    tube([(77, 34, 120), (77, 150, 120)], 1.3, 'laiton', 3, 6, 'Main_courante')
    ligne((-20,12,103.8), (62,12,103.8), (0,0,1), 9, 1.1)
    for i in range(6):
        a = i*math.pi/3+.3; c = V((39.5*math.cos(a), 70+39.5*math.sin(a), 94.6))
        d = V((math.cos(a), math.sin(a), 0)); tige(c-d*3, c+d*3, 2.8, 'bronze', 'Galet', 10); boite('Chape_galet', c+V((0,0,2)), (3, 3, 4), 'fonte', .5)
    disque('Chapeau_pivot', (0,70,105), UZ, 9, 4, 'laiton', 1, 14); couronne_vis(repere((0,70,107), UZ), 6.5, 6, 1)
an = math.radians(-52)
M14, ph14 = engrener(MC, .8, 120, 14, an)
PIGT = pivot('pignon_tourelle', M14.translation, TOUR)
with pris(PIGT):
    roue('Pignon_couronne_z14', .8, 14, 7., M14@Matrix.Rotation(ph14, 4, 'Z'), 'acier', trou=1.6)
    p = M14.translation; tige(p+V((0,0,-4)), p+V((0,0,24)), 2.2, 'acier_poli'); disque('Manchon', p+V((0,0,23)), UZ, 4.2, 6, 'laiton_mat', .8, 10)
with pris(TOUR):
    p = M14.translation; boite('Palier_pignon', (p.x, p.y, 107), (13, 13, 7), 'bronze', 2); graisseur((p.x+6, p.y, 108), (1,0,0), 1.2)

# ================================================ treuil : bâti en A, tambour, z14 / z84, deux cylindres, frein
YC, ZC, YT, XG = 81., 145., 120., 79.
with pris(TOUR):
    flanc = [(66,103), (178,103), (164,128), (134,246), (128,260), (112,260), (106,246), (72,160), (66,140)]
    for x in (-1, 51.):
        M = base3((x, 0, 0), UY, V((1,0,0)))
        F = plaque('Flanc_A', [flanc, [(128,158), (156,113), (134,111)], [(113,172), (127,172), (123,228), (117,228)], [(88,115), (106,130), (108,111), (90,110)]], 3.6, base3((x,0,0), UY, V((1,0,0))), 'peinture_noire', .8)
        xx = x+(2.2 if x > 28 else -2.2); n = (1 if x > 28 else -1, 0, 0)
        ligne((xx, 72, 108), (xx, 172, 108), n, 8.5, 1.1); ligne((xx, 110, 168), (xx, 115, 240), n, 8, 1.0); ligne((xx, 130, 240), (xx, 160, 130), n, 8, 1.0)
        for c in ((YC, ZC), (YT, ZC)):
            anneau('Palier_bronze', (x+(2.6 if x > 28 else -2.6), c[0], c[1]), UX, 3.6, 7.5, 3, 'bronze', n=14); couronne_vis(repere((x+(4.2 if x > 28 else -4.2), c[0], c[1]), V(n)), 6, 4, .9, a0=.78)
            graisseur((x+(3 if x > 28 else -3), c[0], c[1]+8), UZ, 1.3)
    tige((-8, PF.y, PF.z), (59, PF.y, PF.z), 5, 'acier_poli', 'Axe_fleche', 14)
    for x, n in ((-8,-1), (59,1)): disque('Ecrou_axe', (x, PF.y, PF.z), UX, 7.4, 3.6, 'laiton', .8, 6)
    tige((0, 170, 112), (51, 170, 112), 3); tige((0, 68, 112), (51, 68, 112), 3)
    plaque_id((53.6, 147, 122), (1,0,0), [('TREUIL 3 t', 3.4), ('m 8', 3)], 24, 9)

M14b = repere((XG, YC, ZC), UX)
a84 = math.atan2(*((M14b.to_3x3().inverted()@V((0,1,0))).yx))
M84, ph84 = engrener(M14b, .8, 14, 84, a84)
VIL = pivot('vilebrequin', (XG, YC, ZC), TOUR)
PIGN = pivot('pignon_treuil', (XG, YC, ZC), TOUR)
TAMB = pivot('tambour', (XG, YT, ZC), TOUR)
with pris(TAMB):
    roue('Roue_z84', .8, 84, 6., M84@Matrix.Rotation(ph84, 4, 'Z'), 'fonte', bras=6, trou=3.5, moyeu=9)
    couronne_vis(M84, 6.4, 4, 1.2, 3.2)
    anneau('Frette_z84', (XG+3.2, YT, ZC), UX, 26.5, 30, 1.4, 'laiton', .4, 36)
    tige((-6, YT, ZC), (84, YT, ZC), 3.8, 'acier_poli', 'Arbre_tambour', 12)
    tour('Tambour', [(3.4,0), (27,0), (27,4), (20,5), (20,35), (27,36), (27,40), (3.4,40)], repere((3, YT, ZC), UX), 'fonte', 26)
    tuyau('Cable_enroule', [V((9+t/(2*math.pi)*1.55, YT+21*math.cos(t), ZC+21*math.sin(t))) for t in np.linspace(0, 2*math.pi*18, 18*10)], .75, 'acier', lisse=False, n=4)
    # tambour de frein Ø 600, à bras, à l'extérieur
    tour('Jante_frein', [(25,-4.5), (30,-4.5), (30,4.5), (25,4.5), (25,-4.5)], repere((70, YT, ZC), UX), 'acier', 32)
    for i in range(5):
        a = i*2*math.pi/5+.2; d = V((0, math.cos(a), math.sin(a)))
        fer([V((70, YT, ZC))+d*5, V((70, YT, ZC))+d*26], 3, 5, 'fonte', 'Bras_frein', haut=UX)
    disque('Moyeu_frein', (70, YT, ZC), UX, 8, 9, 'fonte', 1.2, 14); couronne_vis(repere((74.6, YT, ZC), UX), 5.5, 4, 1.2)
    disque('Bout_arbre', (84, YT, ZC), UX, 3, 3, 'laiton', .8, 8)
with pris(TOUR):
    arc = [V((70, YT+31.2*math.cos(a), ZC+31.2*math.sin(a))) for a in np.linspace(math.radians(-70), math.radians(200), 28)]
    balayage('Bande_frein', arc, [(-4,-.9), (4,-.9), (4,.9), (-4,.9)], 'acier', haut=UX)
    balayage('Garniture', [V((70, YT, ZC))+(q-V((70, YT, ZC)))*.977 for q in arc], [(-4.2,-.5), (4.2,-.5), (4.2,.4), (-4.2,.4)], 'bronze', haut=UX)
    ancrage = arc[0]; tige(ancrage, V((70, ancrage.y+2, 103)), 1.6, 'fer_noir', 'Ancrage_bande'); boite('Chape_ancrage', (70, ancrage.y+2, 106), (8, 6, 6), 'fonte', 1)
    boite('Palier_levier', (65, 112, 106), (5, 8, 10), 'fonte', 1)
    tige((51, 112, 108), (75, 112, 108), 1.8, 'acier_poli')
    tour('Piston_frein', [(0,0), (4.5,0), (4.5,9), (3,10), (0,10)], repere((73, 66, 101), UZ), 'laiton_mat', 12)
    boite('Console_piston', (71, 66, 101), (10, 11, 4), 'fonte', .8)
FREIN = pivot('frein', (73, 112, 108), TOUR)
with pris(FREIN):
    fer([(73, 122, 108), (73, 112, 108), (73, 44, 113)], 2.4, 5, 'peinture_rouge', 'Levier_frein')
    tige((73, 66, 108), (73, 66, 112), 1.5, 'acier_poli')
    tige((73, 119, 108), arc[-1], 1.1, 'acier', 'Tirant_frein')
    disque('Contrepoids_48', (73, 47, 113), UY, 10, 13, 'fonte', 2, 16); disque('Boulon_cp', (73, 39.6, 113), UY, 3, 2, 'acier', .5, 6)
    texte('48 kg', base3((73, 40.2, 119), V((1,0,0)), V((0,-1,0))), 3.6, 'email_blanc')

# vilebrequin à deux manetons calés à 90 degrés
CYL = ((10., 0.), (60., math.pi/2)); R_MAN, L_BIEL = 10., 32.
def maneton(a, ph): return V((0, YC-R_MAN*math.cos(a+ph), ZC+R_MAN*math.sin(a+ph)))
def yc_de(a, ph): m = maneton(a, ph); return m.y-math.sqrt(L_BIEL**2-(m.z-ZC)**2)
with pris(PIGN):
    roue('Pignon_z14', .8, 14, 7.5, M14b, 'acier', trou=2.8)
    anneau('Griffe', (XG-5, YC, ZC), UX, 2.8, 6.4, 3, 'laiton_mat', n=8)
    for a in (0, 1.57, 3.14, 4.71): boite('Dent_griffe', (XG-7, YC+4.6*math.cos(a), ZC+4.6*math.sin(a)), (2, 2.4, 2.4), 'acier', .3)
with pris(VIL):
    tige((1, YC, ZC), (83, YC, ZC), 3.1, 'acier_poli', 'Vilebrequin', 10)
    for x, ph in CYL:
        m = maneton(0, ph); xm = x
        fer([(xm-4.5 if x > 30 else xm+4.5, YC, ZC), (xm-4.5 if x > 30 else xm+4.5, m.y, m.z)], 7, 3, 'fonte', 'Manivelle', haut=UX)
        disque('Contre_masse', (xm-4.5 if x > 30 else xm+4.5, 2*YC-m.y, 2*ZC-m.z), UX, 8, 3, 'fonte', .8, 12)
        tige((xm+6 if x < 30 else xm-6, m.y, m.z), (xm-3.5 if x < 30 else xm+3.5, m.y, m.z), 2.4, 'acier_poli', 'Maneton', 10)
MOTEUR = []
for i, (x, ph) in enumerate(CYL):
    y0 = yc_de(0, ph); m0 = maneton(0, ph)
    CR = pivot('crosse%d' % i, (x, y0, ZC), TOUR)
    with pris(CR):
        boite('Crosse', (x, y0, ZC), (8, 7, 8), 'bronze', 1.2); tige((x-5, y0, ZC), (x+5, y0, ZC), 1.7, 'acier_poli')
        tige((x, y0-30, ZC), (x, y0, ZC), 1.8, 'acier_poli', 'Tige_piston')
    bielle((x, y0, ZC), (x, m0.y, m0.z), (1,0,0), 4.2, 5.2, 4.6, 'acier', pivots=(CR, VIL))
    MOTEUR.append((CR, x, ph, y0))
    with pris(TOUR):
        F = repere((x, -13, ZC), UY)
        tour('Cylindre', arrondir([(0,0), (10.4,0), (10.4,3), (8.6,3.6), (8.6,30), (10.4,30.6), (10.4,34), (4,34), (3,37), (0,37)], .5), F, 'peinture_verte', 18)
        for z in (9, 17, 25): anneau('Frette_cyl', (x, -13+z, ZC), UY, 8.4, 9.2, 1.6, 'laiton_mat', .2, 18)
        for z, sn in ((0,-1), (34,1)): couronne_vis(repere((x, -13+z, ZC), V((0,sn,0))), 8.6, 7, 1.0)
        boite('Boite_vapeur', (x, 2, ZC+10.5), (9, 22, 7), 'fonte', 1.2); couronne_vis(repere((x, 2, ZC+14), UZ), 6, 4, .8, a0=.78)
        for dy in (-10, 14): tige((x, 2+dy, ZC-9), (x, 2+dy, 130), 1.0, 'cuivre', 'Purgeur'); disque('Robinet_purge', (x, 2+dy, 130), UZ, 2, 3, 'laiton', .4, 6)
        boite('Semelle_cyl', (x, 4, 133), (13, 36, 6), 'fonte', 1); boite('Bati_cyl', (x, 4, 117), (8, 30, 28), 'peinture_noire', 1.5)
        for yy in (30, 47): boite('Glissiere', (x, yy+4, ZC-6), (10, 20, 2), 'acier', .3); boite('Glissiere', (x, yy+4, ZC+6), (10, 20, 2), 'acier', .3)
        tige((x, 56, ZC-6), (x, 56, 104), 1.8); tige((x, 56, ZC+6), (x, 56, ZC-6), 1.0)
tube([(10, 21, 124), (60, 21, 124)], 1.2, 'cuivre')
# pompe à huile entraînée par le vilebrequin : elle nourrit le vérin
with pris(TOUR):
    boite('Pompe_huile', (44, 56, 112), (16, 18, 14), 'bronze', 3); disque('Poulie_pompe', (53, 56, 114), UX, 5.6, 3.4, 'fonte', .8, 14)
    tube([(44, 47, 116), (44, 36, 126), (36, 22, 130)], 1.1, 'acier', 4, 6)
    boite('Bache_huile', (-13, 24, 112), (16, 26, 16), 'laiton_mat', 3); disque('Bouchon_huile', (-13, 24, 121), UZ, 3.2, 3, 'laiton', .6, 8)
    tube([(-6, 24, 108), (12, 40, 108), (36, 56, 108)], 1.3, 'cuivre', 6, 6)

# ================================================ vérin télescopique de flèche
VA = V((28, 24, 120)); VB = V((28, 120-110, 225))
def pt_fleche(s, dz, el):
    """point de la flèche (abscisse s depuis l'axe, hauteur dz au-dessus) à l'élévation el, en degrés"""
    e = math.radians(el); return V((PF.x, PF.y-s*math.cos(e)+dz*math.sin(e), PF.z+s*math.sin(e)+dz*math.cos(e)))
FLECHE = pivot('fleche', PF, TOUR)
with pris(TOUR):
    boite('Chape_verin', (28, 24, 110), (18, 14, 14), 'fonte', 2); tige((17, 24, 120), (39, 24, 120), 2.8, 'acier_poli')
    tube([(36, 22, 130), (37, 17, 134), (36, 20, 142)], 1.0, 'acier', 3, 6)
d0 = (VB-VA).normalized(); L0 = (VB-VA).length
def corps_verin(a, b, r, mat, nom):
    F = repere(a, b-a); L = (b-a).length
    return tour(nom, arrondir([(0,0), (r*1.2,0), (r*1.2,4), (r,5), (r,L-5), (r*1.22,L-4), (r*1.22,L), (r*.8,L)], .4), F, mat, 16)
av = set(bpy.data.objects); corps_verin(VA, VA+d0*94, 7.4, 'peinture_noire', 'Fut_verin'); disque('Oeil_fond', VA, UX, 5.6, 14, 'fonte', 1.2, 12); e0 = set(bpy.data.objects)-av
av = set(bpy.data.objects); tige(VB-d0*95, VB, 3.4, 'acier_poli', 'Tige_verin', 12); disque('Oeil_tige', VB, UX, 5, 13, 'acier', 1, 12); e2 = set(bpy.data.objects)-av
PV = anim.viser(e0, TOUR, VA, FLECHE, VB); anim.viser(e2, FLECHE, VB, TOUR, VA)
ETAGE = pivot('etage_verin', VA, PV)
with pris(ETAGE):
    corps_verin(VA+d0*((L0-94)/2), VA+d0*((L0-94)/2+94), 5.3, 'acier', 'Etage_verin')

# ================================================ flèche en treillis
def treillis(s0, s1, h, w, mat, pas, neuve=None, nom='Treillis'):
    """caisson de cornières de côté 2h centré sur l'axe de flèche, entre les abscisses s0 et s1"""
    pt = lambda s, x, z: V((PF.x+x, PF.y-s, PF.z+z))
    for sx in (-1,1):
        for sz in (-1,1):
            fer([pt(s0, sx*h, sz*h), pt(s1, sx*h, sz*h)], w, w, neuve if (neuve and sx == 1 and sz == -1) else mat, 'Membrure')
    n = max(1, int(round((s1-s0)/pas))); L = (s1-s0)/n
    for i in range(n+1):
        s = s0+i*L
        for sx in (-1,1):
            tige(pt(s, sx*h, -h), pt(s, sx*h, h), w*.3, mat, 'Montant_t', 4)
            tetes([pt(s, sx*(h+w*.5), h-w*.2), pt(s, sx*(h+w*.5), -h+w*.2)], (sx,0,0), w*.24, 'fer_noir')
        tige(pt(s, -h, h), pt(s, h, h), w*.3, mat, 'Traverse_t', 4); tige(pt(s, -h, -h), pt(s, h, -h), w*.3, mat, 'Traverse_t', 4)
    for i in range(n):
        a, b = s0+i*L, s0+(i+1)*L; k = 1 if i % 2 else -1
        for sx in (-1,1): fer([pt(a, sx*h, -h*k), pt(b, sx*h, h*k)], w*.34, w*.7, mat, 'Diagonale', haut=UX)
        for sz in (-1,1): fer([pt(a, -h*k, sz*h), pt(b, h*k, sz*h)], w*.7, w*.34, mat, 'Diagonale', haut=UZ)
        for sx in (-1,1):
            for q in (.12, .88): tetes([pt(a+L*q, sx*(h+w*.2), -h*k+2*h*k*q)], (sx,0,0), w*.22, 'bronze')
def galet(s, x, z, r=4.4):
    c = V((PF.x+x, PF.y-s, PF.z+z)); tige(c+V((-2.6,0,0)), c+V((2.6,0,0)), r, 'bronze', 'Galet', 12); tige(c+V((-4,0,0)), c+V((4,0,0)), 1.3, 'acier', 'Axe_galet', 6)
with pris(FLECHE):
    treillis(-12, 375, 22.5, 5.0, 'peinture_creme', 43, neuve='acier')
    # moyeu de pied, plaques d'axe
    for s in (-1,1):
        plaque('Gousset_pied', [[(-19,-25), (34,-25), (52,-12), (52,12), (34,25), (-19,25)], cercle(0, 0, 6, 12)], 2.6, base3((PF.x+s*25.6, PF.y, PF.z), V((0,-1,0)), V((s,0,0))), 'peinture_noire', .6)
        couronne_vis(repere((PF.x+s*27.2, PF.y, PF.z), V((s,0,0))), 12, 8, 1.3, mat='bronze')
    # tête de pied : cadre, quatre galets
    for z in (-26.5, 26.5): boite('Cadre_tete', (PF.x, PF.y-367, PF.z+z), (52, 14, 3.4), 'peinture_noire', .8)
    for x in (-25.4, 25.4):
        boite('Cadre_tete', (PF.x+x, PF.y-367, PF.z), (3.4, 14, 56), 'peinture_noire', .8); ligne((PF.x+x*1.08, PF.y-367, PF.z-22), (PF.x+x*1.08, PF.y-367, PF.z+22), (1 if x > 0 else -1,0,0), 11, 1.1)
    for x in (-13, 13):
        for z in (-21.5, 21.5): galet(367, x, z)
    # chape du vérin sous le treillis
    for x in (-8, 8): plaque('Chape_fleche', [[(-14,0), (14,0), (7,-7), (0,-9), (-7,-7)]], 3, base3((PF.x+x, PF.y-110, PF.z-21), V((0,1,0)), V((1,0,0))), 'fonte', .6)
    tige((PF.x-11, PF.y-110, 225), (PF.x+11, PF.y-110, 225), 2.6, 'acier_poli')
    tige((PF.x-22, PF.y-110, PF.z-22.5), (PF.x+22, PF.y-110, PF.z-22.5), 2.2)
    # poulie coaxiale à l'axe : le câble garde sa longueur quand la flèche se dresse
    tour('Poulie_axe', [(5,-3), (21,-3), (22,-2), (19,0), (22,2), (21,3), (5,3)], repere((PF.x-4, PF.y, PF.z), UX), 'fonte', 26)
    tige((PF.x-4, PF.y+2, PF.z+20), (PF.x-4, PF.y-374, PF.z+27), 1.0, 'acier', 'Cable_pied', 5)
    for s in (100, 200, 300):
        tige((PF.x-6.5, PF.y-s, PF.z+25.5), (PF.x-1.5, PF.y-s, PF.z+25.5), 1.9, 'bronze', 'Rouleau_guide', 8)
        tige((PF.x-22.5, PF.y-s, PF.z+24), (PF.x+22.5, PF.y-s, PF.z+24), 1.0, 'fer_noir', 'Porte_rouleau', 4)
RALL = pivot('rallonge', PF, FLECHE)
with pris(RALL):
    treillis(-120, 376, 16.2, 3.8, 'peinture_noire', 40, nom='Rallonge')
    for x in (-13, 13):
        for z in (-17, 17): galet(-60, x, z, 3.6)
    # bec : deux joues, poulie, butée, anneau de brin mort
    for s in (-1,1):
        plaque('Joue_bec', [[(-24,-19), (2,-18), (15,-8), (15,8), (2,19), (-24,19)], cercle(0, 0, 3, 8)], 2.6, base3((PF.x+s*9, PF.y-S_BEC, PF.z), V((0,-1,0)), V((s,0,0))), 'peinture_rouge', .7)
        tetes([(PF.x+s*10.6, PF.y-S_BEC+d, PF.z+z) for d in (7, 18) for z in (-12, 12)], (s,0,0), 1.2, 'bronze')
    tour('Poulie_bec', [(3,-3), (12,-3), (13,-2), (10.5,0), (13,2), (12,3), (3,3)], repere((PF.x, PF.y-S_BEC, PF.z), UX), 'bronze', 22)
    tige((PF.x-13, PF.y-S_BEC, PF.z), (PF.x+13, PF.y-S_BEC, PF.z), 2.8, 'acier_poli')
    for x in (-13, 13): disque('Ecrou_bec', (PF.x+x, PF.y-S_BEC, PF.z), UX, 4, 2.6, 'laiton', .5, 6)
    tige((PF.x-4, PF.y+2, PF.z+19), (PF.x-4, PF.y-S_BEC, PF.z+12.5), .95, 'acier', 'Cable_rallonge', 5)
    tige((PF.x-9, PF.y-S_BEC+22, PF.z+19), (PF.x+9, PF.y-S_BEC+22, PF.z+19), 1.8)
    # fanion de gabarit rouge au bec
    plaque_id((PF.x+10.8, PF.y-S_BEC+12, PF.z), (1,0,0), [('9 m', 4.5)], 14, 9, 'email_blanc')
with pris(TOUR):
    tige((PF.x-4, YT+21, ZC), (PF.x-4, PF.y+22, PF.z), .95, 'acier', 'Cable_montant', 5)

# brins pendants (14 tronçons coulissants) et moufle à crochet
LS = 60.
BEC0 = V((PF.x, PF.y-S_BEC, PF.z))
BRINS = []
for k in range(14):
    p = pivot('brin%d' % k, BEC0, TOUR); BRINS.append(p)
    z0 = -min(k*LS, D0+7-LS)
    with pris(p):
        for dy in (-11.4, 9.): tige(BEC0+V((0, dy, z0)), BEC0+V((0, dy, z0-LS)), .8, 'acier', 'Brin', 5)
    p['z0'] = z0
CROC = pivot('crochet', BEC0+V((0,0,-D0)), TOUR)
with pris(CROC):
    c = BEC0+V((0,0,-D0))
    for s in (-1,1):
        plaque('Joue_moufle', [[(-13,2), (13,2), (16,-8), (9,-24), (-9,-24), (-16,-8)]], 2.4, base3(c+V((s*6,0,0)), V((0,s,0)), V((s,0,0))), 'peinture_rouge', .7)
        tetes([c+V((s*7.6, y, z)) for y, z in ((-10,-4), (10,-4), (0,-19))], (s,0,0), 1.5, 'acier')
    tour('Poulie_moufle', [(2,-3), (11,-3), (12,-2), (9.6,0), (12,2), (11,3), (2,3)], repere(c+V((0,-1.2,-7)), UX), 'bronze', 20)
    tige(c+V((-9,-1.2,-7)), c+V((9,-1.2,-7)), 2.2, 'acier_poli')
    tige(c+V((0,0,-22)), c+V((0,0,-32)), 3.6, 'acier'); disque('Butee', c+V((0,0,-26)), UZ, 6.5, 3, 'laiton', .8, 14)
    tuyau('Crochet', [c+V((0,y,z)) for y, z in ((0,-30), (0,-38), (6,-44), (9,-52), (5,-60), (-3,-62), (-10,-57), (-11,-49))], 3.4, 'fonte', lisse=True, rayons=None, n=10)
    tige(c+V((0,-11,-49)), c+V((0,-11.3,-45)), 2.4, 'acier_poli', 'Bec_crochet')
    tige(c+V((0,3,-41)), c+V((0,-10,-47)), .8, 'acier', 'Linguet')
    ancre('main', c+V((0,0,-57)), (0,0,-1), UY, parent=CROC, cote='droite', charge_kg=3000)

# ================================================ chaudière debout Ø 850 x 1 500, à gauche
XB, YB, RB = -41., 122., 38.
def pol(a, r, z): return V((XB+r*math.cos(a), YB+r*math.sin(a), z))
with pris(TOUR):
    tour('Cendrier', [(0,104), (30,104), (32,108), (RB+3,112), (RB+3,118), (0,118)], repere((XB,YB,0), UZ), 'fonte', 28)
    tour('Virole', [(RB,118), (RB,236), (RB+1.6,238), (RB+1.6,243), (36,245), (29,254), (17,260), (0,262)], repere((XB,YB,0), UZ), 'tole', 36)
    for z in (122, 160, 198, 234):
        if z > 122: anneau('Cerclage', (XB,YB,z-3), UZ, RB-.4, RB+1.1, 3.6, 'laiton_mat', n=36)
        aa = np.linspace(0, 2*math.pi, 28, endpoint=False)
        rivets([pol(a, RB, z) for a in aa], [V((math.cos(a), math.sin(a), 0)) for a in aa], .95, 'fer_noir', .7)
    for a in (math.radians(160), math.radians(285)):
        zz = np.arange(126, 232, 7)
        rivets([pol(a+d/RB, RB, z) for d in (-2.4, 2.4) for z in zz], [V((math.cos(a), math.sin(a), 0)) for d in (-2.4, 2.4) for z in zz], .85, 'fer_noir', .7)
    # pièce rapportée
    a = math.radians(198)
    boite('Rustine', (0, 0, 0), (2, 30, 24), 'tole_rouillee', .6, Mx=Matrix.Translation(pol(a, RB+.2, 214))@Matrix.Rotation(a, 4, 'Z'))
    for dy, dz in [(y, z) for y in (-12, 0, 12) for z in (-9, 9)]: vis(pol(a+dy/RB, RB+1.4, 214+dz), (math.cos(a), math.sin(a), 0), 1.0, 'acier')
# porte de foyer, tournée vers l'avant gauche
af = math.radians(250); nf = V((math.cos(af), math.sin(af), 0)); tf = V((-math.sin(af), math.cos(af), 0))
PFo = V((XB, YB, 138))+nf*(RB+.5)
Mf = base3(PFo, tf, nf)
with pris(TOUR):
    plaque('Cadre_foyer', [rectangle(36, 34, 8), rectangle(23, 21, 6)], 7, base3(PFo+nf*.5, tf, nf), 'fonte', 1.6)
    plaque('Braise', [rectangle(25, 23, 6)], 1, base3(PFo+nf*.6, tf, nf), 'braise', .2)
    for k in range(-2, 3): tige(PFo+tf*(k*4.6)+nf*2.2+V((0,0,-11)), PFo+tf*(k*4.6)+nf*2.2+V((0,0,11)), .9, 'fer_noir', 'Grille_foyer', 6)
    couronne_vis(base3(PFo+nf*4.2, tf, nf), 17.5, 8, 1.2, a0=.4)
    for z in (-10, 10): tige(PFo+tf*(-17)+nf*5+V((0,0,z-3.5)), PFo+tf*(-17)+nf*5+V((0,0,z+3.5)), 2.0, 'acier', 'Gond', 8)
    lampe(PFo+nf*9, 160, (1., .42, .12), 6, parent=TOUR, groupe='braise')
    vapeur(PFo+nf*6+V((0,0,8)), nf+V((0,0,.5)), .5, .2, .5, 'chaleur', parent=TOUR)
    boite('Tablette_foyer', PFo+nf*6+V((0,0,-19)), (12, 12, 2), 'fer_noir', .4)
PORTE = pivot('porte_foyer', PFo+tf*(-17)+nf*5.5, TOUR)
with pris(PORTE):
    plaque('Porte_foyer', [rectangle(30, 28, 9)]+[rectangle(2.6, 13, 1.2, x, -2) for x in (-7,-2.4,2.4,7)]+[cercle(0, 9, 2.8, 8)], 2.8, base3(PFo+nf*6, tf, nf), 'fonte', .7)
    for z in (-10, 10): fer([PFo+tf*(-17)+nf*6.4+V((0,0,z)), PFo+tf*(-4)+nf*7.8+V((0,0,z))], 1.4, 3.4, 'acier', 'Penture')
    tige(PFo+tf*11+nf*8+V((0,0,0)), PFo+tf*16+nf*12, 1.3, 'acier_poli', 'Loquet'); disque('Pommeau', PFo+tf*16.4+nf*12.4, nf, 2.6, 3.4, 'laiton', .8, 8)
    for x, z in ((-12,11), (12,11), (-12,-11), (12,-11)): vis(PFo+tf*x+nf*7.5+V((0,0,z)), nf, .9, 'acier')
with pris(TOUR):
    # manomètre, niveau d'eau, purge
    am = math.radians(216); nm = V((math.cos(am), math.sin(am), 0))
    tige(pol(am, RB-2, 184), pol(am, RB+7, 184), 2.4, 'laiton'); cadran(repere(pol(am, RB+6, 184), nm), 11, 16, 9, 8, 32, animer=(.05, 2.6))
    disque('Dos_mano', pol(am, RB+5.8, 184), nm, 12.4, 1.4, 'fer_noir', .3, 18)
    an_ = math.radians(284); nn = V((math.cos(an_), math.sin(an_), 0))
    for z in (166, 214): tige(pol(an_, RB-2, z), pol(an_, RB+7, z), 2.3, 'laiton'); disque('Tete_niveau', pol(an_, RB+7, z), UZ, 3, 5, 'laiton', .8, 8)
    tige(pol(an_, RB+7, 168), pol(an_, RB+7, 212), 1.7, 'verre', 'Tube_niveau'); tige(pol(an_, RB+7, 168), pol(an_, RB+7, 194), 1.1, 'email_bleu', 'Eau_niveau')
    for d in (-.07, .07): tige(pol(an_+d, RB+7, 166), pol(an_+d, RB+7, 214), .55, 'laiton', 'Garde_niveau', 4)
    tube([pol(an_, RB+7, 162), pol(an_, RB+7, 152), pol(an_+.2, RB+3, 126), pol(an_+.2, RB+4, 104)], 1.1, 'cuivre', 4, 6)
    plaque_id(pol(math.radians(252), RB+.5, 186), (math.cos(math.radians(252)), math.sin(math.radians(252)), 0), [('8 BAR', 4), ('N° 0586', 3)], 24, 12)
    # dôme, soupape à levier, sifflet
    tour('Dome', [(0,258), (13,258), (13,268), (10,274), (6,277), (0,278)], repere((XB-13, YB-12, 0), UZ), 'laiton', 20)
    couronne_vis(repere((XB-13, YB-12, 261), UZ), 14.4, 8, .9)
    tige((XB+4, YB-18, 252), (XB+4, YB-18, 274), 2.6, 'bronze', 'Soupape'); disque('Clapet_soupape', (XB+4, YB-18, 272), UZ, 4.4, 4, 'bronze', .8, 10)
    tige((XB+17, YB-18, 248), (XB+17, YB-18, 277), 1.5, 'fer_noir', 'Appui_levier')
    # sifflet Ø 90
    tube([(XB-13, YB-12, 276), (XB-13, YB-12, 288)], 2.2, 'laiton')
    tour('Sifflet', [(0,287), (4.5,288), (4.5,290), (2,291.5), (2,294), (4.5,294.5), (4.5,308), (3.5,310), (1.4,311), (1.4,313), (0,314)], repere((XB-13, YB-12, 0), UZ), 'laiton', 16)
    vapeur((XB-13, YB-17, 294), (0,-.6,1), .7, .15, 2.2, 'vapeur', rythme=.12, parent=TOUR)
    # cheminée
    XC, YCh = XB-4, YB+13
    tour('Cheminee', [(15,250), (15,262), (11,264), (11,328), (13.4,330), (13.4,338), (9.6,338), (9.6,306), (0,306)], repere((XC, YCh, 0), UZ), 'fer_noir', 20)
    for z in (276, 304): anneau('Bride_chem', (XC,YCh,z), UZ, 10.6, 13, 3, 'laiton_mat', n=20); couronne_vis(repere((XC,YCh,z+1.6), UZ), 12, 8, .7)
    vapeur((XC, YCh, 338), (0,.1,1), 1.0, .3, 1.3, 'fumee', parent=TOUR)
    vapeur((XC, YCh, 339), (0,0,1), 1.0, .22, 3.0, 'vapeur', rythme=1.6, parent=TOUR)
    for a_ in (.6, 2.7, 4.8): tige((XC+11*math.cos(a_), YCh+11*math.sin(a_), 302), (XB+30*math.cos(a_), YB+30*math.sin(a_), 249), .6, 'fer_noir', 'Hauban', 4)
    # vapeur vive vers les tiroirs, échappement vers la cheminée
    conduite([(XB+20, YB-28, 228), (-4, 84, 224), (-8, 40, 196), (-4, 10, 170), (10, 2, 160)], 2.8, 'cuivre')
    conduite([(10, 2, 160), (36, 12, 172), (60, 2, 159)], 2.2, 'cuivre')
    robinet((-7, 52, 205), (0,-.8,-.55), (-1,0,0), 2.8)
    conduite([(10, 14, ZC+12), (-2, 32, 186), (-12, 80, 250), (XC+9, YCh-8, 262)], 3.6, 'fer_noir')
    conduite([(60, 14, ZC+12), (46, 40, 182), (10, 30, 182), (-2, 32, 186)], 3.0, 'fer_noir', ecrous=False)
    for p_ in ((10, -13, ZC-9), (60, -13, ZC-9)):
        vapeur(p_, (0,-1,-.5), .5, .08, 1.4, 'vapeur', rythme=1.8, parent=TOUR)
SOUP = pivot('levier_soupape', (XB+17, YB-18, 277), TOUR)
with pris(SOUP):
    boite('Levier_soupape', (XB+4, YB-18, 278), (34, 2.6, 2.2), 'acier', .5); disque('Contrepoids_soupape', (XB-11, YB-18, 278), UX, 5, 6, 'fonte', 1.2, 14)
    tige((XB+4, YB-18, 273), (XB+4, YB-18, 278), 1, 'acier')
with pris(TOUR):
    vapeur((XB+4, YB-18, 278), (0,0,1), .4, .1, 2.0, 'vapeur', rythme=.2, parent=TOUR)

# ================================================ soute à houille (le contrepoids) et vis de chargement
with pris(TOUR):
    ys0, ys1 = 167., 252.
    boite('Fond_soute', (0, 209, 108), (150, 85, 10), 'peinture_noire', 1.6)
    for s in (1,-1):
        M = base3((s*73, 0, 0), UY, V((1,0,0)))
        plaque('Joue_soute', [[(ys0,105), (ys1,105), (ys1,178), (ys1-22,190), (ys0,196)]], 3.4, base3((s*73, 0, 0), UY, V((1,0,0))), 'peinture_noire', .9)
        xx = s*75
        for y in (ys0+4, 209, ys1-4): fer([(xx, y, 108), (xx, y, 188 if y < 215 else 176)], 2, 7, 'fer_noir', 'Raidisseur', haut=UY); ligne((s*76.2, y, 112), (s*76.2, y, 174), (s,0,0), 9, 1.0)
        ligne((xx, ys0+10, 110), (xx, ys1-10, 110), (s,0,0), 8, 1.1)
        fer([(s*73, ys0, 197), (s*73, ys1-22, 191), (s*73, ys1, 179)], 6, 3.4, 'fer_noir', 'Lisse')
    boite('Paroi_ar', (0, ys1-1.6, 141), (146, 3.4, 74), 'peinture_noire', .9)
    boite('Paroi_av', (0, ys0+1.6, 146), (146, 3.4, 84), 'peinture_noire', .9)
    fer([(-73, ys1, 179), (73, ys1, 179)], 6, 3.4, 'fer_noir', 'Lisse'); fer([(-73, ys0, 189), (73, ys0, 189)], 6, 3.4, 'fer_noir', 'Lisse')
    for x in (-50, 0, 50): fer([(x, ys1+1, 108), (x, ys1+1, 176)], 7, 2.4, 'fer_noir', 'Raidisseur', haut=UY); ligne((x, ys1+2.4, 114), (x, ys1+2.4, 170), (0,1,0), 9, 1.0)
    for z in (112, 170): ligne((-68, ys1+.4, z), (68, ys1+.4, z), (0,1,0), 8, 1.0)
    # tas de houille visible : il baisse vers la vis
    rng = np.random.default_rng(7)
    boite('Tas_houille', (4, 210, 142), (136, 78, 52), 'charbon', 8)
    for i in range(30):
        x = rng.uniform(-64, 66); y = rng.uniform(ys0+8, ys1-9); h = 168+14*math.exp(-((x-18)**2+(y-214)**2)/1800)-18*math.exp(-((x+52)**2+(y-192)**2)/700)+rng.uniform(-3,3)
        r = rng.uniform(5.5, 9.5); h = max(166.5, min(h, 167+r*.15))
        tour('Houille', [(0,-r*.8), (r, -r*.15), (r*.55, r*.6), (0, r*.8)], repere((x, y, h-r*.2), V((rng.uniform(-.6,.6), rng.uniform(-.6,.6), 1))), 'charbon', 5)
    # trappe de soutirage, jauge à la craie sur la paroi droite
    plaque('Trappe', [rectangle(24, 20, 3)], 2, base3((-40, ys1+1.4, 128), V((-1,0,0)), V((0,1,0))), 'tole_rouillee', .5); tetes([(-40+x, ys1+2.6, 128+z) for x in (-9,9) for z in (-7,7)], (0,1,0), 1.2, 'acier')
    tige((-48, ys1+2.2, 138), (-32, ys1+2.2, 138), 1.2, 'acier')
    for z, t in ((180, '900'), (158, '580'), (136, '250')):
        boite('Trait_craie', (74.8, 236, z), (.5, 13, 1.1), 'email_blanc', .1); texte(t, base3((74.9, 222, z), V((0,1,0)), V((1,0,0))), 6, 'email_blanc')
    for z in (146, 168): boite('Trait_craie', (74.8, 239, z), (.5, 7, .7), 'email_blanc', .1)
    boite('Rapiecage', (75.0, 190, 132), (1.4, 30, 26), 'tole_rouillee', .4); tetes([(75.9, 190+y, 132+z) for y in (-12,0,12) for z in (-10,10)], (1,0,0), 1.2, 'acier')
    plaque_id((-76.6, 206, 178), (-1,0,0), [('HOUILLE 900 kg', 5)], 54, 13)
    # feu arrière
    tige((-60, ys1-2, 168), (-60, ys1+4, 168), 2, 'fer_noir'); disque('Feu_arriere', (-60, ys1+4, 168), UY, 4.6, 3, 'signal_rouge', 1, 12); anneau('Cerclage_feu', (-60, ys1+4.6, 168), UY, 4.2, 6.2, 2.4, 'laiton', .5, 12)
    # reducteur de la vis a houille, a decouvert sur la joue gauche : deux etages, 4,4 tr/s entrent, 0,5 sortent
    MR = repere((-77, 222.5, 140), V((-1,0,0)))
    def ang(deg):
        q = math.radians(deg); d = MR.to_3x3().inverted()@V((0, math.cos(q), math.sin(q))); return math.atan2(d.y, d.x)
    boite('Platine_reducteur', (-74.8, 204, 140), (2, 62, 16), 'fonte', .8)
    AX, wv = train('Reducteur', MR, [(.8, 14, 48, ang(170)), (.8, 14, 36, ang(225))], 4.4, mats=('laiton', 'laiton', 'laiton_mat'), ep=4.2, pas_z=5.2)
    for A in AX:
        c = A.translation; boite('Chapeau_palier', (-74.6, c.y, c.z), (2.4, 11, 11), 'bronze', 1); graisseur((-75, c.y, c.z+6), UZ, 1.1)
    c = AX[-1].translation; tige((-78, c.y, c.z), (-71, 170, 124), 2.2, 'acier_poli', 'Renvoi_vis'); disque('Cardan', (-77, c.y-1, c.z-.5), UY, 3.8, 5, 'fonte', .8, 8)
    # auge de la vis, du bas de la soute au foyer
    A0 = V((-71, 170, 124)); A1 = V((-80, 98, 128))
    u = (A1-A0).normalized(); n1 = u.cross(UZ).normalized(); n2 = n1.cross(u).normalized()
    if n2.z < 0: n2 = -n2
    balayage('Auge', [A0, A1], [(-8,1), (-7,-6), (0,-9), (7,-6), (8,1), (6.6,1), (5.6,-5), (0,-7.4), (-5.6,-5), (-6.6,1)], 'tole')
    for q in (.2, .75):
        c = A0.lerp(A1, q); fer([c+V((12,0,-22)), c+V((2,0,-7))], 3, 3, 'fer_noir', 'Support_auge', haut=UY); fer([c+V((12,0,-22)), V((c.x+24, c.y, 100))], 3, 3, 'fer_noir', 'Support_auge', haut=UY)
    conduite([A1+V((0,-2,-2)), (-74, 88, 130), PFo+tf*(-20)+nf*4+V((0,0,-8))], 5, 'fonte', ecrous=False)
    for i in range(7):
        c = A0.lerp(A1, .12+.12*i); disque('Houille_vis', c+n1*1.5+V((0,0,-2)), u+n1*.4, 3.4, 4.4, 'charbon', 1.4, 6)
# hélice de la vis : perpétuelle autour de son axe
F = repere(A0, A1-A0); Lv = (A1-A0).length
ame = tige(A0, A1+(A1-A0).normalized()*3, 1.7, 'acier', 'Ame_vis')
rv = rotor(ame, .5, parent=TOUR)
NT = 90
P_ = []; Ff = []
for i in range(NT+1):
    t = i/NT; a = t*2*math.pi*5.5
    for r in (1.6, 6.0): P_.append(tuple(F@V((r*math.cos(a), r*math.sin(a), t*Lv))))
for i in range(NT): Ff.append([2*i, 2*i+1, 2*i+3, 2*i+2]); Ff.append([2*i+2, 2*i+3, 2*i+1, 2*i])
vis_h = maillage('Helice', np.array(P_), Ff, 'acier_poli', lisse=60.); attacher(vis_h, rv)
with pris(TOUR):
    disque('Palier_vis', A0, A1-A0, 6, 5, 'bronze', 1, 12); disque('Palier_vis', A1+(A1-A0).normalized()*3, A1-A0, 6, 5, 'bronze', 1, 12)

# ================================================ ancres de jeu
for x, y in ((148,-128), (-148,-128), (148,228), (-148,228)):
    ancre('interaction', (x, y, 8), (1 if x > 0 else -1, 0, 0), action='caler')
ancre('poste', (-76, -19, 37), (1,0,0), metier='elingueur')

for o in bpy.data.objects:
    if o.type == 'CURVE' and o.name.startswith(('Roue_z84', 'Reducteur', 'Couronne_optique', 'Pignon')): o.data.extrude += o.data.bevel_depth; o.data.bevel_depth = 0.
# ================================================ cycles
def lisse_(a, b, t):
    u = min(1., max(0., (t-a)/(b-a))); return u*u*(3-2*u)
def cles(t, *K):
    """interpolation lissée entre des clés (t, v)"""
    if t <= K[0][0]: return K[0][1]
    for (a, va), (b, vb) in zip(K, K[1:]):
        if t <= b: return va+(vb-va)*lisse_(a, b, t)
    return K[-1][1]
L_V0 = (VB-VA).length
def pose_fleche(el=0., ext=0.):
    tourner(FLECHE, x=-el); placer(RALL, dy=-ext)
    B = pt_fleche(110, -25, el); placer(ETAGE, dz=((B-VA).length-L_V0)/2)
def bec_de(el, ext):
    q = pt_fleche(S_BEC+ext, 0, el); return q
def pose_crochet(el=0., ext=0., d=D0, sy=0., sx=0.):
    """d : longueur du brin. sx, sy : balancement en degrés"""
    b = bec_de(el, ext); d = max(LS, min(d, 14*LS))
    Rb = Matrix.Rotation(math.radians(sx), 4, 'X')@Matrix.Rotation(math.radians(sy), 4, 'Y')
    for k, p in enumerate(BRINS):
        z = -min(k*LS, d+7-LS)
        M = Matrix.Translation(b-AXE_T)@Rb@Matrix.Translation((0,0,z-p['z0']))
        p.matrix_local = M
    CROC.matrix_local = Matrix.Translation(b-AXE_T)@Rb@Matrix.Translation((0,0,-d))
def seg_pose(p, a0, b0, a1, b1):
    """place un maillon (parent : la caisse, sans rotation propre) sans recalcul de la scène"""
    q = (b0-a0).rotation_difference(b1-a1)
    p.matrix_local = Matrix.Translation(a1-V((0,60,60)))@q.to_matrix().to_4x4()
def pose_bras(o, v, c):
    """o : ouverture des bras 0..1, v : descente des vis 0..1, c : cales tirées 0..1"""
    for (B, s, sens, H), P in zip(BRAS, PATINS):
        tourner(B, z=-90*s*sens*o); placer(P, dz=-40.5*v)
    for C, C0, C1, s, segs in CALES:
        u = lisse_(0, 1, c); q = C0.lerp(C1, u)+V((0,0,4*math.sin(math.pi*u)))
        placer(C, q.x-C0.x, q.y-C0.y, q.z-C0.z, ry=-90*s*u)
        for p, a, b, a1, b1 in segs:
            if u > 0: seg_pose(p, a, b, a.lerp(a1, u), b.lerp(b1, u))
def pose_cales_balance(ang):
    for i, (C, C0, C1, s, segs) in enumerate(CALES):
        A = segs[0][1]; R_ = Matrix.Rotation(math.radians(ang[i]), 4, 'X')
        f = lambda q: A+R_@(q-A)
        for p, a, b, _, __ in segs: seg_pose(p, a, b, f(a), f(b))
        q = f(C0); placer(C, q.x-C0.x, q.y-C0.y, q.z-C0.z, rx=ang[i])
def moteur(a, b=None):
    """a : angle du vilebrequin ; b : angle du pignon de treuil (griffe), radians"""
    b = a if b is None else b
    tourner(VIL, x=-math.degrees(a)); tourner(PIGN, x=-math.degrees(b)); tourner(TAMB, x=math.degrees(b)/6)
    for CR, x, ph, y0 in MOTEUR: placer(CR, dy=yc_de(a, ph)-y0)

def mise(a):
    """la couronne de la grande optique tourne de a degres, le pignon z14 la suit en sens inverse"""
    tourner(MISE, y=a); tourner(PMISE, y=-a*54/14)
def repos(t):
    moteur(0)
    w = onde(t)
    tourner(TETE, z=cles(t, (0,0), (.18,-18), (.34,-18), (.5,6), (.64,20), (.82,4), (1,0)), x=1.5*onde(t, 2))
    tourner(VOLET, x=cles(t, (0,0), (.45,0), (.48,44), (.52,0), (.9,0), (.94,-10), (1,0)))
    mise(cles(t, (0,0), (.2,0), (.28,34), (.34,20), (.6,20), (.7,-22), (.9,-22), (1,0)))
    pose_fleche(0, 0); pose_crochet(d=D0+3*onde(t, 2), sy=5*onde(t, 2, .1), sx=3.5*onde(t, 1, .3))
    tourner(PORTE, z=-cles(t, (0,6), (.3,30), (.55,8), (.75,20), (1,6)))
    tourner(SOUP, y=cles(t, (0,0), (.66,0), (.69,7), (.72,2), (.75,6), (.8,0), (1,0)))
    pose_bras(0, 0, 0)
    pose_cales_balance([1.2*onde(t, 2, i*.21) for i in range(4)])
cycle('repos', 5., repos)
def marche(t):
    mise(0)
    moteur(2*math.pi*t*2, 0.)
    placer(CAISSE, dz=.7*abs(onde(t, 1))-.3, rx=.35*onde(t, 2), ry=.45*onde(t, 1, .2))
    tourner(TETE, z=4*onde(t), x=2*onde(t, 2, .3))
    tourner(VOLET, x=3*onde(t, 2))
    pose_fleche(.25*abs(onde(t, 2)), 0)
    pose_crochet(el=.25*abs(onde(t, 2)), d=D0+2*onde(t, 2), sx=9*onde(t, 1, .15), sy=3*onde(t, 2))
    tourner(PORTE, z=-4-3*onde(t, 2)); tourner(SOUP, y=1.6*abs(onde(t, 3))); tourner(FREIN, x=.8*onde(t, 2))
    pose_cales_balance([11*onde(t, 1, p) for p in (0, .18, .5, .7)])
cycle('marche', 1., marche, avance=1.)

# 12 s : bras, vis, cales, puis flèche et rallonge
def ouvre(t):
    mise(cles(t, (0,0), (.4,0), (.55,32), (1,32)))
    o = cles(t, (.04,0), (.12,1.04), (.16,1)); o = o if t > .04 else 0.
    v = cles(t, (.2,0), (.42,1.03), (.45,1))
    c = cles(t, (.12,0), (.3,1))
    el = cles(t, (.48,0), (.5,-.4), (.76,EL+1.2), (.81,EL))
    ext = cles(t, (.74,0), (.95,S_EXT+6), (1,S_EXT))
    pose_bras(o, v, c); pose_fleche(el, ext)
    b = bec_de(el, ext); zh = cles(t, (0,PF.z-D0), (.48,PF.z-D0), (.78,330), (1,320))
    pose_crochet(el, ext, b.z-zh, sx=cles(t, (.46,0), (.6,7), (.75,-6), (.86,3), (1,0)))
    moteur(2*math.pi*cles(t, (.74,0), (.96,14)))
    tourner(FREIN, x=cles(t, (.72,0), (.75,-7), (.95,-7), (.99,0)))
    tourner(TETE, z=cles(t, (0,0), (.08,21), (.22,-21), (.4,10), (.55,0), (1,0)), x=cles(t, (.45,0), (.8,-18), (1,-18)))
    tourner(PORTE, z=-cles(t, (0,5), (.5,35), (1,20))); tourner(SOUP, y=cles(t, (0,0), (.02,6), (.1,0), (1,0)))
cycle('ouvre', 12., ouvre, boucle=False)

# 24 s : descendre, élinguer, lever, tourner d'un quart, déposer, revenir
def travail(t):
    mise(cles(t, (0,0), (.1,30), (.3,30), (.4,-26), (.6,-26), (.72,30), (.9,0), (1,0))); pose_bras(1, 1, 1); el = EL-cles(t, (.16,0), (.22,1.6), (.3,1.0), (.64,1.0), (.68,0)); ext = S_EXT
    pose_fleche(el, ext)
    zh = cles(t, (0,320), (.11,118), (.165,118), (.175,124), (.34,330), (.56,330), (.65,150), (.69,130), (.735,130), (.79,320), (1,320))
    th = cles(t, (.33,0), (.585,90), (.74,90), (.995,0))
    tourner(TOUR, z=th); tourner(PIGT, z=th*120/14)
    b = bec_de(el, ext)
    sx = cles(t, (.3,0), (.4,2.6), (.47,-1.6), (.54,1.2), (.6,-2.2), (.66,0), (.8,0), (.87,1.8), (.94,-1.4), (1,0))
    sy = cles(t, (.33,0), (.4,-3), (.5,1.4), (.6,2.6), (.66,0), (.74,0), (.82,2.4), (.92,-1.4), (1,0))
    pose_crochet(el, ext, b.z-zh, sy=sy, sx=sx)
    cable = 2*(zh-320)            # longueur enroulée : deux brins
    moteur(cable/21.*6*-1.)
    tourner(FREIN, x=cles(t, (0,-7), (.11,-7), (.125,0), (.17,0), (.185,-7), (.335,-7), (.35,0), (.555,0), (.57,-7), (.69,-7), (.705,0), (.735,0), (.75,-7), (.985,-7), (1,-7)))
    tourner(TETE, z=cles(t, (0,0), (.16,0), (.3,-8), (.42,22), (.55,12), (.7,0), (.82,-22), (1,0)), x=cles(t, (0,-18), (.11,6), (.17,6), (.34,-16), (.6,8), (.72,8), (.82,-18), (1,-18)))
    tourner(VOLET, x=cles(t, (0,0), (.14,0), (.155,30), (.175,0), (.7,0), (.72,40), (.74,0), (1,0)))
    tourner(PORTE, z=-cles(t, (0,12), (.17,40), (.34,45), (.5,14), (.75,30), (1,12)))
    tourner(SOUP, y=cles(t, (0,0), (.14,6), (.17,0), (.5,0), (.53,6), (.56,0), (1,0)))
cycle('travail', 24., travail)

def parle(t):
    mise(12*onde(t, 2)); moteur(0); pose_bras(0, 0, 0); pose_fleche(0, 0)
    coup = max(0., onde(t, 2)) if t < .9 else 0.
    tourner(TETE, z=cles(t, (0,0), (.1,-12), (.5,12), (.9,-6), (1,0)), x=-9*coup)
    tourner(VOLET, x=-14*coup+cles(t, (0,0), (.45,0), (.5,36), (.55,0), (1,0)))
    tourner(PORTE, z=-6-28*coup); tourner(SOUP, y=8*coup)
    pose_crochet(d=D0+10*coup, sx=12*onde(t, 2, .25)*math.sin(math.pi*t), sy=4*onde(t, 3)*math.sin(math.pi*t))
    pose_cales_balance([0, 0, 0, 0])
cycle('parle', 3., parle)

def froid(t):
    mise(-30); moteur(0); pose_bras(0, 0, 0); pose_fleche(0, 0)
    tourner(TETE, z=-6+2*onde(t), x=13+1.2*onde(t))
    tourner(VOLET, x=34+3*onde(t))
    tourner(PORTE, z=-1.5*abs(onde(t))); tourner(SOUP, y=0)
    pose_crochet(d=D0+22+1.5*onde(t), sx=1.2*onde(t))
    pose_cales_balance([.4*onde(t, 1, i*.25) for i in range(4)])
cycle('froid', 8., froid)

exporter(dict(titre='Chèvre à vapeur', resume="Engin de levage de rue : treillis couché sur six roues, soute à houille en contrepoids, treuil à découvert. Elle lève 3 t à 4 m et moins le soir.",
    fiche='docs/bestiaire/rouleurs/chevre-a-vapeur.md', metier='lever poutres, cuves et pans de façade', vitesse=1.0), taille=(170, 520, 340), tolerer=('Graduation', 'Texte'))
