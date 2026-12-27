# Lierre de tuyaux, module courant (BES-FLO-LIER) : 3,6 m de réparations empilées contre un mur.
# Trois lignes, trois âges : en bas le tube brun d'origine au ras du mur (poche d'eau, pot de purge) ; au milieu le
# calorifugé rapiécé ; en haut l'ancien tronçon percé, contourné par 1,4 m d'acier clair qui passe devant tout.
# Un quatrième tube, coupé, fait un bras mort givré sous bouchon. Devant tout, un nœud à brides (BES-FLO-LIER-06)
# pendu par deux tiges distribue les abonnés : leurs petits tubes se croisent en biais. L'effort descend au mur par les suspentes.
# Repère : mur au plan y = 0, rue vers -Y, origine au milieu du faisceau. Raccord (avec lierre_montant) :
# faces de brides en x = +-180, axes en y = -11, z = -30, 0, 30, disque de rayon 5,2.
import sys, os, math; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
demarrer('lierre_courant', 'structure')
pi, cos, sin = math.pi, math.cos, math.sin
g = np.random.default_rng(17)
YT, XB, RT, RF = -11., 180., 2.1, 5.2

def u(o, suie=.35, huile=0.):
    o['suie'] = suie; o['huile'] = huile; return o
def bloc(nom, c, d, mat, Mx=None):              # pavé à douze triangles
    V = [(x*d[0]/2, y*d[1]/2, z*d[2]/2) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)]
    o = maillage(nom, V, [(0,1,3,2), (4,6,7,5), (0,4,5,1), (2,3,7,6), (0,2,6,4), (1,5,7,3)], mat, lisse=30)
    T = Matrix.Translation(V3(c)); o.matrix_world = Mx@T if Mx is not None else T; return o
def v(p, n, r=.55, mat='acier'):                 # vis à tête carrée
    return u(tour('Vis', [(r*1.35, -r*.3), (0, r*1.15)], repere(p, n, (p[0]*7+p[2]*13) % 3.1), mat, 4))
def tube(pts, r, mat, coude=8., nom='Tube', suie=.35, n=7):
    o = u(tuyau(nom, coudes(pts, coude) if len(pts) > 2 else pts, r, mat, lisse=False, n=n), suie); o['lisse'] = 75.; return o
def fil(pts, r, mat, suie=.3, nom='Fil'): return u(tuyau(nom, pts, r, mat, lisse=False, n=4), suie)
def manchon(p, d, r, L, mat, n=8, ri=1.9, suie=.35):
    ri = min(ri, r*.8); pr = [(ri, -L/2), (r, 0), (ri, L/2)] if L < 5. else [(ri, -L/2), (r, -L*.3), (r, L*.3), (ri, L/2)]
    n = min(n, 6) if r < 4.5 else min(n, 8)
    return u(tour('Manchon', pr, repere(p, d), mat, n), suie)
def bride_bout(s, z):                            # identique à celle du module montant : faces en x = s*180
    F = repere((s*XB, YT, z), (-s, 0, 0))
    u(tour('Bride_bout', [(0, 0), (RF, .1), (RF, 1.7), (2.9, 1.9), (2., 3.6)], F, 'fonte', 8), .45)
    for a in ((pi/4, 3*pi/4) if s < 0 else (pi/4, 3*pi/4)):
        v(F@V3((3.95*cos(a), 3.95*sin(a), 1.85)), (-s, 0, 0), .55)
def prise(p, rouge=False, r=RT):                 # collier de prise : deux demi-coques, oreilles et vis
    p = V3(p); manchon(p, UX, r+1.2, 5.6, 'laiton', suie=.25)
    for s in (1, -1):
        q = p+V3((0, 0, s*(r+1.5))); bloc('Oreille', q, (4.2, 2.0, 1.8), 'acier'); v(q+V3((0, -1.0, 0)), -UY, .65, 'peinture_rouge' if rouge else 'acier')
def platine(x, z, l=6., h=7., mat='fonte', vis=2):
    u(bloc('Platine', (x, -.7, z), (l, 1.4, h), mat), .55)
    for k in range(vis): v((x, -1.4, z+(k*2-1)*(h/2-1.4) if vis > 1 else z), -UY, .7)
