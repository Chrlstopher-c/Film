import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
import meca
demarrer('bras_de_poutre', 'creature', tol=.3)
# pièce de 13 m : la tolérance de corde est élargie, et les rondelles des petites vis (invisibles à cette échelle) sont omises
_vis = meca.vis
def _vis_leg(p, n, r=.3, mat='acier', tete='carree', rondelle=True):
    """tête carrée en dix triangles"""
    F = repere(p, n, (p[0]*7+p[2]*13) % 3.1); h = r*1.1
    if r < 1.7:                                        # petites têtes : quatre triangles
        V = [F@V3((1.2*r*a, 1.2*r*b, -r*.2)) for a, b in ((1,1), (-1,1), (-1,-1), (1,-1))]+[F@V3((0, 0, h))]
        maillage('Vis', [tuple(v) for v in V], [[j, (j+1) % 4, 4] for j in range(4)], mat, lisse=30.); return
    V = [F@V3((q*r*a, q*r*b, z)) for q, z in ((1.15, -r*.2), (.9, h)) for a, b in ((1,1), (-1,1), (-1,-1), (1,-1))]
    maillage('Vis', [tuple(v) for v in V], [[j, (j+1) % 4, 4+(j+1) % 4, 4+j] for j in range(4)]+[[4, 5, 6, 7]], mat, lisse=30.)
