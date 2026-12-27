"""Bras de forge n° 58, tenant de série V (BES-BRAS-FORGE).
Parti de forme : une mante de fer pendue à une potence rivetée. Épaule sous la poutre, coude haut lancé vers l'avant, avant-bras
qui revient, tenailles noires tendues vers l'enclume. Le bras a perdu son frappeur, le n° 57, parti à la refonte : la forge a boulonné
la masse du mort sur son propre poignet. Il tient et il frappe, seul.
Énergie : Veine 10 bar -> détendeur -> cylindre vapeur 253 mm -> piston d'huile 80 mm -> distributeur de tourelle -> vérins et moteurs à huile.
Chaleur perdue : retour des condensats, purge, cheminée de la boîte d'esprit. Entretien : graisseur, échelons au dos du poteau, clé carrée cachée.
Montage : tenailles horizontales à 0,89 m (enclume à 0,84 m), donc épaule à 2,85 m. Le poteau occupe les 60° que l'azimut de ±150° n'atteint jamais."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
demarrer('bras_de_forge', 'creature', tol=.12)
rad, deg = math.radians, math.degrees
import meca; _pl = meca.plaque                      # denture : chanfrein net sur les deux roues que l'on voit de près, arête vive ailleurs (il valait 5 000 triangles pour 0,2 mm)
meca.plaque = lambda nom, c, ep, Mx, mat, b=.05: _pl(nom, c, ep, Mx, mat, .09 if nom in ('Roue_repetiteur', 'Roue_poignet') else 0. if 'Couronne' in nom or 'Pignon' in nom else b)
ZS, L1, L2 = 285., 160., 140.                       # épaule, bras, avant-bras (fiche 4)
AZR = 42.; RP = 115.; ZP = 89.                      # azimut du réchaud ; poignet en prise : rayon, hauteur
def cin(r, z):
    """angles absolus du bras et de l'avant-bras pour un poignet au rayon r, à la hauteur z ; coude haut"""
    x, y = r, z-ZS; d = min(math.hypot(x, y), L1+L2-.1); a1 = math.atan2(y, x)+math.acos((L1*L1+d*d-L2*L2)/(2*L1*d)); return a1, math.atan2(y-L1*math.sin(a1), x-L1*math.cos(a1))
class Rep:
    """repère d'un membre dans son plan : u le long, w au-dessus, x en travers (x du monde)"""
    def __init__(s, o, a): s.o = V3(o); s.a = a; s.U = V3((0, -math.cos(a), math.sin(a))); s.W = V3((0, math.sin(a), math.cos(a)))
    def p(s, u, w, x=0.): return s.o+s.U*u+s.W*w+UX*x
    def m(s, u=0., w=0., x=0.): return base3(s.p(u, w, x), s.U, -UX)
    def pol(s, r, a, x=0.): return s.p(r*math.cos(rad(a)), r*math.sin(rad(a)), x)
arc = lambda x, y, r, a0, a1, n=6: [(x+r*math.cos(rad(a)), y+r*math.sin(rad(a))) for a in np.linspace(a0, a1, n)]
N0 = dict(r=92., z=122., tilt=-12., masse=14.)      # pose de repos
a1, a2 = cin(N0['r'], N0['z']); a4 = rad(N0['tilt'])
S = V3((0, 0, ZS)); F0 = Rep(S, 0); F1 = Rep(S, a1); E = F1.p(L1, 0); F2 = Rep(E, a2); W = F2.p(L2, 0); F3 = Rep(W, a4); H = F3.p(30, 20); F4 = Rep(H, a4+rad(N0['masse']))
_n = [0]
def _tri(): dg = bpy.context.evaluated_depsgraph_get(); return [(o.name.split('.')[0], sum(len(p.vertices)-2 for p in o.evaluated_get(dg).to_mesh().polygons)) for o in bpy.context.scene.objects if o.type in ('MESH', 'CURVE', 'FONT')]
def compte(nom, fin=False):
    """bilan des triangles par organe, seulement avec COMPTE=1"""
    if not os.environ.get('COMPTE'): return
    L = _tri(); t = sum(b for _, b in L); print(f'{nom:24s} {t-_n[0]:6d}  total {t}'); _n[0] = t
    if fin:
        d = {}
        for a, b in L: q = d.setdefault(a, [0, 0]); q[0] += 1; q[1] += b
        L = sorted(d.items(), key=lambda q: -q[1][1])[:75]; [print('   '.join(f'{n[:20]} {a}x={b}' for n, (a, b) in L[i:i+5])) for i in range(0, 75, 5)]

# ---------------- petits assemblages propres à la pièce, comptés au plus juste
arr = lambda p, b=.4, ferme=False: arrondir(p, b, 1, ferme)
def boulon(p, n, r=1.1, mat='acier'): return tour('Boulon', [(r*1.3,-.4), (r*1.3,r*.8), (r*.9,r*1.15), (0,r*1.15)] if r > 1.2 else [(r*1.3,-.4), (r*1.2,r), (0,r)], repere(p, n, (p[0]*7+p[2]*13) % 1.5), mat, 4)
def couronne(Mx, R0, n, r, z=0., mat='acier', a0=0.): nn = Mx.to_3x3()@UZ; [boulon(Mx@V3((R0*math.cos(a), R0*math.sin(a), z)), nn, r, mat) for a in a0+np.arange(n)*2*np.pi/n]
def clous(P, N, r=.95, mat='acier', nom='Rivets'):
    """rivets à tête bombée, douze facettes utiles par tête"""
    V, T = [], []
    for p, n in zip(P, N):
        Q = repere(p, n); b = len(V); V += [Q@V3((r*q*math.cos(a), r*q*math.sin(a), h)) for q, h in ((1.05,-.2), (.72,r*.5)) for a in np.arange(6)*1.0472]; T += [[b+i, b+(i+1) % 6, b+6+(i+1) % 6, b+6+i] for i in range(6)]+[[b+6+i for i in range(6)]]
    return maillage(nom, V, T, mat, lisse=70.)
def rang(a, b, n, k, r=.95, mat='acier'): a, b = V3(a), V3(b); return clous([a.lerp(b, t) for t in np.linspace(0, 1, k)], [V3(n)]*k, r, mat)
def tube(pts, r, mat, coude=0., n=7): return tuyau('Tube', coudes(pts, coude) if coude else pts, r, mat, lisse=False, n=n)
def brides(p, d, r, mat='fonte', n=6):
    F = repere(p, d); tour('Bride', [(r,-1.5), (r*1.75,-1.5), (r*1.75,-.15), (r*1.6,0), (r*1.75,.15), (r*1.75,1.5), (r,1.5)], F, mat, 14); couronne(F, r*1.42, n, .55, 1.5)
def manometre(Mx, r, maxi, rouge, val, anime=None):
    """cadran à douze divisions, boîtier de laiton, verre bombé"""
    tour('Boitier', [(0,-.6), (r*1.1,-.6), (r*1.1,r*.42), (r*1.18,r*.5), (r*1.1,r*.62), (r*.93,r*.6), (r*.93,r*.3)], Mx, 'laiton', 18); z = r*.36; tour('Email', [(r*.98,z), (0,z)], Mx, 'email_blanc', 14); tour('Verre', [(r*.97,r*.5), (r*.55,r*.62), (0,r*.66)], Mx, 'verre', 12); up = Mx.to_3x3().inverted()@UZ; au = math.atan2(up.y, up.x); an = lambda v: au+rad(135-270*v/maxi); tr = {False: [], True: []}
    for k in range(13): v = maxi*k/12; a = an(v); c, s_ = math.cos(a), math.sin(a); w = r*(.035 if k % 3 == 0 else .02); q = r*(.6 if k % 3 == 0 else .7); tr[v > rouge] += [(q*c-w*s_, q*s_+w*c, z-.03), (q*c+w*s_, q*s_-w*c, z-.03), (r*.88*c+w*s_, r*.88*s_-w*c, z+.14), (r*.88*c-w*s_, r*.88*s_+w*c, z+.14)]
    for k, L in tr.items():
        if L: maillage('Graduation', np.array(L), np.arange(len(L)).reshape(-1, 4), 'encre_rouge' if k else 'encre').matrix_world = Mx
    o = maillage('Aiguille', [(-.25*r,-.05*r,-.1), (.74*r,0,0), (-.25*r,.05*r,-.1), (0,0,-.5)], [(0,1,2), (0,3,1), (2,1,3)], 'encre'); o.matrix_world = Mx@Matrix.Rotation(an(val), 4, 'Z')@Matrix.Translation((0,0,z+.3)); oscillant(o, *anime) if anime else None
def vanne(p, d, n, r, rv, mat='laiton'):
    """vanne à soupape : corps, chapeau boulonné, volant de rayon rv"""
    p, n = V3(p), V3(n).normalized(); tour('Corps_vanne', [(r,-r*2.2), (r*1.6,-r*2.2), (r*1.6,-r*1.7), (r*1.15,-r*1.5), (r*1.7,-r*.5), (r*1.7,r*.5), (r*1.15,r*1.5), (r*1.6,r*1.7), (r*1.6,r*2.2), (r,r*2.2)], repere(p, d), mat, 14); G = repere(p, n); tour('Chapeau_vanne', [(r*1.2,r*.4), (r*1.2,r*2.2), (r*1.6,r*2.3), (r*1.6,r*2.8), (r*.6,r*3), (r*.5,r*4), (0,r*4)], G, mat, 12); couronne(G, r*1.3, 4, r*.16, r*2.75); c = p+n*r*5.4; F = repere(c, n); tuyau('Volant', [F@V3((rv*math.cos(a), rv*math.sin(a), 0)) for a in np.linspace(0, 2*np.pi, 17)], rv*.09, 'peinture_rouge', lisse=False, n=6, bouts=False); [barre('Bras_volant', F@V3((-rv*math.cos(a), -rv*math.sin(a), 0)), F@V3((rv*math.cos(a), rv*math.sin(a), 0)), rv*.06, 'peinture_rouge', n=5) for a in (.3, 1.35, 2.4)]; barre('Tige_vanne', c-n*r*2, c+n*r*.4, r*.3, 'acier_poli', n=6); boulon(c+n*r*.3, n, r*.28)
