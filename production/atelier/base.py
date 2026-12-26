"""Atelier, formes de base. 1 unité = 1 cm, Z vers le haut, l'avant regarde -Y, le sol est à z = 0.
Deux modes : 'jeu' (facettes comptées, biseaux simples) et 'film' (tout lisse). Le même script sert aux deux."""
import bpy, math, os, sys, json, numpy as np
from mathutils import Matrix, Vector
V3 = Vector; UX, UY, UZ = V3((1,0,0)), V3((0,1,0)), V3((0,0,1))
ICI = os.path.dirname(os.path.abspath(__file__)); RACINE = os.path.abspath(ICI+'/../..')
MATIERES = json.load(open(ICI+'/matieres.json')); NOMS_MATIERES = [m['nom'] for m in MATIERES]
M = {}                                   # M['laiton'] : matière Blender prête à poser
R = dict(mode='jeu', tol=.02, maxi=64, genre='creature', nom='sans_nom')
ENGRENAGES = []                          # registre contrôlé par controle.py (R-M02, R-M03)

def demarrer(nom, genre='creature', mode=None, tol=None):
    """Vide la scène et prépare les matières. genre : creature, objet, menuaille, batiment, structure, vehicule, colosse"""
    bpy.ops.wm.read_factory_settings(use_empty=True); R['mode'] = mode or os.environ.get('ATELIER_MODE', 'jeu'); R['nom'] = nom; R['genre'] = genre; ENGRENAGES.clear()
    R['tol'] = tol or dict(creature=.022, objet=.03, menuaille=.006, vehicule=.06, batiment=.22, structure=.2, colosse=.2)[genre]; R['maxi'] = 64
    if R['mode'] == 'film': R['tol'] *= .12; R['maxi'] = 192
    bpy.context.scene.render.fps = 24; M.clear()
    if R['mode'] == 'film':
        import matieres_film; M.update(matieres_film.faire())
    for m in MATIERES:
        if m['nom'] not in M:
            x = bpy.data.materials.new(m['nom']); x.diffuse_color = (*m['teinte'], 1); M[m['nom']] = x
        M[m['nom']]['jeu'] = m['nom']; M[m['nom']].use_fake_user = True
    return bpy.context.scene

def seg(r, n=None):
    """nombre de côtés d'un cercle de rayon r pour un écart de corde sous la tolérance"""
    r = max(r, 1e-4); k = 6 if r <= R['tol'] else int(math.ceil(2*math.pi/(2*math.acos(max(-1, 1-R['tol']/r)))))
    k = min(max(k, 6 if r < 1.2 else 10), R['maxi']); return max(3, min(k, n) if n else k)
def lies(o, mat=None):
    bpy.context.scene.collection.objects.link(o)
    if mat is not None: o.data.materials.append(M[mat] if isinstance(mat, str) else mat)
    return o
def maillage(nom, V, F, mat=None, uv=None, lisse=50.):
    """V : (n,3), F : tableau (m,3|4) ou liste de faces ; uv : (n,2) en mètres, facultatif"""
    m = bpy.data.meshes.new(nom); V = np.asarray(V, float)
    if isinstance(F, np.ndarray):
        k = F.shape[1]; m.vertices.add(len(V)); m.vertices.foreach_set('co', V.ravel().astype('f4')); m.loops.add(F.size); m.loops.foreach_set('vertex_index', F.ravel().astype('i4')); m.polygons.add(len(F)); m.polygons.foreach_set('loop_start', np.arange(len(F), dtype='i4')*k); m.update(calc_edges=True); L = F.ravel()
    else: m.from_pydata(V.tolist(), [], [list(map(int, f)) for f in F]); L = np.array([i for f in F for i in f])
    if uv is not None: m.uv_layers.new(name='UV').data.foreach_set('uv', np.asarray(uv, 'f4')[L].ravel())
    m.shade_smooth(); o = lies(bpy.data.objects.new(nom, m), mat); o['lisse'] = lisse; return o

