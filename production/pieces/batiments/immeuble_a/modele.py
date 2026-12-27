"""Immeuble de logis d'ouvriers des Trois-Marteaux (immeuble_a), 17,2 x 19,8 x 21,6 m.
Parti : brique noircie, une faille d'escalier de fer entre deux corps inégaux.
Masses (de +X à -X, soit de la rue du Gel au mitoyen) : le pignon haut (halle, comble-séchoir, palan à charges), la faille en retrait
(escalier à deux volées par étage, réservoir d'eau sur le toit), le corps à coursives avec séchoir à linge de mailles sur le toit, l'aile
basse de cour à l'arrière.
Énergie : vapeur du Capillaire (corniche porte-conduites à 320) -> machine à volant derrière la vitrine du pignon -> arbre et courroie ->
noria de charbon sur le flanc. Chaleur perdue : échappement et cheminées. Eau : terrasses -> descentes. Entretien : concierge et locataires."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from archi import *; from machines import *; from export import exporter
import archi as ar
demarrer('immeuble_a', 'batiment')
PI = math.pi; R1 = Matrix.Rotation
rng = np.random.default_rng(417)
_n = [0]
def compte(nom):
    if not os.environ.get('COMPTE'): return
    dg = bpy.context.evaluated_depsgraph_get(); t = sum(sum(len(p.vertices)-2 for p in o.evaluated_get(dg).to_mesh().polygons) for o in bpy.context.scene.objects if o.type in ('MESH', 'CURVE', 'FONT') and o.get('col') != 2)
    print(f'{nom:18s} {t-_n[0]:6d} total {t}'); _n[0] = t

BR = ('brique', .62)         # brique sombre : suie d'un siècle
BR2 = ('brique', .35)        # reprises plus claires
NIV = [0., 360., 720., 1080., 1440.]

def mur_b(Mx, l, z0, z1, B=(), mat=BR, col=True, **k):
    mur(Mx, l, z1-z0, B, mat, 34, None, z=z0, arcs=k.pop('arcs', 'refractaire'), col=col, **k)

def croisee(Mx, b, petits=None, allumee=.35, ret=13, det=0, **k):
    if b['genre'] == 'rond': return oeil_de_boeuf(Mx, b, int(rng.integers(0, 99)), allumee)
    fenetre(Mx, b, petits or ((2, 4) if b['l'] < 80 else (3, 4)), 'fer_noir', ret, allumee, .22, int(rng.integers(0, 999)), det, **k)

def rideau_p4(Mx, b, ouv, graine=0, teinte='tole'):
    """rideau de lames d'atelier à la cote P4 : coulisses boulonnées, lames, tambour, manivelle de laiton"""
    lp, hp = 160., 320.; x, z = b['x'], b['z']; r = np.random.default_rng(graine+31); L = Lot('Rideau', Mx); zb = z+hp*ouv; w = lp/2+4
    for i in range(int((z+hp-zb)/16)+1):
        q = z+hp-i*16; q0 = max(zb, q-16)
        if q-q0 < 4: break
        m = 'peinture_rouge' if r.random() < .12 else 'tole_rouillee' if r.random() < .2 else teinte
        L.bande([(-13, q0), (-10.5, q0+1.5), (-10.5, q-6), (-13, q-1), (-13, q)], x-w, x+w, m, bouts=False, y=r.uniform(-1.2, 1) if q0 < z+140 else 0)
    L.boite(x-w, x+w, 5, 15, zb-4, zb+5, 'fer_noir'); L.boite(x-18, x+18, 2, 6, zb-3, zb+1, 'laiton')
    for s in (-1, 1):
        q = x+s*(lp/2+5); L.boite(q-6, q+6, 2, 18, z, z+hp+9, 'fer_noir', '-z'); L.couture((q, 2, z+18), (q, 2, z+hp-8), 46, 1.4, 'bronze', fin=True); L.boite(q-8, q+8, -2, 16, z, z+34, 'fonte', '-z')
    L.cyl((x-lp/2-9, 24, z+hp+3), (x+lp/2+9, 24, z+hp+3), 13, 'tole', 10)
    q = x+lp/2+2; L.cyl((q, 6, z+108), (q, -10, z+108), 2.2, 'acier', 8); L.tube([(q+11*math.cos(t), -10, z+108+11*math.sin(t)) for t in np.arange(10)*PI/5], 1.3, 'laiton', 5, True)
    L.barreau((q-11, -10, z+108), (q+11, -10, z+108), 1.8, 1.8, 'laiton', UY)
    if zb < z+170: L.col(x-lp/2, x+lp/2, 4, 16, zb, z+hp)
    L.fin(); D = Mx.to_3x3()@V3((0, -1, 0)); ancre('porte', Mx@V3((x, 0, z)), D, classe='P4', largeur=lp, hauteur=hp, vers='interieur', etat='ouverte' if ouv > .5 else 'fermee')
    ancre('interaction', Mx@V3((q, -12, z+108)), D, action='treuil_rideau')