meca.vis = _vis_leg; vis = _vis_leg
import base
_arr = base.arrondir
def _arr1(pts, b=.05, s=None, ferme=False): return _arr(pts, b, 1, ferme) if b >= 1.2 else list(pts)
base.arrondir = meca.arrondir = arrondir = _arr1          # un seul pan de chanfrein : suffisant à cette échelle
R['maxi'] = 14
_cv = meca.couronne_vis
def _couronne(Mx, R0, n, r, z=0., mat='acier', tete='carree', a0=0.): _cv(Mx, R0, max(3, n//2) if n > 4 else n, r*1.15, z, mat, tete, a0)
meca.couronne_vis = couronne_vis = _couronne
def rivets(P, N, r, mat='bronze', h=.6, nom='Rivets'):
    """têtes de rivets à quatre pans, une seule pièce par ligne"""
    VV = []; FF = []
    for i, (p, d) in enumerate(zip(P, N)):
        F = repere(p, d); k = i*5
        VV += [F@V3((r*math.cos(a), r*math.sin(a), -r*.2)) for a in np.linspace(0, 2*np.pi, 4, endpoint=False)]+[F@V3((0, 0, r*h*1.1))]
        FF += [[k+j, k+(j+1) % 4, k+4] for j in range(4)]
    if VV: return maillage(nom, [tuple(v) for v in VV], FF, mat, lisse=80.)
def ressort(p, q, rayon, r, n, mat='acier'):
    p, q = V3(p), V3(q); F = repere(p, q-p); L = (q-p).length; k = int(n*5)
    return tuyau('Ressort', [F@V3((rayon*math.cos(t), rayon*math.sin(t), L*t/(2*np.pi*n))) for t in np.linspace(0, 2*np.pi*n, k)], r, mat, lisse=False, n=4)
def graisseur(p, n, r=.45):
    tour('Graisseur', [(r*.5,-.4), (r*.5,r*.6), (r,r*.8), (r,r*2.2), (0,r*2.8)], repere(p, n), 'laiton', 6)
meca.graisseur = graisseur
def flexible(pts, r=.38, mat='fer_noir'):
    L = sum((V3(b)-V3(a)).length for a, b in zip(pts, pts[1:])); k = max(6, int(min(L/(r*7.), 16))); Q = lissage(pts, k*2+1)
    o = tuyau('Flexible', Q, r, mat, lisse=False, rayons=[1.2 if i % 2 else .9 for i in range(len(Q))], n=5)
    for a, b in ((Q[0], Q[2]), (Q[-1], Q[-3])): tour('Collier', [(r*1.5,0), (r*1.5,r*2), (r*.9,r*2)], repere(a, b-a), 'laiton', 6)
    return o
_pl = base.plaque
def _plaque_nette(nom, contours, ep, Mx, mat, biseau=.05):          # engrenages et crémaillère : arêtes vives, deux fois moins de triangles
    return _pl(nom, contours, ep, Mx, mat, 0.)
meca.plaque = _plaque_nette
_tx = base.texte
def texte(txt, Mx, h, mat='encre', ep=.02):
    o = _tx(txt, Mx, h, mat, ep); o.data.resolution_u = 1; return o
meca.texte = texte
# Bras de poutre. Origine : sous la semelle du rail. Le bras se plie dans le plan XZ, coude vers +X, treuil en contrepoids vers -X.
rad = math.radians
def P(x, z, y=0.): return V3((x, y, z))
def XZ(y=0.): return base3((0, y, 0), UX, -UY)          # repère de tôle : local (x, y) = monde (x, z)
def arc(cx, cz, r, a0, a1, n=8): return [(cx+r*math.cos(rad(a)), cz+r*math.sin(rad(a))) for a in np.linspace(a0, a1, n)]
def rv(a, b, pas, n, r=.8, mat='fer_noir'):
    a, b = V3(a), V3(b); k = max(2, int((b-a).length/pas)+1); rivets([a.lerp(b, i/(k-1)) for i in range(k)], [V3(n)]*k, r, mat, r*.7)
def roue_(nom, m, z, ep, Mx, mat, **k): return roue(nom, m, z, ep, Mx, mat, **k)

# ================================================================ RAIL de démonstration (6 m), fixe
for s in (1, -1):
    y = 90*s
    boite('Semelle_basse', (0, y, 2.2), (600, 30, 4.4), 'fer_noir', .5); boite('Ame', (0, y, 23), (600, 2.6, 38), 'fer_noir', .3); boite('Semelle_haute', (0, y, 43), (600, 26, 4), 'fer_noir', .5)
    boite('Bande_miroir', (0, y+s*9.5, 4.55), (556, 7, .5), 'acier_poli', .1)
    rv((-290, y-s*11, -.1), (290, y-s*11, -.1), 26, -UZ, 1.0)
    for x in (-240, -120, 120, 240): boite('Raidisseur', (x, y+s*6.5, 23), (2.2, 11, 38), 'fer_noir', .2)
    # éclisse : les deux chocs qu'on entend à chaque passage
    boite('Eclisse', (62, y+s*2.4, 24), (46, 2.4, 24), 'fonte', .4)
    for x in (46, 57, 69, 80): vis((x, y+s*3.7, 24), V3((0, s, 0)), 1.7, 'acier')
    for x in (-215, 215):                                          # suspentes du rail vers la charpente
        plaque('Suspente', [[(x-14, 44), (x+14, 44), (x+6, 82), (x-6, 82)], cercle(x, 70, 4.2)], 3, XZ(y), 'fonte', .4)
        for dx in (-9, 9): vis((x+dx, y+s*6, 45), UZ, 1.6, 'acier')
for x in (-215, 215): barre('Entretoise_haute', (x, -90, 70), (x, 90, 70), 4.5, 'fer_noir', .3, 8)
for e in (-1, 1):                                                  # traverses d'about et butoirs
    x = 296*e
    boite('Traverse_about', (x, 0, 48), (10, 206, 8), 'fer_noir', .6)
    for s in (1, -1):
        boite('Butoir', (x, 100*s, -22), (8, 22, 50), 'peinture_rouge', .8)
        barre('Tampon', (x-e*3, 100*s, -30), (x-e*11, 100*s, -30), 3.2, 'acier_poli', .2, 8)
        ressort((x-e*4, 100*s, -30), (x-e*10, 100*s, -30), 4.6, .9, 3)
        barre('Tete_tampon', (x-e*10, 100*s, -30), (x-e*13, 100*s, -30), 6.5, 'fonte', .6, 10)
        for z in (-2, -42): vis((x-e*4.2, 100*s, z), V3((-e, 0, 0)), 1.5, 'acier')
# crémaillère de translation, module 20, sous la semelle avant
cremaillere('Cremaillere', 2., 90, 6., 6., base3((0, -78, -6), UX, UY), 'acier')
# traits de pesée entaillés près du butoir, groupés par cinq
VT = [(-270+i*2.6+(i//5)*3+dx, -91.3-.08*dx/.45, 24+(i % 3)*.2+dz) for i in range(31) for dx, dz in ((-.45,-4.5), (.45,-4.5), (.45,4.5), (-.45,4.5))]
maillage('Traits', VT, [[4*i, 4*i+1, 4*i+2, 4*i+3] for i in range(31)], 'acier_poli')
plaque_id((-160, -91.32, 23), (0, -1, 0), [('NEF III  -  RAIL 7', 4.6)], 52, 17)

# ---------------- ancrage de la Veine et patte d'ancrage
ANC = P(0, -22, 232)
for dx in (-24, 24):
    barre('Patte_ancrage', (dx, 91, 30), (dx*.3, 232, -10), 2.6, 'fer_noir', .3, 8); barre('Patte_ancrage', (dx, 91, 8), (dx*.3, 232, -24), 2.2, 'fer_noir', .3, 8)
    boite('Platine', (dx, 94, 19), (14, 5, 32), 'fonte', .6); [vis((dx+a, 96.6, 19+b), UY, 1.3) for a in (-4, 4) for b in (-11, 11)]
boite('Sabot_ancrage', (0, 232, -12), (24, 20, 30), 'fonte', 2)
conduite([(0, 232, -16), (0, 232, 40), (0, 232, 112), (-10, 232, 132), (-44, 232, 134)], 4.6, 'cuivre', coude=12)
bride((0, 232, 46), (0, 0, 1), 4.6); bride((-44, 232, 134), (1, 0, 0), 4.6)
robinet((0, 232, 72), (0, 0, 1), (0, -1, 0), 4.6)
cadran(repere((17, 226, 100), -UY), 9, 16, 12, 10, animer=(rad(3), 2.3)); barre('Piquage', (0, 232, 100), (17, 223, 100), 1.6, 'laiton'); tour('Fond_manometre', [(0,0), (9.7,0), (9.7,1.5), (0,1.5)], repere((17, 226.7, 100), -UY), 'laiton', 14)
ancre('interaction', (0, 205, 72), (0, 1, 0), action='vanne_ancrage')
ancre('prise_vapeur', (-44, 232, 134), (-1, 0, 0))
vapeur((3, 228, 58), (.4, -.5, -.2), .25, .08, .7, rythme=.4)

# ================================================================ CHARIOT (axe X)
CH = pivot('chariot', (0, 0, 0))
RMOT = []
with pris(CH):
    for s in (1, -1):
        y = 112*s
        if s < 0:   # flasque avant : large fenêtre sur la réduction et le marteau
            ct = [(-122, -62), (-64, -68), (64, -68), (122, -62), (126, 8), (110, 36), (70, 36), (54, -44), (-54, -44), (-70, 36), (-110, 36), (-126, 8)]
            tr = [cercle(-90, -40, 9), cercle(90, -40, 9), cercle(-90, 24, 6), cercle(90, 24, 6)]
        else:
            ct = [(-122, -62), (-60, -68), (60, -68), (122, -62), (126, 8), (110, 36), (60, 36), (40, 12), (-40, 12), (-60, 36), (-110, 36), (-126, 8)]
            tr = [cercle(0, -28, 21), cercle(-44, -34, 13), cercle(44, -34, 13), cercle(-90, -40, 9), cercle(90, -40, 9)]
        plaque('Flasque', [ct]+tr, 3.4, XZ(y), 'peinture_creme', .6)
        rv((-118, y+1.9*s, -58), (-58, y+1.9*s, -62), 13, (0, s, 0), 1.3, 'bronze'); rv((58, y+1.9*s, -62), (118, y+1.9*s, -58), 13, (0, s, 0), 1.3, 'bronze')
        rv((-118, y+1.9*s, -46), (-120, y+1.9*s, 6), 13, (0, s, 0), 1.3, 'bronze'); rv((118, y+1.9*s, -46), (120, y+1.9*s, 6), 13, (0, s, 0), 1.3, 'bronze')
        for x in (-90, 90):
            for z, nom in ((21.4, 'Galet_porteur'), (-17., 'Contre_galet')):
                F = repere((x, 98.6*s, z), (0, s, 0))
                g = tour(nom, arrondir([(4,-4.6), (15.6,-4.6), (15.6,-3), (18,-2.6), (18,4.2), (16.8,4.6), (9,4.6), (8,3), (4,3)], .5), F, 'acier')
                e = rotor(g, 0., parent=CH); e['libre_'] = 0; RMOT.append((e, x, z, s))
                tour('Chapeau_essieu', arrondir([(7,13.4), (7,17.2), (4.5,18), (0,18)], .5), F, 'laiton', 10); barre('Essieu', (x, 92*s, z), (x, 114*s, z), 4.3, 'acier_poli', .2, 10)
                couronne_vis(F, 5, 4, .9, 17.3)
            graisseur((x, 116*s, 36), UZ, 1.6); boite('Boite_essieu', (x, 115*s, 30), (13, 4, 12), 'bronze', 1)
    # platelage : longerons et traverses, ajouré au-dessus de la couronne
    for x in (-118, -72, 72, 118): boite('Traverse_chariot', (x, 0, -57), (9, 222, 14), 'fer_noir', 1)
    for y in (-46, 46): boite('Longeron_chariot', (0, y, -57), (240, 9, 14), 'fer_noir', 1)
    for x in (-95, 95): boite('Tole_larmee', (x, 0, -49.4), (42, 180, 1.6), 'plaque_sol', .3)
    for x in (-118, -72, 72, 118): rv((x, -100, -64.2), (x, 100, -64.2), 24, -UZ, 1.0)
    # palier central d'azimut
    tour('Palier_azimut', arrondir([(44,0), (58,0), (58,5), (50,7), (50,16), (44,16)], 1), repere((0,0,-72), UZ), 'bronze', 24)
    for a in range(4): b = rad(45+90*a); barre('Bras_palier', (48*math.cos(b), 48*math.sin(b), -58), (72*np.sign(math.cos(b)), 46*np.sign(math.sin(b)), -57), 4, 'fonte', .5, 8)

# ---------------- translation : crémaillère, pignon de 14, réduction 14/70, frein
PIG = pivot('pignon_translation', (0, -78, -20), CH)
F = base3((0, -78, -20), UX, -UY)
with pris(PIG):
    plaque('Pignon_cremaillere', meca._developpante(2., 14, trou=3.6), 7, F@Matrix.Rotation(rad(90-180/14), 4, 'Z'), 'acier', .5)
    barre('Arbre_translation', (0, -82, -20), (0, -52, -20), 3.6, 'acier_poli', .3, 10)
    MR = base3((0, -66, -20), UX, -UY); roue('Roue_reduction_70', .8, 70, 4., MR, 'laiton', trou=4.5, bras=5)
    tour('Moyeu', arrondir([(8,-3), (8,3), (5,4.4), (0,4.4)], .5), MR, 'bronze', 12); couronne_vis(MR, 5.4, 4, .8, 4.3)
MP, ph = engrener(MR, .8, 70, 14, 0.)
PIG2 = pivot('pignon_moteur', MP.translation, CH)
with pris(PIG2):
    roue('Pignon_moteur_14', .8, 14, 5., MP@Matrix.Rotation(ph, 4, 'Z'), 'acier', trou=1.8)
    barre('Arbre_moteur', (33.6, -70, -20), (33.6, -38, -20), 2., 'acier_poli', .2, 8)
    tour('Tambour_frein', arrondir([(0,-3), (10,-3), (10,3), (0,3)], .5), repere((33.6, -56, -20), UY), 'fonte', 16)
tour('Moteur_huile', arrondir([(0,0), (13,0), (13,3), (11,4), (11,16), (8,19), (0,19)], .8), repere((33.6, -50, -20), UY), 'bronze', 14)
with pris(CH):
    for o in [bpy.data.objects[n] for n in ('Moteur_huile',)]: pass
for a in (-1, 1):
    with pris(CH):
        barre('Machoire_frein', (33.6+a*12, -56, -31), (33.6+a*11, -56, -11), 2.2, 'fonte', .4, 8)
with pris(CH):
    attacher(bpy.data.objects['Moteur_huile'], CH)
    ressort((22, -56, -9), (45, -56, -9), 3, .7, 6)
    boite('Palier_reduction', (0, -55, -34), (16, 6, 34), 'fonte', 1.5); boite('Chaise_moteur', (33.6, -36, -38), (22, 16, 22), 'fonte', 1.5)

# ---------------- groupe moteur : volant rouge en façade, cylindre à vapeur, train de la pompe
VX, VZ, YV = -90., -40., -128.
with pris(CH):
    barre('Arbre_volant', (VX, YV-8, VZ), (VX, 48, VZ), 3.4, 'acier_poli', .3, 8)
    for y in (-106, -2, 30): boite('Palier_volant', (VX, y, VZ), (13, 6, 13), 'bronze', 1); boite('Chaise_volant', (VX, y, VZ-10), (9, 4, 14), 'fonte', 1)
    boite('Support_palier', (VX, -106, VZ-16), (12, 14, 5), 'fonte', 1)
    boite('Banc_moteur', (-42, 20, -48.5), (120, 40, 5), 'fonte', 1)
vol = tour('Jante_volant', [(36,-4), (45,-4), (45,4), (36,4), (34,2.2), (34,-2.2), (36,-4)], repere((VX, YV, VZ), UY), 'peinture_rouge', 24)
EV = rotor(vol, .9, parent=CH)
for i in range(5):
    a = 2*math.pi*i/5; attacher([barre('Rayon_volant', (VX+5*math.cos(a), YV, VZ+5*math.sin(a)), (VX+35*math.cos(a), YV, VZ+35*math.sin(a)), 2.6, 'peinture_rouge', .3, 5)], EV)
attacher([tour('Moyeu_volant', [(0,-6), (9,-6), (9,6), (4,8), (0,8)], repere((VX, YV, VZ), -UY), 'laiton', 12), tour('Contrepoids', [(34,-5), (34,5), (0,5)], repere((VX+0, YV, VZ), UY), 'fonte', 3) if False else barre('Ergot_volant', (VX+40, YV-3, VZ), (VX+40, YV-9, VZ), 3.5, 'laiton', .3, 6)], EV)
M48 = repere((VX, 40, VZ), UY); roue('Roue_pompe_48', .8, 48, 3.6, M48, 'laiton', tours=.9, parent=CH, trou=3.4, bras=5)
M16, ph = engrener(M48, .8, 48, 16, rad(200)); roue('Pignon_pompe_16', .8, 16, 4.4, M16@Matrix.Rotation(ph, 4, 'Z'), 'acier', tours=-2.7, parent=CH, trou=1.8)
q = M16.translation
with pris(CH):
    tour('Pompe_huile', [(0,0), (11,0), (11,13), (8,16), (0,16)], repere((q.x, 21, q.z), UY), 'bronze', 12); couronne_vis(repere((q.x, 37, q.z), UY), 7.5, 4, 1, 0)
    boite('Pied_pompe', (q.x, 29, (q.z-46)/2), (10, 10, abs(q.z+46)+8), 'fonte', 1)
    tour('Cylindre_vapeur', [(0,0), (12,0), (13,2), (11,4), (11,36), (13,38), (12,40), (0,40)], repere((-14, 6, VZ+4), UX), 'laiton_mat', 14)
    for x in (-4, 16): tour('Frette', [(11,-1.5), (12.6,-1.5), (12.6,1.5), (11,1.5)], repere((x, 6, VZ+4), UX), 'cuivre', 14)
    boite('Berceau_cylindre', (6, 6, -48), (32, 16, 8), 'fonte', 1)
    barre('Bielle_moteur', (VX+10, 6, VZ+6), (-48, 6, VZ+4), 1.8, 'acier', .2, 6); barre('Maneton', (VX+10, 9, VZ+6), (VX+10, 1, VZ+6), 2.4, 'acier_poli', .2, 6); boite('Bras_manivelle', (VX+5, 8, VZ+3), (16, 3, 8), 'fonte', 1)
    boite('Crosse', (-48, 6, VZ+4), (8, 8, 8), 'bronze', 1); boite('Glissiere', (-48, 6, VZ-1.8), (28, 5, 5), 'acier_poli', .4); boite('Pied_glissiere', (-48, 6, -44.5), (6, 6, 8), 'fonte', .5)
tige = barre('Tige_piston', (-48, 6, VZ+4), (-12, 6, VZ+4), 2., 'acier_poli', .2, 6)
with pris(CH):
    attacher([tige], CH)
    # réservoir d'huile et accumulateur
    boite('Reservoir_huile', (92, 12, -26), (40, 74, 46), 'peinture_noire', 5)
    for z in (-42, -10): boite('Cercle_reservoir', (92, 12, z), (42, 76, 3), 'laiton_mat', .6)
    tour('Bouchon', arrondir([(6,0), (6,4), (3,6), (0,6)], .5), repere((92, 30, -3), UZ), 'laiton', 12)
    tour('Accumulateur', arrondir([(0,0), (13,2), (14,8), (14,52), (11,60), (4,63), (0,63)], 2), repere((64, -20, -50), UZ), 'cuivre', 16)
    for z in (-34, -2): tour('Sangle', [(14.2,-2), (15.4,-2), (15.4,2), (14.2,2)], repere((64, -20, z), UZ), 'fer_noir', 16)
    conduite([(64, -20, 12), (64, -20, 22), (80, -10, 24), (92, -4, -3)], 2, 'cuivre', coude=6, ecrous=False)
    conduite([(q.x, 34, q.z), (q.x, 54, q.z), (20, 56, -30), (76, 40, -30)], 2.2, 'cuivre', coude=7, ecrous=False)
    # échappement : la chaleur perdue part en cheminée, derrière
    conduite([(20, 6, -28), (24, 30, 10), (-92, 56, 16), (-100, 58, 30), (-100, 58, 96)], 4.4, 'tole', coude=12)
    cheminee((-100, 58, 86), 36, 8, 'tole', 1); bride((-100, 58, 87), (0, 0, 1), 7.6, n=4); boite('Appui_cheminee', (-100, 58, 20), (12, 12, 150), 'fer_noir', 1.5)
    bride((-100, 58, 54), (0, 0, 1), 4.4)
    # admission : de l'articulation au cylindre
    conduite([(0, 116, -46), (0, 70, -30), (0, 48, 0), (8, 6, -4), (8, 6, -28)], 3.6, 'cuivre', coude=9)
    robinet((0, 59, -15), (0, -22, 30), (1, .3, .2), 3)
    cadran(repere((88, -115.5, -20), -UY), 11, 100, 82, 66); tour('Fond_cadran', [(0,0), (11.8,0), (11.8,1.5), (0,1.5)], repere((88, -115, -20), -UY), 'laiton', 14); boite('Support_cadran', (88, -108.5, -20), (8, 14, 8), 'fonte', 1)
    conduite([(88, -104, -20), (80, -70, -20), (68, -26, -20)], 1.1, 'cuivre', ecrous=False)
    plaque_id((93, -113.75, -46), (0, -1, 0), [('III-2407', 7)], 46, 22)
    lampe_ampoule((116, -116, -69.5), (0, 0, -1), 4., cage=False, puissance=90, portee=10)
    boite('Potence_lampe', (116, -113, -66), (10, 8, 6), 'laiton_mat', 1)
vapeur((-100, 58, 124), (0, 0, 1), .9, .22, 1.4, rythme=1.8, parent=CH)
vapeur((8, -4, -38), (0, -1, -.6), .15, .05, .5, rythme=.3, parent=CH)

# ---------------- marteau de rail : la voix
MRT = pivot('marteau', (-46, -100, -33), CH, axe=-UY)
with pris(MRT):
    barre('Manche_marteau', (-46, -100, -33), (-16, -100, -24), 3.2, 'acier', .3, 8)
    tour('Tete_marteau', [(0,-9), (9,-9), (12,-6), (12,4), (6,7), (0,7.5)], repere((-13, -100, -22), UZ), 'peinture_rouge', 12); tour('Frappe', [(5,6), (5,8.5), (0,9)], repere((-13, -100, -22), UZ), 'acier_poli', 8)
    barre('Queue_marteau', (-46, -100, -33), (-57, -100, -44), 2., 'acier', .3, 8)
with pris(CH):
    barre('Axe_marteau', (-46, -114, -33), (-46, -95, -33), 2.6, 'acier_poli', .3, 10); boite('Chape_marteau', (-52, -112, -48), (16, 6, 36), 'fonte', 1.5)
    ressort((-57, -101, -44), (-57, -101, -64), 3, .6, 6); boite('Ergot', (-57, -108, -65), (8, 16, 4), 'fer_noir', .5)

# ---------------- moteur et pignon d'azimut
with pris(CH):
    tour('Moteur_azimut', arrondir([(0,0), (15,0), (16,3), (13,5), (13,24), (9,29), (0,30)], .8), repere((-112, 0, -50), UZ), 'bronze', 16)
    couronne_vis(repere((-112, 0, -48), UZ), 14, 6, 1, 1.2)
    conduite([(-112, 0, -20), (-112, 0, -8), (-96, 30, -6), (-70, 48, -30)], 1.8, 'cuivre', coude=6, ecrous=False)

# ================================================================ AZIMUT
ZC = -78.
AZ = pivot('azimut', (0, 0, ZC), CH)
MC = repere((0, 0, ZC), UZ); MZ, phz = engrener(MC, 2., 98, 14, 0.)        # ce repère a son X vers -X : le pignon tombe à gauche, sous son moteur
with pris(AZ):
    roue('Couronne_azimut_98', 2., 98, 10., MC, 'laiton', trou=64, bras=6, jante=86, moyeu=72)
    couronne_vis(MC, 91, 14, 1.8, 5.2)
    tour('Table_tournante', arrondir([(0,-20), (60,-20), (66,-14), (66,-5), (45.2,-4), (45.2,12), (0,12)], 1.5), MC, 'fonte', 24)
    tour('Frette_table', [(65.4,-13), (68,-12), (68,-7), (65.4,-6)], MC, 'laiton_mat', 24)
    couronne_vis(repere((0,0,ZC-20), -UZ), 52, 10, 2., 0)
PZ = pivot('pignon_azimut', MZ.translation, CH)
with pris(PZ):
    roue('Pignon_azimut_14', 2., 14, 14., MZ@Matrix.Rotation(phz, 4, 'Z'), 'acier', trou=4)
    barre('Arbre_azimut', (-112, 0, ZC-9), (-112, 0, -40), 4, 'acier_poli', .4, 10)
    tour('Ecrou_azimut', [(0,0), (7,0), (7,4), (0,4.5)], repere((-112, 0, ZC-7), -UZ), 'laiton', 6)

# ---------------- chape d'épaule et treuil
S = P(0, -172)
TH3, TH4 = -30., -134.
u = V3((math.cos(rad(TH3)), 0, math.sin(rad(TH3)))); nu = V3((-u.z, 0, u.x))
f = V3((math.cos(rad(TH4)), 0, math.sin(rad(TH4)))); nf = V3((-f.z, 0, f.x))
L1, L2 = 600., 500.
E = S+u*L1; W = E+f*L2
AV1 = P(-92, -318)                   # pied des vérins d'épaule
DR = P(-100, -146)                   # tambour du treuil
with pris(AZ):
    for s in (1, -1):
        ct = [(-128, -98), (58, -98), (50, -130)]+arc(S.x, S.z, 36, 40, -100, 9)+[(-40, -218), (-70, -306)]+arc(AV1.x, AV1.z, 17, 0, -160, 7)+[(-126, -250), (-138, -140)]
        plaque('Joue_chape', [ct, cercle(-62, -238, 17), cercle(-90, -274, 9), cercle(-20, -118, 10), cercle(DR.x, DR.z, 6), cercle(S.x, S.z, 9)], 5, XZ(44*s), 'peinture_creme', .8)
        rv((-122, 46.6*s, -104), (50, 46.6*s, -104), 19, (0, s, 0), 1.6, 'bronze')
        rv((-132, 46.6*s, -140), (-118, 46.6*s, -252), 19, (0, s, 0), 1.6, 'bronze')
    for p in ((-118, -106), (40, -108), (-116, -250), (-84, -332)): barre('Entretoise_chape', (p[0], -42, p[1]), (p[0], 42, p[1]), 5, 'fer_noir', .6, 10)
    boite('Bride_chape', (-30, 0, -99), (176, 92, 6), 'fer_noir', 1)
    tourillon((S.x, 0, S.z), (0, 1, 0), 24, 110, 'fonte', n=8, vr=2.2)
    barre('Axe_pied_verin', (AV1.x, -50, AV1.z), (AV1.x, 50, AV1.z), 7, 'acier', .8, 10)
    plaque_id((-46, -46.55, -111), (0, -1, 0), [('CHARGE 3 t', 6.5)], 56, 20)
with pris(AZ):
    graisseur((-92, -46.6, -214), (0, -1, 0), 3.)
# treuil : tambour, réduction 14/70, rochet
TB = pivot('tambour', (DR.x, 0, DR.z), AZ)
with pris(TB):
    tour('Tambour', arrondir([(0,-38), (27,-38), (27,-33), (17,-32), (17,32), (27,33), (27,38), (0,38)], 1), repere((DR.x, 0, DR.z), UY), 'fonte', 20)
    for i in range(9): y = -27+i*6.7; tour('Spire', [(17,-2.9), (19.6,0), (17,2.9)], repere((DR.x, y, DR.z), UY), 'acier', 14)
    barre('Arbre_tambour', (DR.x, -60, DR.z), (DR.x, 50, DR.z), 5.5, 'acier_poli', .5, 10)
    MT = base3((DR.x, -53, DR.z), UX, -UY); roue('Roue_treuil_70', .8, 70, 5., MT, 'laiton', trou=5.5, bras=5)
    couronne_vis(MT, 10, 5, 1.1, 2.6)
    for i in range(5): a = 2*math.pi*i/5+.3; boite('Masse_index', (DR.x+26*math.cos(a), -55.5, DR.z+26*math.sin(a)), (4, 1.6, 4), 'peinture_rouge' if i == 0 else 'bronze', .5)
MTP, ph = engrener(MT, .8, 70, 14, rad(205))
TP = pivot('pignon_treuil', MTP.translation, AZ)
with pris(TP):
    roue('Pignon_treuil_14', .8, 14, 6.5, MTP@Matrix.Rotation(ph, 4, 'Z'), 'acier', trou=2)
    barre('Arbre_pignon', (MTP.translation.x, -58, MTP.translation.z), (MTP.translation.x, -46, MTP.translation.z), 2.2, 'acier_poli', .2, 8)
with pris(AZ):
    q = MTP.translation
    tour('Moteur_treuil', arrondir([(0,0), (14,0), (14,22), (10,26), (0,27)], .8), repere((q.x, -47, q.z), UY), 'bronze', 14)
    couronne_vis(repere((q.x, -47, q.z), -UY), 11, 4, 1, .15)
    barre('Cliquet', (DR.x+8, -53, DR.z+44), (DR.x+22, -53, DR.z+26), 2.4, 'acier', .4, 8); barre('Axe_cliquet', (DR.x+8, -46, DR.z+44), (DR.x+8, -58, DR.z+44), 2.6, 'acier_poli', .3, 8); boite('Support_cliquet', (DR.x+6, -46, DR.z+44), (10, 6, 12), 'fonte', 1)
    # câble tambour -> réa d'épaule
    SH = S+V3((-4, 0, 34))
    tuyau('Cable_tambour', [(DR.x, 0, DR.z+19.5), (SH.x, 0, SH.z)], 2.3, 'acier', lisse=False, n=6)
    # collecteur tournant et huile vers l'épaule
    tour('Collecteur_tournant', arrondir([(0,0), (15,0), (15,14), (10,18), (0,18)], 1), repere((20, 0, -116), UZ), 'laiton', 14)
    for y in (-30, 30):
        flexible([(20, y*.3, -116), (-10, y, -150), (-30, y*1.3, -215), (-58, y*1.2, -280)], 2.6)

# ---------------- caissons
def caisson(a, b, h0, h1, w, trous, nom):
    a, b = V3(a), V3(b); d = (b-a).normalized(); n = V3((-d.z, 0, d.x)); L = (b-a).length
    h = lambda x: h0+(h1-h0)*x/L
    for s in (1, -1):
        M_ = base3(a+V3((0, w*s, 0)), d, -UY)
        ct = [(0, -h0), (L, -h1), (L, h1), (0, h0)]; hs = []
        x0, x1 = 58, L-58; k = trous; pas = (x1-x0)/k
        for i in range(k):
            xa, xb = x0+pas*i+pas*.13, x0+pas*(i+1)-pas*.13; r = h(xa)*.42
            hs.append([(xa+r, -r), (xb-r*.6, -r*.82), (xb, 0), (xb-r*.6, r*.82), (xa+r, r), (xa, 0)])
        plaque(nom+'_flanc', [ct]+hs, 1.8, M_, 'peinture_creme', .5)
        for t in (1, -1):
            p0 = a+n*(t*(h0-3.4))+V3((0, (w+1.2)*s, 0)); p1 = b+n*(t*(h1-3.4))+V3((0, (w+1.2)*s, 0))
            rv(p0+d*14, p1-d*14, 19, (0, s, 0), 1.15, 'fer_noir')
        for i in range(k+1):                                   # montants rivetés entre les jours
            x = x0+pas*i
            plaque(nom+'_couvre_joint', [[(x-4, -h(x)), (x+4, -h(x)), (x+4, h(x)), (x-4, h(x))]], 1., base3(a+V3((0, (w+1.3)*s, 0)), d, -UY), 'peinture_creme', .3)
            for z in (-.5, .5): rivets([a+d*x+n*(h(x)*z)+V3((0, (w+1.8)*s, 0))], [V3((0, s, 0))], 1.1, 'fer_noir', .8)
    for t in (1, -1):
        p0, p1 = a+n*(t*h0), b+n*(t*h1); dd = (p1-p0); 
        boite(nom+'_semelle', (0, 0, 0), (dd.length, 2*w+5, 2.6), 'peinture_creme', .6, base3((p0+p1)/2, dd, n))
    return d, n, L
def rea(p, r, y=0., ep=6.):
    F = repere((p.x, y, p.z), UY)
    tour('Rea', arrondir([(r*.3,-ep/2), (r*1.08,-ep/2), (r*1.08,-ep*.3), (r*.88,0), (r*1.08,ep*.3), (r*1.08,ep/2), (r*.3,ep/2)], .5), F, 'bronze', 20)
    barre('Axe_rea', (p.x, y-ep*.9, p.z), (p.x, y+ep*.9, p.z), r*.34, 'acier_poli', .4, 8)

# ---------------- épaule
EP = pivot('epaule', (S.x, 0, S.z), AZ)
with pris(EP):
    d, n, L = caisson(S+u*4, E-u*4, 30, 22, 18, 6, 'Fleche')
    for s in (1, -1):
        plaque('Joue_epaule', [arc(S.x, S.z, 34, 60, 300, 12)+[(S.x+(u*78-n*27).x, S.z+(u*78-n*27).z), (S.x+(u*78+n*27).x, S.z+(u*78+n*27).z)], cercle(S.x, S.z, 9)], 4, XZ(20*s), 'fer_noir', .7)
        couronne_vis(repere((S.x, 22*s, S.z), (0, s, 0)), 28, 8, 2, .1)
        plaque('Joue_coude', [arc(E.x, E.z, 31, -110, 110, 12)+[((E-u*75+n*20).x, (E-u*75+n*20).z), ((E-u*75-n*20).x, (E-u*75-n*20).z)], cercle(E.x, E.z, 9)], 4, XZ(20*s), 'fer_noir', .7)
    rea(S, 37.)
    # câble sur le dos de la flèche, guidé par des galets
    tuyau('Cable_fleche', [tuple(S+nu*34), tuple(E+nu*34)], 2.3, 'acier', lisse=False, n=6)
    for x in (170, 400):
        q = S+u*x+nu*27.6; barre('Galet_cable', q+V3((0,-5,0)), q+V3((0,5,0)), 5.2, 'bronze', .8, 10)
        for s in (1, -1): boite('Chape_galet', (0, 0, 0), (7, 1.6, 12), 'fer_noir', .3, base3(q+V3((0, 6*s, 0))-nu*1.5, u, nu))
    # pattes des vérins d'épaule
    B1 = S+u*178-nu*44
    for s in (1, -1): plaque('Patte_verin', [[((S+u*138-nu*22).x, (S+u*138-nu*22).z), ((B1-nu*11).x-u.x*7, (B1-nu*11).z-u.z*7), ((B1-nu*9).x+u.x*11, (B1-nu*9).z+u.z*11), ((S+u*226-nu*21).x, (S+u*226-nu*21).z)], cercle(B1.x, B1.z, 6)], 4, XZ(20*s), 'fer_noir', .7)
    barre('Axe_tete_verin', (B1.x, -46, B1.z), (B1.x, 46, B1.z), 6, 'acier', .8, 10)
    # plaque de renfort datée sur une fissure, et trou d'arrêt
    M_ = base3(S+u*262+V3((0, -20.6, 0)), u, -UY)
    plaque('Renfort', [[(-26, -15), (22, -19), (30, 12), (-4, 20), (-28, 9)]], 1.8, M_, 'tole_rouillee', .4)
    for p in ((-22,-11), (-23,6), (-3,15), (25,9), (19,-14), (-2,-14)): vis(M_@V3((p[0], p[1], .9)), (0, -1, 0), 1.7, 'acier')
    texte('RIVE F9-91', M_@Matrix.Translation((0, -1, 1.)), 5.4)
    plaque_id(tuple(S+u*505+V3((0, -20.6, 0))), (0, -1, 0), [('III-2407', 7)], 38, 13, haut=nu)
    # huile : conduites rigides le long de la flèche jusqu'au coude
    for s, o in ((1, -4), (-1, 4)):
        conduite([tuple(S+u*60+V3((0, 21.5*s, 0))+nu*o), tuple(S+u*520+V3((0, 21.5*s, 0))+nu*o)], 1.5, 'cuivre', ecrous=False)
        for x in (110, 300, 480): boite('Bride_conduite', (0, 0, 0), (4, 3, 8), 'laiton', .4, base3(S+u*x+V3((0, 20.6*s, 0))+nu*o, u, nu))
# vérins d'épaule, Ø 200
for s in (1, -1):
    pr = verin((AV1.x, 31*s, AV1.z), (B1.x, 31*s, B1.z), 20, 8.5, .42, 'fer_noir', prises=False, pivots=(AZ, EP))

# ---------------- train d'épaule : la grande roue de 48 suit la flèche, le pignon de 14 porte la came de surcharge (table de charge)
def came(p, y, pv, nom):
    tour(nom, [(8,0), (8,4), (5,5.5), (0,5.5)], repere((p.x, y, p.z), -UY), 'fer_noir', 10)
    boite(nom+'_bec', (p.x+8, y-2.5, p.z), (11, 3, 6), 'peinture_rouge', .4)
M48E = base3((S.x, -58, S.z), UX, -UY)
with pris(EP):
    roue('Roue_epaule_48', 2., 48, 6., M48E, 'laiton', trou=9, bras=6, jante=40, moyeu=17)
    barre('Arbre_secteur', (S.x, -61, S.z), (S.x, -18, S.z), 10, 'acier', .8, 12)
    tour('Chapeau_roue', [(16,0), (16,4), (11,6), (0,7)], repere((S.x, -61, S.z), -UY), 'bronze', 14)
    couronne_vis(repere((S.x, -61, S.z), -UY), 13, 6, 1.6, 5.)
ME, phe = engrener(M48E, 2., 48, 14, rad(195))
PE1 = pivot('pignon_came_epaule', ME.translation, AZ)
with pris(PE1):
    roue('Pignon_came_14', 2., 14, 9., ME@Matrix.Rotation(phe, 4, 'Z'), 'acier', trou=4)
    barre('Arbre_came', (ME.translation.x, -68, ME.translation.z), (ME.translation.x, -43, ME.translation.z), 4.4, 'acier_poli', .4, 8)
    came(ME.translation, -63, PE1, 'Came_epaule')
# ---------------- train de coude : même table, lue au second joint
M40C = base3((E.x, -41, E.z), UX, -UY)
MK, phk = engrener(M40C, 2., 40, 14, rad(150))
with pris(EP):
    barre('Palier_came_coude', (MK.translation.x, -17, MK.translation.z), (MK.translation.x, -33, MK.translation.z), 8, 'fonte', 1, 10)
PE2 = pivot('pignon_came_coude', MK.translation, EP)
with pris(PE2):
    roue('Pignon_coude_14', 2., 14, 7., MK@Matrix.Rotation(phk, 4, 'Z'), 'acier', trou=4)
    barre('Arbre_came_coude', (MK.translation.x, -48, MK.translation.z), (MK.translation.x, -30, MK.translation.z), 4.4, 'acier_poli', .4, 8)
    came(MK.translation, -44, PE2, 'Came_coude')

# ---------------- coude et avant-bras
CO = pivot('coude', (E.x, 0, E.z), EP)
Q2 = E-f*62+nf*4            # corne du vérin de coude
P1 = S+u*400+nu*56
with pris(EP):
    for s in (1, -1): plaque('Patte_verin_coude', [[((S+u*368+nu*24).x, (S+u*368+nu*24).z), ((S+u*436+nu*23).x, (S+u*436+nu*23).z), ((P1+nu*9+u*8).x, (P1+nu*9+u*8).z), ((P1+nu*9-u*8).x, (P1+nu*9-u*8).z)], cercle(P1.x, P1.z, 6)], 4, XZ(15*s), 'fer_noir', .7)
    barre('Axe_pied_coude', (P1.x, -19, P1.z), (P1.x, 19, P1.z), 6, 'acier', .8, 10)
with pris(EP): tourillon((E.x, 0, E.z), (0, 1, 0), 18, 70, 'fonte', n=8, vr=1.8)
with pris(CO):
    roue('Roue_coude_40', 2., 40, 5.5, M40C, 'laiton', trou=8, bras=5, jante=32, moyeu=14)
    barre('Arbre_roue_coude', (E.x, -43, E.z), (E.x, -16, E.z), 8.5, 'acier', .8, 12)
    tour('Chapeau_coude', [(13,0), (13,3.5), (8,5), (0,6)], repere((E.x, -43.5, E.z), -UY), 'bronze', 12)
    caisson(E+f*6, W, 23, 15, 13, 5, 'Avant')
    # bout d'avant-bras peint au minium : ce que l'élingueur doit voir venir
    for y in (-15.2, 15.2): boite('Bande_minium', (0, 0, 0), (52, 1.2, 33), 'peinture_rouge', .4, base3(W-f*72+V3((0, y, 0)), f, nf))
    rea(E, 37.)
    for s in (1, -1):
        plaque('Corne_coude', [[((E+f*56-nf*17).x, (E+f*56-nf*17).z), ((E+f*60+nf*17).x, (E+f*60+nf*17).z), ((Q2+nf*11).x, (Q2+nf*11).z), ((Q2-f*9).x, (Q2-f*9).z), ((Q2-nf*11).x, (Q2-nf*11).z), ((E-nf*24).x, (E-nf*24).z)], cercle(E.x, E.z, 9), cercle(Q2.x, Q2.z, 6)], 4, XZ(15.5*s), 'fer_noir', .7)
        couronne_vis(repere((E.x, 18*s, E.z), (0, s, 0)), 23, 6, 1.8, -.4)
    barre('Axe_corne', (Q2.x, -19, Q2.z), (Q2.x, 19, Q2.z), 6, 'acier', .8, 10)
    # nez : réa de tête, câble
    CS = W+nf*48
    rea(CS, 14.4)
    for s in (1, -1):
        plaque('Joue_nez', [[((W-f*40+nf*11).x, (W-f*40+nf*11).z), ((W-f*40-nf*11).x, (W-f*40-nf*11).z), ((W+f*10-nf*11).x, (W+f*10-nf*11).z), ((CS+f*13).x, (CS+f*13).z), ((CS+nf*11).x, (CS+nf*11).z), ((CS-f*14).x, (CS-f*14).z)], cercle(CS.x, CS.z, 3)], 3, XZ(9*s), 'fer_noir', .6)
    tuyau('Cable_avant', [tuple(E+nf*34), tuple(W-f*8+nf*34)], 2.3, 'acier', lisse=False, n=6)
    for x in (190, 350):
        q = E+f*x+nf*27; barre('Galet_cable', q+V3((0,-5,0)), q+V3((0,5,0)), 6, 'bronze', .8, 10)
        for s in (1, -1): boite('Chape_galet', (0, 0, 0), (7, 1.6, 18), 'fer_noir', .3, base3(q+V3((0, 6*s, 0))-nf*4.5, f, nf))
    M_ = base3(E+f*260+V3((0, -15.0, 0)), f, -UY)
    plaque('Renfort_bas', [[(-30, -11), (26, -13), (30, 8), (-27, 12)]], 1.6, M_, 'peinture_verte', .4)
    for p in ((-24,-7), (-23,7), (22,-8), (25,4)): vis(M_@V3((p[0], p[1], .8)), (0, -1, 0), 1.5, 'laiton')
    for s in (1, -1): flexible([tuple(E-nf*30+V3((0, 21.5*s, 0))-f*40), tuple(E-nf*44+V3((0, 17*s, 0))+f*26), tuple(E+f*96-nf*23+V3((0, 12*s, 0)))], 2.2)
    for s in (1, -1): conduite([tuple(E+f*96-nf*22+V3((0, 12*s, 0))), tuple(W-f*50-nf*15+V3((0, 12*s, 0)))], 1.2, 'cuivre', ecrous=False)
    lampe_ampoule(tuple(W-f*55-nf*15.5), tuple(-nf), 3.4, cage=False, puissance=60, portee=7)
pr = verin((P1.x, 0, P1.z), (Q2.x, 0, Q2.z), 20, 9, .42, 'fer_noir', prises=False, pivots=(EP, CO))

# ================================================================ CROCHET, PESON, PALONNIER, CHARGE
HK = V3((CS.x-13.2, 0, CS.z)); CAB = 92.
PD = pivot('pendule', HK, CO)
# le jeu ne sait pas étirer une pièce : le brin qui se déroule est fait de quatre tronçons qui coulissent l'un sur l'autre
def brin(nom):
    for dy in (-7, 7): tuyau(nom, [(HK.x, dy, HK.z), (HK.x, dy, HK.z-CAB-2)], 3.2, 'fer_noir', lisse=False, n=4)
CBS = []
for i in range(4):
    c_ = pivot(f'cable_{i}', HK, PD); CBS.append(c_)
    with pris(c_): brin('Cable_libre')
with pris(PD): tour('Axe_tete', [(0,-9), (3,-9), (3,9), (0,9)], repere(HK, UY), 'acier_poli', 8)
H0 = HK-UZ*CAB
BL = pivot('moufle', H0, PD)
def z_(dz, x=0., y=0.): return H0+V3((x, y, -dz))
with pris(BL):
    for s in (1, -1):
        plaque('Joue_moufle', [[(H0.x-7, H0.z+4), (H0.x+7, H0.z+4), (H0.x+22, H0.z-22), (H0.x+17, H0.z-46), (H0.x-17, H0.z-46), (H0.x-22, H0.z-22)], cercle(H0.x, H0.z-20, 3)], 2.6, XZ(10*s), 'peinture_rouge', .5)
        couronne_vis(repere((H0.x, 11.4*s, H0.z-20), (0, s, 0)), 9, 4, 1.4, 0)
    for dz in (2, 44): barre('Axe_moufle', z_(dz, 0, -13), z_(dz, 0, 13), 3, 'acier', .4, 8)
    tour('Lest', arrondir([(0,0), (9,0), (13,4), (13,14), (8,18), (0,18)], 1), repere(z_(44), UZ), 'fonte', 14)
    # peson : ressort et cadran émaillé Ø 260
    barre('Tige_peson', z_(44), z_(94), 2.8, 'acier_poli', .3, 8)
    ressort(z_(52), z_(88), 7, 1.3, 7)
    boite('Traverse_peson', z_(90), (16, 10, 6), 'fer_noir', 1.2)
    tour('Fond_cadran_peson', [(0,0), (14,0), (14,1.6), (0,1.6)], repere(z_(63, 0, -14), -UY), 'laiton', 16)
    boite('Support_cadran_peson', z_(56, 0, -9), (8, 14, 6), 'laiton_mat', 1)
av = set(bpy.data.objects)
cadran(repere(z_(63, 0, -14.5), -UY), 13, 30, 24, 12, divisions=30)
neuf = set(bpy.data.objects)-av; aig = [o for o in neuf if o.name.startswith('Aiguille')][0]
AIG = pivot('aiguille', z_(63, 0, -20), BL, axe=-UY); attacher([aig], AIG); attacher(neuf-{aig}, BL)
with pris(BL):
    tour('Emerillon', arrondir([(0,0), (7,0), (9,3), (9,8), (5,10), (5,13), (9,15), (9,19), (0,21)], .8), repere(z_(114), UZ), 'bronze', 14)
    barre('Crochet_tige', z_(94), z_(118), 4, 'acier', .5, 8)
    tuyau('Crochet', [z_(112), z_(128), z_(136, 9), z_(147, 11), z_(155, 3), z_(152, -8), z_(144, -10)], 4.4, 'acier', rayons=[1, 1.1, 1.25, 1.25, 1.1, .8, .35], n=8)
    # palonnier à deux pinces
    boite('Palonnier', z_(176), (132, 13, 13), 'peinture_rouge', 1.6)
    for s in (1, -1):
        tuyau('Elingue', [z_(150, 2*s), z_(171, 40*s)], 1.7, 'acier', lisse=False, n=6)
        boite('Boucle', z_(169, 40*s), (8, 5, 7), 'fer_noir', 1)
        rv(z_(176, 20*s, -6.6), z_(176, 62*s, -6.6), 10, (0, -1, 0), 1.1, 'laiton')
ZJ = 190.; KJ = 1.35; ZP = ZJ+38*KJ; RP = 23*KJ      # axe des mâchoires, axe de la conduite portée
JAWS = []
for x in (-52, 52):
    with pris(BL):
        boite('Chape_pince', z_(184, x), (11, 16, 16), 'fer_noir', 1.5); barre('Axe_pince', z_(ZJ, x-9), z_(ZJ, x+9), 3.2, 'acier_poli', .4, 8)
    for s in (1, -1):
        J = pivot('machoire', z_(ZJ, x), BL, axe=UX); JAWS.append((J, s))
        with pris(J):
            pts = [(0, -5), (6*s, -1), (22*s, ZJ+8-ZJ), (30*s, 28), (29*s, 48), (17*s, 62), (10*s, 66), (13*s, 58), (20*s, 47), (22*s, 34), (16*s, 20), (4*s, 12), (-4*s, 6)]
            cont = [(y*KJ, H0.z-ZJ-dz*KJ) for y, dz in pts]
            plaque('Machoire', [cont if s < 0 else cont[::-1]], 8., base3((H0.x+x+(4.1 if s > 0 else -4.1), 0, 0), UY, UX), 'fer_noir', .9)
            boite('Patin', z_(ZJ+58*KJ, x+(4.1 if s > 0 else -4.1), 15*KJ*s), (12, 9, 11), 'bronze', 1.2)
# la charge : un tronçon de conduite
CG = V3((H0.x, 0, H0.z-ZP))
LO = pivot('charge', CG)
with pris(LO):
    def ax(r, x): return (r, x)
    F = repere(CG, UX)
    tour('Troncon', arrondir([(RP-5,-118), (RP,-118), (RP,118), (RP-5,118)], .6), F, 'tole', 24)
    for x in (-112, 112): bride(tuple(CG+V3((x, 0, 0))), (1, 0, 0), RP, 'tole_rouillee', n=7)
    for x in (-30, 30): tour('Cerclage', [(RP-.4,x-4), (RP+2,x-3), (RP+2,x+3), (RP-.4,x+4)], F, 'fer_noir', 24)
    rv(tuple(CG+V3((-104, -RP-.2, 0))), tuple(CG+V3((-42, -RP-.2, 0))), 12, (0, -1, 0), 1.2, 'fer_noir'); rv(tuple(CG+V3((42, -RP-.2, 0))), tuple(CG+V3((104, -RP-.2, 0))), 12, (0, -1, 0), 1.2, 'fer_noir')
    texte('Ø45  N° 118', base3(CG+V3((0, -RP-.05, 4)), UX, -UY), 11., 'email_blanc')

# ================================================================ TETE minuscule, au bout d'un cou coudé
N0 = V3((-66, -48, -218)); N1 = V3((-150, -84, -232)); H = V3((-188, -102, -322))
C1 = pivot('cou', N0, AZ)
C2 = pivot('cou2', N1, C1)
TE = pivot('tete', H, C2)
with pris(AZ):
    boite('Embase_cou', (N0.x, -52, N0.z), (24, 14, 24), 'fer_noir', 2)
    tourillon(tuple(N0), (0, 1, 0), 12, 24, 'laiton', n=4)
with pris(C1):
    for s in (1, -1): barre('Cou_tube', N0+V3((0, 0, 5*s)), N1+V3((0, 0, 4*s)), 5.6, 'acier', .3, 8)
    tourillon(tuple(N1), (0, 1, 0), 11, 20, 'laiton', n=4)
with pris(C2):
    for s in (1, -1): barre('Cou_tube2', N1+V3((4*s, 0, 0)), H+V3((7*s, 0, 44)), 5.2, 'acier', .3, 8)
    flexible([tuple(N1+V3((0, 9, 0))), tuple((N1+H)/2+V3((-20, 12, 6))), tuple(H+V3((-10, 24, 16)))], 1.8)
with pris(C1): flexible([(-30, -44, -170), (-92, -74, -186), tuple(N1+V3((8, 6, 6)))], 2.)
dv = V3((.28, -.955, -.08)).normalized(); side = dv.cross(UZ).normalized(); up = side.cross(dv).normalized()
def hq(a, b, c): return H+dv*a+side*b+up*c
F = repere(H, dv)
def secteur(nom, t, r0, a0, a1, ep, mat, corde=None, n=10):
    pts = arc(0, 0, r0, a0, a1, n)
    if corde is not None: pts += arc(0, 0, corde, a1, a0, n)
    plaque(nom, [pts], ep, base3(hq(t, 0, 0), -side, dv), mat, .3)
with pris(TE):
    tourillon(tuple(H+up*42), tuple(side), 9, 40, 'laiton', n=4)
    for s in (1, -1): barre('Etrier', hq(-4, 17*s, 42), hq(-4, 35*s, 0), 3.6, 'fer_noir', .3, 6); tour('Pivot_tete', [(8,0), (8,4), (0,5)], repere(hq(-4, 34*s, 0), side*s), 'laiton', 10)
    tour('Crane', arrondir([(0,-34), (17,-32), (27,-23), (32,-9), (32,11), (36,13), (36,20), (28,20)], 2.5), F, 'cuivre', 20)
    tour('Frette_crane', [(32.2,-8), (34,-6), (34,-2), (32.2,0)], F, 'laiton', 20)
    tour('Visage', [(34,17), (34,22), (0,22.5)], F, 'fer_noir', 20)
    couronne_vis(F, 30, 12, 1.5, 22.3)
    # l'oeil : grande bague de laiton, fond noir, iris allumé
    tour('Canon_oeil', arrondir([(22,20), (22,30), (26,31), (26,34), (21.5,36), (19,32), (19,23)], .8), F, 'laiton', 20)
    tour('Fond_oeil', [(19.5,24), (0,24)], F, 'trou', 20)
    for i in range(3): barre('Ouie', hq(22.6, -12+i*.8, -24-i*3.2), hq(22.6, 12-i*.8, -24-i*3.2), 1.1, 'laiton', .2, 5)
    Fp = repere(hq(20, 25, -17), dv); tour('Petit_oeil', [(8,0), (8,10), (6,12), (5,9)], Fp, 'bronze', 12); tour('Lentille2', [(5.2,9), (3,10.5), (0,11)], Fp, 'lueur', 10)
    tour('Cheminette', arrondir([(4.6,0), (4.6,17), (7.5,19), (7.5,22), (3,22)], .4), repere(hq(-12, 14, 26), UZ), 'tole', 10)
    cadran(repere(hq(-6, 33, -2), side), 9, 10, 8, 4, divisions=10); tour('Fond_cadran_tete', [(0,0), (9.8,0), (9.8,2.5), (0,2.5)], repere(hq(-7.5, 31.5, -2), side), 'laiton', 14)
    # la mise au point : roue de 24 et pignon de 14 sur la tempe, qui ne s'arrêtent jamais
    Mo = repere(hq(-2, -34.5, 3), -side)
    roue('Roue_oeil_24', .8, 24, 3.4, Mo, 'laiton', tours=.25, parent=TE, trou=2.5, bras=5)
    Mo2, pho = engrener(Mo, .8, 24, 14, rad(35))
    roue('Pignon_oeil_14', .8, 14, 4.2, Mo2@Matrix.Rotation(pho, 4, 'Z'), 'acier', tours=-.25*24/14, parent=TE, trou=1.6)
    for M_ in (Mo, Mo2): barre('Axe_tempe', M_@V3((0, 0, -5)), M_@V3((0, 0, 3.4)), 2.2, 'acier_poli', .2, 8)
    rv(hq(-4, -32.6, -10), hq(12, -32.6, -10), 5, -side, 1.2, 'fer_noir')
PUP = pivot('pupille', hq(26, 0, 0), TE)
with pris(PUP):
    tour('Iris', [(14,23.6), (14,30), (12,32), (0,32.5)], F, 'lueur', 20)
    tour('Iris_bague', [(13.8,29), (16,31), (14.8,33), (13.4,31.8)], F, 'laiton_mat', 20)
    tour('Pupille', [(5.4,32), (4.8,34), (0,34.6)], F, 'trou', 14)
vapeur(tuple(hq(-12, 14, 50)), (0, 0, 1), .12, .05, .5, rythme=.5, parent=TE)
lampe(tuple(hq(48, 0, 0)), 18, (1., .7, .3), 4., d=tuple(dv), angle=70, parent=TE)
# paupières : deux secteurs de laiton qui se rejoignent devant l'oeil ; sourcil : une visière qui penche
VO = pivot('volet', hq(40, 0, 0), TE, axe=tuple(dv))
with pris(VO):
    secteur('Volet', 39.5, 27, 18, 162, 2., 'laiton_mat')
    for a in (50, 90, 130): vis(hq(40.5, -20*math.cos(rad(a)), 20*math.sin(rad(a))), dv, 1.4, 'fer_noir')
VB = pivot('volet_bas', hq(40, 0, 0), TE, axe=tuple(dv))
with pris(VB):
    secteur('Volet_bas', 37.8, 26.5, 212, 328, 1.8, 'laiton_mat')
SC = pivot('sourcil', hq(40, 0, 0), TE, axe=tuple(dv))
with pris(SC):
    secteur('Sourcil', 41, 38, 48, 132, 5., 'fer_noir', corde=31)
    for a in (60, 90, 120): vis(hq(43.7, -34.5*math.cos(rad(a)), 34.5*math.sin(rad(a))), dv, 1.6, 'laiton')
with pris(TE):
    for s in (1, -1):
        barre('Axe_paupiere', hq(20, 25*s, 11), hq(40, 25*s, 11), 2.2, 'acier', .2, 6)
        barre('Axe_paupiere_bas', hq(20, 19*s, -19), hq(38, 19*s, -19), 2.2, 'acier', .2, 6)
    barre('Axe_sourcil', hq(18, 0, 34), hq(42, 0, 34), 3., 'acier', .2, 8)

# ================================================================ CONDUITES A GENOUX
JC = V3((0, 116, -46)); JA = V3((0, 232, -46)); LK = 126.
def genou(a, c):
    d = c-a; m = (a+c)/2; h = math.sqrt(max(LK*LK-(d.length/2)**2, 0)); n = V3((d.y, -d.x, 0)).normalized()
    if n.x > 0: n = -n
    return m+n*h
JK = genou(JA, JC)
G1 = pivot('genou1', JA); G2 = pivot('genou2', JK, G1); G3 = pivot('rotule_chariot', JC, G2)
def joint(p, z0, z1):
    tour('Joint_tournant', arrondir([(0,z0), (11,z0), (11,z0+3), (9,z0+4), (9,z1-4), (12,z1-3), (12,z1), (0,z1)], .8), repere((p.x, p.y, 0), UZ), 'bronze', 16)
    couronne_vis(repere((p.x, p.y, z1), UZ), 9, 6, 1.2, 0)
    tour('Presse_etoupe_amiante', [(9.2,z1), (7,z1+2), (7,z1+5), (4,z1+6)], repere((p.x, p.y, 0), UZ), 'toile', 12)
def bras_tube(a, b, z, nom):
    a = V3((a.x, a.y, z)); b = V3((b.x, b.y, z)); d = (b-a).normalized()
    tuyau(nom, [a, b], 6.4, 'toile', lisse=False, n=12)
    for k in (.5,): q = a.lerp(b, k); tour('Frette_tube', [(6.6,-1.6), (7.6,-1.2), (7.6,1.2), (6.6,1.6)], repere(q, d), 'laiton_mat', 12)
    for q, s in ((a, 1), (b, -1)): bride(tuple(q+d*s*15), tuple(d), 5.6, n=6)
    barre(nom+'_raidisseur', a-UZ*11, b-UZ*11, 1.8, 'fer_noir', .3, 6)
    for k in (.16, .84): q = a.lerp(b, k); barre('Lien', q-UZ*11.5, q-UZ*4, 1.4, 'fer_noir', .2, 6)
with pris(G1): joint(JA, -62, -10); bras_tube(JA, JK, -28, 'Tube1')
with pris(G2): joint(JK, -96, -22); bras_tube(JK, JC, -76, 'Tube2')
with pris(G3):
    joint(JC, -96, -46)
with pris(CH):
    boite('Console_rotule', (0, 116, -48), (30, 16, 12), 'fonte', 2); barre('Jambe_rotule', (0, 116, -50), (0, 46, -57), 4.5, 'fer_noir', .5, 8)
vapeur((JK.x, JK.y, -16), (0, 0, 1), .2, .07, .6, rythme=.35, parent=G2)
vapeur((JK.x-5, JK.y, -98), (0, 0, -1), .2, .01, .4, 'goutte', rythme=.3, parent=G2)
vapeur((H0.x, 0, CS.z-20), (0, 0, -1), .08, .01, .3, 'goutte', rythme=.15, parent=CO)

# ================================================================ ancres
ancre('main', (CG.x, 0, CG.z), (0, 0, -1), haut=UY, parent=BL, cote='droite')
ancre('regard', tuple(hq(42, 0, 0)), tuple(dv), parent=TE)
ancre('poste', (CG.x-140, -120, CG.z-240), (1, .7, 0), metier='elingueur')
ancre('interaction', (CG.x, -70, CG.z), (0, -1, 0), action='commander_charge')
ancre('accroche', (-280, -92, 30), (0, -1, 0), sorte='affiche_rail')

# ================================================================ CYCLES
def lis(x): x = min(max(x, 0.), 1.); return x*x*x*(x*(x*6-15)+10)
def cle(t, K):
    """interpolation adoucie entre clés (t, valeur)"""
    if t <= K[0][0]: return K[0][1]
    for (a, va), (b, vb) in zip(K, K[1:]):
        if t <= b: return va+(vb-va)*lis((t-a)/(b-a))
    return K[-1][1]
W_LOAD = Matrix.Translation(CG)
def maj(): bpy.context.view_layer.update()
def pose_bras(x=0., az=0., th3=0., th4=0., dl=0., bal=0., bal2=0.):
    """x : chariot (cm). az, th3, th4 : degrés depuis le repos. dl : câble filé (cm). bal : pendule dans le plan du bras, bal2 : en travers"""
    placer(CH, dx=x); tourner(AZ, z=az); tourner(EP, y=-th3); tourner(CO, y=-th4)
    for e, gx, gz, s in RMOT: pass
    ang = x/14.; tourner(PIG, y=math.degrees(ang)); tourner(PIG2, y=-math.degrees(ang)*5); 
    tourner(PE1, y=th3*48/14); tourner(PE2, y=th4*40/14); tourner(PZ, z=-az*98/14); a_t = dl/19.; tourner(TB, y=math.degrees(a_t)); tourner(TP, y=-math.degrees(a_t)*5)
    # genoux
    a, c = JA, JC+V3((x, 0, 0)); k = genou(a, c)
    orienter(G1, JA, JK, a, k); orienter(G2, JK, JC, k, c); orienter(G3, JC, JC+UX, c, c+UX)
    # pendule : toujours d'aplomb au brin vertical du réa
    maj(); Rz = Matrix.Rotation(rad(az), 4, 'Z'); pc = CO.matrix_world@(_repos_inv(CO)@CS)
    org = pc+Rz@V3((-13.2, 0, 0))
    PD.matrix_world = Matrix.Translation(org)@Rz@Matrix.Rotation(rad(bal), 4, 'Y')@Matrix.Rotation(rad(bal2), 4, 'X'); maj()
    [placer(c_, dz=-dl*i/3) for i, c_ in enumerate(CBS)]; placer(BL, dz=-dl); maj()
def _repos_inv(p):
    from anim import _repos_monde
    return _repos_monde(p).inverted()
def machoires(o):
    for J, s in JAWS: tourner(J, z=s*38*o)
def charge_tenue(): maj(); return BL.matrix_world@_repos_inv(BL)@W_LOAD

def pose_repos(t):
    w = 2*math.pi*t
    pose_bras(x=0, th3=.7*math.sin(w), th4=-1.1*math.sin(w+.8), bal=1.6*math.sin(2*w), bal2=1.1*math.sin(w+1.), az=1.2*math.sin(w+2.2))
    machoires(0); LO.matrix_local = charge_tenue()
    tourner(AIG, z=cle(t, [(0, 0), (.55, 0), (.6, 14), (.64, -10), (.68, 6), (.73, 0), (1, 0)]))
    tourner(C1, y=cle(t, [(0, 0), (.2, 7), (.45, 7), (.7, -5), (1, 0)])); tourner(C2, y=cle(t, [(0, 0), (.2, -5), (.5, 3), (1, 0)]))
    tourner(TE, z=cle(t, [(0, 0), (.15, 0), (.28, 24), (.5, 24), (.62, -20), (.85, -20), (1, 0)]), y=4*math.sin(w))
    _volet(cle(t, [(.0, 0), (.4, 0), (.43, 1), (.46, 0), (.82, 0), (.85, 1), (.88, 0), (1, 0)]))
    _visage(cle(t, [(0, 0), (.15, 0), (.22, 4.5), (.5, 4.5), (.57, -4.5), (.85, -4.5), (1, 0)]), cle(t, [(0, 0), (.3, 2), (.6, -1.5), (1, 0)]), cle(t, [(0, 0), (.3, 4), (.7, -3), (1, 0)]))
    tourner(MRT, z=0)
def _glisse(p, v):
    Mr = Matrix([list(r) for r in p['repos']])
    p.matrix_local = Matrix.Translation(_repos_inv(p.parent).to_3x3()@v)@Mr
def _volet(b):
    """les paupières se rejoignent devant l'iris (0 ouvertes, 1 closes)"""
    _glisse(VO, -up*13.*b); _glisse(VB, up*12.5*b)
def _visage(gx=0., gz=0., sour=0.):
    """regard (cm sur le fond d'oeil) et penchant du sourcil (degrés)"""
    _glisse(PUP, -side*gx+up*gz); tourner(SC, z=sour)
maj()
# point de dépose, calculé une fois sur la cinématique elle-même
X_D, AZ_D, DL_D = 130., 20., 200.
def reset(): neutre(); maj()
pose_bras(x=X_D, az=AZ_D, dl=DL_D); DEPOSE = charge_tenue(); reset()

def pose_travail(t):
    x = cle(t, [(0, 0), (.09, X_D), (.42, X_D), (.55, -135), (.57, -135), (.66, X_D), (.91, X_D), (1, 0)])
    az = cle(t, [(0, 0), (.09, AZ_D), (.42, AZ_D), (.55, -24), (.57, -24), (.66, AZ_D), (.91, AZ_D), (1, 0)])
    dl = cle(t, [(.1, 0), (.24, DL_D), (.31, DL_D), (.41, 0), (.67, 0), (.76, DL_D), (.82, DL_D), (.91, 0)])
    th3 = cle(t, [(.42, 0), (.55, 7), (.57, 7), (.66, 0)]); th4 = cle(t, [(.42, 0), (.55, 14), (.57, 14), (.66, 0)])
    def onde_(t0, t1, amp, n): u_ = (t-t0)/(t1-t0); return amp*math.sin(2*math.pi*n*u_)*(1-u_) if 0 < u_ < 1 else 0.
    bal = onde_(0, .1, 5, 1.5)+onde_(.42, .66, 11, 3)+onde_(.91, 1, -4, 1.5); bal2 = onde_(.42, .66, 6, 2)
    pose_bras(x=x, az=az, th3=th3, th4=th4, dl=dl, bal=bal, bal2=bal2)
    machoires(cle(t, [(.255, 0), (.30, 1), (.34, 1), (.40, .15), (.66, .15), (.70, 1), (.765, 1), (.815, 0)]))
    LO.matrix_local = DEPOSE if .25 < t < .815 else charge_tenue()
    tourner(AIG, z=cle(t, [(.23, 0), (.27, 112), (.30, 98), (.33, 108), (.77, 108), (.84, -16), (.87, 8), (.9, 0)]))
    tourner(C1, y=cle(t, [(0, 0), (.1, -8), (.24, 16), (.33, 16), (.45, 0), (.7, 0), (.76, 16), (.86, 16), (1, 0)]))
    tourner(C2, y=cle(t, [(0, 0), (.24, 12), (.33, 12), (.45, 0), (.7, 0), (.76, 12), (.86, 12), (1, 0)]))
    tourner(TE, y=cle(t, [(0, 0), (.24, 16), (.33, 16), (.45, -6), (.7, -6), (.76, 16), (.86, 16), (1, 0)]), z=cle(t, [(0, 0), (.42, 0), (.48, -35), (.57, -35), (.63, 0)]))
    _visage(0, cle(t, [(0, 0), (.1, -5), (.34, -5), (.45, 0), (.7, 0), (.76, -5), (.88, -5), (1, 0)]), cle(t, [(0, 0), (.2, -9), (.34, -9), (.46, 7), (.6, 0), (.76, -9), (.86, -9), (1, 0)]))
    _volet(cle(t, [(.36, 0), (.375, 1), (.39, 0)])); tourner(MRT, z=cle(t, [(.0, 0), (.012, -9), (.024, 22), (.036, 0), (.415, 0), (.427, -9), (.439, 22), (.451, 0)]))

def pose_parle(t):
    w = 2*math.pi*t
    pose_bras(x=cle(t, [(0, 0), (.1, -28), (.2, 18), (.3, 0), (1, 0)]), th3=cle(t, [(0, 0), (.1, 5), (.17, -2), (.3, 0), (.38, 4), (.46, -1), (.52, 3), (.6, 0), (1, 0)]), bal=20*math.sin(w*3)*math.sin(math.pi*t), bal2=17*math.cos(w*3)*math.sin(math.pi*t))
    machoires(0); LO.matrix_local = charge_tenue()
    # un coup long, deux courts, comme sur le rail
    K = [(0, 0), (.06, -12), (.11, 23), (.17, 23), (.22, 0), (.36, -10), (.40, 23), (.44, 0), (.49, -10), (.53, 23), (.57, 0), (1, 0)]
    tourner(MRT, z=cle(t, K))
    tourner(AIG, z=18*math.sin(w*9)*cle(t, [(.55, 0), (.65, 1), (.85, 1), (.95, 0)]))
    tourner(C1, y=cle(t, [(0, 0), (.1, -22), (.3, -22), (.42, -6), (.6, -20), (1, 0)]))
    tourner(C2, y=0); tourner(TE, y=cle(t, [(0, 0), (.1, 14), (.18, -4), (.4, 12), (.47, -3), (.53, 12), (.6, -2), (1, 0)]), z=cle(t, [(.55, 0), (.68, 30), (.85, 30), (1, 0)]))
    _visage(cle(t, [(0, 0), (.55, 0), (.66, 5), (.76, -5), (.86, 4), (1, 0)]), 0, cle(t, [(0, 0), (.08, -16), (.3, -16), (.45, 14), (.6, 10), (.75, -6), (1, 0)]))
    _volet(max(cle(t, [(.7, 0), (.73, 1), (.76, 0), (.8, 1), (.83, 0)]), 0))

cycle('repos', 6., pose_repos)
cycle('travail', 18., pose_travail)
cycle('parle', 5., pose_parle)

exporter(dict(titre='Bras de poutre', espece='Bras de poutre', metier='décharge', matricule='III-2407', resume='chariot sur deux rails, flèche à caissons, treuil, palonnier à pinces et tête minuscule', fiche='docs/bestiaire/main-d-oeuvre/bras-de-poutre.md', rail_cm=600, course_cm=150, depose_sous_rail_cm=round(-(CG.z-DL_D-RP))), au_sol=False, tolerer=('Graduation', 'Aiguille', 'Texte', 'Filament', 'Ampoule'))