def grumeaux(centre, n, etale, r, mat='email_blanc'):   # givre ou tartre
    c = V3(centre)
    for _ in range(n):
        p = c+V3((g.uniform(-1, 1)*etale[0], g.uniform(-1, 1)*etale[1], g.uniform(-1, 1)*etale[2])); q = r*g.uniform(.6, 1.4)
        u(tour('Croute', [(0, -q*.6), (q, -q*.1), (0, q*.8)], repere(p, (g.uniform(-1, 1), g.uniform(-1, 1), g.uniform(-.4, 1))), mat, 4), .12)
def stalactite(p, L, r=.6, mat='porcelaine'):
    u(tour('Stalactite', [(0, -L), (r*.45, -L*.45), (r, 0), (0, .3)], repere(p, UZ), mat, 5), .1)
# ================= brides de raccord
for s in (-1, 1):
    for z in (-30, 0, 30): bride_bout(s, z)

# ================= 1. premier âge, en bas : tube brun au ras du mur, qui fléchit et fait sa poche d'eau
Zp = -35.                                        # point bas
tube([(-178, YT, -30), (-160, YT, -30), (-148, -4.2, -30), (-60, -4.2, -31), (30, -4.2, Zp), (62, -4.2, Zp), (146, -4.2, -30), (158, YT, -30), (178, YT, -30)], RT, 'tole_rouillee', 4.5, 'Ancien', .75)
for x, z in ((-128, -30.2), (-16, -32.9), (100, -32.6)):     # crampons cloués au mur
    u(balayage('Crampon', [(x, -.3, z+4.4), (x, -4.8, z+2.8), (x, -6.6, z), (x, -4.8, z-2.8), (x, -.3, z-4.4)], rectangle(2.4, .5), 'fer_noir', haut=UX), .6)
    for d in (4.4, -4.4): v((x, -.7, z+d), -UY, .6)
# obturation de fortune : toile goudronnée et fil de fer
manchon((-82, -4.2, -30.7), UX, 3.5, 11, 'toile', suie=.8)
for x in (-85.5, -78.5): manchon((x, -4.2, -30.7), UX, 3.8, .7, 'fer_blanc')
fil([(-78, -6, -32.6), (-76, -8.4, -36), (-77.6, -8.6, -39.5)], .22, 'fer_blanc')
# manchon à vis, plus récent, en bronze
manchon((8, -4.2, -34.1), (1, 0, -.044), 3.3, 7, 'bronze'); manchon((86, -4.2, -33.4), (1, 0, .06), 3.1, 4, 'fonte')
# pot de purge au point bas : té, pot, robinet d'essai, bec, goutte
manchon((46, -4.2, Zp), UX, 3.4, 6, 'fonte')
tube([(46, -4.2, Zp), (46, -10, -37), (46, -10, -40)], 1.5, 'tole_rouillee', 2.5, 'Descente_pot', n=6)
u(tour('Pot', [(0, 0), (3.6, .3), (4.4, 1.6), (4.4, 9.5), (5.2, 9.9), (5.2, 11.4), (2.4, 12.4), (0, 13)], repere((46, -10, -52), UZ), 'fonte', 10), .55)
for a in (-2.3, -.85): v((46+4*cos(a), -10+4*sin(a), -40.4), UZ, .55)
u(tour('Bouchon_pot', [(0, -1.8), (1.9, -1.8), (1.9, 0), (0, 0)], repere((46, -10, -51.5), UZ), 'bronze', 6), .4)
tube([(46, -13.5, -48), (46, -19, -48), (46, -21, -51.5)], .8, 'cuivre', 1.8, 'Bec', n=6)
manchon((46, -16.6, -48), UY, 1.6, 2.4, 'laiton', 6, ri=.7)
fil([(46, -16.6, -46.8), (46, -16.6, -44.6)], .45, 'laiton'); fil([(43.6, -16.6, -44.4), (48.4, -16.6, -44.4)], .55, 'laiton', .1)
grumeaux((46, -21, -51.6), 3, (.3, .3, .2), .9); stalactite((46.4, -21.2, -52), 3.0, .5)
u(bloc('Voile_tartre', (49.3, -13, -45), (.4, 2.4, 6.5), 'email_blanc'), .2)

