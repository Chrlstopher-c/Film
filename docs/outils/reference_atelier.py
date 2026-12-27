"""Régénère docs/production/atelier-reference.md depuis les docstrings de production/atelier."""
import ast, pathlib
R = pathlib.Path(__file__).resolve().parents[2]; o = ['# Atelier : référence des fonctions', '', 'Fichier généré par `docs/outils/reference_atelier.py`. Longueurs en cm, repère Blender : Z en haut, avant vers −Y. `Mx` est une matrice de repère (`repere(p, z)` ou `base3(o, x, z)`). `UX UY UZ` sont les axes unité, `V3` un vecteur.', '']
for f, t in (('base', 'Formes'), ('meca', 'Mécanique'), ('archi', 'Architecture'), ('machines', 'Machines d\'architecture'), ('anim', 'Mouvement, ancres, lampes'), ('export', 'Export')):
    p = R/'production/atelier'/(f+'.py')
    if not p.exists(): continue
    o += [f'## {t} (`{f}.py`)', '']
    for n in ast.parse(p.read_text()).body:
        if isinstance(n, (ast.FunctionDef, ast.ClassDef)) and not n.name.startswith('_'):
            a = ast.unparse(n.args) if isinstance(n, ast.FunctionDef) else 'p'; d = ' '.join((ast.get_docstring(n) or '').split()); o.append(f'- `{n.name}({a})` {d}')
    o.append('')
(R/'docs/production/atelier-reference.md').write_text('\n'.join(o))