# ---------------- repères
def repere(p, z, roulis=0.):
    """matrice posée en p dont l'axe Z suit z"""
    z = V3(z).normalized(); return Matrix.Translation(V3(p))@z.to_track_quat('Z', 'Y').to_matrix().to_4x4()@Matrix.Rotation(roulis, 4, 'Z')
def base3(o, x, z):
    """matrice posée en o : X suit x exactement, Z au plus près de z"""
    x = V3(x).normalized(); z = V3(z); z = (z-x*z.dot(x)).normalized(); y = z.cross(x); return Matrix.Translation(V3(o))@Matrix((x, y, z)).transposed().to_4x4()

# ---------------- profils 2D
def cercle(x, y, r, n=None):
    n = seg(r, n); return [(x+r*math.cos(a), y+r*math.sin(a)) for a in np.linspace(0, 2*np.pi, n, endpoint=False)]
def rectangle(w, h, r=.0, x=0., y=0.):
    """rectangle centré, coins arrondis de rayon r"""
    if r <= 0: return [(x+w/2, y+h/2), (x-w/2, y+h/2), (x-w/2, y-h/2), (x+w/2, y-h/2)]
    n = max(2, seg(r)//4+1); return [(x+sx*(w/2-r)+r*math.cos(a), y+sy*(h/2-r)+r*math.sin(a)) for sx, sy, a0 in ((1,1,0), (-1,1,90), (-1,-1,180), (1,-1,270)) for a in np.radians(np.linspace(a0, a0+90, n))]
def capsule(L, r0, r1):
    """bielle plate : cercle r0 à l'origine, cercle r1 en x = L"""
    n = max(4, seg(max(r0, r1))//2+1); s = math.asin(max(-1, min(1, (r0-r1)/L))); return [(L+r1*math.cos(a), r1*math.sin(a)) for a in np.linspace(-np.pi/2+s, np.pi/2-s, n)]+[(r0*math.cos(a), r0*math.sin(a)) for a in np.linspace(np.pi/2-s, 3*np.pi/2+s, n)]
def arrondir(pts, b=.05, s=None, ferme=False):
    """casse les angles d'une ligne brisée (profil de tour, contour) sur une longueur b"""
    s = s or ((1 if b < .12 else 2 if b < .6 else 4) if R['mode'] == 'jeu' else 4); P = [np.array(p, float) for p in pts]; n = len(P); out = [] if ferme else [P[0]]
    for i in (range(n) if ferme else range(1, n-1)):
        A0, B0 = P[i-1], P[(i+1) % n]; u = A0-P[i]; w = B0-P[i]; lu = np.linalg.norm(u); lw = np.linalg.norm(w)
        if lu < 1e-9 or lw < 1e-9: continue
        d = min(b, lu*.45, lw*.45); A = P[i]+u/lu*d; B = P[i]+w/lw*d
        for t in np.linspace(0, 1, s+1): out.append((1-t)**2*A+2*t*(1-t)*P[i]+t*t*B)
    if not ferme: out.append(P[-1])
    return [tuple(p) for p in out]

# ---------------- solides
def tour(nom, profil, Mx, mat, n=None, mod=None):
    """solide de révolution autour de Z local. profil : [(rayon, z)...] de la face à l'autre. mod(angle, k) déforme le rayon"""
    p = np.asarray(profil, float); n = seg(p[:,0].max(), n) if n is None or n > 6 else n; a = np.linspace(0, 2*np.pi, n+1); k = len(p); r = p[:,0][:,None]*np.ones(n+1)
    if mod is not None: r = r+mod(a[None,:], np.arange(k)[:,None])
    V = np.stack([r*np.cos(a), r*np.sin(a), p[:,1][:,None]*np.ones(n+1)], 2).reshape(-1, 3); d = np.r_[0, np.cumsum(np.hypot(*np.diff(p, axis=0).T))]*.01; U = np.stack([(a*p[:,0].max()*.01)[None,:]*np.ones((k,1)), d[:,None]*np.ones(n+1)], 2).reshape(-1, 2)
    i, j = np.meshgrid(np.arange(k-1), np.arange(n), indexing='ij'); w = n+1; Q = np.stack([i*w+j, i*w+j+1, (i+1)*w+j+1, (i+1)*w+j], 2).reshape(-1, 4)
    s = 0
    for (r0, z0), (r1, z1) in zip(p, p[1:]): s += (r0+r1)*(z1-z0)
    if s < 0 or (abs(s) < 1e-9 and p[-1,0] < p[0,0]): Q = Q[:,::-1]
    o = maillage(nom, V, Q, mat, U); o.matrix_world = Mx; return o
def barre(nom, a, b, r, mat, bv=.04, n=None):
    """cylindre plein de a à b, arêtes cassées"""
    a, b = V3(a), V3(b); L = (b-a).length; return tour(nom, arrondir([(0,0), (r,0), (r,L), (0,L)], min(bv, r*.3)), repere(a, b-a), mat, n)
def plaque(nom, contours, ep, Mx, mat, biseau=.05):
    """tôle découpée dans le plan XY local, épaisseur ep centrée. contours[0] = bord extérieur, les suivants = trous"""
    c = bpy.data.curves.new(nom, 'CURVE'); c.dimensions = '2D'; c.fill_mode = 'BOTH'; biseau = min(biseau, ep*.35); c.extrude = max(ep/2-biseau, .0005); c.bevel_depth = biseau; c.bevel_resolution = 2 if R['mode'] == 'film' else 0
    for p in contours:
        s = c.splines.new('POLY'); s.points.add(len(p)-1); s.use_cyclic_u = True
        for q, x in zip(s.points, p): q.co = (x[0], x[1], 0, 1)
    o = lies(bpy.data.objects.new(nom, c), mat); o.matrix_world = Mx; o['lisse'] = 50.; return o
def boite(nom, centre, dims, mat, biseau=.1, Mx=None, sans=''):
    """pavé droit à arêtes cassées. centre et dims en cm, Mx facultatif multiplie à gauche. sans : faces à omettre parmi '-x+x-y+y-z+z'"""
    h = np.array(dims, float)/2; b = min(biseau, h.min()*.6); V = []; idx = {}
    for sx in (-1,1):
        for sy in (-1,1):
            for sz in (-1,1):
                s = np.array([sx,sy,sz]); 
                for ax in range(3): q = s*(h-b); q[ax] = s[ax]*h[ax]; idx[(sx,sy,sz,ax)] = len(V); V.append(q)
    F = []; K = idx
    for ax in range(3):
        u, v = (ax+1) % 3, (ax+2) % 3
        for s in (-1,1):
            if ('+' if s > 0 else '-')+'xyz'[ax] in sans: continue
            c = []
            for a_, b_ in ((-1,-1), (1,-1), (1,1), (-1,1)): t = [0,0,0]; t[ax] = s; t[u] = a_; t[v] = b_; c.append(K[(*t, ax)])
            F.append(c if s > 0 else c[::-1])
        for a_ in (-1,1):                                     # chanfreins d'arêtes parallèles à ax
            for b_ in (-1,1):
                t = [0,0,0]; t[u] = a_; t[v] = b_; t[ax] = -1; A = tuple(t); t[ax] = 1; B = tuple(t); q = [K[(*A,u)], K[(*A,v)], K[(*B,v)], K[(*B,u)]]; F.append(q[::-1] if a_*b_ < 0 else q)
    for sx in (-1,1):
        for sy in (-1,1):
            for sz in (-1,1): q = [K[(sx,sy,sz,0)], K[(sx,sy,sz,1)], K[(sx,sy,sz,2)]]; F.append(q if sx*sy*sz > 0 else q[::-1])
    V = np.array(V); o = maillage(nom, V, F, mat); C = Matrix.Translation(V3(centre)); o.matrix_world = Mx@C if Mx is not None else C; _oriente(o); return o
def _oriente(o):
    """retourne les faces d'un solide convexe centré si elles regardent l'intérieur"""
    m = o.data
    for p in m.polygons:
        if p.normal.dot(p.center) < 0: p.flip()
    m.update()
def lissage(P, n):
    """courbe de Catmull-Rom passant par P, n points répartis"""
    P = [V3(p) for p in P]
    if len(P) == 2: return [P[0].lerp(P[1], t) for t in np.linspace(0, 1, max(n, 2))]
    out = []; Q = [P[0]*2-P[1]]+P+[P[-1]*2-P[-2]]
    for t in np.linspace(0, len(P)-1-1e-6, max(n, 2)):
        i = int(t); u = t-i; a, b, c, d = Q[i:i+4]; out.append(.5*((2*b)+(c-a)*u+(2*a-5*b+4*c-d)*u*u+(3*b-a-3*c+d)*u**3))
    return out
def coudes(P, r):
    """tracé de plombier : segments droits et coudes de rayon r (à préférer pour toute tuyauterie de bâtiment)"""
    P = [V3(p) for p in P]; out = [P[0]]
    for a, b, c in zip(P, P[1:], P[2:]):
        u = (a-b); w = (c-b); lu, lw = u.length, w.length; u.normalize(); w.normalize(); ang = u.angle(w, math.pi)
        if ang > math.pi-.02: out.append(b); continue
        d = min(r/math.tan(ang/2), lu*.48, lw*.48); rr = d*math.tan(ang/2); ce = b+(u+w).normalized()*(rr/math.sin(ang/2)); A = b+u*d-ce; B = b+w*d-ce; th = A.angle(B); n = max(3, int(seg(rr)*th/6.283)+1)
        for t in np.linspace(0, 1, n): out.append(ce+(A*math.sin((1-t)*th)+B*math.sin(t*th))/math.sin(th))
    out.append(P[-1]); return out
def tuyau(nom, pts, r, mat, lisse=True, rayons=None, n=None, bouts=True):
    """tube le long de pts. lisse=True : courbe souple passant par les points ; False : suit exactement pts (voir coudes)"""
    if lisse and len(pts) > 2:
        L = sum((V3(b)-V3(a)).length for a, b in zip(pts, pts[1:])); k = int(min(160, max(len(pts)*(5 if R['mode'] == 'jeu' else 14), L/max(r*2.5, 1.5) if R['mode'] == 'film' else 0))); P = lissage(pts, k)
        if rayons is not None: rayons = np.interp(np.linspace(0, 1, k), np.linspace(0, 1, len(rayons)), rayons)
    else: P = [V3(p) for p in pts]
    k = len(P); rr = np.full(k, r) if rayons is None else np.asarray(rayons, float)*r; n = seg(rr.max(), n); T = [(P[min(i+1,k-1)]-P[max(i-1,0)]).normalized() for i in range(k)]; N = T[0].orthogonal().normalized(); V = []; U = []; d = 0; a = np.linspace(0, 2*np.pi, n+1)
    for i in range(k):
        if i: N = (T[i-1].rotation_difference(T[i])@N).normalized(); N = (N-T[i]*N.dot(T[i])).normalized(); d += (P[i]-P[i-1]).length
        B = T[i].cross(N); q = np.array(P[i])+rr[i]*(np.outer(np.cos(a), N)+np.outer(np.sin(a), B)); V.append(q); U.append(np.stack([a*rr.max()*.01, np.full(n+1, d*.01)], 1))
    i, j = np.meshgrid(np.arange(k-1), np.arange(n), indexing='ij'); w = n+1; Q = np.stack([i*w+j, i*w+j+1, (i+1)*w+j+1, (i+1)*w+j], 2).reshape(-1, 4); V = np.concatenate(V); U = np.concatenate(U)
    if not bouts: return maillage(nom, V, Q, mat, U)
    F = Q.tolist()+[list(range(n-1, -1, -1)), [(k-1)*w+j for j in range(n)]]; return maillage(nom, V, F, mat, U)
def balayage(nom, pts, section, mat, haut=UZ, ferme=False):
    """profilé : section 2D [(côté, haut)...] fermée, balayée le long de pts (corniches, rails, gouttières, mains courantes)"""
    P = [V3(p) for p in pts]; k = len(P); S = np.asarray(section, float); m = len(S); V = []; U = []; per = np.r_[0, np.cumsum(np.hypot(*np.diff(np.r_[S, S[:1]], axis=0).T))]*.01; d = 0
    for i in range(k):
        a = (P[i]-P[i-1]).normalized() if i or ferme else None; b = (P[(i+1) % k]-P[i]).normalized() if i < k-1 or ferme else None; a = a or b; b = b or a; t = (a+b).normalized(); c = a.cross(V3(haut)).normalized()+b.cross(V3(haut)).normalized(); c.normalize(); e = 1/max(.35, c.dot(b.cross(V3(haut)).normalized())); h = c.cross(t).normalized()
        if i: d += (P[i]-P[i-1]).length
        for x, (s, z) in enumerate(np.r_[S, S[:1]]): V.append(P[i]+c*s*e+h*z); U.append((per[x], d*.01))
    w = m+1; F = [[i*w+j, i*w+j+1, ((i+1) % k)*w+j+1, ((i+1) % k)*w+j] for i in range(k if ferme else k-1) for j in range(m)]
    if not ferme: F += [[j for j in range(m-1, -1, -1)], [(k-1)*w+j for j in range(m)]]
    aire = sum(S[i-1][0]*S[i][1]-S[i][0]*S[i-1][1] for i in range(m))
    if aire > 0: F = [f[::-1] for f in F]
    return maillage(nom, np.array([tuple(v) for v in V]), F, mat, U)

# ---------------- coques sculptées : une surface paramétrique, des tôles découpées dedans par un champ de distance
def _alea(i, s):
    h = (i[...,0]*374761393+i[...,1]*668265263+i[...,2]*2147483647+s*1274126177).astype(np.int64) & 0xffffffff; h = ((h ^ (h >> 13))*1274126177) & 0xffffffff; return ((h ^ (h >> 16)) & 0xffff)/65535.
def bruit(P, s=0):
    i = np.floor(P).astype(np.int64); f = P-i; f = f*f*(3-2*f); r = 0
    for a in (0,1):
        for b in (0,1):
            for c in (0,1): w = (f[:,0] if a else 1-f[:,0])*(f[:,1] if b else 1-f[:,1])*(f[:,2] if c else 1-f[:,2]); r = r+w*_alea(i+np.array([a,b,c]), s)
    return r*2-1
def fbm(P, o=4, s=0):
    r = 0; a = 1; t = 0
    for k in range(o): r = r+a*bruit(P*2**k+k*17.3, s+k); t += a; a *= .5
    return r/t
def lisse01(a, b, x): t = np.clip((x-a)/(b-a), 0, 1); return t*t*(3-2*t)
def normales(V, T):
    n = np.cross(V[T[:,1]]-V[T[:,0]], V[T[:,2]]-V[T[:,0]]); N = np.zeros_like(V)
    for k in range(3):
        for c in range(3): N[:,c] += np.bincount(T[:,k], n[:,c], len(V))
    return N/np.maximum(np.linalg.norm(N, axis=1, keepdims=True), 1e-12)
def surface(fn, nu, nv, passes=0):
    """surface fermée en u : fn(u, v) -> (n,3) avec u, v dans 0..1. Rend P, N, T. passes : lissages"""
    if R['mode'] == 'jeu': nu, nv = max(40, int(nu*.42)), max(24, int(nv*.42))
    u, v = np.meshgrid(np.linspace(0, 1, nu, endpoint=False), np.linspace(0, 1, nv), indexing='ij'); P = fn(u.ravel(), v.ravel()); Q = P.reshape(nu, nv, 3)
    for _ in range(passes): Q[:,1:-1] = .25*Q[:,:-2]+.5*Q[:,1:-1]+.25*Q[:,2:]; Q[:] = .25*np.roll(Q, 1, 0)+.5*Q+.25*np.roll(Q, -1, 0)
    P = Q.reshape(-1, 3); i, j = np.meshgrid(np.arange(nu), np.arange(nv-1), indexing='ij'); a = (i*nv+j).ravel(); b = (((i+1) % nu)*nv+j).ravel(); T = np.concatenate([np.stack([a,b,b+1], 1), np.stack([a,b+1,a+1], 1)]); N = normales(P, T)
    if ((P-P.mean(0))*N).sum() < 0: T = T[:,::-1]; N = -N
    return P, N, T
def _coupe(V, A, T, f, niv):
    s = f-niv; s = np.where(np.abs(s) < 1e-6, 1e-6, s); p = s > 0; pt = p[T]; c = pt.sum(1); mix = (c == 1) | (c == 2); K = T[~mix]; Mx = T[mix]; pm = pt[mix]; seul = np.where((pm.sum(1) == 1)[:,None], pm, ~pm).argmax(1); r = np.arange(len(Mx)); a = Mx[r,seul]; b = Mx[r,(seul+1) % 3]; d = Mx[r,(seul+2) % 3]
    E = np.concatenate([np.stack([a,b], 1), np.stack([a,d], 1)]); u, inv = np.unique(np.sort(E, 1), axis=0, return_inverse=True); inv = inv.ravel(); t = s[u[:,0]]/(s[u[:,0]]-s[u[:,1]]); t3 = t[:,None]; n = len(V); ab = inv[:len(Mx)]+n; ad = inv[len(Mx):]+n
    V2 = np.concatenate([V, V[u[:,0]]*(1-t3)+V[u[:,1]]*t3]); A2 = np.concatenate([A, A[u[:,0]]*(1-t3)+A[u[:,1]]*t3]); f2 = np.concatenate([f, np.full(len(u), niv)]); return V2, A2, np.concatenate([K, np.stack([a,ab,ad], 1), np.stack([ab,b,d], 1), np.stack([ab,d,ad], 1)]), f2
def _garde(V, A, T, f, niv=0):
    T = T[(f[T] >= niv-1e-5).all(1)]; u, i = np.unique(T, return_inverse=True); return V[u], A[u], i.reshape(-1, 3), f[u]
def _bords(T):
    E = np.concatenate([T[:,[0,1]], T[:,[1,2]], T[:,[2,0]]]); S = np.sort(E, 1); _, i, c = np.unique(S, axis=0, return_index=True, return_counts=True); return E[i[c == 1]]
def points_iso(V, N, T, f, niv, pas):
    V2, N2, T2, f2 = _coupe(V, N, T, f, niv); V3_, N3, T3, f3 = _garde(V2, N2, T2, f2, niv)
    if not len(T3): return np.zeros((0,3)), np.zeros((0,3))
    E = _bords(T3); E = E[(np.abs(f3[E]-niv) < 1e-4).all(1)]; nxt = {a: b for a, b in E.tolist()}; vu = set(); P = []; Q = []
    for a in [a for a in nxt if a not in set(nxt.values())]+list(nxt):
        if a in vu: continue
        ch = [a]; vu.add(a)
        while ch[-1] in nxt and nxt[ch[-1]] not in vu: ch.append(nxt[ch[-1]]); vu.add(ch[-1])
        if len(ch) < 5: continue
        X = V3_[ch]; d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(X, axis=0), axis=1))]; k = int(d[-1]/pas)
        for t in (np.arange(k)+.5)*d[-1]/max(k, 1): i = min(np.searchsorted(d, t), len(ch)-1); P.append([np.interp(t, d, X[:,c]) for c in range(3)]); n = N3[ch[i]]; Q.append(n/np.linalg.norm(n))
    return np.array(P).reshape(-1, 3), np.array(Q).reshape(-1, 3)