# ================= 2. deuxième âge, au milieu : calorifugé de laine, rapiécé, qui enjambe un vieux collier
LM = [(-178, 0), (-80, 0), (-58, 12), (-4, 12), (17, 0), (178, 0)]
def zm(x): return float(np.interp(x, [p[0] for p in LM], [p[1] for p in LM]))
tube([(x, YT, z) for x, z in LM], RT, 'tole_rouillee', 9, 'Ame', .6)
def gaine_(x0, x1, mat, r, suie=.55, ecrase=0.):
    a, b = V3((x0, YT, zm(x0))), V3((x1, YT, zm(x1))); L = (b-a).length
    pr = [(2., 0), (r*.88, .1), (r, 1.6)]+([(r*(.9-ecrase), L*.45), (r, L*.74)] if L > 26 else [])+[(r*.9, L-.1), (2., L)]
    o = u(tour('Calorifuge', pr, repere(a, b-a), mat, 7), suie); o['lisse'] = 62.
for x0, x1, m, r in ((-168, -131, 'toile', 6.0), (-131, -106, 'laine_laitier', 5.3), (-106, -80, 'toile', 6.3), (-80, -58, 'tole', 5.6), (-58, -30, 'toile', 6.2), (-30, -4, 'peinture_creme', 5.9), (-4, 17, 'toile', 5.4), (40, 60, 'laine_laitier', 5.0), (60, 104, 'toile', 6.4), (104, 130, 'zinc', 6.0), (130, 169, 'toile', 5.6)):
    gaine_(x0, x1, m, r, .65 if m == 'toile' else (.05 if m in ('laine_laitier', 'peinture_creme') else .35), .1 if x0 in (-106, 60) else 0.)
for x in (-167, -131, -106, -58, -30, 17, 60, 104, 130):
    a = math.atan2(zm(x+2)-zm(x-2), 4); manchon((x, YT, zm(x)), (cos(a), 0, sin(a)), 6.5 if x not in (17, 60) else 5.6, 1.3, 'fer_noir', 8, suie=.45)
for x in (107, 127):                             # rivets de la tôle rapportée
    v((x, YT-5.1*cos(.4), 5.1*sin(.4)), (0, -cos(.4), sin(.4)), .7, 'bronze')
# la brèche : le tube à nu entre deux lambeaux, laine qui pend
for x0, dz in ((19, -1), (36, 1)):
    u(tour('Lambeau', [(2.1, 0), (4.4, .3), (3.0, 3.2), (2.1, 4.0 if x0 < 30 else 3.6)], repere((x0, YT, dz*.5), UX), 'laine_laitier', 7, mod=lambda a, k: .9*np.sin(3*a+k)*(k == 2)), .7)
for x, L in ((21, 7.5), (23.5, 5), (38, 6)):
    u(bloc('Meche', (x, -12.9, -1.5-L/2), (1.5, .5, L), 'laine_laitier'), .7)
u(balayage('Toile_pendante', [(-24, -13, 7), (-24, -17.5, 2), (-23, -17, -7)], rectangle(7, .4), 'toile', haut=UX), .8)
# laçage de fil de fer sur la couture de la toile
for x0, n in ((-103, 5), (64, 6), (136, 5)):
    fil([(x0+i*4.2, YT-5.6, zm(x0+i*4.2)+(1.9 if i % 2 else -1.2)) for i in range(n+1)], .25, 'fer_blanc', nom='Lacage')
# compte à la craie de métal : une cinquaine barrée et deux traits, sans matricule (le module se répète)
for i in (0, 1, 2, 3): bloc('Rature', (112+i*2.2, YT-6.15, .4), (.55, .2, 5.2), 'email_blanc')
bloc('Rature', (0, 0, 0), (10.5, .2, .55), 'email_blanc', Matrix.Translation((115.3, YT-6.3, .4))@Matrix.Rotation(-.42, 4, 'Y'))
for i in (0, 1): bloc('Rature', (123+i*2.2, YT-6.15, .6), (.55, .2, 4.6), 'email_blanc')

