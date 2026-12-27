# Lierre de tuyaux, module courant (BES-FLO-LIER) : 3,6 m de réparations empilées contre un mur.
# Trois lignes, trois âges : en bas le tube brun d'origine au ras du mur (poche d'eau, pot de purge) ; au milieu le
# calorifugé rapiécé ; en haut l'ancien tronçon percé, contourné par 1,4 m d'acier clair qui passe devant tout.
# Un quatrième tube, coupé, fait un bras mort givré sous bouchon. L'effort descend au mur par les suspentes.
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
    ri = min(ri, r*.8); pr = [(ri, -L/2), (r, 0), (ri, L/2)] if L < 3.2 else [(ri, -L/2), (r, -L*.3), (r, L*.3), (ri, L/2)]
    n = min(n, 6) if r < 4.5 else min(n, 8)
    return u(tour('Manchon', pr, repere(p, d), mat, n), suie)
def bride_bout(s, z):                            # identique à celle du module montant : faces en x = s*180
    F = repere((s*XB, YT, z), (-s, 0, 0))
    u(tour('Bride_bout', [(0, 0), (RF-.35, 0), (RF, .35), (RF, 1.7), (3.1, 1.9), (2.6, 3.4), (2., 3.6)], F, 'fonte', 9), .45)
    for k in range(4):
        a = pi/4+k*pi/2; v(F@V3((3.95*cos(a), 3.95*sin(a), 1.85)), (-s, 0, 0), .55)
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
def craie(t, p, h, raye=False, rot=0.):
    M_ = base3(p, (cos(rot), 0, sin(rot)), -UY); o = texte(t, M_, h, 'email_blanc', 0.); o.data.resolution_u = 1
    if raye: bloc('Rature', (0, 0, .08), (len(t)*h*.62, h*.12, .05), 'email_blanc', M_)

# ================= brides de raccord
for s in (-1, 1):
    for z in (-30, 0, 30): bride_bout(s, z)

# ================= 1. premier âge, en bas : tube brun au ras du mur, qui fléchit et fait sa poche d'eau
Zp = -35.                                        # point bas
tube([(-178, YT, -30), (-160, YT, -30), (-148, -4.2, -30), (-60, -4.2, -31), (30, -4.2, Zp), (62, -4.2, Zp), (146, -4.2, -30), (158, YT, -30), (178, YT, -30)], RT, 'tole_rouillee', 7, 'Ancien', .75)
for x, z in ((-128, -30.2), (-16, -32.9), (100, -32.6)):     # crampons cloués au mur
    u(balayage('Crampon', [(x, -.3, z+4.4), (x, -4.8, z+2.8), (x, -6.6, z), (x, -4.8, z-2.8), (x, -.3, z-4.4)], rectangle(2.4, .5), 'fer_noir', haut=UX), .6)
    for d in (4.4, -4.4): v((x, -.7, z+d), -UY, .6)
# obturation de fortune : toile goudronnée et fil de fer
manchon((-82, -4.2, -30.7), UX, 3.5, 11, 'toile', suie=.8)
for x in (-86, -84.4, -79.8, -78): manchon((x, -4.2, -30.7), UX, 3.8, .7, 'fer_blanc')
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

# ================= 2. deuxième âge, au milieu : calorifugé de laine, rapiécé
tube([(-178, YT, 0), (178, YT, 0)], RT, 'tole_rouillee', nom='Ame', suie=.6)
def gaine_(x0, x1, mat, r, suie=.55, ecrase=0.):
    L = x1-x0
    u(tour('Calorifuge', [(2., 0), (r*.9, .1), (r, 1.3), (r*(.91-ecrase), L*.4), (r, L*.72), (r*.9, L-.1), (2., L)], repere((x0, YT, 0), UX), mat, 7), suie)
for x0, x1, m, r in ((-168, -131, 'toile', 4.6), (-131, -109, 'laine_laitier', 4.2), (-109, -63, 'toile', 4.8), (-63, -37, 'tole', 5.0), (-37, 18, 'toile', 4.5), (40, 57, 'laine_laitier', 3.9), (57, 104, 'toile', 4.8), (104, 130, 'zinc', 5.1), (130, 169, 'toile', 4.5)):
    gaine_(x0, x1, m, r, .7 if m == 'toile' else .45, .1 if x0 in (-109, 57) else 0.)
for x in (-166, -149, -131, -109, -86, -63, -37, -14, 17, 57, 80, 104, 130, 150, 167):
    manchon((x, YT, 0), UX, 5.3, 1.1, 'fer_noir', 9, suie=.45)
    if x in (-149, -86, -14, 80, 150): v((x, -15.9, 1.0), -UY, .5)