def articulation(p, r, L, mat='fer_noir', n=5, gr=True):
    """axe de travers complet : manchon, bagues de bronze, plaques d'arrêt boulonnées, graisseur"""
    p = V3(p); h = L/2; tour('Manchon', [(r*.8,-h), (r*.8,h)], repere(p, UX), mat, 16)
    for s in (1, -1):
        F = repere(p+UX*s*h, UX*s); tour('Bague', [(r*1.02,-2), (r*1.02,.1), (r*.88,.7), (r*.6,.7)], F, 'bronze', 20); tour('Axe', [(r*.72,.2), (r*.72,1.1), (r*.62,1.6), (0,1.6)], F, 'acier', 16); couronne(F, r*.46, n, max(.6, r*.085), 1.5, a0=.4)
    if gr: q = p+UX*(h-1.4)+UZ*r*.95; tour('Graisseur', [(.6,-.4), (.6,.6), (1.1,.8), (1.1,2.2), (.5,2.8), (0,2.8)], repere(q, UZ), 'laiton', 7)
def presse(p, q, D, tige, fut, piv, mat='fer_noir', cote=1, huile=True):
    """vérin entre p et q : fût de longueur fixe et tirants, presse-étoupe, tige polie, chapes ; tube d'huile rigide au flanc"""
    p, q = V3(p), V3(q); L = (q-p).length; r = D/2; b0 = r*.9; d = (q-p).normalized(); lat = UX*cote; F = repere(p, d); av = set(bpy.data.objects)
    tour('Fut', [(0,b0-.6), (r*1.18,b0-.6), (r*1.18,b0+r*.6), (r,b0+r*.7), (r,fut-r*.8), (r*1.2,fut-r*.7), (r*1.2,fut), (r*.8,fut+.3), (r*.8,fut+r*.3), (tige*.52,fut+r*.55)], F, mat, 19); tour('Presse_etoupe', [(r*.95,fut+r*.1), (r*.95,fut+r*.38), (tige*.6,fut+r*.62), (tige*.4,fut+r*.62)], F, 'laiton', 10)
    che = lambda c: tour('Chape', arr([(0,-r*.55), (r*.82,-r*.55), (r*.82,r*.55), (0,r*.55)], .3), repere(c, UX), 'acier', 12); che(p); [tour('Collier_fut', [(r*.98,-.8), (r*1.13,-.8), (r*1.13,.8), (r*.98,.8)], repere(p+d*(b0+(fut-b0)*z), d), 'laiton', 16) for z in ((.36, .7) if huile else (.5,))]
    if huile:
        a = p+d*(b0+r*.25)+lat*r*1.1; b = p+d*(fut-r*.35)+lat*r*1.12; [tour('Raccord', [(1.1,-.6), (1.1,1.1), (0,1.3)], repere(c, lat), 'laiton', 6) for c in (a, b)]; tube([b+lat*.8, b+lat*2, a+lat*2, p+lat*(r+2)-d*r*.2, p+lat*2.2-d*r*.2], .55, 'cuivre', 1.2, 5)
    corps = set(bpy.data.objects)-av; av = set(bpy.data.objects); barre('Tige', p+d*(b0+(fut-b0)*.3), q-d*r*.4, tige/2, 'acier_poli', n=10); che(q); tg = set(bpy.data.objects)-av; viser(corps, piv[0], p, piv[1], q); viser(tg, piv[1], q, piv[0], p)
def corniere(F, pts, x, ep=.9, l=3.6, pas=7., sens=1):
    """cornière rivetée sur le bord d'une joue"""
    s = 1 if x > 0 else -1; P = [F.p(u, w, x) for u, w in pts]; k = 1 if s > 0 else -1; g = -sens; c = (P[-1]-P[0]).normalized().cross(F.W); k = 1 if c.x*s > 0 else -1
    sec = [(-.3*k,-ep*g*.4), (l*k,-ep*g*.4), (l*k,ep*g*.6), (ep*k,ep*g*.6), (ep*k,l*g), (-.3*k,l*g)]; ar_ = sum(sec[i-1][0]*sec[i][1]-sec[i][0]*sec[i-1][1] for i in range(6)); balayage('Corniere', P, sec if ar_ < 0 else sec[::-1], 'fer_noir', haut=F.W); d = [0]+list(np.cumsum([(b-a).length for a, b in zip(P, P[1:])])); n = int(d[-1]/pas)
    clous([V3([np.interp((i+.5)*d[-1]/n, d, [p[j] for p in P]) for j in range(3)])+UX*s*ep-F.W*sens*l*.62 for i in range(n)], [UX*s]*n, .9)

# ================ 1. potence, socle, multiplicateur
YC = 114.; XC = 17.; YCa, YCb = YC-17, YC+17; YA, YB = -56., 136.
plaque('Semelle', [rectangle(76, 74)], 6, Matrix.Translation((0, YC, 3)), 'fonte', .8)
for sx in (1, -1):
    for sy in (1, -1):
        x, y = sx*XC, YC+sy*17; c = 8.; L = [(0,0), (-sx*c,0), (-sx*c,-sy*1.3), (-sx*1.3,-sy*1.3), (-sx*1.3,-sy*c), (0,-sy*c)]
        if sx*sy < 0: L = L[::-1]
        maillage('Montant', [(x+a, y+b, z) for z in (5.6, 377) for a, b in L], [[5,4,3,2,1,0], [6,7,8,9,10,11]]+[[i, (i+1) % 6, 6+(i+1) % 6, 6+i] for i in range(6)], 'fer_noir', lisse=30.)
        boulon((sx*31, YC+sy*31, 6), UZ, 2.8); plaque('Gousset_pied', [[(-.5,0), (17,0), (17,3), (2,30), (-.5,30)]], 1.6, base3((sx*XC, YC+sy*13, 5.8), UX*sx, UY*-sx), 'fer_noir', .2)
    zz = np.linspace(38, 330, 9); P = []                                                    # treillis rivé
    for i, (za, zb) in enumerate(zip(zz, zz[1:])):
        q = 1 if i % 2 else -1; a, b = V3((sx*(XC-.2), YC-q*13.5, za)), V3((sx*(XC-.2), YC+q*13.5, zb)); boite('Latte', (0,0,0), ((b-a).length+6, 5, 1.2), 'fer_noir', .15, base3(a.lerp(b, .5)+UX*sx*.5, b-a, UX*sx)); P += [a+UX*sx*1.1]
    clous(P, [UX*sx]*len(P), 1.1)
for z in (62, 330): boite('Barrette', (0, YCa-.4, z), (36, 1.4, 15), 'fer_noir', .2); clous([(x, YCa-1.1, z+dz) for x in (-13.5, 13.5) for dz in (-4.5, 4.5)], [-UY]*4)
for i, z in enumerate(range(40, 335, 33)): tube([(-12, YCb-1.4, z), (-12, YCb+13, z), (12, YCb+13, z-(1.8 if i == 4 else 0)), (12, YCb-1.4, z)], 1.0, 'acier' if i % 4 else 'fer_noir', 0, 5)      # échelons du graisseur
for sx in (1, -1):
    x = sx*15; balayage('Poutre', [(x, YB, 360), (x, YA, 360)], [(-5.5,-18), (5.5,-18), (5.5,-16), (.8,-16), (.8,16), (5.5,16), (5.5,18), (-5.5,18), (-5.5,16), (-.8,16), (-.8,-16), (-5.5,-16)][::-1], 'fer_noir')
    for y in (-46, 4, 66): boite('Raidisseur', (x+sx*2.9, y, 360), (4.6, 1.4, 32.8), 'fer_noir', .2)
    rang((sx*15.8, 60, 352), (sx*15.8, -40, 352), UX*sx, 9, 1.1); rang((sx*15.8, 60, 368), (sx*15.8, -40, 368), UX*sx, 9, 1.1)
    plaque('Console', [[(-.6,-56), (6,-56), (32,-8), (36,0), (-.6,0)], [(5,-36), (19,-9), (5,-9)]], 2, base3((sx*(XC-2), YCa+.4, 342.4), -UY, -UX), 'fer_noir', .3)
boite('About_arriere', (0, YB+.3, 360), (43, 2, 38), 'fer_noir', .5); boite('About', (0, YA-.3, 360), (43, 2, 38), 'fonte', .5); clous([(sx*19.2, YA-1.3, 360+dz) for sx in (1,-1) for dz in (-16,-5.5,5.5,16)], [-UY]*8, 1.2)
for y in (-38, 38): boite('Sellette', (0, y, 382), (92, 9, 8.4), 'fer_noir', .5)
plaque('Platine', [rectangle(90, 90, 8)], 8, Matrix.Translation((0, 0, 338)), 'fonte', .8)          # 900 x 900 x 80, huit boulons de 36
for sx in (1, -1):
    for sy in (1, -1): barre('Tirant', (sx*39, sy*38, 333), (sx*39, sy*38, 391), 1.8, 'acier', n=8); boulon((sx*39, sy*38, 386), UZ, 2.8, 'fer_noir'); boulon((sx*39, sy*38, 334.2), -UZ, 2.8, 'fer_noir'); boulon((sx*15, sy*41, 334.2), -UZ, 2.8, 'laiton' if sx > 0 and sy < 0 else 'fer_noir')