# ================= 3. troisième âge, en haut : l'ancien tronçon percé et son contournement d'acier clair
tube([(-178, YT, 30), (178, YT, 30)], RT, 'tole_rouillee', nom='Troncon_haut', suie=.85)
# le trou : lèvres éclatées, coulure, vieux collier d'obturation resté là
u(tour('Eclat', [(2.0, 0), (3.1, 1.4), (2.0, 2.0)], repere((-22, YT, 30), UX), 'trou', 7, mod=lambda a, k: .7*np.sin(5*a)*(k == 1)), .9)
u(tour('Eclat2', [(2.0, 0), (2.9, .5), (2.0, 2.2)], repere((-17.6, YT, 30), UX), 'tole_rouillee', 7, mod=lambda a, k: .9*np.cos(4*a)*(k == 1)), .8)
for x in (6, 12): manchon((x, YT, 30), UX, 3.2, 1.6, 'fer_noir', suie=.7)
bloc('Demi_coque', (9, -13.6, 30), (6.5, 1.0, 3.6), 'tole_rouillee'); v((9, -14.3, 30), -UY, .7)
XC, YC, ZC = 70., -28.5, 45.
for x in (-XC, XC): prise((x, YT, 30), x < 0)
DIL = pivot('dilatation', (0, YC, ZC))
with pris(DIL):
    tube([(-XC, YT-1, 31), (-XC, YC, ZC), (XC, YC, ZC), (XC, YT-1, 31)], RT, 'acier_poli', 10, 'Contournement', .1, n=8)
    for x in (-XC, XC):                          # brides à vis sur les deux jambes
        d = V3((0, YC-YT, ZC-31)).normalized(); c = V3((x, YT-1, 31))+d*8.5
        for k in (0,): u(tour('Bride_coude', [(1.9, -.7), (4.0, -.7), (4.0, .7), (1.9, .7)], repere(c+d*k, d), 'fonte', 9), .3)
        v(c+d*.6+V3((3.0, 0, 0)), d, .6)
    # vanne d'isolement à volant rouge, côté amont
    manchon((-38, YC, ZC), UX, 3.4, 8, 'bronze', suie=.2)
    u(barre('Tige_vanne', (-38, YC, ZC), (-38, -39.6, ZC), .7, 'acier_poli', .05, 6), .1)
    manchon((-38, -32.6, ZC), UY, 2.0, 3.0, 'laiton', ri=.6)
    F = repere((-38, -39.8, ZC), -UY)
    u(tuyau('Jante', [F@V3((5.6*cos(a), 5.6*sin(a), 0)) for a in np.linspace(0, 2*pi, 13)], .7, 'peinture_rouge', lisse=False, n=5, bouts=False), .2)
    for k in range(3):
        a = .5+k*2*pi/3; fil([F@V3((0, 0, 0)), F@V3((5.6*cos(a), 5.6*sin(a), 0))], .45, 'peinture_rouge')
    u(tour('Moyeu', [(1.4, -.8), (1.4, .7), (0, 1.0)], F, 'laiton', 8), .1)
    # soudure et poinçon de l'atelier
    for x in (30,): manchon((x, YC, ZC), UX, 2.65, 1.4, 'acier', suie=.2)
    bloc('Poincon', (48, -30.55, ZC), (9, .6, 2.4), 'laiton_mat'); texte('A 60', base3((48, -30.9, ZC), UX, -UY), 1.6, 'encre', 0.).data.resolution_u = 1
# fil et plaque ronde de la vanne, pendus à la jambe amont : elle se balance au moindre coup
PL = pivot('plaque_vanne', (-XC+9, -23, 27))
fil([(-XC, -20, 37.6), (-XC+9, -23, 27)], .25, 'fer_blanc')
with pris(PL):
    fil([(-XC+4, -23, 21.5), (-XC+9, -23, 27), (-XC+14, -23, 21.5)], .25, 'fer_blanc')
    FD = repere((-XC+9, -22.4, 16), -UY)
    u(tour('Disque_vanne', [(0, 0), (8.4, 0), (8.4, .9), (0, 1.1)], FD, 'fer_noir', 14), .4)
    u(tour('Cercle_vanne', [(7.5, .8), (8.2, 1.7), (8.9, .8)], FD, 'laiton', 14), .15)
    for s_ in (-1, 1): v((-XC+9+s_*5, -23.4, 21), -UY, .6, 'laiton')
    panneau('prop_vanne', (-XC+9, -23.7, 16), (0, -1, 0), 14, parent=PL)