for x in (-60, -41, 107, 127):                   # rivets des tôles rapportées
    for a in (-.7, .5): v((x, YT-4.6*cos(a), 4.6*sin(a)), (0, -cos(a), sin(a)), .5, 'bronze')
# la brèche : le tube à nu entre deux lambeaux, laine qui pend
for x0, dz in ((19, -1), (36, 1)):
    u(tour('Lambeau', [(2.1, 0), (4.4, .3), (3.0, 3.2), (2.1, 4.0 if x0 < 30 else 3.6)], repere((x0, YT, dz*.5), UX), 'laine_laitier', 7, mod=lambda a, k: .9*np.sin(3*a+k)*(k == 2)), .7)
for x, L in ((21, 7.5), (23.5, 5), (38, 6)):
    u(bloc('Meche', (x, -12.9, -1.5-L/2), (1.5, .5, L), 'laine_laitier'), .7)
u(balayage('Toile_pendante', [(-24, -12.2, -3.4), (-24, -14.8, -7), (-23, -14, -12.5)], rectangle(7, .4), 'toile', haut=UX), .8)
# laçage de fil de fer sur la couture de la toile
for x0, n in ((-103, 6), (64, 5), (136, 4)):
    fil([(x0+i*4.2, -15.55, 1.7 if i % 2 else -1.0) for i in range(n+2)], .2, 'fer_blanc', nom='Lacage')
# numéros d'abonnés à la craie de métal sur les tôles
craie('0417', (-50, -16.05, -.4), 3.6, rot=.05); craie('118', (117, -16.15, .6), 3.3, True, -.07); craie('902', (117, -15.9, -3.0), 2.2)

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
    tube([(-XC, YT-1, 31), (-XC, YC, ZC), (XC, YC, ZC), (XC, YT-1, 31)], RT, 'acier_poli', 10, 'Contournement', .1, n=9)
    for x in (-XC, XC):                          # brides à vis sur les deux jambes
        d = V3((0, YC-YT, ZC-31)).normalized(); c = V3((x, YT-1, 31))+d*8.5
        for k in (0, 1.6): u(tour('Bride_coude', [(1.9, -.7), (4.0, -.7), (4.0, .7), (1.9, .7)], repere(c+d*k, d), 'fonte', 9), .3)
        for s in (-1, 1): v(c+d*2.4+V3((s*3.0, 0, 0)), d, .5)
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
    for x in (-18, 30): manchon((x, YC, ZC), UX, 2.65, 1.4, 'acier', suie=.2)
    bloc('Poincon', (48, -30.55, ZC), (9, .6, 2.4), 'laiton_mat'); texte('A 60', base3((48, -30.9, ZC), UX, -UY), 1.6, 'encre', 0.).data.resolution_u = 1
# fil et plaque ronde de la vanne, pendus à la jambe amont
fil([(-XC, -20, 37.6), (-XC+4, -23, 27), (-XC+6, -23, 21.5)], .2, 'fer_blanc')
u(tour('Disque_vanne', [(0, 0), (8.4, 0), (8.4, .9), (0, 1.1)], repere((-XC+9, -22.4, 17), -UY), 'fer_noir', 14), .4)
panneau('prop_vanne', (-XC+9, -23.7, 17), (0, -1, 0), 15)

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
    grumeaux(P_(.92)+V3((0, -.6, 3.0)), 5, (4, .6, .3), 1.3); grumeaux(P_(.62)+V3((0, -.3, 2.3)), 2, (2.5, .4, .15), 1.0); grumeaux(D1+dd*3+V3((0, 0, 3.6)), 2, (.8, .8, .2), 1.2)
    o = tour('Givre', [(2.0, 0), (2.9, 3.0), (3.6, 7.5), (3.1, 10.5), (4.4, 13), (3.0, 14.5)], repere(P_(.74), dd), 'porcelaine', 7, mod=lambda a, k: .55*np.sin(3*a+k*2.1)*((k > 0)*(k < 5))); u(o, 0.); o['lisse'] = 25.
    for t, L in ((.72, 4.5), (.83, 9), (.94, 3.5), (1.03, 6.5)): stalactite(P_(t)+V3((0, -.4, -2.2)), L*1.15, .75, 'porcelaine')

