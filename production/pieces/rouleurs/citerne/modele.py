"""La Citerne (BES-ROUL-CITE). Porteuse d'eau adoucie : trois cuves debout, dépareillées, sur six roues, un balancier de laiton pour tête.
Énergie : col de recharge (prise de croupe) -> accumulateur 400 kg d'eau à 16 bar sous le ventre -> détente dans deux cylindres de route
(coulisses sur le vilebrequin, pignon z16 -> roue z64 module 4 sur l'essieu arrière) et dans le petit cylindre du balancier.
Eau : prise d'eau -> collecteur haut -> trois cuves -> une vanne par cuve -> collecteur bas -> turbine-compteur -> quatre robinets ; pompe -> refoulement.
Perte : soupape, purges gelées, égouttures. Entretien : visites boulonnées, graisseurs, tendeurs."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
import base, meca
demarrer('citerne', 'vehicule', tol=.55)
V = V3
def roue(nom, m, z, ep, Mx, mat, tours=0., parent=None, trou=0., bras=0):
    """roue à denture trapézoïdale (4 points par dent), dent 0 sur +X comme la développante ; inscrite au registre des engrenages"""
    g = math.pi/z; rp = m*z/2; P = [(r*math.cos(2*g*i+da*g), r*math.sin(2*g*i+da*g)) for i in range(z) for r, da in ((rp-1.16*m, -.76), (rp+m, -.3), (rp+m, .3), (rp-1.16*m, .76))]; L = [P]
    if trou: L.append(cercle(0, 0, trou, 8))
    for i in range(bras):
        a0 = 2*math.pi*i/bras; a1 = a0+2*math.pi/bras; ro = rp-3*m; ri = max(trou*2., rp*.26); w = .08*rp+.2*m
        L.append([(ro*math.cos(a), ro*math.sin(a)) for a in np.linspace(a0+w/ro, a1-w/ro, 5)]+[(ri*math.cos(a), ri*math.sin(a)) for a in np.linspace(a1-w/ri, a0+w/ri, 2)])
    o = plaque(nom, L, ep, Mx, mat, 0.); import anim
    r = anim.rotor(o, tours, parent=parent) if tours or parent else o; meca.ENGRENAGES.append(dict(o=o, m=m, z=z, ep=ep, tours=tours, M=Mx.copy())); return r

# ---------------- visserie allégée (budget : 60 000 triangles)
def rivets(P, N, r, mat='bronze', h=.7, nom='Rivets'):
    a = np.arange(3)*np.pi*2/3; B = np.r_[np.c_[1.15*r*np.cos(a), 1.15*r*np.sin(a), 0*a-.3], np.c_[.7*r*np.cos(a), .7*r*np.sin(a), 0*a+h*r]]; Vv = []; Ff = []
    for i, (p, d) in enumerate(zip(P, N)):
        Q = np.array(V(d).to_track_quat('Z', 'Y').to_matrix()); Vv.append(B@Q.T+np.array(p)); k = 6*i; Ff += [[k+j, k+(j+1) % 3, k+3+(j+1) % 3, k+3+j] for j in range(3)]+[[k+3+j for j in range(3)]]
    return maillage(nom, np.concatenate(Vv), Ff, mat, lisse=75.)
def couronne_vis(Mx, R0, n, r, z=0., mat='acier', tete='carree', a0=0.):
    n = max(4, int(n*.3)); d = Mx.to_3x3()@UZ; a = a0+np.arange(n)*2*np.pi/n; rivets([Mx@V((R0*math.cos(q), R0*math.sin(q), z)) for q in a], [d]*n, r*1.35, mat, .8, 'Vis_couronne')
def vis(p, n, r=.3, mat='acier', tete='carree', rondelle=True): rivets([V(p)], [V(n)], r*1.35, mat, .9, 'Vis')
def graisseur(p, n, r=.6): tour('Graisseur', [(r*.55,-r*.8), (r,r*.8), (0,r*2.3)], repere(p, n), 'laiton', 6)
_txt = base.texte
def texte(t, Mx, h, mat='encre', ep=.02): o = _txt(t, Mx, h, mat, ep); o.data.resolution_u = 1; o.data.extrude = .012; return o
base.texte = meca.texte = texte
meca.couronne_vis, meca.graisseur, meca.vis, meca.rivets = couronne_vis, graisseur, vis, rivets
def tige(a, b, r, mat='fer_noir', nom='Tige', n=4): a, b = V(a), V(b); l = (b-a).length; return tour(nom, [(0,0), (r,0), (r,l), (0,l)], repere(a, b-a), mat, n)
def disque(nom, c, axe, r, ep, mat, bv=.3, n=None):
    return tour(nom, [(0,-ep/2), (r-bv,-ep/2), (r,-ep/2+bv), (r,ep/2-bv), (r-bv,ep/2), (0,ep/2)], repere(V(c), axe), mat, n)
def tube(pts, r, mat='cuivre', nom='Tube', n=6, lis=False, rayons=None):
    P = [V(p) for p in pts]
    if lis: P = lissage(P, (len(P)-1)*5+1)
    return tuyau(nom, P, r, mat, lisse=False, n=n, rayons=rayons)
def tuyauterie(pts, r, mat='cuivre', coude=None):
    return tuyau('Conduite', coudes(pts, coude or r*2.5), r, mat, lisse=False, n=5)
def anneau(c, axe, r, ep, mat='laiton', larg=None):
    l = larg or ep; return tour('Bague', [(r-.6,-l/2), (r+ep*.5,-l/2), (r+ep*.5,l/2), (r-.2,l/2)], repere(V(c), axe), mat, 6 if r < 4 else 8 if r < 9 else 20)
def glacon(p, l, r=1.1): tour('Glacon', [(r,0), (r*.55,-l*.4), (r*.3,-l*.62), (r*.34,-l*.7), (0,-l)], repere(V(p), UZ), 'verre', 4)

def bride(p, d, r, mat='fonte', n=6):
    F = repere(p, d); e = r*.2; tour('Bride', [(r*.9,-e), (r*1.55,-e), (r*1.55,e), (r*.9,e)], F, mat, 8)
    rivets([F@V((r*1.25*math.cos(a), r*1.25*math.sin(a), s_*e)) for s_ in (1,-1) for a in (.4, 3.5)], [V(d).normalized()*s_ for s_ in (1,-1) for a in range(2)], r*.2, 'acier')
def volant(p, n, r, mat='peinture_rouge', bras=4, tige=None, pivot=None):
    F = repere(p, n); t = np.linspace(0, 2*np.pi, 9); tuyau('Volant', [F@V((r*math.cos(a), r*math.sin(a), 0)) for a in t], r*.12, mat, lisse=False, n=4, bouts=False)
    for i in range(2): a = math.pi*i/2; tuyau('Bras', [F@V((s_*r*math.cos(a), s_*r*math.sin(a), 0)) for s_ in (-1,1)], r*.08, mat, lisse=False, n=4)
    if tige: tuyau('Tige_vanne', [F@V((0,0,-tige)), F@V((0,0,r*.3))], r*.12, 'acier_poli', lisse=False, n=5)
def robinet(p, d, n, r, mat='laiton'):
    F = repere(p, d); tour('Corps_vanne', [(r*1.4,-r*2), (r*1.4,-r*1.5), (r*1.15,-r*1.4), (r*1.65,0), (r*1.15,r*1.4), (r*1.4,r*1.5), (r*1.4,r*2)], F, mat, 10)
    tour('Chapeau_vanne', [(r*1.1,r*.6), (r*1.1,r*2.2), (r*.6,r*2.4), (r*.5,r*3.2), (0,r*3.2)], repere(p, n), mat, 8); volant(V(p)+V(n).normalized()*r*4.4, n, r*2., tige=r*1.6)
# ================= pivots
YAV, YMI, YAR = -105., 30., 145.
RA, RM = 30., 31.
CAISSE = pivot('caisse', (0, YAR, RA))
ZB = 106.                                            # assise des cuves
CUVES = [dict(y=-75., r=52.5, h=110., mat='fer_blanc', use='cuivre'), dict(y=38., r=57.5, h=100., mat='cuivre', use='fer_blanc'), dict(y=148., r=50., h=115., mat='fer_blanc', use='cuivre')]

# ================= six roues : quatre à voile plein, deux à rayons (et pas du même fourgon)
def roue_route(y, s, R_, rayons=0):
    c = V((s*68, y, R_)); F = repere(c, UX); W = 1./(2*math.pi*R_*.01); e = s    # e : côté extérieur
    A = lambda pts: [(r, z) for r, z in pts]
    m = tour('Moyeu', [(0,-6), (5,-6), (6,-5), (7.6,-4), (7.6,4), (6,5.2), (5,6.4), (0,6.4)] if e > 0 else [(0,-6.4), (5,-6.4), (6,-5.2), (7.6,-4), (7.6,4), (6,5), (5,6), (0,6)], F, 'laiton' if rayons != 7 else 'bronze', 14); rt = rotor(m, W)
    with pris(rt):
        tour('Bandage', [(R_-3,-4.6), (R_-1,-5), (R_,-3.8), (R_,3.8), (R_-1,5), (R_-3,4.6), (R_-3,-4.6)], F, 'acier', 20)
        tour('Jante', [(R_-6.5,-3.4), (R_-2.8,-4), (R_-2.8,4), (R_-6.5,3.4), (R_-6.5,-3.4)], F, 'fonte', 20)
        if rayons:
            for i in range(rayons):
                a = 2*math.pi*i/rayons+.25; d = V((0, math.cos(a), math.sin(a)))
                tube([c+d*6, c+d*14, c+d*(R_-5.8)], 1.8, 'peinture_rouge' if not (rayons == 7 and i == 2) else 'acier', 'Rai', 6, rayons=[2.3, 1.5, 1.3])
        else:
            tour('Voile', [(7,e*.4), (12,e*1.6), (18,-e*.2), (R_-6,e*.8), (R_-6,e*.8-e*1.6), (18,-e*1.8), (12,e*0), (7,-e*1.2)][::e], F, 'peinture_rouge', 20)
            for i in range(5):
                a = 2*math.pi*i/5+y*.03; p = c+V((e*.1, math.cos(a)*17, math.sin(a)*17))
                tour('Regard_voile', [(3.4,-.5), (3.4,.5), (0,.5)][::1], repere(p, UX*s), 'trou', 8); anneau(p+V((e*.3,0,0)), UX, 3.6, 1.0, 'fonte', .8)
                q = a+.63; tige(c+V((e*1.0, math.cos(q)*7, math.sin(q)*7)), c+V((e*1.0, math.cos(q)*(R_-6), math.sin(q)*(R_-6))), .9, 'fonte', 'Nervure', 4)
        rivets([c+V((s*4.1, (R_-4.6)*math.cos(a), (R_-4.6)*math.sin(a))) for a in np.arange(8)*2*math.pi/8+y*.1], [UX*s]*8, .9, 'fer_noir')
        boite('Clavette', c+V((-s*6.2, 0, 2.8)), (2.4, 2, 3.4), 'acier', .2)
        couronne_vis(repere(c+UX*s*5.2, UX*s), 5.6, 8, .65, .2, 'acier')
        tour('Chapeau', [(3.6,0), (3.6,1.6), (2.2,2.8), (0,3)], repere(c+UX*s*6, UX*s), 'bronze' if rayons else 'laiton', 8)
        graisseur(c+V((s*7.4, 0, 2.2)), UX*s, .6)
for s in (1,-1):
    roue_route(YAV, s, RA); roue_route(YAR, s, RA); roue_route(YMI, s, RM, 8 if s > 0 else 7)
for y, r_ in ((YAV, RA), (YMI, RM), (YAR, RA)):
    tige((-75.5, y, r_), (75.5, y, r_), 2.6, 'acier_poli', 'Essieu', 10)
    for s in (1,-1): tour('Collet_essieu', [(2.4,-1.6), (4.2,-1.6), (4.2,1.6), (2.4,1.6)], repere((s*61.8, y, r_), UX), 'bronze', 10)
# ressorts à lames, boîtes d'essieu, jumelles
with pris(CAISSE):
    for y, r_ in ((YAV, RA), (YMI, RM), (YAR, RA)):
        for s in (1,-1):
            for i in range(3):
                L = 30-i*7.5
                balayage('Lame', [V((s*41, y+t*L, 54-i*1.6-(1-t*t)*0+4.6*(t*L/30)**2-5)) for t in (-1,-.5,0,.5,1)], [(-2.6,-.9), (2.6,-.9), (2.6,.9), (-2.6,.9)], 'acier')
            boite('Boite_essieu', (s*41, y, r_+6), (8, 9, 14), 'fonte', 1.2); couronne_vis(repere((s*45, y, r_), UX*s), 3.2, 6, .6)
            boite('Bride_ressort', (s*41, y, 46.5), (7, 4, 9), 'fer_noir', .3); graisseur((s*45, y, r_+7.5), UX*s, .8)
            for e in (-29, 29): tige((s*41, y+e, 53.6), (s*41, y+e*.93, 65), 1.2, 'fer_noir', 'Jumelle'); vis((s*43, y+e, 54), UX*s, .8)

# ================= châssis : longerons, traverses, plate-forme de proue, butoirs
with pris(CAISSE):
    for s in (1,-1):
        balayage('Longeron', [V((s*40, y, z)) for y, z in ((-196,70), (-176,70), (-60,70), (60,70), (150,70), (186,70), (198,66))], [(-2.2,-6), (2.2,-6), (2.2,6), (-2.2,6)], 'peinture_rouge')
        for dz in (-6.4, 6.4): balayage('Aile_longeron', [V((s*40, -196, 70+dz)), V((s*40, 186, 70+dz))], [(-3.6,-.6), (3.6,-.6), (3.6,.6), (-3.6,.6)], 'fer_noir')
        rivets([V((s*42.3, y, z)) for y in np.arange(-190, 184, 46) for z in (66.5, 73.5)], [UX*s]*(2*len(np.arange(-190, 184, 46))), .85)
    for s in (1,-1): balayage('Lisere', [V((s*43, -196, 70)), V((s*43, 186, 70))], [(-.9,-1.1), (.9,-1.1), (.9,1.1), (-.9,1.1)], 'laiton')
    for y in (-192, -130, -60, 4, 70, 120, 192): tige((-40, y, 69), (40, y, 69), 2.4, 'fer_noir', 'Traverse', 8)
    boite('Plate_forme', (0, -165, 77.2), (84, 70, 2.6), 'plaque_sol', .4)
    rivets([V((x, y, 78.6)) for x in (-38, 38) for y in np.arange(-196, -130, 9)]+[V((x, -197, 78.6)) for x in np.arange(-32, 33, 9)], [UZ]*(2*len(np.arange(-196, -130, 9))+len(np.arange(-32, 33, 9))), .9)
    tige((-52, -199, 66), (52, -199, 66), 3.4, 'acier', 'Butoir', 10)
    for s in (1,-1):
        disque('Tampon', (s*52, -199, 66), UX, 5.4, 4, 'bronze', 1.2, 12); tige((s*40, -194, 68), (s*40, -199, 66), 2.6, 'fonte')
    plaque_id((-21, -200.6, 67), -UY, [('CITERNE 2-037', 3.2), ('DE LA FONDERIE', 1.8)], 34, 8, 'laiton_mat')
    tige((-21, -199.8, 66), (-21, -196, 66), 2., 'fer_noir')

# ================= cuves : trois chaudières mortes
def RZ(c, z):
    u = max(-1., min(1., (z-ZB-c['h']/2)/(c['h']/2))); return c['r']-11.*u*u
def coque(c):
    y, r, h = c['y'], c['r'], c['h']; n = 28; th = np.linspace(0, 2*np.pi, n, endpoint=False); z0, z1 = ZB, ZB+h
    def w(k, base_): return base_*(1+.55*np.sin(3*th+k*2.1+y)+.35*np.sin(7*th+k*4.7)+.2*np.sin(13*th+k))
    ha, hb = z0+20, z1-20
    rows = [np.full(n, z0), z0+5+w(0, 3).clip(0, 8), ha-3.6-w(1, 3.2).clip(0, 8), np.full(n, ha), ha+3.6+w(2, 3.2).clip(0, 9), np.full(n, z0+h*.36), np.full(n, z0+h*.5), np.full(n, z0+h*.64), hb-3.6-w(3, 3.2).clip(0, 9), np.full(n, hb), hb+3.6+w(4, 3.2).clip(0, 8), np.full(n, z1)]
    mats = [c['use'], c['mat'], c['use'], c['use'], c['mat'], c['mat'], c['mat'], c['mat'], c['use'], c['use'], c['mat']]
    Q = [np.array([RZ(c, z) for z in row]) for row in rows]
    P = np.array([np.c_[q*np.cos(th), y+q*np.sin(th), row] for q, row in zip(Q, rows)])
    for m in set(mats):
        F = [[j*n+i, j*n+(i+1) % n, (j+1)*n+(i+1) % n, (j+1)*n+i] for j in range(len(mats)) if mats[j] == m for i in range(n)]
        u = sorted({v for f in F for v in f}); mp = {v: k for k, v in enumerate(u)}
        maillage('Cuve', P.reshape(-1, 3)[u], [[mp[v] for v in f] for f in F], m, lisse=60.)
def P_(c, a, z, d=0.): q = RZ(c, z)+d; return V((q*math.cos(a), c['y']+q*math.sin(a), z))
def N_(a): return V((math.cos(a), math.sin(a), 0))
def tendeur(c, z, a, mat='fer_noir'):
    """cercle de fer fendu en a, deux chapes et un manchon à six pans"""
    da = 17./c['r']
    balayage('Cercle', [P_(c, t, z, .9) for t in np.linspace(a+da/2, a+2*math.pi-da/2, 23)], [(-.9,-3), (.9,-3), (.9,3), (-.9,3)], mat)
    e = [P_(c, a-da/2, z, 3.6), P_(c, a+da/2, z, 3.6)]
    for p, q in ((e[0], a-da/2), (e[1], a+da/2)):
        boite('Chape_cercle', (0,0,0), (5, 3, 6.6), 'fonte', .5, base3(P_(c, q, z, 2.6), N_(q), UZ))
    tige(e[0], e[1], .9, 'acier', 'Filet', 8); m = (e[0]+e[1])/2; d = (e[1]-e[0]).normalized()
    tour('Manchon', [(0,-3.6), (2.0,-3.6), (2.4,-3), (2.4,3), (2.0,3.6), (0,3.6)], repere(m, d), 'laiton', 6)
    for q in (e[0], e[1]): tour('Ecrou_tendeur', [(0,-.9), (1.8,-.9), (1.8,.9), (0,.9)], repere(q, d), 'acier', 6)
def rang_rivets(c, z, pas=25, d=.35, mat='bronze', trou=None):
    n = int(2*math.pi*RZ(c, z)/pas); A = [i*2*math.pi/n+z for i in range(n)]
    rivets([P_(c, a, z, d) for a in A], [N_(a) for a in A], 1.05, mat)
with pris(CAISSE):
    for k, c in enumerate(CUVES):
        coque(c); y, r, h = c['y'], c['r'], c['h']; z1 = ZB+h
        tour('Fond_cuve', [(0,-2), (r-14,-2), (r-11.8,2.4)], repere((0, y, ZB), UZ), 'fer_noir', 40)
        rang_rivets(c, ZB+3.4); rang_rivets(c, z1-4.6); rang_rivets(c, ZB+h/2+1.5, 27, .15, 'acier')
        a0 = math.radians((-62, -70, -55)[k])
        rivets([P_(c, a0+math.pi*.98+dx/r, z, .1) for z in np.arange(ZB+8, z1-6, 14) for dx in (-2.4, 2.4)], [N_(a0+math.pi*.98+dx/r) for z in np.arange(ZB+8, z1-6, 14) for dx in (-2.4, 2.4)], 1.0, 'acier')
        tendeur(c, ZB+20, math.radians((196, 164, 205)[k])); tendeur(c, z1-20, math.radians((158, 200, 166)[k]))
        # couvercle : collet boulonné, dôme, charnière, moraillon
        lm = ('laiton_mat', 'tole', 'cuivre')[k]
        rb = r-10.8; tour('Collet', [(rb-1.5,-1.5), (rb+2.2,-1), (rb+2.2,1.6), (rb-.5,2.4), (rb-4,2.4)], repere((0, y, z1), UZ), 'fer_noir', 30)
        couronne_vis(repere((0, y, z1), UZ), rb+.6, 26, 1.0, 1.8, 'bronze')
        tour('Dome', [(rb-2.5,2), (rb*.85,7), (rb*.62,10), (rb*.33,11.6), (0,12.2)], repere((0, y, z1), UZ), c['mat'], 30)
        tour('Trappe', [(17,9), (17,13), (15,14.4), (9,15.2), (0,15.6)], repere((0, y+(6, -10, 8)[k], z1), UZ), lm, 24)
        couronne_vis(repere((0, y+(6, -10, 8)[k], z1+14), UZ), 13.6, 10, .9)
        yt = y+(6, -10, 8)[k]; tige((-8, yt+17, z1+13), (8, yt+17, z1+13), 1.6, 'acier', 'Charniere'); [boite('Penture', (x, yt+11, z1+13.8), (3, 13, 1.4), 'fer_noir', .3) for x in (-5, 5)]
        boite('Moraillon', (0, yt-17, z1+12), (4, 6, 5), 'fonte', .8); tube([(-5, yt-10, z1+15), (-4, yt-12, z1+18.5), (4, yt-12, z1+18.5), (5, yt-10, z1+15)], 1.0, 'laiton', 'Poignee', 6, True)
        # évent à champignon
        ev = V((-r*.55, y-(12, -16, 10)[k], z1+6))
        tuyauterie([ev, ev+V((0,0,11))], 1.8, 'cuivre'); tour('Champignon', [(0,3.6), (3,2.8), (4.6,0), (1.6,.4)], repere(ev+V((0,0,10)), UZ), 'laiton', 12)
        # selle : collier de fonte et deux traverses sur montants
        tour('Selle', [(r-14,-5), (r-3.5,-5), (r-3.5,-1), (r-5.5,1.4), (r-14,1.4)], repere((0, y, ZB), UZ), 'fonte', 28)
        for dy in (-r*.45, r*.45):
            boite('Sommier', (0, y+dy, ZB-6), (min(88, 2*r*.85), 9, 5), 'fonte', 1.0)
            for s in (1,-1):
                plaque('Montant', [[(-9,0), (9,0), (5,27), (-5,27)]], 3, base3((s*40, y+dy, 75.5), UY, UX), 'fonte', 0.)
                vis((s*41.8, y+dy-4, 78), UX*s, 1.1); vis((s*41.8, y+dy+4, 78), UX*s, 1.1)
        # tirants de sanglage jusqu'au longeron, avec lanterne de serrage
        for a in (math.radians((215, 222, 140)[k]), math.radians((142, 135, 222)[k])):
            p = P_(c, a, ZB+20, 3.4); q = V((-42, p.y, 72)) 
            boite('Patte', (0,0,0), (4, 3.4, 5), 'fonte', .5, base3(P_(c, a, ZB+20, 2.4), N_(a), UZ))
            tige(q, p, .8, 'acier'); tour('Lanterne_serrage', [(0,-3), (1.6,-3), (1.9,-2), (1.9,2), (1.6,3), (0,3)], repere(q.lerp(p, .5), p-q), 'laiton', 6)
            boite('Oreille', q, (6, 4, 5), 'fonte', .6)
    # plaques de chaudière d'origine, chacune d'un fondeur différent
    for k, (a, z, t1, t2) in enumerate(((-86, 160, 'CH. 11-4', '12 BAR'), (174, 172, 'CH. 77', 'MORTE'), (-88, 176, '508', 'LIMÉ'))):
        c = CUVES[k]; a = math.radians(a); n = N_(a); plaque_id(P_(c, a, z, -.3), n, [(t1, 2.6), (t2, 1.9)], 22, 9, 'laiton' if k != 1 else 'laiton_mat')
    # greffes rapportées : tôle rouillée sur la troisième, cuivre sur la première
    for k, a, z, dw, dh, mat in ((2, 205, 158, 30, 26, 'tole_rouillee'), (0, 152, 176, 24, 19, 'cuivre'), (1, -112, 140, 18, 14, 'tole')):
        c = CUVES[k]; a = math.radians(a); A = [a+t*dw/2/c['r'] for t in (-1,-.5,0,.5,1)]
        pts = [P_(c, q, z-dh/2+i*.6, 1.1) for i, q in enumerate(A)]+[P_(c, q, z+dh/2-i*1.1, 1.1) for i, q in enumerate(A)]
        maillage('Rapiece', pts+[P_(c, a_, p.z, -.3) for a_, p in zip(A+A, pts)], [[i, i+1, 6+i, 5+i] for i in range(4)]+[[10, 11, 1, 0], [11, 12, 2, 1], [12, 13, 3, 2], [13, 14, 4, 3], [5, 6, 16, 15], [6, 7, 17, 16], [7, 8, 18, 17], [8, 9, 19, 18], [0, 5, 15, 10], [14, 19, 9, 4]], mat)
        Q = [(q, zz) for q in A for zz in (z-dh/2+4, z+dh/2-6)]
        rivets([P_(c, q, zz, 1.3) for q, zz in Q], [N_(q) for q, zz in Q], 1.3, 'acier')
    # trou de visite au flanc d'entretien de la grosse cuve
    c = CUVES[1]; a = math.radians(178); n = N_(a); G = repere(P_(c, a, 142, -1.5), n)
    tour('Visite', [(15,0), (15,3.6), (13.6,4.8), (10.6,4.8), (10,3.6), (5,4.6), (0,5.4)], G, 'tole', 24); couronne_vis(G, 12.2, 14, 1.1, 4.8, 'acier')
    tube([P_(c, a, 142, 2.5)+V((0,-7,0)), P_(c, a, 142, 8)+V((0,-5,0)), P_(c, a, 142, 8)+V((0,5,0)), P_(c, a, 142, 2.5)+V((0,7,0))], 1.0, 'fonte', 'Poignee_visite', 6, True)
    for d, l in ((-6, 17), (2, 26), (9, 11)):
        tube([P_(c, a+d/57, 127, .5), P_(c, a+(d+1)/57, 127-l*.5, .5), P_(c, a+d/57, 127-l, .4)], 1.0, 'porcelaine', 'Tartre', 4, False, None)

# ================= collecteur haut et prise d'eau de croupe
with pris(CAISSE):
    XT = 22.
    for k, c in enumerate(CUVES):
        p = V((XT, c['y']+(20, 20, -16)[k], ZB+c['h']+6)); tuyauterie([p+V((0,0,-2)), p+V((0,0,9))], 2.6, 'cuivre'); bride(p+V((0,0,3)), UZ, 2.8, 'fonte', 6)
    tuyauterie([(XT, -55, 224), (XT, -34, 224), (XT, -34, 233), (XT, 12, 233), (XT, 12, 224), (XT, 80, 224), (XT, 104, 230), (XT, 132, 230), (XT, 186, 230), (XT, 199, 222), (XT, 199, 168)], 2.6, 'cuivre', 5)
    for c_, y_ in ((0, -55), (1, 58), (2, 132)):
        tuyauterie([(XT, y_, ZB+CUVES[c_]['h']+12), (XT, y_, {0:224,1:224,2:230}[c_])], 2.6); disque('Te', (XT, y_, {0:224,1:224,2:230}[c_]), UY, 4, 7, 'laiton', 1, 10)
    for y_, z_ in ((-18, 233), (90, 226.5), (170, 230)): bride((XT, y_, z_), (0,1,0) if z_ != 226.5 else (0,16,6), 2.8, 'fonte', 6)
    # prise d'eau : col évasé, couvercle retenu par sa chaîne
    PE = V((XT, 199, 160))
    tour('Col_prise', [(2.8,10), (3.4,6), (6.6,3), (7.4,-1), (7.4,-3), (5.6,-3), (5.0,1)], repere(PE, UZ), 'laiton', 16); couronne_vis(repere(PE+V((0,0,-1)), -UZ), 6.4, 8, .7, 2.2)
    tube([PE+V((4.6,0,4)), PE+V((10,-1,2)), PE+V((12,-3,-8)), PE+V((10,-4,-18)), PE+V((8,-6,-22))], .9, 'fer_noir', 'Attache_bouchon', 4, True)
    disque('Bouchon', PE+V((8,-6,-25)), UY, 6, 2.6, 'bronze', .8, 12)
    ancre('prise_eau', PE+V((0,0,-4)), (0,1,0)); ancre('interaction', PE+V((0,3,-4)), (0,1,0), action='prise_eau')

# ================= accumulateur de ventre : 400 kg d'eau à 16 bar
with pris(CAISSE):
    ZA_, RA_ = 68., 29.5
    tour('Accumulateur', [(0,-106), (RA_*.45,-105), (RA_*.8,-101), (RA_,-93), (RA_,93), (RA_*.8,101), (RA_*.45,105), (0,106)], repere((0, 14, ZA_), UY), 'fer_noir', 28)
    for y in (-78, -20, 50, 106):
        anneau((0, y, ZA_), UY, RA_+.2, 1.4, 'acier', 5)
        A = np.arange(8)*2*math.pi/8
        for d in (-1.3, 1.3): rivets([V(((RA_+.7)*math.cos(a), y+d, ZA_+(RA_+.7)*math.sin(a))) for a in A[(np.arange(8)+(d > 0)) % 2 == 0]], [V((math.cos(a), 0, math.sin(a))) for a in A[(np.arange(8)+(d > 0)) % 2 == 0]], 1.0, 'acier')
    # laine de laitier : chemise ouverte sur le dessus, matelas qui déborde
    def laine(y0, y1, a0, a1, s):
        nu, nv = 12, 8; u, v = np.meshgrid(np.linspace(0,1,nu), np.linspace(0,1,nv), indexing='ij'); yy = y0+(y1-y0)*u; a = a0+(a1-a0)*v
        rr = RA_+.6+2.4*fbm(np.c_[yy.ravel()*.16, a.ravel()*9, np.full(nu*nv, s)], 3, s).reshape(nu, nv).clip(-.4, 1)+1.6*np.sin(np.pi*u)*np.sin(np.pi*v)
        P = np.stack([rr*np.cos(a), yy, ZA_+rr*np.sin(a)], -1).reshape(-1, 3)
        maillage('Laine', P, [[i*nv+j, i*nv+j+1, (i+1)*nv+j+1, (i+1)*nv+j] for i in range(nu-1) for j in range(nv-1)], 'laine_laitier')
    laine(-74, -38, .25, 2.9, 1); laine(-30, 10, .2, 2.9, 2); laine(66, 102, .3, 2.8, 4)
    for y in (-55, 40):
        anneau((0, y, ZA_), UY, RA_+3.6, 1.2, 'fer_noir', 3)
        for s in (1,-1): tige((s*(RA_+2), y, ZA_+12), (s*39, y, 74), 1.3, 'fer_noir', 'Suspente'); vis((s*42.4, y, 74), UX*s, 1.4)
    # bout avant : manomètre, purge, soupape à levier et contrepoids
    Ya = -79.
    disque('Fond_visite', (0, Ya-13.6, ZA_), -UY, 11, 3, 'tole', .8, 20); couronne_vis(repere((0, Ya-15, ZA_), -UY), 8.6, 10, .9)
    tuyauterie([(8, Ya-12, ZA_+10), (15, Ya-22, ZA_+16), (15, Ya-30, 90)], 1.0, 'cuivre', 3)
    cadran(repere((15, Ya-33, 94), -UY), 7.5, 25, 18, 16, divisions=25, animer=(.04, 2.6))
    tuyauterie([(-9, Ya-12, ZA_+10), (-17, Ya-20, ZA_+14), (-17, Ya-20, 88)], 2.0, 'cuivre', 4)
    tour('Soupape', [(3.6,0), (3.6,6), (2.4,8), (2.4,14), (3.4,15), (3.4,17), (1,18), (0,18)], repere((-17, Ya-20, 86), UZ), 'bronze', 12)
    tige((-17, Ya-20, 103), (-17, Ya-20, 108), .9, 'acier'); tige((-21, Ya-20, 107), (-2, Ya-32, 108), .8, 'fer_noir', 'Levier'); disque('Contrepoids', (-3, Ya-31.4, 108), (19,-12,1), 3.8, 4, 'fonte', 1, 12)
    tige((-21, Ya-20, 107), (-22, Ya-18, 92), .8, 'fer_noir')
    vapeur((-17, Ya-20, 110), (-.3,-.5,1), debit=.25, taille=.07, vitesse=1.1, rythme=.12)
    tuyauterie([(0, Ya-6, ZA_-18), (0, Ya-22, ZA_-24), (0, Ya-22, 36)], 1.6, 'cuivre', 4); robinet((0, Ya-22, 41), UZ, -UY, 1.5)
    for dx, l in ((-2, 11), (1.4, 16), (3.5, 7)): glacon((dx, Ya-22, 37.5), l, 1.3)
    vapeur((0, Ya-22, 35), (0,0,-1), debit=.3, taille=.02, vitesse=.4, genre='goutte', rythme=.6)
    ancre('prise_vapeur', (-14, 204, ZA_+4), (0,1,0))
    tuyauterie([(-4, 118, ZA_), (-14, 124, ZA_), (-14, 192, ZA_), (-14, 196, ZA_+4)], 3.0, 'cuivre', 6)
    tour('Prise_croupe', [(3,0), (6,0), (6.4,3), (6.4,7), (5,8), (3.2,8), (3.2,3), (0,3)], repere((-14, 195, ZA_+4), UY), 'laiton', 14); couronne_vis(repere((-14, 201, ZA_+4), UY), 5, 8, .7, 1)
    volant((-14, 186, ZA_+11), UZ, 6.5, 'peinture_rouge', 4, tige=10)

# ================= transmission : deux cylindres à coulisse, vilebrequin, pignon z16 -> roue z64 (module 4)
W = 1./(2*math.pi*RA*.01); FQ = 4*W
dy, dz = -11.2, math.sqrt(16**2-11.2**2); YV, ZV = YAR+dy, RA+dz
ang = math.atan2(dz, dy)
MR = repere((-52, YAR, RA), UX)
roue('Roue_motrice_64', .4, 64, 3.2, MR, 'laiton', W, trou=5.6)
tour('Moyeu_roue', [(2.4,-3.4), (5.6,-3), (5.6,3), (2.4,3.4)], MR, 'bronze', 14); couronne_vis(repere((-54, YAR, RA), -UX), 4.4, 6, .7, 1.2)
loc = MR.to_3x3().inverted()@V((0, dy, dz)); al = math.atan2(loc.y, loc.x)
PB, ph = engrener(MR, .4, 64, 16, al, 0.)
roue('Pignon_16', .4, 16, 3.8, PB@Matrix.Rotation(ph, 4, 'Z'), 'acier', -FQ, parent=CAISSE, trou=.9)
with pris(CAISSE):
    vb = tour('Vilebrequin', [(0,-57), (2.1,-57), (2.1,57), (0,57)], repere((0, YV, ZV), UX), 'acier_poli', 8); vr = rotor(vb, -FQ)
    for s in (1,-1):
        x = s*47.5; pin = V((x, YV, ZV+5)) if s > 0 else V((x, YV-5, ZV))
        with pris(vr):
            tour('Manivelle', [(0,-1.5), (3.4,-1.5), (3.4,1.5), (0,1.5)], repere((x-s*3, YV, ZV), UX), 'fonte', 12)
            boite('Joue', ((x-s*3), (YV+pin.y)/2, (ZV+pin.z)/2), (2.6, 9 if s < 0 else 5, 5 if s < 0 else 9), 'fonte', 1.2)
            tige(pin-UX*s*3, pin+UX*s*2.6, 1.5, 'acier_poli', 'Maneton', 10)
        # cylindre 70 x 100, coulisse exacte
        F = repere((x, YV-44, ZV), UY)
        tour('Cylindre', [(0,-1), (5.4,-1), (6.2,0), (6.2,2.4), (4.9,3), (4.9,19), (6.2,19.6), (6.2,22), (2.6,23), (1.8,25)], F, 'laiton_mat', 18)
        couronne_vis(F, 5.2, 8, .7, -.8); couronne_vis(F, 5.2, 8, .7, 22.2)
        for q in (11,): anneau((x, YV-44+q, ZV), UY, 4.9, .8, 'laiton', 1.4)
        graisseur((x, YV-36, ZV+4.8), UZ, 1.0)
        boite('Sabot_cylindre', (s*44, YV-33, ZV+5), (10, 12, 8), 'fonte', 1.0); tige((s*41, YV-33, ZV+5), (s*40, YV-33, 68), 2.2, 'fonte')
        tuyauterie([(s*20, YV-40, 55), (s*30, YV-42, ZV+12), (x, YV-42, ZV+10), (x, YV-42, ZV+5)], 1.4, 'cuivre', 3)
        tuyauterie([(x, YV-25, ZV-5), (x, YV-25, ZV-12), (s*30, YV-30, ZV-14), (s*24, YV-60, ZV-10)], 1.8, 'fer_noir', 4)
        tg = tige((x, YV-22, ZV), (x, YV-2.4, ZV), 1.3, 'acier_poli', 'Tige_piston', 8)
        cj = plaque('Coulisse', [[(-3.4,-8), (3.4,-8), (3.4,8), (-3.4,8)], [(-1.6,-6.6), (1.6,-6.6), (1.6,6.6), (-1.6,6.6)]], 2.2, base3((x, YV, ZV), UY, UX), 'acier', .3)
        bpy.context.view_layer.update()
        for o in (tg, cj): piston(o, 10., FQ, 0. if s > 0 else -.25, parent=CAISSE)
    # distribution : arbre à cames mené par le vilebrequin, z20 -> z20
    MD = repere((55.5, YV, ZV), UX); DB, dp = engrener(MD, .4, 14, 14, math.radians(62), 0.)
roue('Distribution_14a', .4, 14, 2.2, MD, 'laiton', -FQ, parent=CAISSE, trou=2.0)
roue('Distribution_14b', .4, 14, 2.2, DB@Matrix.Rotation(dp, 4, 'Z'), 'laiton', FQ, parent=CAISSE, trou=1.0)
with pris(CAISSE):
    p = DB.translation; tige((42, p.y, p.z), (58, p.y, p.z), 1.0, 'acier_poli', 'Arbre_cames'); boite('Palier_cames', (44, p.y, p.z), (4, 6, 6), 'bronze', 1.0); tige((41, p.y, p.z), (40, p.y, 68), 1.4, 'fonte')
    vapeur((24, 72, 42), (.2,0,-1), debit=.3, taille=.09, vitesse=.8, rythme=1.6)

# ================= regards de niveau : un par cuve, la colonne d'eau et son flotteur bougent
NIV = []
for k, c in enumerate(CUVES):
    a = math.radians((-30, -20, -28)[k]); n = N_(a); z0, z1 = ZB+9, ZB+99
    q = n*(c['r']+4.2)+V((0, c['y'], z0)); t = q+V((0,0,z1-z0)); h = (z0+z1)/2+(-4, 14, -22)[k]
    with pris(CAISSE):
        for p, z in ((q, z0), (t, z1)):
            tige(P_(c, a, z, -1), p, 1.8, 'laiton', 'Piquage', 8); bride(P_(c, a, z, 1.4), n, 1.9, 'laiton', 6)
            tour('Monture', [(0,-4), (2.2,-4), (2.8,-3), (2.8,3), (2.2,4), (0,4)], repere(p, UZ), 'laiton', 8)
            d = V((-n.y, n.x, 0)); volant(p+d*5.6, d, 2.4, 'peinture_rouge', 3, tige=3.4)
        tour('Tube_verre', [(1.9,0), (1.9,z1-z0)], repere(q, UZ), 'verre', 10)
        for s in (1,-1): d = V((-n.y, n.x, 0))*s; tige(q+d*2.7, t+d*2.7, .35, 'laiton', 'Protecteur', 5)
        d = V((-n.y, n.x, 0)); M = base3(n*(c['r']+1.4)+V((0, c['y'], (z0+z1)/2))-d*5.6, d, UZ)
        boite('Reglette', (0,0,0), (4.6, 1.0, z1-z0-10), 'email_blanc', .2, M)
        for i in range(3): boite('Trait', (-.4 if i % 2 else 0, -.6, -30+i*29), (1.8 if i % 2 else 3.4, .3, .6), 'encre', 0, M, '+y-x+x-z')
        for z in (z0+14, z1-14): tige(P_(c, a, z, -.5), n*(c['r']+1.4)+V((0, c['y'], z))-d*5.6, .6, 'fer_noir')
        niv = pivot(f'niveau_{k}', (q.x, q.y, h), CAISSE)
    with pris(niv):
        tour('Eau', [(0,z0-h-3), (1.45,z0-h-3), (1.45,0), (0,.3)], repere((q.x, q.y, h), UZ), 'email_bleu', 8)
        tour('Flotteur', [(0,-.2), (1.6,0), (1.75,1.2), (1.2,2.4), (0,2.6)], repere((q.x, q.y, h), UZ), 'signal_rouge', 8)
    NIV.append(niv)

# ================= collecteur bas, vannes de cuve, turbine-compteur, quatre robinets
CLES = []
with pris(CAISSE):
    XC = 30.
    for k, c in enumerate(CUVES):
        y = c['y']+(4, -18, -8)[k]
        tuyauterie([(XC, y, ZB+1), (XC, y, 89), (XC+7, y, 89)], 3.2, 'cuivre', 4); bride((XC, y, 97), UZ, 3.3, 'fonte', 6); robinet((XC+11, y, 89), UX, UZ if k != 1 else UX*0+V((0,0,1)), 2.4)
        tuyauterie([(XC+15, y, 89), (46, y, 89), (46, y, 85)], 3.0, 'cuivre', 3)
    tuyauterie([(46, -71, 85), (46, 90, 85)], 3.0, 'cuivre'); tuyauterie([(46, 90, 85), (46, 140, 85)], 3.0, 'cuivre')
    for y in (-58, 8, 104): anneau((46, y, 85), UY, 3.0, 1.6, 'laiton', 4); tige((46, y, 82), (41, y, 74), 1.0, 'fer_noir')
    # turbine d'étain : boîte à hublot entre collecteur et robinets
    T = V((60, 88, 96))
    tuyauterie([(46, 98, 85), (60, 98, 85), (60, 93, 90)], 3.0, 'cuivre', 4)
    F = repere(T, UX)
    tour('Corps_turbine', [(0,-6), (10,-6), (11,-4.6), (11,2), (9.4,3), (8.4,3), (8.4,-3), (0,-3)], F, 'laiton', 26); couronne_vis(F, 9.9, 12, .8, 2.6, 'acier')
    aub = tour('Turbine_moyeu', [(0,-3), (2,-3), (2,.5), (0,.5)], F, 'fer_blanc', 10); tr = rotor(aub, 1.2)
    with pris(tr):
        for i in range(7):
            a = 2*math.pi*i/7; boite('Aube', (4.4, 0, -1.6), (5.6, .7, 2.6), 'fer_blanc', .2, F@Matrix.Rotation(a, 4, 'Z')@Matrix.Rotation(.0, 4, 'X'))
        tige(T+V((0,0,0)), T+V((8.2,0,0)), .5, 'acier_poli')
    tour('Hublot_turbine', [(8.6,2.6), (6,3.9), (0,4.3)], F, 'verre', 20)
    tuyauterie([(60, 82, 90), (60, 76, 92), (64, 70, 100), (64, -16, 100)], 2.8, 'cuivre', 4)
    tige((50, 88, 96), (44, 88, 76), 1.8, 'fer_noir', 'Console_turbine')
# train du compteur, z14 -> z48 module 1
MT = repere((67.6, 88, 96), UX); TB, tp = engrener(MT, .4, 12, 36, math.radians(90), 0.)
roue('Compteur_12', .4, 12, 1.4, MT, 'acier', 1.2, parent=CAISSE, trou=.5)
roue('Compteur_36', .4, 36, 1.2, TB@Matrix.Rotation(tp, 4, 'Z'), 'laiton', -1.2*12/36, parent=CAISSE, trou=1.0, bras=5)
TAMB = []
with pris(CAISSE):
    p = TB.translation; tige((60, p.y, p.z), (68.4, p.y, p.z), .45, 'acier_poli'); tige(p+V((-1,0,0)), (60, p.y, 118), .9, 'laiton')
    # châsse des tambours : quatre chiffres de 6 cm
    ZC = 121.; boite('Chasse_fond', (55, 88, ZC), (3, 24, 13), 'fonte', .8)
    for dz_ in (-6.6, 6.6): boite('Chasse_levre', (60, 88, ZC+dz_), (11, 24, 1.8), 'laiton', .5)
    for dy_ in (-11.4, 11.4):
        boite('Chasse_joue', (60, 88+dy_, ZC), (11, 1.6, 13), 'laiton', .4); vis((65.6, 88+dy_, ZC+4), UX, .7); vis((65.6, 88+dy_, ZC-4), UX, .7)
    tige((55, 88, ZC+6), (48, 92, ZC+10), 1.2, 'fer_noir'); tige((55, 88, ZC-6), (44, 88, 98), 1.4, 'fer_noir')
    tige((59.5, 76, ZC), (59.5, 100, ZC), .7, 'acier', 'Axe_tambours')
for i, ch in enumerate(('0', '4', '1', '7')):
    y = 88-7.8+i*5.2; tb = pivot(f'tambour_{i}', (59.5, y, ZC), CAISSE, UY)
    with pris(tb):
        disque('Tambour', (59.5, y, ZC), UY, 5.4, 4.5, 'email_blanc', .4, 16); anneau((59.5, y+2.4, ZC), UY, 4.8, 1.0, 'laiton', .6)
        for j in range(10):
            a = j*math.pi/5; Mz = base3((59.5+5.55*math.cos(a), y, ZC+5.55*math.sin(a)), UY, V((-math.sin(a), 0, math.cos(a))))
            if j == 0: texte(str((int(ch)+j) % 10), Mz, 4.2, 'encre')
    TAMB.append(tb)
with pris(CAISSE):
    for i in range(4):
        y = -12+25*i; z = 100.
        disque('Boisseau', (64, y, z+4), UZ, 3.6, 9, 'laiton', 1.0, 12)
        tube([(64, y, z+6), (68, y, z+10), (71.5, y, z+10), (73.4, y, z+8), (73.6, y, z+4)], 1.7, 'laiton', 'Bec', 8, True)
        anneau((73.6, y, z+4.6), UZ, 1.7, 1.2, 'laiton', 1.6)
        tige((64, y, z+4), (68, y, z+9), 2.2, 'laiton', 'Col_bec', 8)
        cle = pivot(f'cle_{i}', (64, y, z+11), CAISSE); CLES.append(cle)
        with pris(cle):
            tige((64, y, z+8), (64, y, z+13.6), 1.2, 'acier_poli'); boite('Cle', (64, y, z+14), (2.2, 9.6, 1.6), 'acier_poli', .6); disque('Boule_cle', (64, y+5.2, z+14), UY, 1.5, 2, 'peinture_rouge' if i == 2 else 'laiton', .6, 8)
        # croûte de tartre (crème sale, irrégulière) et grappes d'aiguilles de glace
        tube([(73.6, y, z+4.6), (73.9, y+.5, z+1), (73.8, y+.3, z-3-2*(i % 3))], .8, 'porcelaine', 'Tartre', 4, False, [2.1, 1.0, .25])
        tour('Croute', [(0,-1.3), (2.6,-.9), (3.3,0), (0,.9)], repere((64.6, y+.5, z-.6), (.2,.12*(i-1.5),1)), 'brique_vernissee', 7)
        for dx_, dy_, l, rg in ((0, 0, 8+3*((i*3) % 4), .8), (-1.5, 1.6, 4.5+i, .55), (.9, -1.5, 3.+(i % 2)*2, .45)): glacon((64.6+dx_, y+.8+dy_, z-1.5), l, rg)
        vapeur((73.6, y, z+3), (0,0,-1), debit=.25 if i == 1 else .1, taille=.015, vitesse=.3, genre='goutte', rythme=.5+.2*i)
    for y, l in ((-40, 13), (44, 9), (112, 16)): [glacon((46+dx_, y+dy_, 82.8), l*k_, .9*k_+.2) for dx_, dy_, k_ in ((0, 0, 1.), (.6, 2.2, .55), (-.5, -1.9, .4))]
    ancre('interaction', (74, 25, 106), (1,0,0), action='eau')
    for i in range(4): ancre('file', (130, 25+75*i, 0), (0,-1,0) if i else (-1,0,0), rang=i)
    # ardoise de tarif, vissée au-dessus des robinets
    nt = N_(math.radians(14)); Ft = base3(P_(CUVES[1], math.radians(14), 152, 2.6), UZ.cross(nt), nt)
    plaque('Ardoise_tarif', [rectangle(40, 18, 1.4)], .6, Ft, 'email_blanc', .1)
    for t_, h_, y_ in (('LE DEMI : 0,1 TH', 4.4, 3.6), ('JETON D’ABORD', 4.0, -3.8)): _txt(t_, Ft@Matrix.Translation((0, y_, .31)), h_, 'encre').data.resolution_u = 2
    for sx in (-18, 18): vis(Ft@V((sx, 0, .4)), nt, .9)
    for s in (-14, 14): tige(P_(CUVES[1], math.radians(14+s), 152, -.5), P_(CUVES[1], math.radians(14+s*.7), 152, 3.0), 1.0, 'fer_noir')
    # louche de fer à son crochet : le jour où le compteur est mort
    tige((48, 112, 138), (62, 112, 140), .8, 'fer_noir', 'Crochet'); tige((24, 108, 134), (50, 112, 138), 1.4, 'fonte')
    tube([(62, 112, 141.5), (63.5, 112, 139), (60, 112, 124), (57.4, 112, 108.4)], .7, 'fer_noir', 'Manche', 6)
    tour('Louche', [(0,-5), (3.4,-4.2), (5.2,-1.6), (5.6,.6), (4.9,.6), (4.4,-1.4), (0,-3.8)], repere((62.5, 112, 108.5), (.2,0,1)), 'fer_blanc', 14)

# ================= flanc d'atelier : refoulement à mailles lové, burette, échelle de croupe, fanal
with pris(CAISSE):
    c = CUVES[0]; a = math.radians(188); n = N_(a); t = V((-n.y, n.x, 0)); C_ = P_(c, a, 152, 7)
    pts = [C_+t*math.cos(q)*(17-q*.18)+UZ*(math.sin(q)*(19-q*.2))+n*(q*.22) for q in np.linspace(math.pi/2, math.pi/2+5.6*math.pi, 40)]
    flexible(pts[::2]+[C_+t*18+UZ*-18+n*4, P_(c, a, 114, 7)+t*14], 1.9, 'mailles', True, 8.5)
    # dévidoir : roue de 32 dents menée par un pignon de 14 et sa manivelle
    MD_ = base3(C_+n*4.6, t, n); E_, pe = engrener(MD_, .4, 32, 14, math.radians(-62), 0.)
    roue('Devidoir_32', .4, 32, 1.6, MD_, 'laiton', trou=1.6)
    roue('Devidoir_14', .4, 14, 2.2, E_@Matrix.Rotation(pe, 4, 'Z'), 'acier', trou=.6)
    tige(P_(c, a, 152, -2), C_+n*7.6, 1.7, 'acier_poli', 'Axe_devidoir'); disque('Moyeu_devidoir', C_+n*6, n, 3.4, 1.8, 'bronze', .4, 10)
    for k_ in range(4):
        q = k_*math.pi/2+.4; tige(C_+n*3, C_+n*.6+t*math.cos(q)*15+UZ*math.sin(q)*15, .8, 'fer_noir', 'Rais_devidoir')
    o_ = E_.translation; tige(o_-n*13, o_+n*4, .9, 'acier_poli', 'Axe_pignon'); tige(o_+n*3.4, o_+n*3.4-UZ*6, .9, 'fonte', 'Manivelle_devidoir'); tige(o_+n*3.4-UZ*6, o_+n*8-UZ*6, 1.2, 'laiton', 'Poignee_manivelle')
    e = P_(c, a, 114, 7)+t*14; tour('Lance', [(2.4,0), (2.6,3), (1.8,5), (1.3,14), (1.8,15), (1.8,17), (1,17)], repere(e, (0,-.2,-1)), 'laiton', 10)
    tuyauterie([pts[0], pts[0]+t*-8+UZ*4, P_(c, a-.42, 190, 2), P_(c, a-.55, 190, -1)], 2.0, 'cuivre', 3)
    # échelle de croupe jusqu'au couvercle
    for s in (-13, 13): tube([(s-4, 198, 80), (s-4, 198, 212), (s-4, 194, 224), (s-4, 182, 228)], 1.3, 'fer_noir', 'Montant_echelle', 6)
    for z in np.arange(94, 214, 20): tige((-17, 198, z), (9, 198, z), 1.0, 'acier', 'Barreau')
    for z in (118, 200): [tige((s-4, 198, z), (s-4, 196, z), 1.0, 'fer_noir') for s in (-13, 13)]
    # fanal arrière grillagé
    p = V((-30, 196, 92)); anneau(p+V((0,0,-.7)), UZ, 1.6, 1.0, 'laiton', 1.0); tige((-38, 190, 74), p+V((0,0,-3)), 1.4, 'fonte'); lampe_ampoule(p+V((0,0,-3)), (0,0,1), 2.6, False, 'laiton', 14, (1.,.12,.05), 4)

# ================= pompe : deux corps de bronze sous un balancier de laiton qui fait la tête
YP, ZP = -160., 221.
TETE = pivot('balancier', (0, YP, ZP), CAISSE, UX)
with pris(CAISSE):
    # chevalet de proue : deux flasques ajourées en col
    for s in (1,-1):
        M = base3((s*11, YP, 78), UY, UX)
        plaque('Chevalet', [[(-17,0), (17,0), (6,136), (6,145), (-6,145), (-6,136)], [(-11,8), (11,8), (7,44)][::1]+[(-7,44)], [(-6,52), (6,52), (4,84), (-4,84)], [(-3.6,92), (3.6,92), (2.8,114), (-2.8,114)], cercle(0, 141, 2.6)], 2.6, M, 'fer_noir', .5)
        rivets([V((s*12.6, YP+y, 78+z)) for y, z in ((-13,4), (-5,4), (5,4), (13,4), (-9,28), (9,28), (-6,48), (6,48), (-5,88), (5,88))], [UX*s]*10, 1.3, 'bronze')
        boite('Semelle', (s*11, YP, 79), (8, 40, 3), 'fonte', .6)
        disque('Palier', (s*12, YP, ZP), UX, 5.6, 4, 'bronze', 1.0, 16); couronne_vis(repere((s*14, YP, ZP), UX*s), 4.0, 6, .7); graisseur((s*12, YP, ZP+5.4), UZ, 1.1)
        tube([(s*11, YP+4, 190), (s*20, -138, 196), (s*26, -124, 190)], 1.4, 'fer_noir', 'Hauban', 6); disque('Ancrage', P_(CUVES[0], math.radians(270+s*29), 190, 1), N_(math.radians(270+s*29)), 4, 3, 'fonte', .8, 10)
    for z in (122, 164): tige((-11, YP, z), (11, YP, z), 1.6, 'fer_noir', 'Entretoise')
    # corps de pompe : bronze, clapets à bille, brides
    for y in (YP-25, YP+25):
        F = repere((0, y, 80), UZ)
        tour('Boite_clapets', [(0,0), (8.4,0), (8.4,3), (7,4), (7,11), (8.4,12), (8.4,15), (0,15)], F, 'fonte', 18); couronne_vis(F, 7.4, 8, .9, 14.8)
        for s in (1,-1): disque('Chapeau_clapet', (s*7.4, y, 87), UX, 3.4, 3, 'laiton', .8, 10); couronne_vis(repere((s*8.9, y, 87), UX*s), 2.2, 4, .5)
        if y < YP: graisseur((0, y-6.9, 88), -UY, 1.0)
    tuyauterie([(0, YP+25, 85), (14, -138, 85), (30, -118, 85), (46, -90, 85), (46, -71, 85)], 3.0, 'cuivre', 6)
    tuyauterie([(0, YP-25, 85), (-16, YP-22, 85), (-16, YP+25, 85), (0, YP+25, 85)], 2.6, 'cuivre', 5)
    tuyauterie([(-16, YP+20, 85), (-30, -136, 96), (-48, -112, 100), (-52, -96, 190), (-46, -96, 190)], 2.4, 'cuivre', 6); bride((-49.5, -103, 140), (4,-16,-90), 2.5, 'fonte', 6)
    ancre('poste', (0, -255, 0), (0,1,0), metier='porteur')
# corps et tiges des pistons : articulés au pied et à la tête du balancier
for y in (YP-25, YP+25):
    foot = V((0, y, 93.5)); top = V((0, y, ZP-4))
    av = set(bpy.data.objects)
    with pris(CAISSE): pass
    tour('Corps_pompe', [(0,0), (4.4,0), (6.4,2), (6.4,30), (7.6,30.6), (7.6,34), (5,35), (3,36), (3,38), (1.9,38)], repere(foot, UZ), 'bronze', 20)
    for z in (4, 28): anneau(foot+V((0,0,z)), UZ, 6.4, 1.4, 'laiton', 1.8)
    couronne_vis(repere(foot, UZ), 6.6, 8, .9, 34.2)
    for j in range(3): anneau(foot+V((0,0,38+j*.9)), UZ, 2.2, 1.6, 'toile', .8)
    corps = set(bpy.data.objects)-av; av = set(bpy.data.objects)
    tour('Tige_pompe', [(0,30), (1.8,30), (1.8,(top-foot).z-6), (3.2,(top-foot).z-5), (3.2,(top-foot).z+2), (0,(top-foot).z+2)], repere(foot, UZ), 'acier_poli', 10)
    disque('Chape_pompe', top+V((0,0,2)), UX, 3.4, 9, 'acier', .8, 10)
    tg = set(bpy.data.objects)-av
    viser(corps, CAISSE, foot, TETE, top); viser(tg, TETE, top, CAISSE, foot)
# petit cylindre à vapeur du balancier
for s in (1,):
    verin((s*19, YP+17, 92), (s*19, YP+17, ZP-1), 9.5, 2.6, .5, 'laiton_mat', True, pivots=(CAISSE, TETE))
with pris(CAISSE):
    boite('Pied_cylindre', (19, YP+17, 84), (9, 12, 12), 'fonte', 1.0)
    tuyauterie([(14, -106, 80), (26, -126, 84), (26, -146, 108), (21, YP+19, 108)], 1.3, 'cuivre', 4)

with pris(TETE):
    B = lambda y, z, x=0.: V((x, YP+y, ZP+z))
    H = lambda y, z, x=0.: V((x, YP+y+10, ZP+z))
    # fléau : deux joues de laiton ajourées, du talon (arrière) jusqu'au col
    prof = [(34,-5), (37,0), (34,6), (20,7), (4,12), (-5,12), (-16,8), (-24,9), (-24,-6), (-14,-6), (-4,-9), (6,-9), (20,-5)]
    for s in (1,-1):
        M = base3(B(0, 0, s*5.6), UY, UX)
        plaque('Fleau', [prof, cercle(0, 0, 2.6), [(8,-5), (17,-2.4), (17,3), (8,6)], [(-17,-3), (-8,-5), (-8,5), (-15,4)], cercle(25, .5, 3.2), cercle(1, 7, 2.0)], 2.0, M, 'laiton', .4)
        rivets([B(y, z, s*6.8) for y, z in ((35,0), (31,5), (31,-4), (23,5.4), (-20,7), (-20,-4), (-13,-4.4), (3,-7), (-3,10), (22,-3.4))], [UX*s]*10, .9, 'acier')
        disque('Ecrou_axe', B(0, 0, s*15), UX, 3.4, 2.6, 'acier', .6, 6)
    tige(B(0,0,-16), B(0,0,16), 2.6, 'acier_poli', 'Axe_balancier', 12)
    for y, z in ((25,0), (-25,0)): tige(B(y, z, -7), B(y, z, 7), 1.5, 'acier_poli', 'Axe_piston'); boite('Entretoise_fleau', B(y*.55, 3), (9.4, 4, 4), 'bronze', .8)
    tige(B(17, -1, -6), B(17, -1, 21.5), 1.4, 'acier_poli', 'Axe_verin')
    # crête : timbre d'appel et manchon de graissage
    tour('Timbre', [(0,7.6), (2.6,7), (4.4,5), (5,2), (6,0), (5.2,0)], repere(B(-16, 19.6), (0,.15,1)), 'bronze', 18); tige(B(-16, 18), B(-14.8, 26), 1.0, 'fer_noir')
    disque('Bouton_timbre', B(-14.8, 26.6), UZ, 1.6, 2, 'laiton', .5, 8)
    tube([B(-6, 12, 3), B(-12, 17, 3), B(-21, 18.4, 2)], .7, 'cuivre', 'Huile', 6, True); disque('Godet', B(-6, 13.6, 3), UZ, 2.6, 4, 'verre_ambre', .6, 10); disque('Capuchon', B(-6, 16.2, 3), UZ, 2.9, 1.4, 'laiton', .3, 10)
    plaque_id(B(12, 4, 6.8), UX, [('2-037', 2.2)], 10, 4.4, 'laiton_mat')


# ---- la tête, sur un pivot de col : elle regarde, refuse, salue
B = lambda y, z, x=0.: V((x, YP+y, ZP+z))
H = lambda y, z, x=0.: V((x, YP+y+10, ZP+z))
COL = pivot('tete', H(-21, 5), TETE)
av = set(bpy.data.objects)
# la tête : heaume de laiton, hublot de face, bec courbe
tour('Heaume', [(0,-3), (7,-1.6), (12.6,1), (14.4,5), (14.4,15), (12.8,19), (8,22), (0,23)], repere(H(-21, 5), -UY), 'laiton', 26)
for d in (3.4, 16): anneau(H(-21-d, 5), UY, 14.4, 1.4, 'laiton_mat', 2.4); A = np.arange(10)*math.pi/5; rivets([H(-21-d, 5+14.9*math.sin(a), 14.9*math.cos(a)) for a in A], [V((math.cos(a), 0, math.sin(a))) for a in A], .7, 'acier')
F = repere(H(-44, 6.5), -UY)
tour('Orbite', [(10,-3), (10,1.6), (8.2,2.8), (7,1.8)], F, 'fer_noir', 24); couronne_vis(F, 8.4, 8, .8, 2.4, 'laiton')
tour('Fond_oeil', [(7.4,-.4), (0,-.4)], F, 'trou', 16); tour('Iris', [(1,-.3), (1,.6), (4,.8), (0,1.6)], F, 'lampe', 14); tour('Lentille', [(7.5,1.6), (4.8,3.4), (0,4.4)], F, 'verre', 20)
# paupière : visière de fer rivetée
pts = [[H(y, 6.5+10.4*math.sin(a), 10.4*math.cos(a)) for a in np.linspace(.35, math.pi-.35, 11)] for y in (-42, -49.5)]
pts[1] = [p+V((0,0,-1.6*math.sin(i*math.pi/10))) for i, p in enumerate(pts[1])]
maillage('Visiere', pts[0]+pts[1], [[i, i+1, 12+i, 11+i] for i in range(10)], 'fer_noir'); tube(pts[1], .7, 'laiton', 'Ourlet', 6)
# second œil, de rechange, sur le flanc rue : plus petit, d'une autre série
G = repere(H(-30, 9, 13.8), UX)
tour('Orbite2', [(4.8,-2), (4.8,2), (3.6,2.8), (3.2,2)], G, 'acier', 14); tour('Fond2', [(3.6,.2), (0,.2)], G, 'trou', 8); tour('Iris2', [(.6,-.1), (1.6,1.2), (0,1.8)], G, 'lampe', 8); tour('Lentille2', [(3.3,2.2), (2,3), (0,3.3)], G, 'verre', 12); couronne_vis(G, 4.0, 5, .45, 1.8)
disque('Obturateur', H(-30, 8, -13.8), UX, 4.6, 2, 'tole', .5, 12); couronne_vis(repere(H(-30, 8, -14.8), -UX), 3.2, 5, .6)
# bec : mandibule courbe de fer étamé qui pique
ax = [(-36,-3), (-42,-4), (-46.5,-8), (-49,-15), (-48,-23)]; ry = [7.6, 6, 4.2, 2.8, 1.0]
tube([H(y, z) for y, z in ax], 1, 'fer_blanc', 'Bec', 7, False, ry)
for i in (1, 2, 3): y, z = ax[i]; d = V((0, ax[i+1][0]-ax[i-1][0], ax[i+1][1]-ax[i-1][1])).normalized(); anneau(H(y, z), d, ry[i], 1.0, 'laiton', 1.4)
plaque('Jabot', [[(-24,-6), (-24,-11), (-33,-15), (-42,-9), (-38,-5)], cercle(-32, -10, 2.2)], 8, base3(H(0,0,0), UY, UX), 'laiton_mat', .8)

tete_ = [o for o in bpy.data.objects if o not in av]
O_ = H(-21, 5); SC = Matrix.Translation(O_)@Matrix.Scale(1.2, 4)@Matrix.Translation(-O_); bpy.context.view_layer.update()
for o in tete_:
    if o.parent not in tete_: o.matrix_world = SC@o.matrix_world
bpy.context.view_layer.update(); attacher([o for o in tete_ if o.parent not in tete_], COL)
with pris(COL):
    tour('Collier_col', [(8,-1.5), (13,-1.5), (13,1.5), (8,1.5)], repere(H(-20, 5), UY), 'fer_noir', 20); couronne_vis(repere(H(-18.6, 5), UY), 11, 20, .9, 0., 'laiton')
    lampe(SC@H(-49, 6.5), 30, (1.,.68,.3), 4.0, d=(0,-1,-.25), angle=90); ancre('regard', SC@H(-48, 6.5), (0,-1,0))

# ================= train de distribution au flanc : 36 -> 36 -> 36, module 8, visible entre les roues
with pris(CAISSE):
    G0 = repere((58.8, YV, ZV), UX); G1, p1 = engrener(G0, .8, 36, 36, math.pi, 0.); G2, p2 = engrener(G1, .8, 36, 36, math.pi, p1)
    tige((55, YV, ZV), (61.5, YV, ZV), 2.0, 'acier_poli', 'Bout_vilebrequin')
for k_, (M_, ph_, w_) in enumerate(((G0, 0., -FQ), (G1, p1, FQ), (G2, p2, -FQ))):
    roue(f'Distribution_36_{k_}', .8, 36, 2.6, M_@Matrix.Rotation(ph_, 4, 'Z'), 'laiton', w_, parent=CAISSE, trou=2.4, bras=5)
with pris(CAISSE):
    for M_ in (G1, G2):
        c_ = M_.translation
        tige((55.4, c_.y, c_.z), (62, c_.y, c_.z), 1.9, 'acier_poli', 'Axe_distribution', 8)
        disque('Ecrou_distribution', (61.6, c_.y, c_.z), UX, 3.6, 2.2, 'acier', .5, 6)
        graisseur((61, c_.y, c_.z+3.4), UZ, .9)
    plaque('Platine_distribution', [[(-9,-7), (38,-7), (38,7), (30,26), (-2,26), (-9,7)], cercle(14, 0, 4.5, 10)], 1.4, base3((55.4, G2.translation.y, ZV), UY, UX), 'fer_noir', 0.)
    for y_ in (G2.translation.y+2, G2.translation.y+27): tige((55.4, y_, 63), (41, y_, 68), 1.6, 'fer_noir', 'Bras_platine'); vis((56.2, y_, 63), UX, 1.2)

# ================= cycles
S = lambda a, b, x: (lambda u: u*u*(3-2*u))(max(0., min(1., (x-a)/(b-a))))
def niveaux(a, b, c): [placer(p, dz=v) for p, v in zip(NIV, (a, b, c))]
def cles(*v): [tourner(p, z=a) for p, a in zip(CLES, v)]
def tambours(u): [tourner(p, z=a) for p, a in zip(TAMB, (0, 0, u*.1, u))]
def repos(t):
    tourner(CAISSE, x=.18*onde(t)); tourner(TETE, z=2.4*onde(t)+2.2*math.exp(-((t-.62)/.05)**2))
    tourner(COL, z=22*S(.12, .2, t)*(1-S(.36, .46, t))-16*S(.58, .66, t)*(1-S(.84, .94, t)), x=3*onde(t, 2))
    niveaux(.35*onde(t, 2, .1), .25*onde(t, 2, .4), .3*onde(t, 2, .7)); cles(0, 0, 3*S(.3, .34, t)*(1-S(.4, .5, t)), 0); tambours(0)
def marche(t):
    tourner(CAISSE, x=.45*onde(t, 2), y=.9*onde(t)+.25*onde(t, 3, .2)); tourner(TETE, z=3.6*onde(t, 2, .22))
    tourner(COL, z=7*onde(t, 1, .1), x=3.5*onde(t, 2, .4))
    niveaux(2.6*onde(t, 1, -.12), 2.0*onde(t, 1, -.2), 3.0*onde(t, 1, -.27)); cles(1.5*onde(t, 4), 0, 1.5*onde(t, 4, .3), 0); tambours(0)
def travail(t):
    u = onde(t); a = 13.5*u if u > 0 else 11*u
    tourner(TETE, z=a); tourner(CAISSE, x=.35*u, y=.12*onde(t, 2)); niveaux(-1.2*t*0+.7*onde(t, 1, .25), .5*onde(t, 1, .3), .5*onde(t, 1, .35))
    cles(0, 0, 0, 0); tambours(0); tourner(COL, x=6*onde(t, 1, .2))
def parle(t):
    k = lambda c, w=.04: math.exp(-((t-c)/w)**2)
    tourner(TETE, z=-9*S(.05, .2, t)*(1-S(.32, .42, t))+11*k(.5, .05)+9*k(.66, .05)); tourner(CAISSE, x=-.5*S(.05, .2, t)*(1-S(.7, .95, t)))
    j = S(.1, .18, t)*(1-S(.78, .9, t)); cles(0, -55*j*(k(.24)+k(.4)+k(.56))-4*j, 0, -40*j*k(.72))
    tourner(COL, z=14*j*onde(t, 2), x=9*j*onde(t, 3))
    niveaux(.9*j*onde(t, 9), .7*j*onde(t, 11), .8*j*onde(t, 8)); tambours(36*S(.2, .6, t)-36*S(.82, .98, t))
def froid(t):
    tourner(CAISSE, x=1.0+.08*onde(t, 9)*S(.3, .4, t)*(1-S(.55, .65, t))); tourner(TETE, z=15+1.0*onde(t))
    niveaux(-.4, -.4, -.4); cles(0, 0, 0, 0); tambours(0); tourner(COL, x=10, z=2.5*onde(t, 11)*S(.3, .4, t)*(1-S(.55, .65, t)))
def peur(t):
    j = S(0, .08, t)*(1-S(.8, 1, t))
    tourner(TETE, z=17*j+.8*j*onde(t, 9)); tourner(CAISSE, x=1.1*j); tourner(COL, x=14*j, z=12*j*onde(t, 4)); cles(90*j, 90*j, 90*j, 90*j); niveaux(3*j*onde(t, 3), -2.4*j*onde(t, 3), 2*j*onde(t, 3)); tambours(0)
cycle('repos', 5., repos); cycle('marche', 2.4, marche, avance=2.4); cycle('travail', 1.5, travail); cycle('parle', 3., parle); cycle('froid', 7., froid); cycle('peur', 3.5, peur)

exporter(dict(titre='La Citerne', espece='Rouleur', metier='porteuse d’eau adoucie', resume='Trois cuves dépareillées debout sur six roues, un balancier de laiton pour tête ; elle vend le demi-litre et paie chaque goutte perdue.',
    fiche='docs/bestiaire/rouleurs/citerne.md'), taille=(150, 390, 240), tolerer=('Graduation', 'Filament'))