# ================= 4. le quatrième tube, coupé : bras mort dressé, givré, sous bouchon vissé
prise((96, YT, 30), False)
BM = pivot('bras_mort', (96, -12, 30))
with pris(BM):
    tube([(96, YT-1, 31), (96, -23, 39), (102, -23, 40), (153, -23, 51)], RT, 'tole_rouillee', 6, 'Bras_mort', .55)
    D0, D1 = V3((102, -23, 40)), V3((153, -23, 51)); dd = (D1-D0).normalized(); P_ = lambda t: D0.lerp(D1, t)
    u(tour('Gonflement', [(2.0, 0), (3.0, 3), (3.3, 6), (2.0, 11)], repere(P_(.38), dd), 'tole_rouillee', 8), .6)
    for t in (.14, .76): manchon(P_(t), dd, 2.7, 1.2, 'fer_noir', suie=.6)
    manchon(D1, dd, 3.5, 3.4, 'fonte')
    u(tour('Bouchon', [(0, 0), (3.8, 0), (3.8, 3.2), (1.7, 3.8), (1.6, 5.4), (0, 5.6)], repere(D1+dd*1.4, dd), 'bronze', 6), .25)
    grumeaux(P_(.9)+V3((0, -1.2, 3.2)), 5, (6, .8, .4), 2.2); grumeaux(P_(.55)+V3((0, -.8, 2.6)), 2, (5, .5, .2), 1.6); grumeaux(D1+dd*3+V3((0, -.5, 3.8)), 2, (1., 1., .3), 1.8)
    o = tour('Givre', [(2.0, 0), (3.0, 3.0), (4.0, 7.5), (3.2, 11), (4.6, 14), (2.6, 17)], repere(P_(.68), dd), 'porcelaine', 8, mod=lambda a, k: .9*np.sin(3*a+k*2.1)*((k > 0)*(k < 5))); u(o, 0.); o['lisse'] = 50.
    for t, L, r_ in ((.73, 9, 1.0), (.78, 18, 1.35), (.86, 8, .9), (.93, 14, 1.15), (.98, 10, 1.0)): stalactite(P_(t)+V3((0, -.8, -2.4)), L, r_, 'porcelaine')

# ================= 5. suspentes, toutes différentes
# a. bielle dépareillée, portée par une platine haute, qui tient la ligne du haut
platine(-137, 50, 7, 9, 'tole_rouillee')
B0, B1 = V3((-137, -2.4, 50)), V3((-126, -11, 34.5)); d = B1-B0
u(plaque('Bielle_recup', [capsule(d.length, 3.6, 2.8), cercle(0, 0, 1.4, 6), cercle(d.length, 0, 1.2, 6)], 1.5, base3(B0, d, (0, -1, .5)), 'fonte', .25), .55, .6)
v((-137, -3.4, 50), -UY, 1.0); v((-126, -12.2, 34.5), -UY, .9)
manchon((-126, YT, 30), UX, 3.4, 2.6, 'fer_noir')
# b. chaîne, au bout droit
platine(165, 50, 6, 8)
fil([(165, -1, 50), (165, -6, 49.5), (165, -6.4, 47)], .6, 'fer_noir', .4)
CH = pivot('chaine', (165, -6.4, 47))
with pris(CH):
    pts = [V3((165, -6.4, 47)).lerp(V3((165, YT, 33)), t) for t in np.linspace(0, 1, 6)]
    for i, (a, b) in enumerate(zip(pts, pts[1:])):
        d = (b-a).normalized(); c = a.lerp(b, .5); e = UX if i % 2 else UX.cross(d).normalized(); e = (e-d*e.dot(d)).normalized(); L = (b-a).length*.68
        u(tuyau('Maillon', [c+d*L*cos(t)+e*1.3*sin(t) for t in np.linspace(0, 2*pi, 5)], .6, 'fer_noir', lisse=False, n=4, bouts=False), .35)
manchon((165, YT, 30), UX, 3.3, 2.2, 'fer_noir')
# c. feuillard de tôle cintré autour du calorifugé
for x in (-119, 92):
    u(balayage('Feuillard', coudes([(x, -.3, 10), (x, -8, 7), (x, -16.6, 3), (x, -16.8, -3), (x, -10, -7), (x, -.3, -11)], .9), rectangle(3.4, .6), 'fer_blanc' if x < 0 else 'tole_rouillee', haut=UX), .45)
    for z in (10, -11): v((x, -.8, z), -UY, .7)