# ================= 5. suspentes, toutes différentes
# a. bielle dépareillée, portée par une platine haute, qui tient la ligne du haut
platine(-137, 50, 7, 9, 'tole_rouillee')
B0, B1 = V3((-137, -2.4, 50)), V3((-126, -11, 34.5)); d = B1-B0
u(plaque('Bielle_recup', [capsule(d.length, 3.6, 2.8), cercle(0, 0, 1.4, 8), cercle(d.length, 0, 1.2, 8)], 1.5, base3(B0, d, (0, -1, .5)), 'fonte', .25), .55, .6)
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
        u(tuyau('Maillon', [c+d*L*cos(t)+e*1.3*sin(t) for t in np.linspace(0, 2*pi, 6)], .5, 'fer_noir', lisse=False, n=4, bouts=False), .35)
manchon((165, YT, 30), UX, 3.3, 2.2, 'fer_noir')
# c. feuillard de tôle cintré autour du calorifugé
for x in (-119, 92):
    u(balayage('Feuillard', coudes([(x, -.3, 10), (x, -8, 7), (x, -16.6, 3), (x, -16.8, -3), (x, -10, -7), (x, -.3, -11)], 1.6), rectangle(3.4, .6), 'fer_blanc' if x < 0 else 'tole_rouillee', haut=UX), .45)
    for z in (10, -11): v((x, -.8, z), -UY, .7)
# d. tige filetée et étrier sous la ligne du milieu
platine(145, -19, 5, 5, vis=1)
u(barre('Tige_filetee', (145, -1, -19), (141, YT, -5.6), .7, 'acier', .1, 6), .5)
for t in (.22, .32, .78, .86): manchon(V3((145, -1, -19)).lerp(V3((141, YT, -5.6)), t), (-4, -10, 13.4), 1.35, .9, 'laiton_mat', 6, ri=.5)
manchon((141, YT, 0), UX, 5.6, 2.2, 'fer_noir', 9)
# e. cornières de récupération : deux montants vissés au mur, des étriers vers chaque ligne
for x, z0, z1 in ((-47, -38, 37), (72, -41, 16)):
    u(bloc('Corniere', (x, -.9, (z0+z1)/2), (3.6, 1.8, z1-z0), 'fer_noir'), .6); u(bloc('Aile', (x-1.6, -2.4, (z0+z1)/2), (.6, 3, z1-z0-2), 'fer_noir'), .6)
    for z in (z0+2.5, z1-2.5): v((x+.4, -1.9, z), -UY, .75)
    for z in (-30, 0, 30):
        if z+4 > z1: continue
        yt, zz = (-4.2, -31.8 if x < 0 else -34.3) if z < 0 else (YT, z)
        r = 2.5 if z else 5.4
        u(barre('Bras_etrier', (x, -1, zz-r-.5), (x, yt, zz-r-.5), .75, 'acier', .1, 5), .5)
        fil([(x, yt, zz-r-.5), (x, yt-r, zz-r*.2), (x, yt-r*.6, zz+r*.85), (x, yt+r*.4, zz+r*.95)], .42, 'acier', .45, 'Etrier')

# prises d'abonnés : petits tubes qui quittent une ligne en biais et percent le mur
def client(x0, z0, x1, z1, mat, y=-20.):
    manchon((x0, YT, z0), UX, 3.4, 4.2, 'laiton', suie=.3)
    A, B = V3((x0, y, z0+(3 if z1 > z0 else -3))), V3((x1, y, z1)); tube([(x0, YT-1.5, z0), A, B, (x1, -.5, z1)], 1.35, mat, 3.5, 'Client', .45, n=5)
    C_ = A.lerp(B, .42); manchon(C_, B-A, 2.3, 4.0, 'bronze', 6, ri=1.0); u(barre('Carre_client', C_+V3((0, -1.6, 0)), C_+V3((0, -4.6, 0)), .7, 'laiton', .1, 4), .1)
    u(tour('Rosette', [(3.4, 0), (3.0, 1.2), (1.0, 2.0)], repere((x1, 0, z1), -UY), 'fonte', 6), .5)
client(-152, 30, -112, 13, 'cuivre'); client(20, -30.6 if False else 0, 46, 19, 'tole_rouillee', -21.); client(122, 0, 98, -21, 'cuivre', -19.); client(-30, 0, -12, -20, 'zinc', -19.)