def linge(a, b, graine, n=6, anime_=True, fleche=14.):
    """corde de fil d'acier et pièces de linge de mailles (chemisettes de cuve, sacs, couvertures) qui battent doucement"""
    a, b = V3(a), V3(b); r = np.random.default_rng(graine+5); d = b-a; u = V3((d.x, d.y, 0)).normalized(); nv = V3((-u.y, u.x, 0))
    pt = lambda t: a.lerp(b, t)-UZ*(fleche*4*t*(1-t))
    C = Lot('Corde'); C.tube([pt(t) for t in np.linspace(0, 1, 9)], .8, 'acier', 4); C.fin()
    t = .06
    for i in range(n):
        w = r.uniform(34, 70)/d.length; h = r.uniform(42, 92); t1 = min(t+w, .96)
        if t1-t < .03: break
        G = Lot('Linge'); m = 'mailles' if r.random() < .72 else 'laine_laitier' if r.random() < .5 else 'toile'
        V = []; F = []; k = 5
        for j in range(k+1):
            q = pt(t+(t1-t)*j/k); o = nv*(4*math.sin(j*2.3+i))
            V += [tuple(q), tuple(q+o*.6-UZ*(h*.45)), tuple(q+o+UZ*(-h+r.uniform(-8, 6)))]
        for j in range(k):
            for s in (0, 1): f = (j*3+s, (j+1)*3+s, (j+1)*3+s+1, j*3+s+1); F += [f, f[::-1]]
        G.add(m, V, F)
        for s in (t+.008, t1-.008): q = pt(s); G.boite(q.x-2, q.x+2, q.y-2, q.y+2, q.z-7, q.z+4, 'laiton')
        O = G.fin()
        if anime_ and i % 2 == 0: anime(O, Matrix(), pt((t+t1)/2), u, 'bat', .13+r.uniform(0, .08), .045, r.uniform(0, 1), nom='linge')
        t = t1+r.uniform(.03, .1)

def poteau_f(x, y, z0, z1, r=7.5):
    """colonne de fonte d'un seul jet par étage, bague et platine à chaque plancher"""
    L = Lot('Colonnette'); q = z0
    while q < z1-20:
        h = min(360, z1-q); L.rev([(r*1.7, 0), (r*1.7, 7), (r, 16), (r*.9, h-30), (r*1.35, h-18), (r*1.6, h)], (x, y, q), UZ, 'fonte', 9, False); L.rev([(r*1.25, h*.42), (r*1.25, h*.42+8)], (x, y, q), UZ, 'fer_noir', 9, False)
        L.boite(x-r*2, x+r*2, y-r*2, y+r*2, q, q+3, 'fer_noir', '-z' if q == 0 else ''); q += h
    L.col(x-r, x+r, y-r, y+r, z0, z1); L.fin()

sol = Lot('Trottoir'); sol.boite(-860, 925, -100, 0, -8, .2, 'pave', '-z', col=True); sol.boite(-860, -220, 0, 122, -8, .2, 'pave', '-z', col=True); sol.boite(-220, 262, 0, 332, -8, .3, 'plaque_sol', '-z', col=True); sol.fin()

# ====================================================== 1. CORPS À COURSIVES (x -860..-220, façade y=120)
CA = pan((-540, 120, 0)); cx = lambda x: x+540
at1 = baie_porte(cx(-520), 'P4'); at2 = baie_porte(cx(-322), 'P4')
oc = baie(cx(-742), 280, 52, 52, 'rond')
Bc = [at1, at2, oc]
niv_c = {1: [('P', -765, 'peinture_verte'), ('F', -650, 100, 190), ('F', -520, 70, 180), ('P', -395, 'peinture_bleue'), ('F', -282, 68, 190)],
         2: [('F', -745, 116, 196), ('P', -600, 'peinture_rouge'), ('F', -470, 100, 190), ('F', -360, 56, 150), ('P', -276, 'fer_blanc')],
         3: [('F', -775, 62, 170), ('F', -680, 62, 170), ('P', -560, 'tole'), ('F', -410, 138, 200), ('P', -278, 'peinture_verte')]}
portes_c, fen_c = [], []
for k, spec in niv_c.items():
    for s in spec:
        if s[0] == 'P':
            b = baie_porte(cx(s[1]), 'P3', z=NIV[k]+1); b.update(x=cx(s[1])); portes_c.append((b, s[2], k))
        else: b = baie(cx(s[1]), NIV[k]+(78 if s[3] < 195 else 70), s[2], s[3], 'arc' if rng.random() < .65 else 'cintre'); fen_c.append((b, k))
        Bc.append(b)
# trois époques : rez de pierre, brique, surélévation rapportée en tôle rivetée
mur_b(CA, 640, 0, 360, [b for b in Bc if b['z'] < 360], 'pierre', chants='g')
mur_b(CA, 640, 360, 1080, [b for b in Bc if 360 <= b['z'] < 1080], chants='g')
mur_tole(CA, 640, 360, [b for b in Bc if b['z'] >= 1080], z=1080, mat='tole', usure=.4, graine=5, detail=0, chants='hg')
for b, k in fen_c: croisee(CA, b, allumee=.45)
for i, (b, m, k) in enumerate(portes_c):
    porte(CA, b, 'fermee', m, matricule='4-%d' % (2210+i*7), graine=i*5+1, detail=0, allumee=.3)