# d. tige filetée et étrier sous la ligne du milieu
platine(145, -19, 5, 5, vis=1)
u(barre('Tige_filetee', (145, -1, -19), (141, YT, -5.6), .7, 'acier', .1, 6), .5)
for t in (.26, .82): manchon(V3((145, -1, -19)).lerp(V3((141, YT, -5.6)), t), (-4, -10, 13.4), 1.35, .9, 'laiton_mat', 6, ri=.5)
manchon((141, YT, 0), UX, 6.2, 2.2, 'fer_noir', 9)
# e. cornières de récupération : deux montants vissés au mur, des étriers vers chaque ligne
for x, z0, z1 in ((-47, -38, 37), (112, -41, 16)):
    u(bloc('Corniere', (x, -.9, (z0+z1)/2), (3.6, 1.8, z1-z0), 'fer_noir'), .6); u(bloc('Aile', (x-1.6, -2.4, (z0+z1)/2), (.6, 3, z1-z0-2), 'fer_noir'), .6)
    for z in (z1-2.5,): v((x+.4, -1.9, z), -UY, .75)
    for z in (-30, 0, 30):
        if z+4 > z1: continue
        yt, zz = (-4.2, -31.8 if x < 0 else -32.) if z < 0 else (YT, zm(x) if z == 0 else z)
        r = 2.5 if z else 6.2
        u(bloc('Bras_etrier', (x, (yt-1)/2, zz-r-.5), (1.5, 1-yt, 1.5), 'acier'), .5)
        fil([(x, yt, zz-r-.5), (x, yt-r, zz-r*.2), (x, yt-r*.6, zz+r*.85), (x, yt+r*.4, zz+r*.95)], .42, 'acier', .45, 'Etrier')

# ================= nœud à brides : corps de fonte pendu par deux tiges, trois volants, purgeur
NX, NY, NZ = 58., -23., -16.
u(boite('Noeud', (NX, NY, NZ), (36, 10, 13), 'fonte', 1.2), .5)
for s_ in (-1, 1):
    u(tour('Bride_noeud', [(0, 0), (7.6, 0), (7.6, 2.2), (0, 2.6)], repere((NX+s_*17.5, NY, NZ), (s_, 0, 0)), 'bronze', 8), .2)
    fil([(NX+s_*13, NY+2, NZ+6), (NX+s_*13, YT, 28.5)], 1.0, 'acier', .4, 'Tige_noeud')
    manchon((NX+s_*13, YT, 30), UX, 3.6, 3.0, 'fer_noir', suie=.5)
    v((NX+s_*13, NY-4.6, NZ+4.2), -UY, 1.0, 'laiton')
    for k in (-1, 1): v((NX+s_*19.8, NY+k*3.6, NZ-4.6), (s_, 0, 0), .9)
for x_, z_, r_ in ((NX-10, NZ-.5, 5.6), (NX+1, NZ-1.5, 4.2), (NX+11, NZ+.5, 5.6)):
    F = repere((x_, NY-8.6, z_), -UY)
    u(bloc('Tige_volant', (x_, NY-6.8, z_), (1.5, 4.4, 1.5), 'acier_poli'), .1)
    manchon((x_, NY-5.4, z_), UY, 2.1, 1.8, 'laiton', 6, ri=.6)
    u(tuyau('Jante', [F@V3((r_*cos(a), r_*sin(a), 0)) for a in np.linspace(0, 2*pi, 9)], 1.15, 'laiton' if r_ > 5 else 'cuivre', lisse=False, n=4, bouts=False), .0)
    for a in (.5, .5+pi/2): fil([F@V3((r_*cos(a), r_*sin(a), 0)), F@V3((-r_*cos(a), -r_*sin(a), 0))], .5, 'laiton' if r_ > 5 else 'cuivre', .0)
bloc('Poincon', (NX+1, NY-5.2, NZ+4.6), (9, .6, 2.6), 'laiton')
tube([(NX-9, NY, NZ+5), (NX-9, -13, -7), (NX-9, YT, zm(NX-9))], 1.7, 'cuivre', 3, 'Montee', .35, n=6)
tube([(NX+6, NY, NZ-5), (NX+6, -12, -27), (NX+6, -4.2, -32)], 1.7, 'cuivre', 4, 'Descente', .35, n=6)