tour('Chemin_roulement', [(37,334.6), (37,328), (30,327), (30,334.6)], Matrix.Identity(4), 'acier', 32)
ZM = 396.; FM = repere((0, 106, ZM), -UY)                                                            # multiplicateur 10:1 couché sur la poutre
tour('Cylindre_vapeur', arr([(0,-2), (13,-2), (16.8,0), (16.8,3.6), (14.4,3.6), (14.4,40.4), (16.8,40.4), (16.8,44), (13,46), (4.4,46.4), (4.2,51), (0,51)], .5), FM, 'fonte', 24); tour('Enveloppe', [(14.2,4), (15.4,4), (15.4,40), (14.2,40)], FM, 'laiton', 24)
for z in (11, 22, 33): tour('Cerclage', [(15.2,z-1), (15.9,z-1), (15.9,z+1), (15.2,z+1)], FM, 'fer_noir', 24)
couronne(FM, 15, 8, 1.0, 43.6); couronne(FM@Matrix.Rotation(math.pi, 4, 'X'), 15, 8, 1.0, 0)
for y in (72, 98): boite('Berceau_cylindre', (0, y, 381), (40, 7, 7), 'fonte', .6)
FH = repere((0, 10, ZM), UY); tour('Cylindre_huile', arr([(0,0), (6.6,0), (6.6,3.4), (5.6,3.4), (5.6,23), (7.4,23), (7.4,27), (3.2,28), (3.2,30), (2,30)], .3), FH, 'laiton', 18); boite('Patte_huile', (0, 17, 384), (34, 8, 14), 'fonte', .6)
piston(barre('Tige_multiplicateur', (0, 18, ZM), (0, 76, ZM), 2.3, 'acier_poli', n=10), 7, .9); cx = boite('Crosse', (0,0,0), (14, 9, 5.4), 'acier', .7); cx.matrix_world = repere((0, 47, ZM), UY); piston(cx, 7, .9)
for q in (1, -1): barre('Glissiere', (q*5, 36, ZM), (q*5, 63, ZM), 1.1, 'acier_poli', n=6)
tour('Emmaillotage', [(4,-5), (5.6,-3), (6.2,0), (5.4,4), (4,5)], repere((0, 57, ZM), UY), 'toile', 12); [tour('Fil_cuivre', [(5.4,-.3), (6.4,-.3), (6.4,.3), (5.4,.3)], repere((0, 57+z, ZM), UY), 'cuivre', 12) for z in (-1.8, 0, 1.6)]     # presse-étoupe pansé
boite('Tiroir', (19, 84, ZM), (9.6, 28, 13), 'fonte', .8); [boulon((23.7, y, ZM+dz), UX, 1.0) for y in (74, 94) for dz in (-4, 4)]; piston(barre('Tige_tiroir', (19, 74, ZM), (19, 44, ZM), .9, 'acier_poli', n=6), 4, .9, .25); boite('Palier_tiroir', (17, 46, ZM-4), (6, 4, 11), 'laiton', .4); boite('Patte_tiroir', (17, 46, 384), (7, 5, 14), 'fonte', .4)
tour('Soupape', [(2.4,-1), (2.4,4), (3.2,4.4), (3.2,6), (1.6,6.8), (1.6,11), (2.5,11.4), (2.5,13.4), (0,13.8)], repere((0, 96, ZM+15), UZ), 'laiton', 10); barre('Levier_soupape', (0, 99, ZM+24), (0, 74, ZM+24.8), .7, 'fer_noir', n=5); tour('Masselotte', [(0,-2.4), (2.6,-2.4), (2.6,2.6), (0,2.6)], repere((0, 77, ZM+23), UZ), 'fonte', 10)
manometre(repere((-9, 54, ZM+13), (-.5, -1, .1)), 6.4, 12, 9, 7.6, (.05, 1.8)); tube([(-6, 64, ZM+12), (-8, 58, ZM+6), (-9.1, 54.2, ZM+12.9)], .8, 'cuivre', 2, 5)
compte('potence')

# Veine : descente calorifugée, vanne d'isolement à hauteur de main, détendeur, tableau
XV = 30.; YV = 102.
tube([(XV, YV, 0), (XV, YV, ZM), (22, 92, ZM)], 2.7, 'cuivre', 7, 9); [brides((XV, YV, z), UZ, 2.7) for z in (66, 212)]
tour('Calorifuge', [(2.6,0), (4.7,1), (4.7,104), (2.6,105)], Matrix.Translation((XV, YV, 230)), 'toile', 12); [tour('Feuillard', [(4.5,-.7), (5.0,-.7), (5.0,.7), (4.5,.7)], Matrix.Translation((XV, YV, z)), 'laiton_mat', 12) for z in (236, 262, 288, 314)]
vanne((XV, YV, 124), UZ, -UY, 3.2, 9.5)
tour('Detendeur', [(2.6,-8), (4.6,-8), (4.6,-5), (7.6,-3), (7.6,3), (4.6,5), (4.6,8), (2.6,8)], Matrix.Translation((XV, YV, 174)), 'laiton', 16); tour('Chapeau_detendeur', [(4.8,5), (4.8,10), (3,11), (1,11.4), (1,15), (0,15)], repere((XV, YV, 174), UX), 'laiton', 12)
tube([(-13, 98, ZM-6), (-31, 98, ZM-6), (-31, 98, 0)], 3.3, 'fer_noir', 7, 10); brides((-31, 98, 100), UZ, 3.3)
for z in (44, 200, 320): boite('Etrier', (24, YCa+2.4, z), (15, 3, 4), 'fer_noir', .3); boite('Etrier', (-24.5, YCa+1, z), (16, 3, 4), 'fer_noir', .3)
tube([(-31, 98, 74), (-31, 84, 74), (-31, 84, 56)], 1.2, 'cuivre', 3, 6); vanne((-31, 89, 74), -UY, UZ, 1.3, 3.4); vapeur((-31, 84, 54), (0, -.2, -1), .5, .06, 1.2, rythme=.3)
boite('Tableau', (0, YCa-1.4, 172), (40, 3, 48), 'peinture_noire', .6); [boulon((x, YCa-2.9, 172+dz), -UY, .9, 'laiton') for x in (-17.4, 17.4) for dz in (-21.4, 21.4)]
manometre(repere((-8.6, YCa-3, 183), -UY), 8, 16, 10.5, 9.2, (.04, 2.3)); manometre(repere((10.4, YCa-3, 186), -UY), 5.6, 150, 120, 108)
boite('Compteur', (0, YCa-5.4, 160), (25, 7, 10), 'laiton', .7); boite('Fenetre_compteur', (0, YCa-8.9, 161), (17, .5, 4), 'email_blanc', .1); texte('0418 6 kg', base3((0, YCa-9.16, 161), UX, -UY), 2.8)
tube([(XV, YV-2, 148), (XV, YCa-7, 148), (0, YCa-7, 148), (0, YCa-6, 157)], .8, 'cuivre', 2, 5); boite('Coffret_110V', (0, YCa-5, 124), (24, 10, 26), 'fonte', 1); boite('Porte_coffret', (0, YCa-10.2, 124), (19, 1, 21), 'laiton_mat', .4)
flexible([(-7, YCa-5, 136), (-8, YCa-5, 146), (-19, YCa-3, 158), (-19.6, YCa-2, 230), (-22, YCa-4, 318), (-25, 70, 341), (-25, 10, 346), (-26, 0, 341)], 1.0, 'toile', pas=16)
panneau('prop_colonie', (0, YCa-2.1, 226), -UY, 34); boite('Tole_panneau', (0, YCa-1.2, 226), (37, 1.6, 20), 'tole', .2)
for sx in (1, -1): balayage('Longrine', [(sx*17, YC-34, 3), (sx*17, -222, 3)], [(-4,-3), (4,-3), (4,3), (3,3), (3,-1.8), (-3,-1.8), (-3,3), (-4,3)], 'fer_noir')      # elles tiennent l'écart entre l'axe d'azimut et l'enclume
for y in (10, -90, -175): boite('Entretoise_sol', (0, y, 2.4), (30, 8, 2.4), 'fer_noir', .3)
compte('veine et tableau')

# ================ 2. enclume, réchaud, lingot
YE = -(RP+109.)
tour('Chabotte', arr([(30,0), (30,6), (26.5,6), (25.5,46), (28,46), (28,50), (0,50)], .7), Matrix.Translation((0, YE, 0)), 'fonte', 24); [tour('Frette', [(24.6,-2.6), (27.4,-2.6), (27.2,2.6), (24.4,2.6)], Matrix.Translation((0, YE, z)), 'fer_noir', 24) for z in (17, 35)]
boite('Pied_enclume', (0, YE, 54), (42, 30, 9), 'fer_noir', 1.6); boite('Taille_enclume', (0, YE, 63), (24, 17, 14), 'fer_noir', 1.5)
V = [(x, YE+y, z) for x, hy, z in ((-15,9,66), (13,9,66), (-34,14,76), (22,14,75), (-34,14,83), (22,14,83)) for y in (-hy, hy)]; maillage('Corps_enclume', V, [[0,1,3,2], [0,2,6,4], [1,5,7,3], [0,4,5,1], [2,3,7,6], [4,6,10,8], [5,9,11,7], [4,8,9,5], [6,7,11,10], [8,10,11,9]], 'fer_noir', lisse=30.)
boite('Table_enclume', (-6, YE, 82.6), (57, 28.6, 2.8), 'acier_poli', .5); tour('Bigorne', [(8.6,-1), (8.2,8), (6.6,18), (3.8,28), (1.4,33), (0,33.4)], base3((21, YE, 75.6), UZ, UX), 'acier', 14); boite('Trou_tranche', (-28, YE+4, 84), (3.6, 3.6, .1), 'trou', .01)
[boulon((sx*17.5, YE+sy*11.5, 58.4), UZ, 1.5) for sx in (1, -1) for sy in (1, -1)]; texte('58', base3((-6, YE-14.01, 78.6), UX, -UY), 6, 'encre')
rg = np.random.default_rng(58); Q = []
for _ in range(60): a = rg.uniform(0, 6.28); q = rg.uniform(20.5, 27.4); c = V3((q*math.cos(a), YE+q*math.sin(a), 50.1)); t = rg.uniform(0, 6.28); e = rg.uniform(.8, 2.); Q += [c+V3((e*math.cos(t+k), e*math.sin(t+k)*.7, .3*(j % 2)-.1)) for j, k in enumerate((0, 1.6, 3.1, 4.7))]
maillage('Battitures', Q, np.arange(len(Q)).reshape(-1, 4), 'fer_noir')
MR = Matrix.Rotation(rad(AZR), 4, 'Z'); YR = -(RP+118.); R_ = lambda x, y, z: MR@V3((x, y, z)); feu = lambda o, i: o.__setitem__('intensite', i)
boite('Massif', (0, YR, 28), (42, 42, 56), 'brique', .5, MR); boite('Dalle_massif', (0, YR, 58), (50, 48, 5), 'fonte', .7, MR); boite('Regard_cendres', (0, YR-21.2, 26), (20, 2, 16), 'fonte', .4, MR); boite('Bouche_cendres', (0, YR-22.3, 26), (14, .6, 10), 'trou', .05, MR)
for a, x, y, w, d, h in ((0, -22, 0, 2.4, 47, 21), (0, 22, 0, 2.4, 47, 21), (0, 0, -23, 46, 2.4, 21), (0, 0, 23, 46, 2.4, 15)): boite('Bac', (x, YR+y, 60+h/2), (w, d, h), 'fonte', .4, MR)
for x, y, w, d, h in ((-18, 0, 6, 43, 22), (18, 0, 6, 43, 21), (0, -18.6, 32, 6, 22), (0, 18.6, 32, 6, 15)): boite('Brique', (x, YR+y, 60+h/2), (w, d, h), 'refractaire', .6, MR)
feu(boite('Lit_de_braise', (0, YR, 70), (33, 34, 19), 'braise', .5, MR), .5)
for sx in (1, -1): rang(R_(sx*23.2, YR-19, 63), R_(sx*23.2, YR+19, 63), MR.to_3x3()@UX*sx, 5, 1)
ico = np.array([(0,0,1), (.89,0,.45), (.28,.85,.45), (-.72,.53,.45), (-.72,-.53,.45), (.28,-.85,.45), (.72,.53,-.3), (-.28,.85,-.3), (-.89,0,-.3), (-.28,-.85,-.3), (.72,-.53,-.3)]); fi = [(0,1,2), (0,2,3), (0,3,4), (0,4,5), (0,5,1), (1,6,2), (2,7,3), (3,8,4), (4,9,5), (5,10,1), (1,10,6), (2,6,7), (3,7,8), (4,8,9), (5,9,10)]
n_ = 9; G_ = [MR@V3((-16.4+32.8*i/(n_-1), YR-16.6+33.2*j/(n_-1), 78.6+rg.uniform(0, 1.9)+1.2*math.sin(i*.8)*math.sin(j*.8))) for i in range(n_) for j in range(n_)]; feu(maillage('Croute_de_braise', G_, [[i*n_+j, (i+1)*n_+j, (i+1)*n_+j+1, i*n_+j+1] for i in range(n_-1) for j in range(n_-1)], 'braise', lisse=20.), .5)
for m, k in (('braise', 20), ('charbon', 25), ('cendre', 4)):
    V, T = [], []
    for i in range(k): c = V3((rg.uniform(-14, 14), YR+rg.uniform(-15, 14), rg.uniform(79.5, 81.4))); e = rg.uniform(2.4, 3.8); A = Matrix.Rotation(rg.uniform(0, 6), 3, 'Z'); T += [[len(V)+j for j in f] for f in fi]; V += [MR@(c+A@V3(q*e*rg.uniform(.75, 1.15))) for q in ico]
    o = maillage('Coke', V, T, m, lisse=20.); feu(o, .55) if m == 'braise' else None