oeil_de_boeuf(CA, oc, 3, .9)
rideau_p4(CA, at1, .74, 1)
rideau_p4(CA, at2, .30, 7, 'fer_blanc')
loge(CA, cx(-322), 0, 160, 300, prof=170, y=36, mat='brique_vernissee', puissance=32)
rayonnage(dec(CA, y=196), cx(-322)+22, l=100, h=220, n=3, prof=32, graine=21)
L = Lot('Ballots', CA)
for i, (u, q, w, h) in enumerate(((-48, 120, 46, 40), (-52, 172, 40, 34), (4, 130, 50, 44), (-40, 118, 30, 26))): L.boite(cx(-322)+u-w/2, cx(-322)+u+w/2, q, q+44, 0 if i != 1 else 40, h if i != 1 else 74, 'mailles' if i % 2 == 0 else 'toile', '-z' if i != 1 else '')
L.fin()
for x in (cx(-520), cx(-322)):
    L = Lot('Seuil', CA); L.boite(x-80, x+80, -4, 34, -1, 2.2, 'fonte', '-z'); L.rivets([(x+u, 2, 2.3) for u in range(-70, 71, 20)], UZ, 1.4, 'acier', True); L.fin()
soubassement(CA, 640, 36, 5, 'pierre', [at1, at2], onglets='g')
for z in (NIV[1], NIV[2], NIV[3]): coursive(CA, 640, z, sail=120, bouts='g', pas=213, gc='tube')
corniche(CA, 640, 1392, 26, 48, 'brique', pas=90)
for x in (-852, -632, -428, -229): poteau_f(x, 9, 0, 1066 if x != -428 else 360)
compte('corps C')
# atelier ouvert : rapiéceur de linge de mailles
xa = cx(-520)
loge(CA, xa, 0, 236, 318, prof=300, y=36, mat='brique_vernissee', puissance=55)
for s in (-1, 1): boite_col((-520+s*122, 120+185, 160), (8, 300, 320))
comptoir(dec(CA, y=238), xa-30, l=140, h=88, prof=55, dessus='zinc', mat='fonte', graine=4)
rayonnage(dec(CA, y=318), xa+48, l=110, h=230, n=4, prof=34, graine=9)
L = Lot('Ouvrage', CA)
L.boite(xa-92, xa-40, 215, 250, 89, 93, 'mailles'); L.boite(xa-84, xa-55, 232, 262, 93, 99, 'mailles'); L.cyl((xa-18, 225, 89), (xa-18, 225, 108), 3, 'laiton', 8); L.cyl((xa-32, 225, 108), (xa-4, 225, 108), 2.6, 'acier', 8)
L.cyl((xa+10, 232, 89), (xa+10, 232, 112), 1.4, 'acier', 6); L.tube([(xa+10+13*math.cos(t), 232, 120+13*math.sin(t)) for t in np.arange(12)*PI/6], 2.4, 'bronze', 6, True)
for i, q in enumerate((-100, -76, -52)): L.cyl((xa+q, 333, 215), (xa+q, 333, 214-35-i*8), 1.1, 'acier', 5); L.boite(xa+q-9, xa+q+9, 330, 336, 150-i*8, 182-i*8, 'mailles')
L.boite(xa-110, xa-18, 334, 336, 214, 220, 'fer_noir'); L.fin()
ancre('poste', CA@V3((xa-30, 292, 0)), CA.to_3x3()@V3((0, -1, 0)), metier='rapieceur')
ancre('interaction', CA@V3((xa-30, 205, 95)), CA.to_3x3()@V3((0, -1, 0)), action='etabli')
compte('atelier')
# mur aveugle derrière le poste commun : compteurs, avis, descente
for i, x in enumerate((-782, -718)): compteur(CA, cx(x), 292+0*i, .35+.2*i, graine=i+3)
affiche(CA, cx(-640), 168, 'aff_cle', 34)
affiche(CA, cx(-640), 232, 'numero_3', 24)
descente(CA, cx(-850), 0, 1380, mat='zinc', graine=3)
rapiecage(CA, cx(-600), 1180, 66, 52, 'brique', 4); rapiecage(CA, cx(-720), 596, 58, 44, 'tole_rouillee', 9); rapiecage(CA, cx(-460), 930, 48, 60, 'zinc', 2)
for k in (1, 2, 3):
    L = Lot('Palier_coursive', CA); g = np.random.default_rng(k*13)
    for _ in range(3):
        x = g.uniform(-300, 280); w = g.uniform(14, 30)
        L.rev([(w*.45, 0), (w*.5, 4), (w*.42, w*1.1), (w*.45, w*1.15)], (x, g.uniform(-30, -16), NIV[k]-.6), UZ, str(g.choice(['tole', 'tole_rouillee', 'fonte', 'cuivre'])), 9, False)
    L.fin()
for x, z in ((-728, 1080+228), (-330, 360+232)): applique(CA, cx(x), z, 'abat', 45, 6, sail=22, groupe='logis')
linge((-846, 6, 832), (-640, 6, 832), 2, 3); linge((-420, 4, 1190), (-240, 4, 1190), 3, 3, False, 6)
linge((-630, 4, 470), (-440, 4, 468), 8, 3, False, 4)
compte('coursives')

# flanc dans la faille et mitoyen
TF = pan((-220, 225, 0), (1, 0, 0))
b = [baie(0, NIV[k]+90, 54, 180, 'arc') for k in (1, 2, 3)]
mur_b(TF, 210, 0, 1440, b, chants=''); [croisee(TF, q) for q in b]
MG = pan((-860, 710, 0), (-1, 0, 0))
mur_b(MG, 1180, 0, 1440, [], chants='')
for x in (-400, 0, 400): pilastre(MG, x, 0, 1440, 56, 10, BR, 'pierre', base=True, chapiteau=False, table=False)
for x, z in ((-180, 500), (210, 960), (-250, 1180)): rapiecage(MG, x, z, 90, 70, 'tole', x)
compte('flancs C')