def tole(nom, P, N, T, f, mat, base=.1, ep=.35, r=.2, riv=(.5,1.8,.16), graine=3, bosse=.08, rmat='bronze'):
    """tôle formée : garde la partie de la surface où f > 0 (f = distance au bord, en cm). Bord rabattu, bosses, rivets (retrait, pas, rayon)"""
    s = (f[T] > -.4).any(1)
    if not s.any(): return None
    u, i = np.unique(T[s], return_inverse=True); v, n, tt, ff = P[u], N[u], i.reshape(-1, 3), f[u]; v0, n0, t0, f0 = v, n, tt, ff
    for l in ((0, r*.3, r) if R['mode'] == 'jeu' else (0, r*.12, r*.35, r*.65, r)): v, n, tt, ff = _coupe(v, n, tt, ff, l)
    v, n, tt, ff = _garde(v, n, tt, ff, 0)
    if not len(tt): return None
    n = n/np.linalg.norm(n, axis=1, keepdims=True); q = np.clip(ff/r, 0, 1); h = base+(ep+.05*lisse01(.8, .6, ff))*np.sqrt(1-(1-q)**2)+q*bosse*(fbm(v*.22, 3, graine)-lisse01(.5, .85, bruit(v*.45, graine+9))); o = v+n*h[:,None]; E = _bords(tt); b = np.unique(E); mp = dict(zip(b.tolist(), range(len(o), len(o)+len(b)))); F = []
    for a, c in E.tolist(): F += [(a, mp[a], mp[c]), (a, mp[c], c)]
    ob = maillage(nom, np.r_[o, v[b]+n[b]*(base-.4)], np.r_[tt, np.array(F)], mat, lisse=70.)
    if riv:
        pp, pn = points_iso(v0, n0, t0, f0, riv[0], riv[1])
        if len(pp): rivets(pp+pn*(base+ep+.02), pn, riv[2], rmat)
    return ob