# ================= 6. manomètre sur la ligne du milieu, cendre
tube([(-92, -13, -1), (-92, -20, -9), (-92, -23, -15)], .9, 'cuivre', 2.5, 'Prise_mano', n=6)
manchon((-92, YT, 0), UX, 5.6, 4.0, 'laiton', 10, suie=.2)
FM = repere((-92, -24.6, -16), -UY)
u(tour('Boitier', [(0, -1.2), (5.7, -1.2), (5.9, 2.4), (5.1, 2.6), (4.9, 1.6)], FM, 'laiton', 12), .2)
u(tour('Email', [(5.0, 1.6), (0, 1.6)], FM, 'email_blanc', 12), .3)
for k in range(9):
    a = math.radians(225-k*33.75); rm = 'encre_rouge' if k > 6 else 'encre'
    bloc('Graduation', (3.9*cos(a), 3.9*sin(a), 1.68), (1.3, .35, .1), rm, FM@Matrix.Translation((3.9*cos(a), 3.9*sin(a), 0))@Matrix.Rotation(a, 4, 'Z')@Matrix.Translation((-3.9*cos(a), -3.9*sin(a), 0)))
AIG = maillage('Aiguille', [(-1.2, -.3, 0), (4.3, 0, 0), (-1.2, .3, 0)], [(0, 1, 2)], 'encre'); AIG.matrix_world = FM@Matrix.Rotation(math.radians(100), 4, 'Z')@Matrix.Translation((0, 0, 1.85)); oscillant(AIG, .05, 7.)
u(tour('Axe', [(.6, 1.6), (0, 2.3)], FM, 'laiton', 6), .1)
u(barre('Dos_mano', (-92, -22, -14.6), (-92, -23.8, -16), 1.5, 'laiton', .2, 7), .2)
manchon((-92, -22, -12), (0, -.5, -.87), 1.8, 2.2, 'laiton', 6, ri=.7)
for x0, x1, y, z, e in ((-160, -137, -11, 5.0, .7), (-102, -68, -11, 4.6, 1.1), (62, 89, -11, 4.6, .9), (-3, 16, -11, 32.0, .7), (-134, -120, -11, 31.9, .8)):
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
boite_col((0, -8.5, 0), (360, 17, 70)); boite_col((0, -26, 45), (144, 9, 7)); boite_col((126, -23, 49), (62, 8, 8))
def repos(t):
    a = .5-.5*cos(2*pi*t); placer(DIL, dx=.6*a); tourner(CH, x=1.2*onde(t, 2)); tourner(BM, y=0.)
def peur(t):                                     # coup de bélier : secousse de six images (cycle de 48), puis amortie
    k = t*48
    env = 1. if k < 6 else math.exp(-(k-6)/5.)
    if k > 30: env = 0.
    s = sin(pi*k*.9)*env
    placer(DIL, dx=.6*env, dz=.9*s); tourner(BM, y=1.6*s, x=.7*s); tourner(CH, x=14*s)
def froid(t):
    placer(DIL, dx=-.3+.1*onde(t)); tourner(BM, y=.3*onde(t)); tourner(CH, x=.5*onde(t))
cycle('repos', 6., repos); cycle('peur', 2., peur); cycle('froid', 8., froid)

vapeur((XC+1, -20, 40), (.3, -1, .4), .3, .04, .35, 'vapeur', .5)      # buée à la jambe aval
vapeur((46, -21.3, -55), (0, 0, -1), .5, .012, .2, 'goutte', .7)
vapeur((29, -14, -3), (.2, -1, .5), .2, .05, .25, 'vapeur', .25)        # la brèche dans la laine
vapeur((150, -24, 44), (0, 0, -1), .25, .012, .2, 'goutte', .25)
ancre('interaction', (XC, -18, 30), (0, -1, 0), action='serrer_collier')
for p in ((-XC, -15, 26.5), (96, -15, 26.5), (-126, -15, 27)): ancre('accroche', p, (0, -1, 0), sorte='mousse')
CHEM = [('a', -180), ('b', -126), ('c', -70), ('d', 0), ('e', 70), ('f', 130), ('g', 180)]
for i, (n, x) in enumerate(CHEM):
    ancre('chemin', (x, -11, 33), (0, -1, 0), id=n, liens=','.join(CHEM[j][0] for j in (i-1, i+1) if 0 <= j < len(CHEM)))

exporter(dict(titre='Lierre de tuyaux, courant', resume='Trois mètres soixante de réparations empilées : le tube brun au mur, la laine rapiécée, le contournement clair par-dessus, et un bras mort givré.',
              espece='BES-FLO-LIER', fiche='docs/bestiaire/flore-mecanique/lierre-de-tuyaux.md', raccord=dict(x=180, y=-11, z=[-30, 0, 30], rayon_bride=5.2)),
         au_sol=False, taille=(360, 42, 110), tolerer=('Texte', 'Rature', 'Graduation', 'COL'))
