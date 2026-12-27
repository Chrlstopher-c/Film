"""Burette d'huile de comptoir de l'huilier : elle remplit les burettes de 100 mL des clients (0,4 th, K-A09).
Énergie : la main qui lève l'anse. Transformation : on penche, l'huile quitte le corps par le pied du bec.
Mouvement : versement par le col de cygne ; l'air rentre par la vis d'évent. La pointe dépasse le plein, rien ne coule au repos.
Lecture : tube de verre en vases communicants et réglette à huit traits, un trait par burette vendue, plombée.
Chaleur perdue : aucune en propre, l'huile fige au froid et se réchauffe sur le comptoir. Entretien : bouchon vissé, pièce soudée, essuyage."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
demarrer('burette', 'objet')

R = 4.8                         # rayon du corps
def rad(a): return V3((math.cos(a), math.sin(a), 0))
def pol(r, a, z): return rad(a)*r + V3((0, 0, z))
FACE = -math.pi/2

# ------------------------------------------------------------ corps de fer-blanc, cabossé côté comptoir
def bosse(a, k):                # un choc sur l'arête du comptoir, à l'arrière gauche (écart de rayon en cm)
    d = np.arctan2(np.sin(a-2.35), np.cos(a-2.35))
    return np.where((k == 3) | (k == 4), -.38*np.exp(-(d/.35)**2), 0.)
tour('Corps', [(R, .9), (R, 3.4), (R, 6.2), (R, 8.6), (R, 13.4), (R-.25, 13.9), (3.9, 14.9), (2.6, 15.7), (2.0, 16.1), (2.0, 17.2)],
     repere((0, 0, 0), UZ), 'fer_blanc', 22, mod=bosse)
# pied lesté de laiton : il ne bascule pas quand le bec est plein
tour('Pied', [(0, 0), (5.7, 0), (5.95, .25), (5.95, .8), (5.35, 1.15), (5.1, 1.7), (4.7, 1.9)], repere((0, 0, 0), UZ), 'laiton_mat', 22)
# agrafures roulées (le corps est deux viroles serties)
for z, mat in ((13.45, 'laiton'), (7.4, 'fer_blanc')):
    tour('Jonc', [(R-.15, z-.3), (R+.2, z), (R-.15, z+.3)], repere((0, 0, 0), UZ), mat, 20)
# couture verticale à l'arrière
boite('Agrafe', (0, 0, 7.4), (.55, .35, 12.2), 'fer_blanc', .08, Mx=Matrix.Translation(pol(R+.02, math.pi/2+.55, 0)) @ Matrix.Rotation(.55, 4, 'Z'))

# ------------------------------------------------------------ col, bouchon à oreilles, évent
tour('Bague_col', [(1.9, 16.6), (2.45, 16.85), (2.45, 17.35), (1.9, 17.6)], repere((0, 0, 0), UZ), 'laiton', 14)
tour('Bouchon', [(2.05, 17.3), (2.35, 17.5), (2.35, 18.5), (1.9, 18.9), (.8, 19.1), (0, 19.15)], repere((0, 0, 0), UZ), 'laiton_mat', 14,
     mod=lambda a, k: np.where((np.floor(a/(2*math.pi)*14+.5) % 2 == 1) & ((k == 1) | (k == 2)), .14, 0.))
barre('Barrette', (-2.9, .5, 19.25), (2.9, -.5, 19.25), .3, 'acier', n=7)      # on serre à deux doigts
for s_ in (-1, 1):
    tour('Boule', [(0, -.55), (.45, -.35), (.55, 0), (.45, .35), (0, .55)], repere((s_*2.9, -s_*.5, 19.25), (s_, -s_*.17, 0)), 'laiton', 8)
vis((0, 0, 19.45), UZ, .4, 'laiton')                       # évent : un quart de tour pour verser

# ------------------------------------------------------------ bec en col de cygne, pris au bas du corps
bec = [V3(p) for p in ((4.2, 0, 2.6), (6.3, 0, 3.1), (7.5, 0, 4.6), (9.2, 0, 9.6), (11.4, 0, 15.8), (12.8, 0, 19.3), (14.4, 0, 21.15), (16.0, 0, 21.55), (17.4, 0, 20.7))]
P = lissage(np.array(bec, float), 26)
tuyau('Bec', P, .7, 'laiton', lisse=False, rayons=list(np.linspace(1.15, .34, len(P))), n=9)
def sur(z):                     # point et direction du bec à la cote z, dans sa partie montante
    i = next(i for i in range(1, len(P)) if P[i][2] >= z); A, B = V3(tuple(P[i-1])), V3(tuple(P[i]))
    return A.lerp(B, (z-A.z)/(B.z-A.z)), (B-A).normalized()
BOUT = V3(tuple(P[-1])); DB = (BOUT-V3(tuple(P[-2]))).normalized()
tour('Embase_bec', [(1.9, -.4), (1.95, .2), (1.35, .55), (1.1, 1.1)], repere((4.45, 0, 2.65), (1, 0, .12)), 'laiton_mat', 12)
tour('Manchon', [(.65, -.6), (1.18, -.4), (1.18, .4), (.65, .6)], repere(*sur(7.0)), 'fer_blanc', 10)   # bec recassé, manchonné
tour('Levre', [(.15, -.5), (.55, -.15), (.55, .12), (.15, .12)], repere(BOUT, DB), 'laiton_mat', 9)
tour('Trou_bec', [(.24, .1), (0, .17)], repere(BOUT, DB), 'trou', 8)
# goutte d'huile au bout, et son geste : essuyée d'un doigt, elle revient
tour('Goutte', [(0, -.55), (.24, -.34), (.2, -.1), (.06, .12)], repere(BOUT+V3((.05, 0, -.3)), UZ), 'bitume', 7)
# entretoise brasée : le bec long casserait à la base
barre('Entretoise', (3.6, 0, 14.6), sur(13.9)[0], .28, 'laiton_mat', n=6)
tour('Collier_bec', [(.62, -.4), (.95, -.3), (.95, .3), (.62, .4)], repere(*sur(13.9)), 'laiton_mat', 10)
tour('Patte_ent', [(.8, -.1), (.55, .35), (.3, .45)], repere((3.55, 0, 14.6), (1, 0, .55)), 'laiton_mat', 8)

# ------------------------------------------------------------ anse : feuillard de laiton, poignée polie par la main
anse = [(-4.3, 0, 13.0), (-5.8, 0, 14.9), (-7.9, 0, 15.2), (-9.3, 0, 13.6), (-9.5, 0, 9.5), (-8.9, 0, 5.8), (-7.0, 0, 3.9), (-4.5, 0, 3.6)]
S = [(-.75, -.2), (.75, -.2), (.75, .2), (-.75, .2)]
balayage('Anse', lissage(np.array(anse, float), 20), S, 'laiton', haut=UY)
balayage('Poli', lissage(np.array([(-9.32, 0, 13.3), (-9.52, 0, 11), (-9.45, 0, 9), (-9.05, 0, 6.5)], float), 8),
         [(-.8, -.24), (.8, -.24), (.8, .24), (-.8, .24)], 'acier_poli', haut=UY)   # la brasure à nu là où les doigts serrent
tour('Repose_pouce', [(0, -.1), (.95, 0), (.75, .35), (0, .45)], repere((-7.2, 0, 15.45), (-.1, 0, 1)), 'laiton_mat', 10)
for z, x in ((13.0, -4.9), (3.6, -5.0)):
    boite('Attache', (-4.85, 0, z), (.5, 2.4, 1.9), 'laiton_mat', .12)
    for s in (-1, 1): vis((-5.1, s*.8, z), -UX, .24, 'bronze' if z > 5 or s > 0 else 'acier', 'fendue', False)

# ------------------------------------------------------------ niveau : tube de verre et réglette plombée
YT = -(R+1.15); Z0, PAS = 2.55, 1.32; NIV = 5.0
def zt(k): return Z0+k*PAS
tour('Verre', [(.66, 2.2), (.66, 13.55)], repere((0, YT, 0), UZ), 'verre', 8)
tour('Huile', [(0, 2.3), (.5, 2.3), (.5, zt(NIV)-.12), (.3, zt(NIV)), (0, zt(NIV)-.05)], repere((0, YT, 0), UZ), 'bronze', 8)
for z, s in ((2.15, -1), (13.6, 1)):
    tour('Raccord', [(0, -.55), (.85, -.55), (.95, -.3), (.95, .3), (.85, .55), (0, .55)], repere((0, YT, z), UZ), 'laiton', 8)
    barre('Coude_niv', (0, -R+.25, z), (0, YT, z), .48, 'laiton', n=8)
    tour('Ecrou', [(.5, 0), (.9, .05), (.9, .55), (.5, .6)], repere((0, -R+.02, z), -UY), 'laiton_mat', 6)
vis((0, YT, 14.15), UZ, .3, 'bronze')                     # purge du tube
# réglette : huit traits, un par burette de 100 mL
boite('Reglette', (1.75, -(R+1.02), 7.9), (1.7, .28, 12.0), 'laiton_mat', .06)
for z in (2.15, 13.6):
    boite('Bride_regl', (.95, -(R+1.02), z), (1.0, .34, .7), 'laiton', .06)
for k in range(9):
    l = .85 if k % 2 == 0 else .55
    boite('Trait', (.98+l/2, -(R+1.17), zt(k)), (l, .06, .11), 'encre', 0)
    if k and k % 2 == 0: texte(str(k), base3((2.25, -(R+1.18), zt(k)-.55), UX, -UY), .8)
    if k < 8: boite('Demi', (1.18, -(R+1.17), zt(k)+PAS/2), (.4, .06, .06), 'encre', 0)
# index rouge : le vendeur le pose au niveau avant de servir ; un trait d'écart = une burette due
boite('Index', (1.75, -(R+1.14), zt(6)), (2.0, .24, .34), 'peinture_rouge', .05)
vis((2.55, -(R+1.24), zt(6)), -UY, .18, 'acier', 'fendue', False)
# plomb du vérificateur : la réglette déplacée d'un trait volerait une burette
vis((1.75, -(R+1.16), 13.5), -UY, .3, 'acier', 'fendue')
tuyau('Fil', [(1.75, -(R+1.4), 13.45), (2.7, -(R+1.5), 12.9), (2.95, -(R+1.0), 12.1)], .09, 'acier', n=4)
tour('Plomb', [(0, -.22), (.62, -.22), (.7, 0), (.62, .22), (0, .22)], repere((2.95, -(R+.95), 11.75), -UY), 'zinc', 9)
texte('F', base3((2.95, -(R+1.19), 11.75), UX, -UY), .6)

# ------------------------------------------------------------ plaque de tarif sur son siège plat
a = FACE-1.02; n = rad(a); t = V3((-n.y, n.x, 0))
boite('Siege', (0, 0, 0), (4.3, .9, 3.6), 'laiton_mat', .1, Mx=base3(pol(R-.2, a, 10.1), t, UZ))
plaque_id(pol(R+.3, a, 10.1), n, [('0,4 th', 1.0), ('LE TRAIT', .55), ('ENTAMÉ : DÛ', .42)], 3.9, 3.1, 'laiton')

# ------------------------------------------------------------ pièce soudée et rivetée sur un percement, à l'arrière
def plaq(nom, a0, a1, z0, z1, r, mat, m=7):
    V = []; F = []
    for i in range(m+1):
        u = a0+(a1-a0)*i/m; j = .18*math.sin(i*1.9)
        V += [tuple(pol(r, u, z0+j)), tuple(pol(r, u, z1-j*.6)), tuple(pol(R-.1, u, z0+j-.12)), tuple(pol(R-.1, u, z1-j*.6+.12))]
    for i in range(m):
        b = i*4; c = b+4
        F += [(b, c, c+1, b+1), (b+2, c+2, c, b), (b+1, c+1, c+3, b+3)]
    F += [(0, 1, 3, 2), (m*4, m*4+2, m*4+3, m*4+1)]
    maillage(nom, V, F, mat, lisse=35.)
plaq('Soudure', .42, 1.38, 3.3, 7.0, R+.1, 'zinc')
plaq('Piece', .52, 1.28, 3.65, 6.65, R+.22, 'cuivre')
for u in (.62, .9, 1.18):
    for z in (4.05, 6.25):
        p = pol(R+.2, u, z); rivets([tuple(p)], [tuple(rad(u))], .24, 'bronze')

# ------------------------------------------------------------ coulures nées du geste : l'huile descend du col, côté bec
def coulure(a, z_haut, z_bas, l):
    pts = []
    prof = ((z_haut, 2.05), (16.1, 2.0), (15.7, 2.6), (14.9, 3.9), (13.9, R-.25), (13.45, R+.2), (13.0, R), (11.0, R), (9.0, R), (7.4, R+.2), (6.0, R))
    prof = [(z, r) for z, r in prof if z >= z_bas]
    V = []
    for i, (z, r) in enumerate(prof):
        w = l*(1-.6*i/len(prof))/max(r, 2.0); u = a+.04*math.sin(i*2.3)
        V += [tuple(pol(r+.035, u-w/2, z)), tuple(pol(r+.035, u+w/2, z))]
    maillage('Coulure', V, [(2*i, 2*i+2, 2*i+3, 2*i+1) for i in range(len(prof)-1)], 'bitume', lisse=60.)
coulure(-.42, 16.3, 8.9, .42); coulure(-.3, 15.7, 13.0, .22)

# ------------------------------------------------------------ chaînette au comptoir : on ne l'emporte pas
def maillon(c, d, plan, L=1.05, l=.62):
    c, d = V3(c), V3(d).normalized(); w = d.cross(V3(plan)).normalized()
    pts = [c+d*(L/2*math.cos(k*2*math.pi/5))+w*(l/2*math.sin(k*2*math.pi/5)) for k in range(5+1)]
    tuyau('Maillon', [tuple(p) for p in pts], .13, 'acier', lisse=False, n=3, bouts=False)
tour('Collier_col', [(1.95, 15.95), (2.3, 16.1), (2.3, 16.4), (1.95, 16.5)], repere((0, 0, 0), UZ), 'fer_noir', 14)
q = math.pi/2+.9
boite('Oeil', (0, 0, 0), (.5, 1.0, .5), 'fer_noir', .08, Mx=base3(pol(2.45, q, 16.25), V3((-math.sin(q), math.cos(q), 0)), UZ))
chemin = [pol(2.85, q, 16.1), pol(4.3, q, 15.0), pol(R+.55, q, 13.3), pol(R+.45, q, 10), pol(R+.45, q, 6), pol(R+.75, q, 2.4), pol(6.4, q, .85), pol(7.1, q+.04, .2), pol(9.8, q+.2, .2)]
pts = [chemin[0]]
for A, B in zip(chemin, chemin[1:]):
    m = max(1, int((B-A).length/.2))
    pts += [A.lerp(B, (i+1)/m) for i in range(m)]
s = 0; last = pts[0]; k = 0; prev = pts[0]
for p in pts[1:]:
    s += (p-prev).length
    if s >= .85:
        d = p-last; mid = (p+last)/2; lat = d.cross(mid-V3((0, 0, mid.z)))
        if lat.length < 1e-3: lat = V3((0, 0, 1))
        plan = lat if k % 2 else d.cross(lat)
        maillon(mid, d, plan); last = p; s = 0; k += 1
    prev = p
# piton qui se visse sous le comptoir
fin = pts[-1]
tour('Piton', [(0, -.2), (1.15, -.2), (1.15, .2), (0, .25)], repere((fin.x, fin.y, .2), UZ), 'fonte', 9)
vis((fin.x, fin.y, .45), UZ, .4, 'acier', 'fendue', False)

# ------------------------------------------------------------ jeu
ancre('main', (-9.5, 0, 9.8), (-1, 0, 0), cote='droite')
ancre('interaction', (0, -9, 9), (0, -1, 0), action='lire_niveau')
exporter(dict(titre="Burette de comptoir", resume="Burette d'huilier en fer-blanc et laiton, bec en col de cygne, niveau à huit traits plombé."),
         taille=(0, 0, 22))