[boite('Chenet', (0, YR+y, 77.2), (15, 2.6, 14.2), 'fonte', .3, MR) for y in (1, 13)]; tu = R_(0, YR+33, 0); tube([(XV, YV-2, 30), (XV, 60, 30), (XV, 60, 2.4), (XV, -70, 2.4), (tu.x, tu.y, 2.4), (tu.x, tu.y, 66), R_(0, YR+16, 66)], 1.7, 'cuivre', 5, 7); vanne((XV, 78, 30), UY, UZ, 1.8, 4.6)          # soufflage : jet de vapeur pris sur la Veine
tour('Tuyere', [(1.7,-9), (3,-9), (4.6,3), (1.7,3)], repere(R_(0, YR+25, 66), MR.to_3x3()@-UY), 'laiton', 12); tour('Prise_souffle', [(2.6,-4), (4.2,-4), (4.2,4), (2.6,4)], Matrix.Translation((XV, YV, 30)), 'laiton', 12)
lampe(R_(0, YR, 92), 150, (1, .36, .09), 6, groupe='forge', ombre=True); vapeur(R_(0, YR, 86), UZ, .8, .3, .7, 'chaleur'); vapeur(R_(4, YR, 86), UZ, .5, .02, 1.1, 'braises', rythme=.4)
LG = pivot('lingot', R_(0, -(RP+99), ZP))
with pris(LG):
    M_ = base3(R_(0, -(RP+99), ZP), MR.to_3x3()@UY*-1, UZ); feu(boite('Lingot', (4, 0, 0), (34, 9.8, 9.8), 'braise', 1.5, M_), .42); boite('Queue_lingot', (-17, 0, 0), (9, 9.6, 9.6), 'tole_rouillee', 1.2, M_)
    for k, (mc, nb) in enumerate((('fer_noir', 13), ('tole_rouillee', 8))):                                 # calamine : écailles qui se soulèvent, plus serrées vers la queue froide
        V, T = [], []
        for i in range(nb):
            f = i % 4; x = -11+30*rg.random()**1.5; y = rg.uniform(-2.7, 2.7); e = rg.uniform(1., 2.3); t = rg.uniform(0, 6.28); P_ = [(x, y, .22)]+[(x+e*1.4*q*math.cos(t+g*1.047), y+e*q*math.sin(t+g*1.047), -.05) for g, q in enumerate(rg.uniform(.45, 1.15, 6))]; b = len(V)
            V += [M_@(Matrix.Rotation(f*math.pi/2, 4, 'X')@V3((a, b_, 4.9+h))) for a, b_, h in P_]; T += [[b, b+1+g, b+1+(g+1) % 6] for g in range(6)]
        maillage('Calamine', V, T, mc, lisse=15.)
    lampe(R_(0, -(RP+104), ZP+9), 90, (1, .33, .08), 5, groupe='forge')
compte('enclume et rechaud')

# ================ 3. azimut : couronne 112 x 14, tourelle, distributeur
A1 = pivot('A1_azimut', S); MC = Matrix.Translation((0, 0, 325)); XF, XP = 16.6, 25.4            # plans des flasques et des vérins d'épaule
with pris(A1):
    roue('Couronne', .8, 112, 5.6, MC, 'laiton', k=2); MD, ph = engrener(MC, .8, 112, 14, rad(-22)); tour('Plateau', arr([(0,323), (41,323), (41,317), (36,314.4), (0,314.4)], .7), Matrix.Identity(4), 'fonte', 32); couronne(Matrix.Translation((0,0,317))@Matrix.Rotation(math.pi, 4, 'X'), 38.6, 10, 1.3, .6, a0=.3)
    tour('Virole', [(35,326), (35,328.8), (31,328.8), (31,326)], Matrix.Identity(4), 'acier', 32); barre('Arbre_azimut', (0,0,322), (0,0,383), 5, 'acier', n=14); boite('Dent_reparee', (0,0,0), (3.4, 1.5, 6), 'cuivre', .2, MC@Matrix.Rotation(-math.pi/2+2*np.pi/112*4, 4, 'Z')@Matrix.Translation((44.9, 0, 0)))
    for s in (1, -1):
        x = s*XF; plaque('Flasque', [[(-36,31), (-36,25), (-23,2)]+arc(0, 0, 21.5, 172, 330, 9)+[(27,8)]+arc(35, 22, 7.4, -60, 62, 4)+[(38,31)], [(-26,25), (-16,19), (-15,25)], [(-7,25), (-6,23), (8,22), (22,25)]], 3, F0.m(0, 0, x), 'fonte', .4)
        for u in (-28, -8, 9, 27): boite('Equerre', F0.p(u, 28.2, x+s*3.4), (5, 7, 5.4), 'fonte', .7); boulon(F0.p(u, 28, x+s*5.8), UX*s, 1.2)
        tour('Oreille', [(0,0), (3.6,0), (3.6,18), (4.8,18), (4.8,20), (0,20)], repere(F0.p(35, 22, s*14.4), UX*s), 'acier', 12)
    articulation(S, 16, 38, 'acier', 6)
    boite('Distributeur', (0, 27, 303), (26, 14, 17), 'laiton', .9); boite('Semelle_distributeur', (0, 27, 312.6), (30, 17, 5), 'fonte', .5)           # cinq tiroirs, un par axe
    for i in range(5): x = -9+i*4.5; tour('Tiroir_axe', [(1.8,-.5), (1.8,2), (1.2,2.4), (1.2,5), (0,5.2)], repere((x, 34, 299), UY), 'bronze', 7); piston(barre('Poussoir', (x, 33, 307.5), (x, 42, 307.5), .7, 'acier_poli', n=5), 1.6, .35+.13*i, i*.21)
    for s in (1, -1): flexible([(s*9, 24, 295.5), (s*13, 24, 280), (s*22, 16, 268), (s*23.6, 4, 276), (s*21.6, 0, 284)], 1.2, 'toile' if s > 0 else 'fer_noir', pas=5.5); tube([(s*12, 24, 309), (s*20.6, 24, 309), (s*20.6, -22, 311.6), (s*30, -30, 311.6), (s*34, -35, 308)], .9, 'cuivre', 3, 5)
PG = pivot('pignon_A1', MD.translation); p = MD.translation
with pris(PG): roue('Pignon', .8, 14, 7, MD@Matrix.Rotation(ph, 4, 'Z'), 'acier', trou=1.7, k=2); barre('Arbre_pignon', p-UZ*4.8, p+UZ*12, 1.9, 'acier_poli', n=8)
plaque('Chaise_moteur', [arc(0, 0, 11.6, -110, 110, 9)+[(-22,10.9), (-22,-10.9)]], 4.4, base3((p.x, p.y, 336.4), V3((p.x, p.y, 0)), UZ), 'fonte', .5)
tour('Moteur_huile', arr([(0,0), (10.4,0), (10.4,3.4), (8,3.4), (8,17.6), (9.4,17.6), (9.4,21), (5,23), (0,23)], .4), Matrix.Translation((p.x, p.y, 338.2)), 'laiton', 18); couronne(Matrix.Translation((p.x, p.y, 341)), 9.2, 6, .8, .4); flexible([(p.x-7, p.y+3, 352), (p.x-14, p.y+5, 355), (25, 2, 373), (18, 10, 392), (5, 14, ZM)], 1.2, 'fer_noir', pas=6)
tour('Carter_remontoir', arr([(13.4,377), (13.4,387), (11,389), (0,389)], .6), Matrix.Translation((-3, -2, 0)), 'laiton', 20); couronne(Matrix.Translation((-3, -2, 388.4)), 11, 5, .8)            # roue de 96 et pignon de 12 sous capot : le balancement d'azimut remonte le barillet
compte('azimut')