def rivets(P, N, r, mat='bronze', h=.6, nom='Rivets'):
    """têtes rondes posées en P selon N (une seule pièce)"""
    n, an = (6, (0., .9, 1.571)) if R['mode'] == 'jeu' else (14, np.linspace(.02, np.pi/2, 6)); pr = [(math.sin(t)*r, math.cos(t)*r*h) for t in an]+[(r*1.02, -r*.4)]; pr[0] = (1e-4, pr[0][1]); a = np.linspace(0, 2*np.pi, n, endpoint=False); B = np.array([[q[0]*np.cos(x), q[0]*np.sin(x), q[1]] for q in pr for x in a]); k = len(pr); F = np.array([[i*n+j, (i+1)*n+j, (i+1)*n+(j+1) % n, i*n+(j+1) % n] for i in range(k-1) for j in range(n)]); VV = []; FF = []
    for i, (p, d) in enumerate(zip(P, N)): Q = np.array(V3(d).to_track_quat('Z', 'Y').to_matrix()); VV.append(B@Q.T+np.array(p)); FF.append(F+i*len(B))
    if VV: return maillage(nom, np.concatenate(VV), np.concatenate(FF), mat, lisse=80.)
def rivets_ligne(a, b, n, pas, r, mat='bronze'):
    """ligne de rivets de a à b sur une face de normale n, au pas K-M06"""
    a, b = V3(a), V3(b); k = max(2, int(round((b-a).length/pas))+1); return rivets([a.lerp(b, t) for t in np.linspace(0, 1, k)], [n]*k, r, mat)
def texte(txt, Mx, h, mat='encre', ep=.02):
    """gravure courte sur une pièce (matricule). Les textes de rue passent par ancre('panneau', ...)"""
    c = bpy.data.curves.new('Texte', 'FONT'); c.body = txt; c.size = h; c.align_x = 'CENTER'; c.align_y = 'CENTER'; c.extrude = ep; c.resolution_u = 2 if R['mode'] == 'jeu' else 8; o = lies(bpy.data.objects.new('Texte', c), mat); o.matrix_world = Mx; return o
