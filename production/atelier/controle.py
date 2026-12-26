"""Atelier, contrôle automatique d'une pièce : règles M, D et A vérifiables par calcul."""
from base import *
from mathutils.bvhtree import BVHTree
def controler(objs, C, I, pb, av):
    err = list(pb); avis = list(av); P = C['P']; nl = C['n']; deb = np.r_[0, np.cumsum(nl)[:-1]]; ext = I['bb1']-I['bb0']
    if I['tri'] > I['budget']: err.append(f"{I['tri']} triangles pour un budget de {I['budget']}")
    if I['tri'] < I['budget']*.12 and I['genre'] not in ('objet', 'menuaille'): avis.append(f"seulement {I['tri']} triangles sur {I['budget']} : il manque sans doute des détails à 1 m et à 10 cm (R-D01)")
    if I['taille']:
        for n, a, b in zip('lph', ext, I['taille']):
            if b and abs(a-b) > .07*b+1: err.append(f'cote {n} : {a:.0f} cm au lieu de {b:.0f}')
    if I['au_sol'] and abs(I['bb0'][2]) > (.6 if I['genre'] not in ('batiment', 'structure') else 60): err.append(f"le point le plus bas est à z = {I['bb0'][2]:.1f} cm au lieu de 0")
    # pièces sans contact avec le reste (R-A21)
    n = len(objs); fo = C['o']; lo = np.full((n, 3), 1e9); hi = np.full((n, 3), -1e9); fl = np.repeat(np.arange(len(nl)), nl); po = fo[fl]; X = P[C['v']]
    for c in range(3): np.minimum.at(lo[:,c], po, X[:,c]); np.maximum.at(hi[:,c], po, X[:,c])
    e = max(.03, ext.max()*2.5e-4); par = list(range(n))
    def rac(i):
        while par[i] != i: par[i] = par[par[i]]; i = par[i]
        return i
    ordre = np.argsort(lo[:,0]); arbres = {}; idx = np.split(np.arange(len(nl)), np.flatnonzero(np.diff(fo))+1); fdeb = {int(fo[q[0]]): q for q in idx if len(q)}
    def arbre(i):
        if i not in arbres:
            q = fdeb[i]; f = [C['v'][deb[k]:deb[k]+nl[k]].tolist() for k in q]; u = sorted({v for g in f for v in g}); mp = {v: j for j, v in enumerate(u)}; arbres[i] = BVHTree.FromPolygons(P[u].tolist(), [[mp[v] for v in g] for g in f], epsilon=e)
        return arbres[i]
    vol = np.prod(np.maximum(hi-lo, .01), 1); t = 0
    for a_ in range(n):
        i = ordre[a_]; k = a_+1
        while k < n and lo[ordre[k],0] <= hi[i,0]+e:
            j = ordre[k]; k += 1
            if rac(i) == rac(j) or (lo[j,1:] > hi[i,1:]+e).any() or (lo[i,1:] > hi[j,1:]+e).any(): continue
            if t < 60000 and arbre(i).overlap(arbre(j)): par[rac(i)] = rac(j)
            t += 1
    grp = {}
    for i in range(n): grp.setdefault(rac(i), []).append(i)
    if len(grp) > 1:
        g = sorted(grp.values(), key=lambda q: -sum(vol[i] for i in q)); r = [q for q in g[1:] if not any(objs[i].name.split('.')[0] in I['tolerer'] for i in q)]
        # contenu dans l'assemblage principal sans le toucher (mécanisme sous carter) : simple avis
        if r: (err if len(r) > 2 else avis).append(f"{len(r)} groupe(s) de pièces sans contact avec le reste : "+' ; '.join(', '.join(objs[i].name for i in q[:3])+f" vers ({(lo[q[0]]+hi[q[0]])[0]/2:.0f}, {(lo[q[0]]+hi[q[0]])[1]/2:.0f}, {(lo[q[0]]+hi[q[0]])[2]/2:.0f})" for q in r[:7]))
    # engrenages (R-M02, R-M03, K-M01, K-M03)
    E = ENGRENAGES; mods = (.03, .05, .1, .2, .4, .8, 2.)
    for q in E:
        q['c'] = np.array(q['M'].translation); q['n'] = np.array(q['M'].to_3x3()@UZ); q['v'] = 0
        if not any(abs(q['m']-x) < 1e-6 for x in mods): err.append(f"{q['o'].name} : module {q['m']*10:g} mm hors norme K-M01")
        if q['z'] < 12: err.append(f"{q['o'].name} : {q['z']} dents, minimum 12 (K-M03)")
    for i, a in enumerate(E):
        for b in E[i+1:]:
            d = b['c']-a['c']; s = float(a['n']@b['n']); h = float(d@a['n'])
            if abs(s) < .995 or abs(h) > (a['ep']+b['ep'])/2: continue
            r = np.linalg.norm(d-h*a['n']); en = (a['m']*a['z']+b['m']*b['z'])/2; ma = max(a['m'], b['m'])
            if r < 1e-3 or r > en+2.2*ma: continue
            if r < en-2.5*ma: err.append(f"{a['o'].name} et {b['o'].name} s'interpénètrent : entraxe {r*10:.1f} mm pour {en*10:.1f}"); continue
            a['v'] += 1; b['v'] += 1
            if abs(a['m']-b['m']) > 1e-6: err.append(f"{a['o'].name} / {b['o'].name} : modules différents (R-M02)")
            elif abs(r-en) > .12*ma+.003: err.append(f"{a['o'].name} / {b['o'].name} : entraxe {r*10:.2f} mm au lieu de {en*10:.2f} (K-M02)")
            if a['tours'] or b['tours']:
                at = -a['tours']*a['z']/b['z']*(1 if s > 0 else -1)
                if abs(at-b['tours']) > 1e-3*max(abs(at), abs(b['tours']), 1e-6)+1e-9: err.append(f"{a['o'].name} / {b['o'].name} : vitesses {a['tours']:.4g} et {b['tours']:.4g} tr/s incompatibles, attendu {at:.4g} (R-M03)")
    seules = [q['o'].name for q in E if not q['v']]
    if seules: err.append('roue dentée sans partenaire (R-M02) : '+', '.join(seules[:6]))
    return dict(erreurs=err, avis=avis, budget=I['budget'], pieces=n, engrenages=len(E))