# ====================================================== 2. FAILLE : escalier de fer et façade en retrait (x -220..260, y=330)
FA = pan((20, 330, 0)); fx = lambda x: x-20
pe = baie_porte(fx(-166), 'P3', z=0.)
Bf = [pe]; fen_f = []
for k in (0, 1, 2, 3):
    for x, w, h, g in (((-30, 46, 120, 'arc'), (128, 80, 170, 'cintre')) if k == 0 else ((-166, 48, 160, 'cintre'), (0, 96, 180, 'arc'), (156, 60, 60, 'rond'))):
        if k == 0 and x == -166: continue
        b = baie(fx(x), NIV[k]+(100 if g != 'rond' else 190), w, h, g) if not (k and x == -166) else baie(fx(x), NIV[k]+100, w, h, g)
        Bf.append(b); fen_f.append(b)
mur_b(FA, 480, 0, 1440, Bf, chants='')
for b in fen_f: croisee(FA, b, allumee=.55)
porte(FA, pe, 'ouverte', 'peinture_rouge', matricule='4-117', graine=8, detail=0, fond=False)
loge(FA, fx(-166), 0, 128, 262, prof=190, y=34, mat='brique_vernissee', puissance=30)
compteur(dec(FA, y=221), fx(-190), 138, .6, graine=31)
ES = Matrix.Translation((-120, 260, 0))@R1(-PI/2, 4, 'Z')
escalier_u(ES, niveaux=4, hn=360, larg=90, jour=20, palier=100, marche_g=28, gc='tube', portiques=False)
compte('escalier')
for x in (-212, 253): poteau_f(x, 100, 0, 1440, 6.5); poteau_f(x, 314, 0, 1440, 6.5)
for k in (1, 2, 3, 4):
    a, b = (-212, 100, NIV[k]-14), (253, 100, NIV[k]-14); poutre_i(a, b, 14, 9, 'fer_noir')
for k in (1, 2, 3, 4): ancre('chemin', (-170, 200, NIV[k]), (0, 0, 1), UY, id='pal%d' % k, liens='pal%d' % (k-1) if k > 1 else 'pied', charge=400)
ancre('chemin', (-170, 200, 0), (0, 0, 1), UY, id='pied', liens='pal1', charge=600)
# montants : Capillaire, câble, gaz sur le mur de la faille
for x, r, m in ((60, 8, 'toile'), (84, 4, 'cuivre'), (200, 3, 'fonte')):
    conduite([V3((x, 314, 30)), V3((x, 314, 1400)), V3((x, 318, 1420)), V3((x, 350, 1430))], r, m, coude=12)
    for z in (240, 600, 960, 1320): collier((x, 314, z), UZ, r, 'laiton' if z == 240 else 'fer_noir')
volant((84, 304, 118), (0, -1, 0), 11, 'peinture_rouge')
boite_livrets(FA, fx(-92), 124, graine=2)
affiche(FA, fx(-60), 222, 'cons_je_monte', 44)
affiche(FA, fx(30), 130, 'graf_compte', 78, cadre=None)
lanterne((-60, 180, 330), 16, 70, 7, groupe='logis'); lanterne((-170, 200, 1077), 44, 60, 6, groupe='logis')
linge((-214, 100, 1008), (256, 100, 1016), 11, 6); linge((-214, 100, 1372), (256, 100, 1360), 12, 6)
compte('faille')

# ====================================================== 3. PIGNON HAUT (x 260..860, façade y=0)
PF = pan((560, 0, 0)); px = lambda x: x-560
vm = baie(px(520), 34, 400, 262, 'arc', 52, verre='verre')
f1 = baie(px(706), 430, 114, 200, 'arc'); f2 = baie(px(706), 790, 114, 200, 'cintre'); f3 = baie(px(740), 1150, 66, 180, 'arc')
f4 = [baie(px(430), 1180, 90, 170, 'arc'), baie(px(555), 1180, 90, 170, 'arc')]
g4 = [baie(px(392), 1540, 70, 190, 'cintre'), baie(px(560), 1528, 130, 222, 'cintre'), baie(px(728), 1540, 70, 190, 'cintre')]
mur_b(PF, 600, 0, 360, [vm], 'pierre', chants='')
mur_b(PF, 600, 360, 1440, [f1, f2, f3, *f4], chants='h')
fenetre(PF, vm, (6, 3), 'fer_noir', 12, 0, 0, 11, 1, fond=False, forts=2)
for b in (f1, f2): croisee(PF, b, det=1, allumee=.6)
croisee(PF, f3)
bow_fonte(PF, px(420), 462, 210, 300, 72, 2, graine=2, allumee=.65)
encorbellement(PF, px(495), 1108, l=300, h=290, sail=66, baies='FF', style='cendre', mat='tole', graine=6, allumee=.6, detail=0)
mur_b(PF, 600, 1440, 1800, g4, chants='h')
for b in g4: croisee(PF, b, allumee=.55)
bandeau(PF, 600, 1432, 'pierre', 'larmier', ())
bandeau(PF, 600, 1788, 'pierre', 'dents', ())
soubassement(PF, 600, 34, 6, 'pierre', [vm], onglets='d')
for x in (266, 854): pilastre(PF, px(x + (16 if x < 500 else -16)), 0, 1430, 40, 10, BR2, 'pierre', table=False)
palan(PF, px(560), 1776, sail=100, charge=300)
compte('pignon façade')
loge(PF, px(520), 0, 440, 300, prof=250, y=34, mat='brique_vernissee', puissance=110)
M = machine_a_volant(PF, px(427), 0, r=106, y=120, tours=.55, cote=1, detail=0)
ad, ec = M['admission'], M['echappement']
conduite([ad, V3((ad.x, ad.y, 300)), V3((ad.x, 24, 318)), V3((ad.x, -14, 320))], 8, 'toile', coude=14)     # la vapeur descend de la corniche au tiroir
conduite([ec, V3((ec.x, ec.y, 344)), V3((884, ec.y, 344)), V3((884, 500, 344)), V3((890, 500, 320))], 9, 'fer_noir', coude=22)   # et repart vers la colonne du flanc
for y in (260, 400): collier((884, y, 344), UY, 9, 'laiton')
L = Lot('Suspente_echappement')
for y in (260, 400): L.boite(858, 884, y-3, y+3, 330, 335, 'fer_noir'); L.barreau((884, y, 332), (860, y, 298), 4, 4, 'fer_noir', UY)
L.fin()
compte('machine')
arbre_transmission(PF, -292, 292, 388, sail=34, tours=.8, poulies=[(px(330), 22)], courroies=[(px(808), 24, 150, 17)], pas=300, r=3, detail=0)
flanc_P = pan((260, 165, 0), (-1, 0, 0))
b = [baie(0, NIV[k]+90, 70, 180, 'arc') for k in (1, 2, 3)]+[baie(-20, 80, 56, 150, 'arc')]
mur_b(flanc_P, 330, 0, 1440, b, chants=''); [croisee(flanc_P, q) for q in b]
H = halle(pan((560, 0, 0)), 0, 600, 1300, 360, fleche=330, z=1440, murs='gda', vitre=True, debord=52, style='cendre', lanterneau=True, allumee=.6, graine=5, detail=0)
compte('halle')