# ================ 4. boîte de toit : l'esprit, dans le froid
ZB = 424.
barre('Mat', (0, 6, 377), (0, 6, ZB+.6), 4.6, 'fer_noir', n=12)
for x, m, w in ((-9, 'acier_poli', .5), (6, 'acier', -.31)): t_ = barre('Tringle', (x, -6, 387), (x, -6, ZB+1), .8, m, n=6); rotor(t_, w*.2) if m == 'acier_poli' else oscillant(t_, .5, .7)
for x, y in ((9, 7), (-9, 7)): boite('Gousset_mat', (x*.55, 6, 381), (8, 1.4, 9), 'fer_noir', .2)
tour('Solin', [(4.4,419), (10.4,418), (15,412.6), (33,408.4), (33,407.2), (14,411), (9.6,416.6), (4.4,417.6)], Matrix.Identity(4), 'zinc', 24); clous([(28*math.cos(a), 28*math.sin(a), 409.7) for a in np.arange(10)*.6283], [UZ]*10, .8, 'laiton')
boite('Caisse_esprit', (0, 0, ZB+12), (42, 30, 24), 'laiton', .6, sans='-y'); plaque('Facade_esprit', [rectangle(41.6, 23.6, .8), cercle(-9, 0, 5.6, 16)], .8, base3((0, -15, ZB+12), UX, -UY), 'laiton', .15); boite('Fond_esprit', (-9, -12, ZB+12), (15, 5.4, 15), 'fer_noir', .05, sans='-y'); boite('Socle_caisse', (0, 0, ZB), (46, 34, 2.4), 'fer_noir', .4)
clous([(x, -15.4, ZB+z) for x in np.linspace(-19, 19, 7) for z in (2.4, 21.8)], [-UY]*14, .7, 'bronze'); tour('Hublot', [(4.6,-.4), (7,-.4), (7,1), (5.8,2), (4.6,2), (4.6,-.4)], repere((-9, -15.3, ZB+12), -UY), 'laiton_mat', 18); tour('Verre_hublot', [(5,1.2), (2.6,1.7), (0,1.8)], repere((-9, -15.3, ZB+12), -UY), 'verre', 12)
FB = repere((-9, -13.4, ZB+12), -UY); oscillant(plaque('Balancier', [cercle(0, 0, 4.4, 16), [(3.6*math.cos(a), 3.6*math.sin(a)) for a in np.linspace(.2, 2.94, 6)], [(3.6*math.cos(a), 3.6*math.sin(a)) for a in np.linspace(3.34, 6.08, 6)]], .7, FB, 'laiton', .08), 2.2, 2.5); barre('Pivot_balancier', FB@V3((0,0,-4.6)), FB@V3((0,0,1)), .4, 'acier', n=5)
for i in range(4): boite('Ouie', (10, -15.6, ZB+6+i*4), (16, 1.6, 1.4), 'laiton_mat', .3)
A_ = [(-23.4,0), (-20,5), (-12,8.4), (0,9.6), (12,8.4), (20,5), (23.4,0)]; plaque('Couvercle', [A_[::-1]], 34, base3((0, 0, ZB+23.6), UX, -UY), 'cuivre', .5); [boite('Joint_debout', (0, y, ZB+33.2), (12, 1.2, 1.4), 'cuivre', .2) for y in (-9, 9)]
cheminee((12, 4, ZB+30), 14, 2.5, 'cuivre', 0); vapeur((12, 4, ZB+45), UZ, .6, .08, .7); boite('Loquet', (21.2, 0, ZB+12), (1.8, 5, 8), 'fer_noir', .3); flexible([(-20.4, 4, ZB+6), (-27, 5, ZB), (-28, 4, 404), (-26, 3, 388), (-26, 1, 342)], .9, 'toile', pas=9)
compte('boite de toit')

# ================ 5. bras : joues ventrues, contrepoids, vérins d'épaule
A2 = pivot('A2_epaule', S, A1); T = (58*math.cos(rad(240)), 58*math.sin(rad(240))); XB = 11.4; YV_ = 31.
RC = 22.; haut = [(38,24), (78,23.6), (118,22), (150,21)]; bas = [(20,-26), (46,-27), (86,-25.6), (124,-22.4), (150,-20.4)]
cont = arc(L1, 0, RC, -68, 68, 9)+haut[::-1][1:]+[(12,23)]+arc(0, 0, 22.4, 104, 190, 5)+arc(T[0], T[1], 11, 152, 325, 6)+[(10,-25)]+bas[:-1]
trous = [arr(q, 2.5, True) for q in ([(28,-14), (50,-17), (44,13), (30,13)], [(54,15), (61,-17), (88,-15), (74,14)], [(83,13.4), (96,-14), (115,-11.6), (107,11.4)], [(113,13), (119,-14), (129,-13), (131,12)])]+[cercle(-14, -26, 6, 10)]
with pris(A2):
    for s in (1, -1):
        plaque('Joue_bras', [cont]+trous, 2.6, F1.m(0, 0, s*XB), 'peinture_rouge', .4); corniere(F1, haut, s*(XB+1.2), sens=1); corniere(F1, bas, s*(XB+1.2), sens=-1)
        tour('Bossage', [(17,-.2), (17,1.2), (15.6,2), (11,2), (11,0)], repere(F1.p(L1, 0, s*(XB+1.2)), UX*s), 'fonte', 22); couronne(repere(F1.p(L1, 0, s*(XB+1.2)), UX*s), 19.4, 9, .9, .2) if s < 0 else None; tour('Axe_verin', [(6.4,-.4), (6.4,2), (3.4,2.6), (3.4,20), (4.6,20), (4.6,21.6), (0,21.6)], repere(F1.p(92, 5, s*(XB+1)), UX*s), 'acier', 12)
    for u, w in ((36, 18), (68, -20.4), (111, 14.6), (138, -11.6)): barre('Entretoise', F1.p(u, w, -XB), F1.p(u, w, XB), 2.5, 'acier', n=8); [boulon(F1.p(u, w, s*(XB+1.3)), UX*s, 1.4) for s in (1, -1)]
    boite('Voile_bas', (0,0,0), (64, 1.4, 21), 'peinture_rouge', .2, F1.m(84, -23.4)@Matrix.Rotation(.055, 4, 'Z')); boite('Voile_haut', (0,0,0), (28, 1.4, 21), 'peinture_rouge', .2, F1.m(24, 22.4))
    for x, L, m in ((0, 19, 'fonte'), (18, 10.6, 'fonte'), (-17.2, 9, 'fonte'), (-24.4, 5.6, 'tole_rouillee')): R0 = 21.5 if m == 'fonte' else 17; tour('Contrepoids', [(0,-L/2), (R0-1,-L/2), (R0,-L/2+1), (R0,L/2-1.4), (R0-1.4,L/2), (R0-5,L/2), (R0-6,L/2-1.4), (6,L/2-1.4), (5,L/2), (0,L/2)], repere(F1.p(*T, x), UX if x >= 0 else -UX), m, 22)
    for s, x in ((1, 23), (-1, 27)): barre('Broche', F1.p(*T, 0), F1.p(*T, s*(x+3.4)), 2.5, 'acier', n=8); boulon(F1.p(*T, s*x), UX*s, 3.6, 'fer_noir')
    texte('250 KG', base3(F1.p(T[0], T[1]+10.4, 21.9), UY, UX), 4.8, 'peinture_creme')
    for s in (1, -1): plaque('Oreille_coude', [arc(58, YV_, 7.6, -20, 200, 7)+[(44,14), (74,14)]], 2.4, F1.m(0, 0, s*9.3), 'fonte', .3); [boulon(F1.p(u, 19, s*(XB+1.3)), UX*s, 1.1) for u in (52, 66)]
    barre('Axe_verin_coude', F1.p(58, YV_, -11.4), F1.p(58, YV_, 11.4), 2.6, 'acier', n=10)
    for x, r, m in ((4, 1.3, 'cuivre'), (0, 1.3, 'cuivre'), (-4, 1, 'toile')): tube([F1.p(4, -6, x), F1.p(20, -20.4, x), F1.p(60, -21.4, x), F1.p(128, -14.6, x), F1.p(L1-2, -4, x)], r, m, 5, 6)
    plaque_id(F1.p(20, 5, XB+1.3), UX, [('58', 7)], 12, 9, haut=F1.W)
    plaque('Greffe', [arr([(74,-19), (104,-16), (106,10), (88,17), (70,12)], 2, True)], 1.2, F1.m(0, 0, -XB-1.7), 'tole_rouillee', .2); clous([F1.p(u, w, -XB-2.3) for u, w in ((76,-16.6), (86,-15.8), (95,-14.8), (102,-14), (103,-5), (104,4), (103,9), (95,12), (87,14.6), (78,12), (72.6,9.4), (73.4,0), (74.4,-8.4))], [-UX]*13, .95, 'laiton')            # greffe sur la fêlure
presse_ = [presse(F0.p(35, 22, s*XP), F1.p(92, 5, s*XP), 14, 6, 50, (A1, A2), 'fer_noir', s) for s in (1, -1)]
A3 = pivot('A3_coude', E, A2); C = (34*math.cos(rad(150)), 34*math.sin(rad(150)))
presse(F1.p(58, YV_), F2.p(*C), 15.4, 7, 82, (A2, A3), 'fer_noir', 1)
with pris(A2): articulation(E, 12.4, 29, 'acier', 5)
vapeur(F1.p(92, 2, XP), -UZ, .2, .01, .4, 'goutte', rythme=.25, parent=A2)
XR = 17.8; aR = rad(-208)                                          # répétiteur du coude : roue de 36 calée sur l'avant-bras, pignon de 12, tringle vers l'esprit
MR3 = base3(E+UX*XR, F1.U, UX); MR4, pr = engrener(MR3, .8, 36, 12, aR)
with pris(A3): roue('Roue_repetiteur', .8, 36, 2.6, MR3, 'laiton', trou=3.4, bras=5, k=2); tour('Moyeu_repetiteur', [(5.4,-2.2), (5.4,2), (4.4,2.6), (0,2.6)], MR3, 'acier', 12); couronne(MR3, 3.2, 3, .7, 2.6)
PR_ = pivot('pignon_repetiteur', MR4.translation, A2, UX)
with pris(PR_): roue('Pignon_repetiteur', .8, 12, 3.4, MR4@Matrix.Rotation(pr, 4, 'Z'), 'acier', trou=1.2, k=2); barre('Arbre_repetiteur', MR4.translation-UX*6.4, MR4.translation+UX*2.6, 1.3, 'acier_poli', n=7)
with pris(A2):
    q = MR4.translation-UX*3.5; boite('Boite_repetiteur', q, (3.4, 7, 7), 'laiton', .5); d = F1.p(16, -4, 14.4); barre('Tringle_repetiteur', q, d, .8, 'acier_poli', n=6); [boite('Palier_tringle', q.lerp(d, z), (4, 3.4, 3), 'bronze', .3) for z in (.3, .62, .9)]
compte('bras')

