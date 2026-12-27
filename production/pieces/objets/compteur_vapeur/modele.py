# Compteur de vapeur mural à turbine et tambours (ENE-VAP-CPT) : on le relève, on le plombe, on paie.
# Énergie : la vapeur du réseau elle-même. Transformation : le jet de la tuyère pousse la roue à augets sous verre,
# l'arbre sort par un presse-étoupe, vis sans fin puis trois trains d'engrenages, report sur cinq tambours en thermes.
# Chaleur perdue : purge de condensat sous la chambre (goutte), calorifuge sur le départ. Entretien : releveur, plombs, robinet d'arrêt.
# Repère : dos en y = 0 (mur), z = 0 aux brides de raccord du bas.
import sys, os, math; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
demarrer('compteur_vapeur', 'objet')


# ------------------------------------------------------------ outils sobres (budget : 6 500 triangles)
from meca import ENGRENAGES
def vis(p, n, r=.3, mat='acier', tete='carree', rondelle=False):
    F = repere(p, n, (p[0]*7+p[2]*13) % 3.1)
    V = [(a*r*s_, b*r*s_, z) for z, s_ in ((-r*.45, 1.0), (r*1.1, .82)) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    maillage('Vis', V, [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], mat, lisse=20.).matrix_world = F
    if tete == 'fendue': maillage('Fente', [(-r, -r*.18, r*1.18), (r, -r*.18, r*1.18), (r, r*.18, r*1.18), (-r, r*.18, r*1.18), (0, 0, r*.6)], [(0, 1, 2, 3), (0, 1, 4)], 'trou').matrix_world = F

def barre(nom, a, b, r, mat, bv=0, n=6): return tour(nom, [(0, 0), (r, 0), (r, (V3(b)-V3(a)).length), (0, (V3(b)-V3(a)).length)], repere(V3(a), V3(b)-V3(a)), mat, n)
import base as _base
def boite(nom, centre, dims, mat, biseau=.1, Mx=None, sans=''):
    return _base.boite(nom, centre, dims, mat, 0 if min(dims) < 1.5 else biseau, Mx, sans)

# poinçons : lettres à traits droits (grille 4 x 6), comme frappées au burin
G = dict(B='00 06 36 45 44 33 03|33 42 41 30 00', A='00 04 26 44 40|02 42', C='45 36 16 05 01 10 30 41', D='00 06 26 44 42 20 00', E='46 06 00 40|03 33', F='46 06 00|03 33',
    G='45 36 16 05 01 10 30 41 43 23', H='00 06|40 46|03 43', I='10 30|20 26|16 36', L='06 00 40', M='00 06 23 46 40', N='00 06 40 46',
    O='01 05 16 36 45 41 30 10 01', P='00 06 36 45 44 33 03', R='00 06 36 45 44 33 03|23 40', T='06 46|26 20', U='06 01 10 30 41 46',
    V='06 20 46', Y='06 23 46|23 20')
G.update({'0':'01 05 16 36 45 41 30 10 01', '1':'04 26 20|10 30', '2':'05 16 36 45 44 00 40', '3':'06 46 23 33 42 41 30 10 01',
    '4':'30 36 02 42', '5':'46 06 03 33 42 41 30 00', '6':'36 14 02 01 10 30 41 42 33 03', '7':'06 46 10', '8':'13 04 05 16 36 45 44 33 13 02 01 10 30 41 42 33',
    '9':'10 32 44 45 36 16 05 04 13 43', '-':'13 33', ':':'21 22|24 25', '=':'02 42|04 44', 'h':'00 06|03 23 32 30', 't':'16 11 20 30|04 34',
    '°':'14 16 36 34 14', 'k':'00 06|34 01 30', 'g':'32 12 03 14 34 31 20 10', '|':'20 26', 'É':'45 05 00 40|03 33|17 38'})
def poincon(txt, Mx, h, mat='encre', ep=.09, z=.04):
    u = h/6; av = 5.6*u; x0 = -(len(txt)*av-1.6*u)/2; w = h*ep; V = []; Q = []
    for i, c in enumerate(txt):
        for trait in G.get(c, '').split('|'):
            P = [(x0+i*av+int(q[0])*u, (int(q[1])-3)*u) for q in trait.split()]
            for a, b in zip(P, P[1:]):
                dx, dy = b[0]-a[0], b[1]-a[1]; l = math.hypot(dx, dy) or 1; dx, dy = dx/l*w/2, dy/l*w/2; k = len(V)
                V += [(a[0]-dx+dy, a[1]-dy-dx, z+.08), (b[0]+dx+dy, b[1]+dy-dx, z+.08), (b[0]+dx-dy, b[1]+dy+dx, z+.08), (a[0]-dx-dy, a[1]-dy+dx, z+.08)]; Q.append((k, k+1, k+2, k+3))
    k = len(V); x, y = min(V, key=lambda q: q[0]**2+q[1]**2)[:2]; V += [(x, y, z+.08), (x+w, y, z+.08), (x+w/2, y+w/2, z-.3)]; Q.append((k, k+1, k+2))    # fond du coup de poinçon
    o = maillage('Poincon', V, Q, mat); o.matrix_world = Mx; return o
def plaquette(p, n, lignes, w, h, mat='laiton'):
    Mp = base3(p, UZ.cross(V3(n)), n); boite('Plaque', (0, 0, 0), (w, h, .25), mat, .08, Mx=Mp)
    for i, (t, s) in enumerate(lignes): poincon(t, Mp @ Matrix.Translation((0, h*(.5-(i+.5)/len(lignes))*.82, .08)), s, ep=.13)
    for sx in (-1, 1): vis(Mp @ V3((sx*(w/2-.55), 0, .1)), n, .22, 'acier')

# roue dentée légère, inscrite au registre du contrôle comme les autres
def pignon(nom, m, z, ep, Mx, mat, tours):
    V = []; Q = []; rp = m*z/2; ra = rp+m; rf = rp-1.2*m; ri = .3; N = 4*z
    for i in range(N):
        t = math.tau*(i//4+(-.34, -.15, .15, .34)[i % 4])/z; r = (rf, ra, ra, rf)[i % 4]
        for rr, zz in ((r, -ep/2), (r, ep/2), (ri, ep/2)): V.append((rr*math.cos(t), rr*math.sin(t), zz))
    for i in range(N):
        a = 3*i; b = 3*((i+1) % N); Q += [(a, b, b+1, a+1), (a+1, b+1, b+2, a+2)]
    o = maillage(nom, V, Q, mat, lisse=30.); o.matrix_world = Mx
    ENGRENAGES.append(dict(o=o, m=m, z=z, ep=ep, tours=tours, M=Mx.copy())); pv = rotor(o, tours)
    return pv
def report(Mx, etages, tours):
    axes = [Mx]; w = tours; ph = 0.; dz = 0.; mats = ('laiton', 'laiton_mat', 'cuivre')
    for k, (m, z1, z2, an) in enumerate(etages):
        A = axes[-1] @ Matrix.Translation((0, 0, dz)); pignon('Menante', m, z1, 1.0, A @ Matrix.Rotation(ph, 4, 'Z'), 'acier', w)
        B, p2 = engrener(A, m, z1, z2, an, ph); w = -w*z1/z2; pignon('Menee', m, z2, .85, B @ Matrix.Rotation(p2, 4, 'Z'), mats[(k+1) % 3], w)
        ph = p2; axes.append(B @ Matrix.Translation((0, 0, -dz))); dz += 1.15
    return axes
def bride_(p, d, r):
    F = repere(p, d); tour('Bride', [(r*.9, -.9), (r*1.55, -.9), (r*1.55, .9), (r*.9, .9)], F, 'fonte', 8)
    for k in range(2):
        a = k*math.pi+.5; vis(F @ V3((r*1.28*math.cos(a), r*1.28*math.sin(a), .9)), V3(d), .34, 'acier')

def face(x, y, z): return base3((x, y, z), UX, -UY)            # repère face à la rue : X droite, Y haut, Z vers l'avant
def mur(x, z): return repere((x, 0, z), -UY)

# ------------------------------------------------------------ platine de fonte : quatre oreilles scellées
pl = [(-14, 5), (14, 5), (16, 8), (16, 63), (13, 66), (-13, 66), (-16, 63), (-16, 8)]
plaque('Platine', [pl], 1.6, face(0, -.8, 0), 'fonte', .35)
for x in (-18.2, 18.2):
    for z in (48, 66.0):
        plaque('Oreille', [[(-3, -2.4), (3, -2.4), (3, 2.4), (-3, 2.4)]], 1.2, face(x*.93, -.7, z), 'fonte', 0)
        vis((x*.96, -1.3, z), -UY, .95, 'acier' if (x > 0 and z > 60) else 'fer_noir', 'fendue' if (x > 0 and z > 60) else 'carree')

for z in (15.0, 50.0):
    for x in (-14.3, 14.3): vis((x, -1.6, z), -UY, .45, 'fer_noir')

# ------------------------------------------------------------ coffre des tambours
ZT, YT, RT = 58.0, -7.0, 4.6
for s in (-1, 1):
    plaque('Joue', [[(1.5, -7.2), (11.6, -7.2), (13.2, -4.5), (13.2, 4.5), (11.6, 7.2), (1.5, 7.2)]], 1.6, base3((s*14.2, 0, ZT), -UY, UX), 'fonte', .35)
boite('Fond_coffre', (0, -7, 51.4), (29.6, 11.4, 1.4), 'fonte', .3)
# capot bombé de laiton mat
prof = [(-15.6, 0), (-15.6, 1.0), (-12, 2.9), (-6, 4.0), (0, 4.3), (6, 4.0), (12, 2.9), (15.6, 1.0), (15.6, 0)]
plaque('Capot', [prof], 11.6, face(0, -7.4, 64.8), 'laiton_mat', .3)
# châssis avant à fenêtre
plaque('Lunette', [[(-15.2, -7.3), (15.2, -7.3), (15.2, 7.3), (-15.2, 7.3)], rectangle(25.0, 7.4, 1.0)], 1.1, face(0, -13.2, ZT), 'laiton', .28)
boite('Vitre', (0, -12.75, ZT), (25.6, .2, 8.0), 'verre', 0)
for x in (-13.8, 13.8):
    for z in (-5.8, 5.8): vis((x, -13.75, ZT+z), -UY, .42, 'bronze', 'fendue', False)

def chiffre(d, x, phi, mat='encre', h=3.7):
    n = V3((0, -math.cos(phi), math.sin(phi))); p = V3((x, YT, ZT))+n*(RT-.07)
    o = poincon(str(d % 10), base3(p, UX, n), h, mat, .17)
    return o
VAL = (0, 4, 1, 7)
for i, v in enumerate(VAL):
    x = -9.8+i*4.9
    tour('Tambour', [(0, -2.2), (RT, -2.2), (RT, 2.2), (0, 2.2)], repere((x, YT, ZT), UX), 'email_blanc', 16)
    for k in (0, -1): chiffre(v+k, x, -k*.72)
# tambour des unités : rouge, il tourne
x = 9.8
o = tour('Tambour_u', [(0, -2.2), (RT, -2.2), (RT, 2.2), (0, 2.2)], repere((x, YT, ZT), UX), 'peinture_rouge', 16)
pu = rotor(o, .03); attacher([chiffre(k, x, k*2*math.pi/10, 'email_blanc', 2.7) for k in range(10)], pu)
barre('Axe_tambours', (-14, YT, ZT), (14, YT, ZT), .55, 'acier_poli', n=8)
poincon('th', face(13.8, -13.73, 58), 1.4, ep=.14)
boite('Index', (-12.9, -13.8, ZT), (1.6, .2, .45), 'peinture_rouge', .05)

# ------------------------------------------------------------ chambre de turbine sous verre
ZC = 26.0
F = mur(0, ZC)
tour('Chambre', [(0, 1.4), (12.2, 1.4), (13, 2.6), (13, 5.2), (12.3, 5.8), (12.3, 14.4), (13, 15.0), (13, 16.0), (10.4, 16.0), (10.4, 4.6), (0, 4.6)], F, 'fonte', 16)
tour('Fond_chambre', [(10.3, 4.7), (0, 4.7)], F, 'laiton_mat', 20)
tour('Couronne', [(12.9, 15.6), (13.3, 17.0), (12.5, 17.9), (10.7, 17.9), (10.2, 17.2), (10.2, 15.6)], F, 'laiton', 16)
tour('Hublot', [(10.4, 17.4), (8.8, 19.8), (6.0, 21.4), (3.0, 22.3), (0, 22.6)], F, 'verre', 14)
for k in range(6):
    a = math.pi/6+k*math.pi/3
    vis((11.75*math.cos(a), -17.95, ZC+11.75*math.sin(a)), -UY, .55, 'acier' if k != 4 else 'cuivre', 'carree')
# roue à augets
o = tour('Roue_turbine', [(0, 6.0), (4.3, 6.0), (4.3, 7.6), (2.4, 8.4), (2.4, 14.4), (1.2, 15.4), (0, 15.5)], F, 'laiton', 10)
rt = rotor(o, .9)
augets = []
for k in range(10):
    a = k*math.pi/5
    prof = [(3.6, -.25), (6.0, -.5), (8.2, .1), (9.5, 1.5)]
    V = []; Q = []
    for r, t in prof:
        for dr in (0, .38):
            u = a+(t+dr)/r
            V += [tuple(F @ V3((r*math.cos(u), r*math.sin(u), z))) for z in (7.0, 13.2)]
    for i in range(3):
        b = i*4; c = b+4
        Q += [(b, c, c+1, b+1), (b+2, b+3, c+3, c+2), (b+1, c+1, c+3, b+3), (b, b+2, c+2, c)]
    Q += [(12, 14, 15, 13)]
    augets.append(maillage('Auget', V, Q, 'laiton' if k != 6 else 'cuivre', lisse=30.))
attacher(augets, rt)
barre('Arbre_roue', (0, -4.0, ZC), (0, -16.0, ZC), .6, 'acier_poli', n=6)
vis((0, -15.55, ZC), -UY, .7, 'acier_poli', 'carree', False)
# tuyère : elle prend l'arrivée à gauche et lance le jet sous la roue
barre('Tuyere', (-11.6, -11.2, ZC-1.0), (-8.0, -11.2, ZC-6.0), 1.25, 'bronze', n=10)
barre('Bec_tuyere', (-8.0, -11.2, ZC-6.0), (-5.8, -11.2, ZC-7.8), .65, 'bronze', n=8)

# ------------------------------------------------------------ arrivée à gauche, départ à droite
R = 2.1
XA, XD, YP = -17.2, 17.2, -10.6
tuyau('Conduite', coudes([(XA, YP, 1), (XA, YP, ZC), (-11.6, YP, ZC)], 3.4), R, 'cuivre', lisse=False, n=8)
tuyau('Conduite', coudes([(11.6, YP, ZC), (XD, YP, ZC), (XD, YP, 1)], 3.4), R, 'cuivre', lisse=False, n=8)
for p, d in (((XA, YP, .9), UZ), ((XD, YP, .9), UZ), ((-13.6, YP, ZC), UX), ((13.6, YP, ZC), UX)): bride_(p, d, R)
VZ = 12.5
tour('Corps_vanne', [(R, -4.0), (R*1.4, -3.4), (R*1.05, -2.6), (R*1.55, -1.0), (R*1.55, 1.0), (R*1.05, 2.6), (R*1.4, 3.4), (R, 4.0)], repere((XA, YP, VZ), UZ), 'laiton', 10)
tour('Chapeau_vanne', [(R*1.1, 1.8), (R*1.1, 4.0), (R*1.35, 4.2), (R*1.35, 5.0), (.8, 5.4), (.3, 7.0)], mur(XA, VZ) @ Matrix.Translation((0, 0, -YP)), 'laiton_mat', 8)
HV = V3((XA, YP-R*4.6, VZ))          # volant d'arrêt à quatre rais, peint au minium
tuyau('Volant', [HV+V3((4.3*math.cos(a), 0, 4.3*math.sin(a))) for a in np.linspace(0, math.tau, 13)], .46, 'peinture_rouge', lisse=False, n=5, bouts=False)
for k in range(2):
    d = V3((math.cos(k*math.pi/2), 0, math.sin(k*math.pi/2)))*4.3; barre('Rai_volant', HV-d, HV+d, .3, 'peinture_rouge', n=4)
barre('Tige_vanne', HV, (XA, YP-6.0, VZ), .42, 'acier_poli', n=6)
tour('Ecrou_volant', [(0, -.9), (1.05, -.9), (1.05, .7), (0, .7)], repere((XA, YP-R*4.6, VZ), -UY), 'acier', 6)
# la peinture du volant usée là où la main le prend
tuyau('Poli_volant', [(XA+4.4*math.cos(a), YP-R*4.6-.05, 12.5+4.4*math.sin(a)) for a in np.linspace(.1, 1.5, 6)], .42, 'acier_poli', lisse=False, n=5)
# manomètre : réglé pour 10 bar, l'aiguille marque 8, on paie le kilo plus cher
tuyau('Prise_mano', [(XA, YP, ZC), (XA, YP, 35.0), (XA-.2, -10.0, 39.6)], .7, 'cuivre', lisse=False, n=5)
Mc = face(XA-.2, -9.0, 43.0)
tour('Boitier', [(3.9, -1.8), (4.2, -1.2), (4.2, 1.2), (3.6, 1.4), (3.6, .6)], Mc, 'laiton', 12)
tour('Email', [(3.7, .72), (0, .72)], Mc, 'email_blanc', 12)
tour('Dos_mano', [(0, -1.8), (3.9, -1.8)], Mc, 'fonte', 12)
for k in range(9):
    a = math.radians(225-270*k/8)
    maillage('Grad', [(r*math.cos(a+d), r*math.sin(a+d), h) for r, d, h in ((2.3, -.045, .82), (3.3, -.032, .82), (3.3, .032, .82), (2.3, .045, .82), (2.8, 0, .55))], [(0, 1, 2, 3), (0, 1, 4)], 'encre_rouge' if k > 5 else 'encre').matrix_world = Mc
a10 = math.radians(225-270*10/16)    # l'index rouge marque 10 bar, l'aiguille 8 : on paie le kilo plus cher
maillage('Index_10', [(r*math.cos(a10+d), r*math.sin(a10+d), .8) for r, d in ((1.6, -.11), (3.55, -.05), (3.55, .05), (1.6, .11))], [(0, 1, 2, 3)], 'peinture_rouge').matrix_world = Mc
a = math.radians(225-270*8/16)
o = maillage('Aiguille', [(-.9, -.22, 0), (2.9, 0, 0), (-.9, .22, 0)], [(0, 1, 2)], 'encre'); o.matrix_world = Mc @ Matrix.Translation((0, 0, .88)) @ Matrix.Rotation(a, 4, 'Z'); oscillant(o, .02, 4)
barre('Pivot_mano', Mc @ V3((0, 0, .6)), Mc @ V3((0, 0, 1.15)), .4, 'laiton', n=6)
tour('Vitre_mano', [(3.65, 1.25), (2.0, 1.65), (0, 1.8)], Mc, 'verre', 14)
barre('Col_mano', (XA-.2, -1.4, 43), (XA-.2, -7.4, 43), 1.4, 'laiton_mat', n=8)

# départ calorifugé, et un collier de fortune sur la fuite
tour('Calorifuge', [(R+.05, 0), (R+.95, .35), (R+1.0, 8.6), (R+.05, 9.0)], repere((XD, YP, 7.0), UZ), 'laine_laitier', 14,
     mod=lambda a, k: np.where((k == 1) | (k == 2), .12*np.sin(a*3+k), 0.))
for z in (8.4,):
    tour('Lien', [(R+.9, -.18), (R+1.2, 0), (R+.9, .18)], repere((XD, YP, z), UZ), 'fer_noir', 14)
boite('Collier_fuite', (XD, YP, 19.5), (5.2, 5.2, 2.8), 'zinc', .9)
for s in (-1, 1):
    boite('Oreille_collier', (XD+s*.0, YP-3.1, 19.5+s*.0), (.8, 1.4, 2.6), 'zinc', .15) if s == 1 else None
vis((XD, YP-3.85, 19.5), -UY, .5, 'bronze', 'fendue')
vapeur((XD-2.2, YP-1.5, 21.0), (-.5, -.8, .4), .15, .03, .3, 'vapeur', rythme=.6)

# purge de condensat sous la chambre : la chaleur perdue goutte là
barre('Purge', (3.5, -10.6, ZC-11.2), (3.5, -10.6, ZC-15.2), .8, 'laiton', n=8)
tour('Noix_purge', [(0, -1.0), (1.2, -.7), (1.2, .7), (0, 1.0)], repere((3.5, -10.6, ZC-14.0), UZ), 'bronze', 8)
barre('Cle_purge', (3.5, -11.5, ZC-14.0), (3.5, -13.8, ZC-14.0), .35, 'acier', n=6)
boite('Poignee_purge', (3.5, -14.0, ZC-14.0), (2.6, .6, .8), 'acier_poli', .2)
vapeur((3.5, -10.6, ZC-15.4), (0, 0, -1), .2, .01, .4, 'goutte', rythme=.3)

# ------------------------------------------------------------ transmission : presse-étoupe, vis sans fin, trois trains
XW = -12.0; ZR = 45.3
tour('Presse_etoupe', [(1.9, 0), (1.9, 1.8), (1.3, 2.2), (1.3, 3.4), (.7, 3.7)], repere((XW, -6.0, 32.5), UZ), 'laiton', 8)
boite('Bossage_pe', (XW+2.2, -5.8, 33.2), (4.2, 3.0, 3.0), 'fonte', .5)
barre('Arbre_vis', (XW, -6.0, 35.5), (XW, -6.0, 50.9), .45, 'acier_poli', n=8)
tuyau('Filet', [(XW+.75*math.cos(a), -6.0+.75*math.sin(a), 43.6+a*.85/math.tau) for a in np.linspace(0, math.tau*3, 16)], .24, 'acier', lisse=False, n=4)
boite('Palier_vis', (XW, -3.8, 49.0), (2.0, 4.6, 1.4), 'bronze', .3)
# roue de la vis, calée derrière le premier pignon
XG = -9.2
tour('Roue_vis', [(.4, -.55), (2.5, -.55), (2.5, .55), (.4, .55)], mur(XG, ZR) @ Matrix.Translation((0, 0, 6.0)), 'bronze', 30,
     mod=lambda a, k: np.where((k == 1) | (k == 2), .28*(np.floor(a/math.tau*30+.5) % 2), 0.))
axes = report(face(XG, -7.6, ZR), [(.2, 12, 24, 0.0), (.2, 12, 22, -.12)], .5)
for i, A in enumerate(axes):
    p = A.translation
    barre('Entretoise_axe', (p.x, -1.4, p.z), (p.x, -7.2, p.z), .65, 'fer_noir', bv=0, n=5)
    barre('Arbre', (p.x, -6.8, p.z), (p.x, -8.7-1.15*min(i, 1), p.z), .4, 'acier_poli', bv=0, n=5)
    vis((p.x, -8.7-1.15*min(i, 1), p.z), -UY, .42, 'bronze', 'carree', False)
p = axes[-1].translation
barre('Arbre_montant', (p.x, -6.6, p.z), (p.x, -6.6, 51.0), .45, 'acier_poli', n=8)
tour('Renvoi', [(0, -.8), (1.3, -.8), (.7, .6), (0, .6)], repere((p.x, -6.6, 49.8), UZ), 'laiton', 10)

# ------------------------------------------------------------ plaques, plombs, gestes du releveur
plaquette((-5.0, -1.7, 9.3), -UY, [('CIE VAPEUR', 1.3), ('N° 4471', 1.5), ('1 th = 1 kg', 1.1)], 13.6, 6.4)
boite('Siege_avis', (0, -13.8, 52.4), (19.0, .3, 1.7), 'email_blanc', .1)
poincon('PLOMB ROMPU : PLEIN DÉBIT', face(0, -13.89, 52.4), .76, 'encre_rouge', .16)

def plomb(a, b, c, mat='zinc'):
    A, B, C = V3(a), V3(b), V3(c)
    tuyau('Fil_plomb', [A, A.lerp(C, .5)+V3((0, -.5, -.4)), C, B.lerp(C, .5)+V3((0, -.5, -.4)), B], .11, 'acier', lisse=False, n=4)
    tour('Plomb', [(0, -.35), (1.0, -.35), (1.2, 0), (1.0, .35), (0, .4)], repere(C+V3((0, 0, -.9)), -UY), mat, 8)
    poincon('C', face(C.x, C.y-.36, C.z-.9), 1.1, ep=.18)
plomb((-13.8, -14.0, 63.8), (-13.8, -14.0, 52.2), (-15.9, -13.9, 57.0))
plomb((10.2, -17.8, ZC-5.9), (8.3, -17.8, ZC-8.3), (12.6, -18.4, ZC-9.6))
# traits de relève grattés dans la peinture de fonte : quatre et un en travers
poincon('||||', face(8.4, -1.61, 9.3), 2.6, 'acier_poli', .07, z=.01)
poincon('||', face(11.9, -1.61, 9.1), 2.6, 'acier_poli', .07, z=.01)
maillage('Barre_traits', [(-1.9, -.7, 0), (1.9, .5, 0), (1.9, .72, 0), (-1.9, -.48, 0), (0, 0, -.3)], [(0, 1, 2, 3), (0, 1, 4)], 'acier_poli').matrix_world = face(8.4, -1.63, 9.3)    # le cinquième trait barre les quatre
# pièce de tôle rapportée sur la platine, là où le givre l'a fendue

plaque('Piece_platine', [[(-3.4, -4.6), (2.8, -5.0), (3.4, 4.4), (-2.9, 4.9)]], .5, face(11.6, -1.7, 39.0), 'tole_rouillee', .12)
for x, z in ((9.4, 35.4), (13.8, 35.2), (14.2, 42.6), (9.8, 43.0)): vis((x, -2.0, z), -UY, .4, 'bronze' if z > 40 else 'acier', 'carree', False)

ancre('interaction', (0, -17, 58), (0, -1, 0), action='lire_compteur')
ancre('interaction', (XA, -18, 12.5), (0, -1, 0), action='fermer_robinet')
ancre('prise_vapeur', (XA, YP, 0), (0, 0, -1))

exporter(dict(titre='Compteur de vapeur', resume='compteur mural à turbine sous verre, report par engrenages sur tambours chiffrés, plombs et robinet', fiche='docs/energie/reseau-vapeur/comptage.md'),
         au_sol=False, taille=(45, 25, 70))