# flanc sur la rue du Gel (x=860)
DR = pan((860, 650, 0), (1, 0, 0))
Bd, fd = [], []
for k in range(4):
    for x, w, h, g in ((-505, 92, 180, 'arc'), (-265, 70, 170, 'cintre'), (265, 118, 196, 'arc'), (500, 72, 160, 'arc')):
        if k == 0 and x in (-505, 500): continue
        if k == 2 and x == 500: g, w, h = 'rond', 72, 72
        b = baie(x, NIV[k]+(92 if g != 'rond' else 150), w, h, g); Bd.append(b); fd.append(b)
pl = baie_porte(495, 'P3', z=0.); Bd.append(pl)
mur_b(DR, 1300, 0, 360, [b for b in Bd if b['z'] < 360], 'pierre', chants='', detail=0)
mur_b(DR, 1300, 360, 1440, [b for b in Bd if b['z'] >= 360], chants='', detail=0)
for b in fd: croisee(DR, b, (2, 3))
porte(DR, pl, 'fermee', 'peinture_noire', matricule='4-118', graine=2, detail=0)
soubassement(DR, 1300, 34, 6, 'pierre', [pl], onglets='gd')
for z in (NIV[2], ): bandeau(DR, 1300, z-6, 'refractaire', 'dents', Bd, 'gd')
corniche(DR, 1300, 1392, 26, 48, 'brique', 'g', pas=100)
for x in (-632, -385, 138, 630): pilastre(DR, x, 40, 1390, 36, 9, BR2, 'pierre', table=False)
encorbellement(DR, 385, 726, l=330, h=300, sail=58, baies='FO', style='cendre', mat='tole', graine=9, allumee=.7, detail=0)
linge((868, 180, 1000), (868, 520, 1004), 40, 4, False, 8)
L = Lot('Potences_linge', DR)
for x in (-470, -130): L.boite(x-2.5, x+2.5, -12, 1, 998, 1008, 'fer_noir'); L.barreau((x, -8, 1003), (x, 0, 960), 3, 3, 'fer_noir', UX)
L.fin()
noria(DR, -30, 0, 1440, sail=50, pas=110, coups=.12, l=72)
echappement(DR, -150, 0, 1830, r=14, sail=30, rythme=.09, detail=0, graine=4)
banc_veine(DR, -430, 170)
compteur(DR, 100, 152, .55, graine=6)
for x, z, w, h, m in ((120, 70, 70, 80, 'brique'), (-540, 560, 60, 50, 'tole_rouillee'), (330, 1000, 52, 64, 'zinc'), (-130, 1230, 80, 46, 'tole')): rapiecage(DR, x, z, w, h, m, int(abs(x)))
L = Lot('Gaine_cables', DR)
for x, r, m in ((200, 3.4, 'fonte'), (214, 2.2, 'cuivre')):
    L.tube([(x, 1, 40), (x, -7, 55), (x, -7, 720), (x, -7, 1360), (x, 1, 1375)], r, m, 7)
    for z in (130, 300, 540, 900, 1200): L.boite(x-r-2, x+r+2, -8, 1, z-2, z+2, 'fer_noir')
L.fin()
volant((880-20+14, 650+214, 150), (1, 0, 0), 12, 'peinture_rouge')
L = Lot('Bouche_vanne', DR); L.cyl((214, -7, 150), (214, -15, 150), 5, 'fonte', 8); L.fin()
affiche(DR, -370, 236, 'rec_alcove_libre', 58)
applique(DR, 380, 268, 'gaz', 70, 8)
compte('flanc Gel')