# ================ 6. avant-bras : volets, lignes, moteur de poignet
XA = 7.2; UM = L2-16.8                                                                          # pignon de 14 sur roue de 28, module 8 : entraxe 168
with pris(A3):
    c2 = arc(L2, 0, 12, -72, 72, 6)+[(108,11), (60,13), (22,16), (-6,23)]+arc(C[0], C[1], 7.4, 60, 240, 6)+[(-17,-4)]+arc(0, 0, 16, 205, 290, 5)+[(44,-15.4), (88,-13)]
    for s in (1, -1): plaque('Joue_avant_bras', [c2]+[arr(q, 2, True) for q in ([(20,-9), (44,-10), (38,8), (22,9)], [(48,8), (54,-9.6), (80,-8.4), (70,7)], [(79,6.6), (86,-8), (106,-7), (100,6)])], 2.2, F2.m(0, 0, s*XA), 'peinture_rouge', .3); corniere(F2, [(14,-15.4), (44,-15), (88,-12.6), (126,-10.6)], s*(XA+1), .9, 3.2, 8, sens=-1)
    barre('Axe_crosse', F2.p(*C, -XA-1.4), F2.p(*C, XA+1.4), 2.6, 'acier', n=10); [boulon(F2.p(*C, s*(XA+1.2)), UX*s, 2) for s in (1, -1)]
    for u, w in ((14, -11), (48, -12), (84, -10.4)): barre('Entretoise', F2.p(u, w, -XA), F2.p(u, w, XA), 2, 'acier', n=7); [boulon(F2.p(u, w, s*(XA+1.1)), UX*s, 1.2) for s in (1, -1)]
    for x, r, m in ((4, 1.1, 'cuivre'), (.8, 1.1, 'cuivre'), (-3, .9, 'toile')): tube([F2.p(3, 5, x), F2.p(20, 11.6, x), F2.p(70, 9.6, x), F2.p(116, 7, x), F2.p(L2-3, 2, x)], r, m, 5, 6)
    for s in (1, -1): balayage('Rive_volets', [F2.p(24, 19, s*15), F2.p(107, 16.4, s*15)], [(-1.1,-2.4), (1.1,-2.4), (1.1,2.4), (-1.1,2.4)], 'laiton', haut=F2.W); [boite('Potence_volets', F2.p(u, 13.4, s*11.6), (8, 2.6, 3), 'laiton', .4) for u in (30, 66, 102)]
    for u, w in ((24, 19), (107, 16.4)): boite('Tete_volets', (0,0,0), (3.4, 4.4, 32), 'laiton', .5, F2.m(u, w))
    boite('Palier_exterieur', (0,0,0), (32, 13, 1.8), 'fonte', .4, F2.m(UM-7, 0, 21))
    for u, w in ((UM-20, 4), (UM-20, -4)): barre('Colonnette', F2.p(u, w, XA), F2.p(u, w, 21.6), 1.6, 'acier', n=7); boulon(F2.p(u, w, 21.8), UX, 1.2)
    tour('Moteur_poignet', arr([(0,0), (7.4,0), (7.4,2.4), (5.8,2.4), (5.8,13), (7,13), (7,16), (3.4,17.4), (0,17.4)], .4), repere(F2.p(UM, 0, 21.8), UX), 'laiton', 16); couronne(repere(F2.p(UM, 0, 24), UX), 6.5, 5, .7)
    flexible([F2.p(UM, -5, 28), F2.p(UM-9, -15, 27), F2.p(UM-28, -20, 19), F2.p(UM-46, -14, 11), F2.p(UM-52, -8, 6.6)], 1.1, 'fer_noir', pas=5.5)
VO = []
for i in range(6):
    u = 33.6+i*12.9; w = 18.7-i*.4; v = pivot(f'volet_{i}', F2.p(u, w), A3, UX); VO.append(v)
    with pris(v): g = Rep(F2.p(u, w), a2+rad(-32)); balayage('Lame', [g.p(0, 0, -13.7), g.p(0, 0, 13.7)], [(-6.4,-.6), (-3,.7), (3,.7), (6.4,-.6), (6.4,-1.1), (3,.1), (-3,.1), (-6.4,-1.1)], 'email_blanc' if i != 3 else 'tole', haut=g.W); [boite('Sabot_lame', (0,0,0), (13, 1.3, 4.2), 'fer_noir', .1, base3(g.p(0, .5, x), g.U, g.W)) for x in (-12, 12)]; boite('Nervure_lame', (0,0,0), (13, 1.1, 1.5), 'peinture_rouge' if i % 2 else 'fer_noir', .1, base3(g.p(0, .9, 0), g.U, g.W)); clous([g.p(3.4*(1 if x > 0 else -1), 1.25, x) for x in (-12, 12)], [g.W]*2, .8, 'laiton'); barre('Axe_lame', g.p(0, 0, -16.6), g.p(0, 0, 16.6), .7, 'acier', n=5); tour('Moteur_volet', [(2,0), (2,4), (1.1,4.8), (0,4.8)], repere(g.p(0, 0, 15.8), UX), 'cuivre', 7)
compte('avant-bras')

# ================ 7. poignet, masse greffée
A4 = pivot('A4_poignet', W, A3); XG = 16.8; R4 = base3(F3.p(0, 0, XG), F3.U, UX); K = F2.p(UM, 0, XG); XK = 12.4; XV4 = 16.
with pris(A4):
    q_ = R4.inverted()@K; ang = math.atan2(q_.y, q_.x); roue('Roue_poignet', .8, 28, 3.6, R4, 'laiton', k=2, trou=5); MP, pp = engrener(R4, .8, 28, 14, ang)
    c3 = arc(0, 0, 12.6, 100, 262, 7)+[(12,-15.4), (30,-15)]+arc(34, -9, 5.4, -75, 60, 4)+[(32,3)]+arc(30, 20, 6.4, -20, 150, 5)+[(15,12)]
    for s in (1, -1): plaque('Fourche', [c3, arr([(13,-9), (25,-10), (25,5), (15,6)], 1.8, True)], 2.6, F3.m(0, 0, s*XK), 'fonte', .4)
    articulation(W, 8.6, 30, 'acier', 5, False); boite('Tablier', (0,0,0), (5, 19, 22.6), 'fonte', .7, F3.m(23.6, -2)); boite('Culasse', (0,0,0), (17, 3.4, 22.6), 'fonte', .6, F3.m(17, -14.4))
    tour('Palier_A5', [(9.4,-.4), (9.4,2.4), (7,3), (0,3)], repere(F3.p(26, 0), F3.U), 'bronze', 18); boite('Moyeu_roue', F3.p(0, 0, 14.4), (3.4, 10, 10), 'fonte', .5)
    for s in (1, -1): barre('Tourillon_verin', F3.p(34, -9, s*11), F3.p(34, -9, s*19.6), 2.2, 'acier', n=8); boulon(F3.p(34, -9, s*19.4), UX*s, 1.4); barre('Axe_masse', H+UX*s*2, H+UX*s*15, 3, 'acier', n=10); boulon(H+UX*s*14.8, UX*s, 2.1, 'fer_noir')
    M5 = base3(F3.p(32.6, 0), UX, F3.U); v5 = M5.to_3x3().inverted()@-F3.W; MQ, pq = engrener(M5, .8, 20, 12, math.atan2(v5.y, v5.x)); tour('Moteur_pinces', arr([(0,0), (4.6,0), (5.2,1.4), (5.2,16), (4,17), (0,17)], .3), repere(MQ.translation-F3.U*21, F3.U), 'laiton', 14); boite('Etrier_moteur', (0,0,0), (6, 5, 12), 'fonte', .5, F3.m(18, -13.4))
    for s in (1, -1): tube([F3.p(-4, 8, s*14), F3.p(7, 17, s*15), F3.p(20, 10, s*15), F3.p(23, -5, s*15), F3.p(33, -9, s*18.6)], .7, 'cuivre', 3, 5)
PP = pivot('pignon_A4', K, A3, UX)
with pris(PP): roue('Pignon_poignet', .8, 14, 4.2, MP@Matrix.Rotation(pp, 4, 'Z'), 'acier', trou=1.5, k=2); barre('Arbre_moteur', F2.p(UM, 0, XA-1), F2.p(UM, 0, 23), 1.6, 'acier_poli', n=7)
PQ = pivot('pignon_A5', MQ.translation, A4, F3.U)
with pris(PQ): roue('Pignon_pinces', .8, 12, 3.8, MQ@Matrix.Rotation(pq, 4, 'Z'), 'acier', trou=1.3, k=2); barre('Arbre_pinces', MQ.translation-F3.U*5, MQ.translation+F3.U*2.8, 1.4, 'acier_poli', n=7)
MA = pivot('masse', H, A4); UF = 79.                                                            # la face trempée tombe à l'horizontale sur un lingot de 100 mm
with pris(MA):
    plaque('Manche', [arc(0, 0, 7.4, 100, 260, 6)+[(14,-6.4), (36,-6), (58,-4), (80,-4), (80,4), (58,4), (36,6), (14,6.4)], arr([(13,-3.2), (28,-3), (28,3), (13,3.2)], 1, True)], 5.4, F4.m(), 'acier', 1)
    boite('Masse', (0,0,0), (14, 19, 14), 'fer_noir', 2, F4.m(UF, -1)); boite('Face_trempee', (0,0,0), (12.8, 4.4, 12.8), 'acier_poli', .9, F4.m(UF, -12.4)); boite('Panne', (0,0,0), (10, 3.4, 12), 'acier', 1.2, F4.m(UF, 9.8)); [boite('Frette_masse', (0,0,0), (15, 1.9, 15), 'laiton', .5, F4.m(UF, w)) for w in (-7.4, 5.6)]
    boite('Clavette', (0,0,0), (3, 5.6, 3.6), 'laiton', .4, F4.m(UF+8, 0)); [texte('57', base3(F4.p(UF, -1, s*7.01), F4.U*-s, UX*s), 8, 'peinture_creme') for s in (1, -1)]
    barre('Traverse_masse', F4.p(34, 0, -19), F4.p(34, 0, 19), 2.3, 'acier', n=8); [boulon(F4.p(34, 0, s*18.8), UX*s, 1.4) for s in (1, -1)]; tour('Moyeu_traverse', arr([(2.1,-6), (4.8,-6), (4.8,6), (2.1,6)], .5), repere(F4.p(34, 0), UX), 'fonte', 10)
    tour('Moyeu_manche', [(3,-6), (6.4,-6), (6.4,6), (3,6)], repere(H, UX), 'bronze', 14)
for s in (1, -1): presse(F3.p(34, -9, s*XV4), F4.p(34, 0, s*XV4), 6, 3, 28, (A4, MA), 'laiton', s, False)
compte('poignet et masse')