# prises d'abonnés : chacune quitte une ligne, croise les autres en biais et perce le mur
def abonne(pts, mat, r=1.5, x_vanne=None):
    tube(pts, r, mat, 3., 'Client', .4, n=5)
    x1, z1 = pts[-1][0], pts[-1][2]
    u(tour('Rosette', [(3.8, 0), (3.2, 1.4), (1.2, 2.2)], repere((x1, 0, z1), -UY), 'fonte', 5), .5)
    if x_vanne is not None:
        i, t = x_vanne; A, B = V3(pts[i]), V3(pts[i+1]); C_ = A.lerp(B, t)
        manchon(C_, B-A, r+1.3, 4.4, 'bronze', 6, ri=r*.7)
        if r > 1.7: u(barre('Carre_client', C_, C_+V3((0, -4.6, 0)), .8, 'laiton', .1, 4), .1)
def prend(x, z, r=3.4): manchon((x, YT, z), UX, r, 4.2, 'laiton', suie=.3)
# cuivre : du haut vers le bas, par devant le milieu, jusqu'à sa rosette sous la ligne basse
prend(-156, 30); abonne([(-156, YT, 30), (-156, -20, 25), (-138, -20, 20), (-112, -20, -21), (-68, -20, -21), (-56, -20, -44), (-56, -.5, -44)], 'cuivre', 1.8, (2, .5))
# tôle rouillée : longue rallonge du nœud vers la gauche, à mi-hauteur basse
abonne([(NX-18, NY, NZ-3), (20, -23, -19), (6, -18, -15), (-36, -18, -21), (-46, -18, -13), (-84, -14, -10), (-118, -14, -11), (-118, -.5, -11)], 'tole_rouillee', 1.6, (2, .5))
# cuivre : du nœud vers la droite, puis remonte jusqu'au-dessus de tout le milieu
abonne([(NX+18, NY, NZ+2), (90, -23, -14), (122, -22, 17), (152, -22, 17), (156, -.5, 17)], 'cuivre', 1.8, (1, .45))
# zinc : la dernière posée, qui passe devant le nœud et file sous la ligne basse
abonne([(NX+18, NY, NZ-4), (96, -23, -24), (108, -19, -44), (150, -19, -44), (164, -16, -39), (164, -.5, -39)], 'zinc', 1.5, (1, .5))
# zinc : piquée sur le milieu, elle monte à travers la ligne du haut
prend(-18, 12); abonne([(-18, YT, 12), (-18, -18, 17), (-2, -18, 22), (12, -18, 45), (30, -18, 52), (44, -.5, 52)], 'zinc', 1.4, (2, .55))

# ================= 6. manomètre sur la ligne du milieu, cendre
tube([(-92, -13, -1), (-92, -20, -9), (-92, -23, -15)], .9, 'cuivre', 2.5, 'Prise_mano', n=6)
manchon((-92, YT, 0), UX, 6.7, 4.0, 'laiton', 9, suie=.2)
FM = repere((-92, -24.6, -16), -UY)
u(tour('Boitier', [(0, -1.2), (5.7, -1.2), (5.9, 2.4), (5.1, 2.6), (4.9, 1.6)], FM, 'laiton', 12), .2)
u(tour('Email', [(5.0, 1.6), (0, 1.6)], FM, 'email_blanc', 12), .3)
for k in range(7):
    a = math.radians(225-k*45); rm = 'encre_rouge' if k > 4 else 'encre'
    bloc('Graduation', (3.9*cos(a), 3.9*sin(a), 1.68), (1.3, .35, .1), rm, FM@Matrix.Translation((3.9*cos(a), 3.9*sin(a), 0))@Matrix.Rotation(a, 4, 'Z')@Matrix.Translation((-3.9*cos(a), -3.9*sin(a), 0)))
AIG = maillage('Aiguille', [(-1.2, -.3, 0), (4.3, 0, 0), (-1.2, .3, 0)], [(0, 1, 2)], 'encre'); AIG.matrix_world = FM@Matrix.Rotation(math.radians(100), 4, 'Z')@Matrix.Translation((0, 0, 1.85)); oscillant(AIG, .05, 7.)
u(tour('Axe', [(.6, 1.6), (0, 2.3)], FM, 'laiton', 6), .1)
u(barre('Dos_mano', (-92, -22, -14.6), (-92, -23.8, -16), 1.5, 'laiton', .2, 7), .2)
manchon((-92, -22, -12), (0, -.5, -.87), 1.8, 2.2, 'laiton', 6, ri=.7)
for x0, x1, y, z, e in ((-160, -137, -11, 6.0, .8), (64, 89, -11, 6.4, 1.0), (-134, -120, -11, 31.9, .8)):
    u(tuyau('Cendre', [(x0, y, z-.2), (x0*.6+x1*.4, y-.6, z+.25), (x1, y, z-.2)], e, 'cendre', lisse=False, n=4), .5)