# dos des trois corps (y=1300), au-dessus de l'aile
for (cxx, l, xs) in ((-540, 640, (-190, 30, 210)), (20, 480, (-120, 100)), (560, 600, (-160, 140))):
    A = pan((cxx, 1300, 0), (0, 1, 0))
    b = [baie(x, NIV[k]+90, 76, 180, 'arc') for k in (2, 3) for x in xs]
    mur_b(A, l, 720, 1440, b, chants='', col=False, detail=0); [croisee(A, q, (2, 3)) for q in b]
gaine_saillie(pan((-540, 1300, 0), (0, 1, 0)), 95, 725, 1600, l=96, sail=70, detail=0, graine=11)
affiche(pan((20, 1300, 0), (0, 1, 0)), 0, 860, 'rec_grosse_cle', 130)
echelle(pan((-300, 1300, 0), (0, 1, 0)), 0, 725, 1545)
descente(pan((260, 1300, 0), (0, 1, 0)), 0, 725, 1430, mat='zinc', dauphin=False, graine=9)
compte('dos haut')

# ====================================================== 4. AILE DE COUR (y 1300..1980, hauteur 720)
AR = pan((0, 1980, 0), (0, 1, 0)); ax = lambda x: -x
Ba, fa = [], []
for k in (0, 1):
    for x, w, h in ((-750, 110, 180), (-560, 70, 170), (-330, 120, 190), (-90, 70, 150), (150, 110, 180), (600, 70, 160), (750, 100, 180)):
        if k == 1 and x == 600: continue
        g = 'rond' if (k == 1 and x == -90) else 'arc'
        b = baie(ax(x), NIV[k]+(110 if k == 0 else 80), w, h if g != 'rond' else w, g); Ba.append(b); fa.append(b)
pa = baie_porte(ax(420), 'P3', z=0.); Ba.append(pa)
mur_b(AR, 1720, 0, 360, [b for b in Ba if b['z'] < 360], 'pierre', chants='', detail=0)
mur_b(AR, 1720, 360, 720, [b for b in Ba if b['z'] >= 360], chants='h', detail=0)
for b in fa: croisee(AR, b, (2, 2))
encorbellement(pan((560, 1300, 0), (0, 1, 0)), 0, 790, l=330, h=290, sail=72, baies='FF', style='cendre', mat='tole', graine=14, allumee=.7, detail=0)
L = Lot('Colonnes_air', AR)
# gaine plate d'air vicié (ne dépasse pas l'emprise) : elle monte du rez au-dessus de l'acrotère
L.boite(ax(-650)-38, ax(-650)+38, -22, 1, 40, 880, 'tole', '+y')
for z in range(60, 881, 164): L.boite(ax(-650)-43, ax(-650)+43, -27, 1, z-4, z+4, 'fer_noir')
for z in range(110, 190, 16): L.boite(ax(-650)-28, ax(-650)+28, -25, -21, z, z+6, 'tole_rouillee')
L.boite(ax(-650)-46, ax(-650)+46, -28, 4, 884, 896, 'zinc')
for x, q, m in ((0, 10, 'cuivre'), (38, 13, 'toile')):
    L.tube([(ax(x), -16, 2), (ax(x), -16, 610), (ax(x), 2, 640)], q, m, 8, bouts=True)
    for z in (60, 330, 560): L.boite(ax(x)-q-3, ax(x)+q+3, -17, 1, z-3, z+3, 'fer_noir')
L.tube([(ax(0), -16, 180), (ax(38), -16, 180)], 6, 'fonte', 8, bouts=True); L.col(ax(38)-16, ax(0)+14, -30, 0, 0, 220); L.fin()
porte(AR, pa, 'fermee', 'peinture_verte', matricule='4-119', graine=12, detail=0)
soubassement(AR, 1720, 34, 4, 'pierre', [pa], onglets='gd')
bandeau(AR, 1720, 372, 'refractaire', 'dents', Ba, 'gd')
corniche(AR, 1720, 672, 24, 48, 'brique', 'gd', pas=110)
for x in (-852, -456, 278, 852): pilastre(AR, ax(x), 36, 670, 34, 8, BR2, 'pierre', table=False)
applique(AR, ax(420)-102, 262, 'col', 60, 7, sail=14)
affiche(AR, ax(560), 150, 'aff_nuit', 40)
L = Lot('Conduite_cour', AR)
L.tube([(ax(-590), -10, 320), (ax(852), -10, 320)], 9, 'toile', 8); L.tube([(ax(-590), -8, 342), (ax(852), -8, 342)], 3.5, 'cuivre', 6)
for x in range(-560, 841, 200): L.boite(ax(x)-3, ax(x)+3, -18, 1, 306, 311, 'fer_noir'); L.boite(ax(x)-3, ax(x)+3, -3, 1, 306, 348, 'fer_noir')
L.fin()
for x, z0 in ((-800, 0), (520, 0)): descente(AR, ax(x), z0, 660, mat='zinc', graine=int(abs(x)))
L = Lot('Montee_dos', AR)
for x, m, r in ((-470, 'toile', 7), (-440, 'cuivre', 3.5), (690, 'fonte', 4)):
    L.tube([(ax(x), 2, 320), (ax(x), -10, 340), (ax(x), -10, 760), (ax(x), 4, 790)], r, m, 7)
    for z in (420, 600): L.boite(ax(x)-r-2, ax(x)+r+2, -11, 1, z-2, z+2, 'fer_noir')