# ================ 8. tenailles
A5 = pivot('A5_tenailles', F3.p(32.6, 0), A4, F3.U)
with pris(A5):
    roue('Couronne_pinces', .8, 20, 3.4, M5, 'laiton', k=2); tour('Fourreau', [(4.6,-6), (4.6,1), (7,1), (7,3.4), (5,3.8), (5,9), (5.8,9), (5.8,11), (1.6,12)], repere(F3.p(32.6, 0), F3.U), 'fer_noir', 14); couronne(M5, 6, 6, .7, 3.2, a0=.5)
    for s in (1, -1):
        plaque('Chape_pinces', [arr([(39,-4), (49,-5), (52,-10), (59,-10), (61,-4.6), (61,4.6), (59,10), (52,10), (49,5), (39,4)], 1.4, True)], 1.5, F3.m(0, 0, s*4.6), 'fer_noir', .3); [boulon(F3.p(55, w, s*5.3), UX*s, 1.6) for w in (-6, 6)]
    for w in (-6, 6): barre('Axe_mors', F3.p(55, w, -5.4), F3.p(55, w, 5.4), 1.8, 'acier', n=8)
CR = pivot('crosse_pinces', F3.p(45.4, 0), A5)
with pris(CR): barre('Tige_pinces', F3.p(37, 0), F3.p(45, 0), 1.4, 'acier_poli', n=8); boite('Noix', (0,0,0), (4.4, 5, 7.4), 'bronze', .6, F3.m(45.4, 0))
MO = []
for s, nom in ((1, 'haut'), (-1, 'bas')):
    m = pivot('mors_'+nom, F3.p(55, 6*s), A5); MO.append(m)
    with pris(m):
        L = [(46,11), (48.4,13.4), (54,10.4), (60,10.6), (68,15), (77,14.6), (86,10.6), (91,9.6), (91,5.1), (88.6,5.1), (87.4,6), (85.8,5.1), (84.6,6), (83,5.1), (81.8,6), (80,5.4), (76.6,9), (69,10.4), (62,6.4), (56,2.4), (51.6,4.4), (47,9)]
        plaque('Mors', [[(u, w*s) for u, w in L][::s]], 5.6, F3.m(), 'fer_noir', .7); boite('Joue_mors', (0,0,0), (9.4, 2.6, 10), 'acier', .7, F3.m(86, 7.4*s)); [boulon(F3.p(86, 8.6*s, x), F3.W*s, .8) for x in (3.6, -3.6)]
    bielle(F3.p(45.4, 1.2*s), F3.p(48, 11*s), UX, 1.6, 1.5, 2, 'acier', (CR, m))
compte('tenailles')

# ================ 9. l'œil de poignet : lentille de 45 mm, visière en deux paupières, verres fumés
OX = -28.; PO = F3.p(9, 17, OX)
with pris(A4): barre('Bras_oeil', F3.p(3, 6, -13), F3.p(6, 9, OX), 2.6, 'laiton_mat', n=8); boite('Patte_oeil', (0,0,0), (9, 9, 3), 'laiton_mat', .6, F3.m(3, 5, -14.4)); tour('Rotule_oeil', [(0,-4), (4.4,-4), (4.8,-2), (4.8,1), (3.4,2), (3.4,5), (0,5)], repere(F3.p(8, 7.6, OX), F3.W), 'laiton', 14); flexible([F3.p(-2, -3, -14.6), F3.p(-14, 2, -21), F3.p(-15, 14, OX), F3.p(-5, 17, OX)], 1, 'toile', pas=4.5)
OE = pivot('oeil', PO, A4)
with pris(OE):
    KO = 1.28; FO = repere(PO, F3.U)@Matrix.Scale(KO, 4); tour('Boitier_oeil', arr([(0,-12), (4.6,-12), (5.6,-10), (5.6,-7), (9.6,-5), (9.6,6), (11,6.4), (11,9), (9.4,9.8), (7.6,9.8), (7,6.6)], .4), FO, 'laiton', 26)
    tour('Iris', [(7.4,7.4), (3,5.8)], FO, 'fer_noir', 14); tour('Selenium', [(3.7,6.15), (1.5,5.2)], FO, 'cuivre', 10); tour('Iris_noir', [(5.8,9.8), (3,11.15)], FO, 'fer_noir', 14); tour('Pupille', [(3.1,10.95), (2,11.9), (0,12.2)], FO, 'lueur', 10); tour('Lentille', [(7.6,8), (5.6,10), (2.8,11.2), (0,11.6)], FO, 'verre_ambre', 14)
    for i in range(7): a = i*np.pi*2/7; boite('Lame_iris', (0,0,0), (4, 1.2, .3), 'acier', .1, FO@Matrix.Rotation(a, 4, 'Z')@Matrix.Translation((5.2, .6, 6.9))@Matrix.Rotation(.45, 4, 'Z')@Matrix.Rotation(-.35, 4, 'Y'))
    couronne(FO, 10.3, 6, .5, 8.8, a0=.52); tour('Ailettes', [(5.4,-10), (8,-10), (8,-9.3), (5.6,-9.3), (5.6,-8.6), (8,-8.6), (8,-7.9), (5.6,-7.9)], FO, 'laiton_mat', 14); [tour('Pivot_visiere', [(2.6,-.6), (2.6,3.4), (1.6,4), (0,4)], repere(PO+UX*s*9.4*KO, UX*s), 'acier', 10) for s in (1, -1)]
    ce = PO-UX*11+F3.W*16.4+F3.U*3.6; plaque('Revolver', [cercle(0, 0, 5.4, 14)]+[cercle(3*math.cos(a), 3*math.sin(a), 1.6, 7) for a in (0, 2.09, 4.19)], .7, repere(ce, F3.U), 'laiton_mat', .15); [tour('Verre_fume', [(1.9,0), (0,.2)], repere(ce, F3.U)@Matrix.Translation((3*math.cos(a), 3*math.sin(a), 0)), m, 7) for a, m in ((0, 'verre_ambre'), (2.09, 'vitre_sale'), (4.19, 'vitre_sale'))]; barre('Axe_revolver', ce-F3.U*7, ce+F3.U*1, .8, 'acier', n=5); boite('Bras_revolver', (0,0,0), (3, 8, 2.4), 'laiton', .4, base3(ce-F3.U*5-F3.W*3.4+UX*1.4, F3.U, -UX))          # verres fumés en revolver
def coque(r, b0, b1, n=5, m=11, ep=.7):
    """calotte de visière tournant autour de l'axe X, de l'élévation b0 à b1"""
    V = [PO+(F3.U*math.cos(rad(a))+F3.W*math.sin(rad(a)))*q*math.cos(rad(b))*1.05+UX*q*math.sin(rad(b)) for q in (r, r-ep) for a in np.linspace(b0, b1, n) for b in np.linspace(-76, 76, m)]; k = n*m; G = lambda i, j, c: c*k+i*m+j; f = []
    for i in range(n-1):
        for j in range(m-1): f += [[G(i,j,0), G(i,j+1,0), G(i+1,j+1,0), G(i+1,j,0)], [G(i,j,1), G(i+1,j,1), G(i+1,j+1,1), G(i,j+1,1)]]
        f += [[G(i,0,0), G(i+1,0,0), G(i+1,0,1), G(i,0,1)], [G(i,m-1,0), G(i,m-1,1), G(i+1,m-1,1), G(i+1,m-1,0)]]
    for j in range(m-1): f += [[G(0,j,0), G(0,j,1), G(0,j+1,1), G(0,j+1,0)], [G(n-1,j,0), G(n-1,j+1,0), G(n-1,j+1,1), G(n-1,j,1)]]
    return maillage('Paupiere', V, f, 'peinture_rouge', lisse=40.)
PH = pivot('paupiere_haut', PO, OE); PB = pivot('paupiere_bas', PO, OE)
with pris(PH): coque(16.6, 24, 104, ep=1.)
with pris(PB): coque(16.1, -98, -26, ep=1.)
compte('oeil')
tour('Premier_ecrou', [(1.2,-1), (2.3,-1), (2.3,1), (1.2,1), (1.2,-1)], repere((-20, -46.2, 323.6), (.3, -1, .1)), 'laiton', 6); tube([(-20, -44.6, 337), (-20, -46, 336), (-20, -46.1, 325.2), (-20, -47.6, 324.6)], .22, 'cuivre', 0, 4)          # le premier écrou de son serrage : son acte de naissance

# ================ 10. éclairage, traces de vie, ancres
FL = repere((-31, -46.6, 332), (-.1, -.2, -1)); lampe_ampoule((-31, -46.6, 332), (-.1, -.2, -1), 3.4, cage=False, puissance=110, portee=8); barre('Pied_filament', FL@V3((0,0,-1)), FL@V3((0,0,4.4)), .5, 'acier', n=4); boite('Patte_lampe', (-31, -45.6, 334.6), (7, 6, 4), 'fer_noir', .4); tour('Abat_jour', [(2.8,1), (4,0), (10,-5), (10,-5.6), (3.6,-.8), (2.8,0)], repere((-31, -46.8, 331), (.1, .2, 1)), 'email_blanc', 16); tour('Douille', [(1.4,2.6), (2.4,2.6), (2.4,3.7), (1.4,3.7)], repere((-31, -46.6, 332), (-.1, -.2, -1)), 'laiton', 8)
barre('Cle_carree', (33, -40.5, 335), (33, -40.5, 319), .6, 'acier', n=4); barre('Poignee_cle', (28.4, -40.5, 319), (37.6, -40.5, 319), .7, 'acier', n=5)          # clé de 9 mm glissée dans un creux de platine
plaque_id((0, YA-1.34, 362), -UY, [('BRAS DE FORGE', 3.6), ('SÉRIE V  N° 58', 3.6), ('PROPRIÉTÉ DE LA FONDERIE', 2.2)], 35, 17)
vapeur((0, 57, ZM+6), UZ, .35, .05, .9, rythme=.9); vapeur((0, 96, ZM+29), UZ, .4, .08, 1.6, rythme=.12)
ancre('regard', F3.p(20, 17, OX), F3.U, parent=OE); ancre('main', F3.p(88, 0), F3.U, parent=A5, cote='droite'); ancre('prise_vapeur', (XV, YV, 100), -UY); ancre('prise_courant', (0, YCa-11, 124), -UY)
ancre('interaction', (XV, 84, 124), -UY, action='isoler la Veine'); ancre('interaction', (33, -46, 320), -UY, action='prendre la clé carrée'); ancre('interaction', (0, 84, 170), -UY, action='lire le compteur de platine')
ancre('poste', (62, 66, 0), (-.8, .6, 0), metier='graisseur'); ancre('poste', (-10, -312, 0), (0, 1, 0), metier='aide de forge'); ancre('poste', tuple(R_(62, YR, 0)), MR.to_3x3()@-UX, metier='chauffeur de réchaud'); [ancre('accroche', q, -UZ).__setitem__('info', json.dumps(dict(sorte=k))) for q, k in (((-39, -38, 330), 'lanterne'), ((20, 60, 340), 'palan'))]

