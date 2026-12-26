"""Contrôle anti-slop : tournures vides, slogans interchangeables, noms-étiquettes, rythme mécanique.
Usage : python3 docs/outils/antislop.py [chemins…]   Sans argument : toute la doc et les données du jeu."""
import re, sys, json, pathlib, collections
RACINE = pathlib.Path(__file__).resolve().parents[2]
EXCLUS = {"10-anti-slop.md", "09-regles-de-fer.md"}
# (motif, raison, gravité) : 2 = bloquant, 1 = à relire
MOTIFS = [
 (r"dans un monde où|bienvenue dans (?:un|le) monde", "ouverture de bande-annonce", 2),
 (r"\b(?:ballet|danse|valse|chorégraphie|symphonie|orchestre|poésie|poème)s? (?:mécanique|des? (?:pistons|rouages|engrenages|machines|bielles))", "image usée", 2),
 (r"\bvéritables? (?!nom|cause|raison|charge|prix|coût)", "« véritable » de remplissage", 1),
 (r"\bplus qu[e'’]\s?un(?:e)? simple|bien plus qu[e'’]un", "« plus qu'un simple »", 2),
 (r"\bnon seulement\b[^.]{0,120}\bmais\b", "« non seulement… mais »", 1),
 (r"\bau cœur (?:de|du|des|d['’])|\bau cœur même", "« au cœur de »", 1),
 (r"\bà la croisée d|\bà mi-chemin entre|\bentre ombre et lumière|\bentre tradition et", "« à la croisée de »", 2),
 (r"\btémoins? (?:muets?|silencieux|privilégiés?)|\btémoigne(?:nt)? d['’eu]", "« témoigne de »", 1),
 (r"\bcomme un cœur|\bcœur battant|\bbat(?:tre|tent)? comme|\bforêt d[e'’]|\bjungle\b|\bfourmilière|\bruche\b", "image du vivant (R-A17)", 1),
 (r"\bdepuis (?:toujours|la nuit des temps|des temps immémoriaux)|\btradition ancestrale|\bancestra(?:l|le|ux)\b|\bimmémoria", "raison vide (R-A01)", 2),
 (r"\bl['’]équilibre (?:du monde|des forces)|\bharmonie\b", "raison vide (R-A01)", 1),
 (r"\bl['’]élue?\b|\bmal ancien|\bsavant fou|\bprophétie (?:s['’]accompli|se réalise)", "histoire toute faite (R-A10)", 2),
 (r"\bincontournable|\bemblématique|\bimmersi(?:f|ve)|\bfascinant|\bépoustouflant|\bintemporel|\bécrin\b|\btisse(?:r|nt)? (?:un|des|le) lien", "mot de brochure", 2),
 (r"\bsoulign(?:e|ant) (?:l['’]importance|à quel point)|\bil est important de noter|\bil convient de", "remplissage", 2),
 (r"\brésonne(?:nt)? (?:comme|avec|en)|\bincarne(?:nt)? (?:l['’]|la |le |un)", "abstraction creuse", 1),
 (r"\bsombre secret|\bsecrets? (?:enfouis?|bien gardés?)|\bun lourd passé|\bdestin(?:ée)? (?:tragique|commun)", "mystère de série", 2),
 (r"—", "tiret cadratin : deux-points, virgule ou parenthèses", 1),
 (r"(?-i:\b(?:Rouage(?:on|ot)|Vaporius|Ferrumius|Cog(?:s|sworth|man)|Steam\w*|Gear\w+|Engrenagius)\b)", "nom-étiquette (R-A08)", 2),
]
PASTIS = re.compile(r"\b(?:ce|il|elle) n['’](?:est|était) pas [^.;:]{2,60}[,:;.] ?(?:c['’]est|il est|elle est|mais)", re.I)
SLOGAN_VIDE = re.compile(r"\b(?:ensemble|avenir|demain|rêves?|âme|destin|honneur|progrès|grandeur|gloire|espoir|liberté|unis?|union|force)\b", re.I)
CONCRET = re.compile(r"\d|\bth\b|therme|vanne|pression|heure|jour|nuit|poste|livret|clé|\?|!|interdit|défense|fermé|ouvert|rend|pay|coupe|froid|chaud|kg|bar\b", re.I)
def lignes(t):
    code = False
    for i, l in enumerate(t.split("\n"), 1):
        if l.startswith("```"): code = not code
        if not code: yield i, l
def controle(t, donnees=False):
    out = []
    for i, l in lignes(t):
        for m, r, g in MOTIFS:
            for x in re.finditer(m, l, re.I): out.append((i, g, r, x.group(0)))
        if re.match(r"\s*(?:\||-|\d\.|#+)?\s*\**(?:slogan|affiche|plaque|devise|panneau|réclame)", l, re.I):
            for s in re.findall(r"«\s?([^»]{3,90})\s?»", l):
                if len(s.split()) > 12: out.append((i, 1, "slogan trop long (R-A04)", s))
                if SLOGAN_VIDE.search(s) and not CONCRET.search(s): out.append((i, 2, "slogan vide (R-A05)", s))
    n = len(PASTIS.findall(t)); mots = max(1, len(t.split()))
    if n > 1 + mots/900: out.append((0, 1, f"{n} fois « ce n'est pas X, c'est Y »", ""))
    return out
def fichiers(args):
    if args:
        for a in map(pathlib.Path, args): yield from (sorted(a.rglob("*.md"))+sorted(a.rglob("*.json")) if a.is_dir() else [a])
    else:
        yield from sorted((RACINE/"docs").rglob("*.md")); yield from sorted((RACINE/"jeu/donnees").rglob("*.json"))
if __name__ == "__main__":
    bl = av = nf = 0; motifs = collections.Counter()
    for f in fichiers(sys.argv[1:]):
        if f.name in EXCLUS: continue
        nf += 1; r = controle(f.read_text())
        if not r: continue
        b = [x for x in r if x[1] == 2]; bl += len(b); av += len(r)-len(b); print(f)
        for i, g, m, x in r: motifs[m] += 1; print(f"   {'BLOQUANT' if g == 2 else 'à relire'} l.{i} {m} : {x[:80]}")
    print(f"\n{nf} fichiers, {bl} bloquant(s), {av} à relire"); [print(f"   {n:4d} {m}") for m, n in motifs.most_common(12)]; sys.exit(1 if bl else 0)