L.fin()
for x, z, w, h, m in ((-640, 470, 80, 60, 'tole'), (260, 90, 64, 90, 'brique'), (700, 540, 56, 48, 'zinc'), (-200, 90, 90, 56, 'tole_rouillee')): rapiecage(AR, ax(x), z, w, h, m, int(abs(x)))
RD = pan((860, 1640, 0), (1, 0, 0))
b = [baie(x, NIV[k]+100, 80, 180, 'arc') for k in (0, 1) for x in (-170, 150)]
mur_b(RD, 680, 0, 720, b, chants='', detail=0); [croisee(RD, q, (2, 3)) for q in b]
L = Lot('Colonnes_cour', RD)
for x, m, q in ((-24, 'cuivre', 11), (24, 'toile', 13)):
    L.tube([(x, -16, 2), (x, -16, 640), (x, 2, 660)], q, m, 8, bouts=True)
    for z in (60, 330, 600): L.boite(x-q-3, x+q+3, -17, 1, z-3, z+3, 'fer_noir')
L.tube([(-24, -16, 190), (24, -16, 190)], 6, 'fonte', 8, bouts=True); L.col(-38, 38, -30, 0, 0, 220); L.fin()
compteur(RD, 262, 140, .3, graine=41); 
affiche(RD, 272, 232, 'rec_plein_feu', 110, cadre=None)
corniche(RD, 680, 672, 24, 48, 'brique', 'g', pas=110)
RG = pan((-860, 1640, 0), (-1, 0, 0)); mur_b(RG, 680, 0, 720, [], chants='')
pilastre(RG, 0, 0, 720, 60, 10, BR, 'pierre', chapiteau=False, table=False)
compte('aile')

# ====================================================== 5. TOITS
terrasse(-860, -220, 120, 1300, 1440, 56, mur_mat=BR, sauf='d av')
terrasse(-220, 260, 330, 1300, 1440, 56, mur_mat=BR, sauf='g d av')
terrasse(-860, 860, 1300, 1980, 720, 60, mur_mat=BR, sauf='av')
garde_corps([V3((-850, 132, 1440)), V3((-228, 132, 1440)), V3((-228, 320, 1440))], genre='croix', pas=208)
garde_corps([V3((-120, 340, 1440)), V3((252, 340, 1440))], genre='tube')
# séchoir : portiques de fer et appentis de zinc, ouvert aux quatre vents
L = Lot('Sechoir')
XS = (-836, -560, -268); YS = (260, 720)
for x in XS:
    for y, h in zip(YS, (330, 420)):
        L.boite(x-6, x+6, y-6, y+6, 1440, 1440+h, 'fer_noir', '-z'); L.boite(x-13, x+13, y-13, y+13, 1440, 1446, 'fonte', '-z'); L.col(x-6, x+6, y-6, y+6, 1440, 1440+h)
    L.barreau((x, YS[0], 1762), (x, YS[1], 1852), 8, 12, 'fer_noir'); L.barreau((x, YS[0], 1640), (x, YS[0]+110, 1770), 5, 5, 'fer_noir', UX); L.barreau((x, YS[1], 1730), (x, YS[1]-110, 1836), 5, 5, 'fer_noir', UX)
for y, z in ((YS[0], 1766), (YS[1], 1856)): L.boite(-848, -256, y-4, y+4, z-8, z+6, 'fer_noir')
for x in (-836, -268): L.barreau((x, 260, 1668), (x, 720, 1668), 6, 8, 'fer_noir'); L.barreau((x, 260, 1692), (x, 720, 1692), 4, 4, 'fer_noir')
L.barreau((-836, 720, 1445), (-560, 720, 1850), 3, 3, 'acier', UY); L.barreau((-560, 720, 1445), (-836, 720, 1850), 3, 3, 'acier', UY)
L.fin()
# berceau : arcs de fonte, feuilles de zinc boulonnées (des manquantes), tympan en roue sur la rue
XC, ZS, RX, RZ = -552, 1762, 306, 232
A_ = np.linspace(0, PI, 11)
def P_(t, y, e=0.): return V3((XC-(RX+e)*math.cos(t), y, ZS+(RZ+e)*math.sin(t)))
L = Lot('Berceau'); g = np.random.default_rng(91)
for y in (252, 408, 564, 720): L.tube([P_(t, y) for t in A_], 5.5, 'fer_noir', 5, bouts=True)
for k, (a, b) in enumerate(zip((236, 408, 564), (408, 564, 734))):
    for i, (t, u) in enumerate(zip(A_, A_[1:])):
        if (k, i) in ((0, 3), (1, 7), (2, 2), (1, 1)): continue
        m = 'tole_rouillee' if g.random() < .18 else 'peinture_verte' if g.random() < .08 else 'zinc'; q = [P_(t, a, 6), P_(u, a, 6), P_(u, b, 6), P_(t, b, 6)]
        L.add(m, q, [(0, 1, 2, 3), (3, 2, 1, 0)]); L.barreau(P_(t, a, 8), P_(t, b, 8), 4, 3, 'fer_noir', bouts=False)
for y in (252, 720):
    for t in A_[1:-1]: L.barreau((XC, y, ZS), P_(t, y, -2), 4, 4, 'fer_noir', UY, False)
    L.tube([(XC-78*math.cos(t), y, ZS+78*math.sin(t)) for t in A_], 4, 'laiton_mat', 5, bouts=True)