# ================ mouvement
D0 = [deg(a1), deg(a2-a1), deg(a4-a2)]; bpy.context.view_layer.update(); PRISE = None
def pose(az=0., r=92., z=122., tilt=-12., masse=14., a5=0., ouvre=9., volets=(0,)*6, pan=0., tete=0., pau=0., tenu=False):
    """met la machine en place. ouvre : écart des mors en degrés (0 = lingot serré) ; volets : 0 mi-clos, -32 à plat fermé, +50 ouvert ; pau : 0 ouvert, 1 clos"""
    b1, b2 = cin(r, z); tourner(A1, z=az); tourner(PG, z=-8*az); tourner(A2, x=-(deg(b1)-D0[0])); tourner(A3, x=-(deg(b2-b1)-D0[1])); q = -(tilt-deg(b2)-D0[2]); tourner(A4, x=q); tourner(PP, z=-q*2); tourner(PR_, z=3*(deg(b2-b1)-D0[1]))
    tourner(MA, x=-(masse-N0['masse'])); tourner(A5, z=a5); tourner(PQ, z=-a5*20/12); tourner(MO[0], x=-ouvre); tourner(MO[1], x=ouvre); CR.matrix_local = Matrix.Translation((0, 0, -ouvre*.15))@Matrix([list(l) for l in CR['repos']])                                   # A5 a son axe Z le long des tenailles
    for v, a in zip(VO, volets): tourner(v, z=max(-32, a-15))
    tourner(OE, x=-tete, z=pan); tourner(PH, x=pau*46); tourner(PB, x=-pau*22)
    if tenu: bpy.context.view_layer.update(); LG.matrix_local = A5.matrix_world@PRISE
def piste(t, cles):
    """valeur au temps t d'une suite de clés (temps, valeur, allure de l'arrivée) : s douce, c chute, r relèvement freiné, l linéaire"""
    if t <= cles[0][0]: return cles[0][1]
    for a, b in zip(cles, cles[1:]):
        if t <= b[0]: q = (t-a[0])/max(b[0]-a[0], 1e-6); k = b[2] if len(b) > 2 else 's'; q = q*q*(3-2*q) if k == 's' else q*q if k == 'c' else 1-(1-q)**2 if k == 'r' else q; return a[1]+(b[1]-a[1])*q
    return cles[-1][1]
choc = lambda t, t0, k=9., f=7.: math.exp(-k*(t-t0))*math.sin(2*math.pi*f*(t-t0)) if t >= t0 else 0.
neutre(); pose(AZR, RP, ZP, 0, 14, 0, 0); bpy.context.view_layer.update(); PRISE = A5.matrix_world.inverted()@Matrix([list(l) for l in LG['repos']]); neutre()
OUV = 9.; AZG = -34.                                         # azimut de garde : le bras se tient de côté, dégagé de la potence, l'œil vers l'allée
def repos(t):
    s = 5*t; b = onde(t); p = .5*onde(t, 5)*(.6+.4*onde(t, 1, .3))                                                # la pompe fait frémir tout le bras à 0,9 coup par seconde
    pose(AZG+3.2*onde(t, 1, .1)+1.1*onde(t, 2), 92+2.2*onde(t, 1, .55)+.35*p, 122+3.4*b+.5*p, -12+2.6*onde(t, 1, .8)+.4*p, 14+1.4*onde(t, 1, .62)+.5*p, 9*onde(t, 1, .35), OUV+1.5*onde(t, 2, .1), [10*onde(t, 1, .13*i)+(24*max(0, onde(t, 1, .45))**6 if i in (1, 4) else 0) for i in range(6)], 26*piste(s, [(0,0), (.8,0), (1.15,1), (2.3,1), (2.6,-.55), (3.7,-.55), (4.1,0), (5,0)]), 6*onde(t, 2, .2), .06+.94*max(0, 1-abs(s-2.45)/.14)+.94*max(0, 1-abs(s-4.05)/.12))
TF = (4.6, 6.1, 7.6, 7.95); DT = 11.                      # 40 coups par minute, puis le petit rebond « assez »
def travail(t):
    s = DT*t; az = piste(s, [(0,0), (1.15,43.2), (1.4,AZR), (2.55,AZR), (3.45,-1.6), (3.75,0), (8.35,0), (9.2,43.0), (9.45,AZR), (10.15,AZR), (11,0)])
    r = piste(s, [(0,92), (.9,97), (1.45,97), (1.8,RP), (9.85,RP), (10.15,97), (11,92)]); z = piste(s, [(0,122), (.9,116), (1.4,ZP), (2.1,ZP), (2.65,121), (3.3,121), (3.85,ZP), (8.0,ZP), (8.5,121), (9.1,119), (9.6,ZP), (10.1,ZP), (10.6,118), (11,122)])
    a5 = piste(s, [(4.85,0), (5.35,94), (5.5,90), (6.35,90), (6.85,184), (7.0,180), (8.3,180), (9.2,0)]); lev = 0
    for a, b in ((4.75, 5.5), (6.25, 7.0)):
        if a < s < b: lev += 4.4*math.sin(math.pi*(s-a)/(b-a))**.7
    m = piste(s, [(0,14), (1.2,9), (3.3,12), (3.7,18), (4.3,40,'r'), (4.45,40), (4.6,0,'c'), (4.7,7,'r'), (4.95,10), (5.75,40,'r'), (5.95,40), (6.1,0,'c'), (6.2,7,'r'), (6.45,10), (7.25,41,'r'), (7.45,41), (7.6,0,'c'), (7.76,13,'r'), (7.95,0,'c'), (8.05,5,'r'), (8.5,16), (9.3,9), (11,14)])
    k = sum(choc(s, a)*(1 if i < 3 else .4) for i, a in enumerate(TF)); o = piste(s, [(0,OUV), (1.2,11), (1.85,11), (2.08,-.1), (2.2,0), (9.62,0), (9.85,11), (11,OUV)])
    ch = piste(s, [(0,0), (1.2,-31), (2.6,-26), (8.2,-31), (10.2,-31), (11,0)]); pose(az, r+.5*k, z+lev+0, piste(s, [(0,-12), (1.3,0), (10.1,0), (11,-12)]), m, a5, o, [ch+k*7*(1+.3*i) for i in range(6)], piste(s, [(0,0), (.5,18), (1.3,0), (8.3,0), (8.7,16), (9.4,0), (11,0)]), piste(s, [(0,0), (1.4,-9), (9.8,-9), (11,0)])+k*2, min(1, .1+piste(s, [(0,0), (3.6,.25), (8.1,.25), (9,0)])+sum(.75*max(0, 1-abs(s-a-.02)/.13) for a in TF)), 2.08 <= s <= 9.62)
def parle(t):
    """il descend et frappe l'enclume nue : deux coups longs, un roulé, puis les deux coups de son nom"""
    s = 5*t; q = lisse_(min(1, s/.9))*lisse_(min(1, (5-s)/.9)); C_ = (.95, 1.55, 2.5, 2.66, 2.82, 3.7, 4.0); m = 0.
    for i, c in enumerate(C_):
        a = 30 if i < 2 else 9 if i < 5 else 40 if i == 5 else 18; av = .3 if i in (0, 1, 5) else .08 if i < 5 else .15; ap = .22 if i in (0, 1, 6) else .08 if i < 5 else .15
        if c-av <= s < c: m = max(m, a*(1-((s-c+av)/av)**2))
        elif c <= s < c+ap: m = max(m, a*.45*math.sin(math.pi*(s-c)/ap))
        if c-av*2 <= s < c-av: m = max(m, a*lisse_((s-c+2*av)/av))
    k = sum(choc(s, c, 11, 8) for c in C_); pose(AZG*(1-q)-5*q*onde(t), 92+(RP-92)*q, 122+(79-122)*q+.75*q*m, -12+12*q, 14+(m+.3-14)*q if q > .98 else 14+(max(m, 6)-14)*q, 35*q*onde(t, 1, .1), OUV+3*q*onde(t, 3), [q*(-12+38*max(0, onde(t, 3, .1*i)))+4*k for i in range(6)], 24*q*onde(t, 1, .15), 10*q+2*k, .08+.5*sum(max(0, 1-abs(s-c)/.12) for c in C_ if c not in (2.66,)) if s < 4.4 else .08)
def peur(t):
    """replié contre la voûte, mors clos, volets serrés, il tremble"""
    v = .5*onde(t, 9)+.3*onde(t, 14, .2); pose(-82+5*onde(t, 1, .2)+.8*v, 80+v, 150+1.6*onde(t)+1.2*v, 4+2*onde(t, 1, .4)+v, 13+1.2*v, 0, 0, [-32+1.5*v]*6, 30*onde(t, 1, .3), 8, .9+.08*onde(t, 2))
def froid(t):
    """la veille : tête basse, il balance son premier axe de 60 degrés pour remonter son ressort"""
    pose(-60+24*onde(t), 134+2*onde(t, 2), 58+2.5*onde(t, 2, .2), -24+3*onde(t, 1, -.12), 5+1.5*onde(t, 1, -.15), 6*onde(t, 1, -.1), 3, [26+5*onde(t, 1, .04*i) for i in range(6)], 10*onde(t, 1, -.1), -8, .8+.1*onde(t, 2))
cycle('repos', 5, repos); cycle('travail', DT, travail); cycle('parle', 5, parle); cycle('peur', 2.5, peur); cycle('froid', 9, froid)
ancre('emetteur', (0, YE, ZP+5), (0, -.4, .6), UZ, None, genre='etincelles', debit=2.2, taille=.02, vitesse=4.5, rythme=.4, cycle='travail', instants=[round(a/DT, 3) for a in TF])
for o in bpy.data.objects:
    if o.type == 'FONT' and o.data.size < 5: o.data.resolution_u = 1                                # gravures : deux segments par courbe suffisent
compte('fin', True)
exporter(dict(titre='Bras de forge n° 58', espece='Bras de forge', code='BES-BRAS-FORGE', metier='tenant et frappeur', resume="Tenant de série V dont le frappeur, le n° 57, est parti à la refonte : il porte sa masse au poignet et frappe seul.", fiche='docs/bestiaire/main-d-oeuvre/bras-de-forge.md', coups=[round(a/DT, 3) for a in TF]), taille=(0, 0, 0))