for o in bpy.context.scene.objects:
    pass
if os.environ.get('COMPTE'):
    dg = bpy.context.evaluated_depsgraph_get(); C = {}
    for o in bpy.context.scene.objects:
        if o.type in ('MESH', 'CURVE', 'FONT'):
            me = bpy.data.meshes.new_from_object(o.evaluated_get(dg), depsgraph=dg); k = o.name.split('.')[0]; C[k] = C.get(k, 0)+sum(len(f.vertices)-2 for f in me.polygons)
    print(sorted(C.items(), key=lambda t: -t[1])[:30])

# ================= collisions, cycles, émetteurs, ancres
boite_col((0, -8.5, 0), (360, 17, 70)); boite_col((58, -23, -16), (42, 12, 16)); boite_col((0, -26, 45), (144, 9, 7)); boite_col((126, -23, 49), (62, 8, 8))
PUR = pivot('purges', (0, -20, 0))             # porte les émetteurs : au froid ils rentrent dans le mur, donc s'éteignent
def repos(t):
    a = .5-.5*cos(2*pi*t); placer(DIL, dx=.6*a); tourner(CH, x=1.5*onde(t, 2)); tourner(BM, y=0.); tourner(PL, y=2.5*onde(t)); placer(PUR)
def peur(t):                                     # coup de bélier : secousse de six images (cycle de 48), puis amortie
    k = t*48
    env = 1. if k < 6 else math.exp(-(k-6)/8.)
    if k > 34: env = env*max(0., (44-k)/10.)
    s = sin(pi*k/3.)*env
    placer(DIL, dx=.6*env, dz=2.4*s); tourner(BM, y=4.5*s, x=2.*s); tourner(CH, x=26*s); tourner(PL, y=38*sin(pi*k/8.)*env); placer(PUR)
def froid(t):
    placer(DIL, dx=-.3+.1*onde(t)); tourner(BM, y=.3*onde(t)); tourner(CH, x=.5*onde(t)); tourner(PL, y=.4*onde(t)); placer(PUR, dy=70.)
cycle('repos', 6., repos); cycle('peur', 2., peur); cycle('froid', 8., froid)

vapeur((XC+1, -20, 40), (.3, -1, .4), .3, .04, .35, 'vapeur', .5, parent=PUR)      # buée à la jambe aval
vapeur((46, -21.3, -55), (0, 0, -1), .5, .012, .2, 'goutte', .7, parent=PUR)
vapeur((29, -14, -3), (.2, -1, .5), .2, .05, .25, 'vapeur', .25, parent=PUR)        # la brèche dans la laine
vapeur((150, -24, 44), (0, 0, -1), .25, .012, .2, 'goutte', .25, parent=PUR)
ancre('interaction', (XC, -18, 30), (0, -1, 0), action='serrer_collier')
for p in ((-XC, -15, 26.5), (96, -15, 26.5), (-126, -15, 27)): ancre('accroche', p, (0, -1, 0), sorte='mousse')
CHEM = [('a', -180), ('b', -126), ('c', -70), ('d', 0), ('e', 70), ('f', 130), ('g', 180)]
for i, (n, x) in enumerate(CHEM):
    ancre('chemin', (x, -11, 33), (0, -1, 0), id=n, liens=','.join(CHEM[j][0] for j in (i-1, i+1) if 0 <= j < len(CHEM)))

exporter(dict(titre='Lierre de tuyaux, courant', resume='Trois mètres soixante de réparations empilées : le tube brun au mur, la laine rapiécée, le contournement clair par-dessus, et un bras mort givré.',
              espece='BES-FLO-LIER', fiche='docs/bestiaire/flore-mecanique/lierre-de-tuyaux.md', raccord=dict(x=180, y=-11, z=[-30, 0, 30], rayon_bride=5.2)),
         au_sol=False, taille=(360, 42, 110), tolerer=('Texte', 'Rature', 'Graduation', 'COL'))
