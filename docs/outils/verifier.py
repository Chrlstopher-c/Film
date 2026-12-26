"""Contrôle la doc : liens internes, constantes et règles citées, codes en double, fiches incomplètes, vocabulaire interdit."""
import re, sys, pathlib, collections
D = pathlib.Path(__file__).resolve().parents[1]; canon = D/"00-canon"; err = collections.defaultdict(list)
K = set(re.findall(r"^\| (K-[A-Z]\d\d)", "\n".join(p.read_text() for p in canon.glob("*.md")), re.M)); R = set(re.findall(r"\*\*(R-[A-Z]\d\d)", "\n".join(p.read_text() for p in canon.glob("*.md"))))
codes = {}; n = p4 = mots = 0
INTERDIT = r"\b(plastique|transistor|ordinateur|hologramme|laser|wifi|bluetooth|microprocesseur|LED|torx|cruciforme|éther|humaine?s?|humanité|hommes?|femmes?|repris|cuirs?|liège|coton|papier|viande|pain|bois|plumes?|cheveux|moustachu|chirurgien)\b"
for f in sorted(D.rglob("*.md")):
    t = f.read_text(); rel = str(f.relative_to(D)); n += 1; mots += len(t.split())
    for l in re.findall(r"\]\(([^)#\s]+)(?:#[^)]*)?\)", t):
        if not re.match(r"[a-z]+:", l) and not (f.parent/l).exists(): err[rel].append(f"lien mort : {l}")
    for k in set(re.findall(r"\bK-[A-Z]\d\d\b", t))-K: err[rel].append(f"constante inconnue : {k}")
    for k in set(re.findall(r"\bR-[A-Z]\d\d\b", t))-R: err[rel].append(f"règle inconnue : {k}")
    if canon in f.parents: continue
    for c in re.findall(r"^#{3,4} ([A-Z]{3}-[A-Z0-9-]+-\d+)", t, re.M):
        p4 += 1
        if c in codes: err[rel].append(f"code en double : {c} (déjà dans {codes[c]})")
        codes[c] = rel
    for w in sorted({m.group(0) for m in re.finditer(INTERDIT, t, re.I)}):
        if f.name not in ("shaders.md",) and "PRO-" not in t[:200]: err[rel].append(f"mot hors univers : {w}")
    if f.name != "README.md" and len(t.split()) < 250: err[rel].append(f"fiche trop courte ({len(t.split())} mots)")
    if re.search(r"\b(TODO|à compléter|lorem)\b", t, re.I): err[rel].append("texte à compléter")
for r, e in err.items(): print(r); [print("   -", x) for x in e]
print(f"\n{n} fichiers, {mots} mots, {p4} composants P4, {sum(map(len, err.values()))} problème(s)"); sys.exit(1 if err else 0)