L.boite(XC-RX-14, XC+RX+14, 244, 258, ZS-10, ZS+6, 'fer_noir')
for t in A_: L.boulon(P_(t, 246, 0), -UY, 4, 'laiton')
L.cyl(P_(PI/2, 300, 0), P_(PI/2, 300, 70), 16, 'tole', 10); L.rev([(30, 0), (8, 22), (2, 30)], P_(PI/2, 300, 70), UZ, 'cuivre', 10)
L.cyl(P_(PI/2, 610, 0), P_(PI/2, 610, 48), 12, 'tole', 10); L.rev([(23, 0), (6, 17), (2, 22)], P_(PI/2, 610, 48), UZ, 'cuivre', 10)
L.fin(); vapeur(P_(PI/2, 300, 100), (0, 0, 1), 1.2, .35, 1.0, 'vapeur', .25)
haute_cheminee((-612, 1770, 720), h=1440, r0=66, r1=42, socle=120, n=12, detail=0, echelle_=False, graine=5)
for i, y in enumerate((330, 450, 580, 690)): linge((-834, y, 1668), (-270, y, 1668), 20+i, 7, i in (0, 2), 18)
compte('séchoir')
citerne((20, 700, 1438), r=138, h=190, pieds=215, mat='cuivre', graine=4)
conduite([V3((84, 345, 1430)), V3((84, 480, 1470)), V3((40, 610, 1600)), V3((30, 660, 1660))], 4.5, 'cuivre', coude=20)
bouquet_cheminees((-690, 1080, 1438), (520, 420, 640, 360), 22, graine=7, fumee=2)
souche((-340, 1140, 1440), 130, 62, 190, 3, ('brique', .5), graine=2, fumee=1, detail=0)
ventilateur((180, 1150, 1438), 34, 110, d=(.6, -1, 0))
for i, (x, y) in enumerate(((330, 1800),)): souche((x, y, 720), 140, 58, 230, 3, ('brique', .5), graine=i+4, fumee=1-i, detail=0)
reservoir((640, 1660, 720), 230, 62, 60, 90, graine=5, detail=0)
ventilateur((-130, 1620, 720), 30, 80, d=(0, 1, 0), tours=.9)
for x in (-430, -180):
    poteau_f(x, 1420, 720, 940, 4.5); poteau_f(x+0, 1880, 720, 940, 4.5)
linge((-430, 1420, 935), (-430, 1880, 935), 30, 6, False); linge((-180, 1420, 935), (-180, 1880, 935), 31, 6, False)
depot(-820, -620, 900, 1010, 1441, 7, 'cendre', 3); depot(560, 800, 1330, 1420, 721, 8, 'cendre', 5); depot(-200, 0, 1000, 1180, 1441, 6, 'cendre', 9)
# girouette sur le faîte du pignon et trompe de fumée
L = Lot('Girouette'); L.cyl((560, 20, 2105), (560, 20, 2158), 2.2, 'fer_noir', 6); L.boite(520, 596, 18, 22, 2140, 2143, 'laiton'); L.prisme([(520, 0), (486, 14), (486, -14)], 2, 'laiton', Matrix.Translation((0, 21, 2141))@R1(PI/2, 4, 'X'), True); L.rev([(5, 0), (6, 5), (2, 9)], (560, 20, 2158), UZ, 'laiton', 8); L.fin()
compte('toits')

# ====================================================== 6. CORNICHE PORTE-CONDUITES, pieds de mur, traces
porte_conduites(PF, 600, z=320, lyres=(px(790),), vannes=(px(304),), purges=(), graine=3, detail=0)
porte_conduites(pan((-280, 0, 0)), 1080, z=320, lyres=(-180,), vannes=(310,), graine=5, detail=0, pas=220)
L = Lot('Suspentes_conduite')
for x in (-852, -632, -428, -283, -229): L.boite(x-3, x+3, -15, 8, 310, 318, 'fer_noir'); L.boite(x-2, x+2, -2, 3, 310, 348, 'fer_noir')
for x in (-212, 253): L.boite(x-3, x+3, -15, 102, 309, 318, 'fer_noir'); L.barreau((x, 100, 390), (x, -10, 314), 4, 4, 'fer_noir', UX)
L.fin()
purge(PF, px(780), 320, 45, 1, .35)
bouche_purge(PF, px(300), 20, debit=.9)
descente(PF, px(852), 0, 1420, mat='zinc', y=None, graine=6)
chasse_roue((880, -20, 0))
affiche(PF, px(770), 210, 'aff_cinquieme', 34)
enseigne(dec(CA, y=-2), cx(-421), 372-16, 'ens_couvertures', 150, 0) if False else None
affiche(CA, cx(-421), 240, 'prop_compteur', 16, cadre=None)
enseigne_potence(PF, px(292), 300, 'ens_grilles', 100, sail=80, graine=2)
for x, y in ((-520, 70), (-322, 64), (430, -40)):
    L = Lot('Usure_seuil'); L.boite(x-52, x+52, y-22, y+22, -.4, .4, 'fonte', '-z'); L.fin()
depot(-216, -110, 334, 360, 0, 3, 'cendre', 11); depot(-860, -700, 122, 150, 0, 5, 'cendre', 12); depot(340, 420, -10, 0, 0, 3, 'cendre', 14); depot(868, 900, 40, 320, 0, 4, 'cendre', 15)
affiche(PF, px(810), 150, 'graf_eau', 62, cadre=None)
compte('détails')

exporter(dict(titre='Immeuble des Trois-Marteaux', resume='Logis d\'ouvriers : coursives, escalier de fer, séchoir et ateliers au rez',
              fiche='docs/vie-quotidienne/logis-et-voisinage.md'), taille=(1720, 1980, 2160))
