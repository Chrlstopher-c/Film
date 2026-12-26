/** Un quartier d'essai des Presses : rues en damier, une passerelle, escaliers, et les lieux qu'il faut pour vivre. */
import type { Lieu, Quartier } from './affluence.ts';
import type { Arete, Noeud, TypeArete } from './navigation.ts';

export function quartierEssai(nombre = 300, colonnes = 7, lignes = 4, pas = 30): Quartier {
  const noeuds: Noeud[] = [], aretes: Arete[] = [], lieux: Lieu[] = [];
  const rues = ['rue des Émailleurs', 'rue du Laitier', 'rue des Deux-Purges', 'rue Basse-Veine'].slice(0, lignes);
  const noeud = (x: number, y: number, z: number): number => noeuds.push({ x, y, z }) - 1;
  const lier = (de: number, a: number, type: TypeArete, largeur = 3): void => { aretes.push({ de, a, type, largeur }); };
  const g: number[][] = [];
  for (let j = 0; j < lignes; j++) {
    g.push([]);
    for (let i = 0; i < colonnes; i++) {
      g[j].push(noeud(i * pas, 0, j * pas));
      if (i > 0) lier(g[j][i - 1], g[j][i], 'trottoir');
      if (j > 0) lier(g[j - 1][i], g[j][i], i % 3 === 0 ? 'chaussee' : 'trottoir');
    }
  }
  // passerelle à 6 m le long de la première rue, deux escaliers
  const p0 = noeud(pas * 0.5, 6, -4), p1 = noeud(pas * (colonnes - 1.5), 6, -4);
  lier(g[0][0], p0, 'escalier', 2); lier(p0, p1, 'passerelle', 2.4); lier(p1, g[0][colonnes - 1], 'escalier', 2);

  /** Un lieu au bout d'une courte impasse, à l'écart du flot. */
  const lieu = (j: number, i: number, dx: number, dz: number, l: Omit<Lieu, 'noeud' | 'rue'>): number => {
    j %= lignes; i %= colonnes;
    const n = noeud(i * pas + dx, 0, j * pas + dz);
    lier(g[j][i], n, 'trottoir', 2);
    lieux.push({ ...l, noeud: n, rue: j });
    return n;
  };
  const niches = Math.ceil((nombre / 2 / (lignes * colonnes)) * 1.25);
  for (let j = 0; j < lignes; j++) {
    for (let i = 0; i < colonnes; i++) lieu(j, i, 4, 7, { type: 'alcove', places: niches });
    lieu(j, 0, -6, 0, { type: 'vannes', nom: `chambre de vannes, ${rues[j]}` });
  }
  const nAteliers = lignes * 3;
  const ateliers: number[] = [];
  for (let k = 0; k < nAteliers; k++) ateliers.push(lieu(k % lignes, (k * 3 + 1) % colonnes, -7, -5, { type: 'atelier', places: Math.ceil(nombre / nAteliers / 2) }));
  const nPostes = Math.ceil(nombre / 18); // K-P06 : 18 inscrits par poste
  // d'abord « le poste de l'atelier », à quelques pas de sa porte (VIE-JOUR), le reste réparti aux coins
  for (let k = 0; k < nPostes; k++) {
    if (k < nAteliers) lier(ateliers[k], lieu(k % lignes, (k * 3 + 1) % colonnes, -3, -5, { type: 'poste' }), 'trottoir', 2);
    else lieu(k % lignes, (k * 2 + Math.floor(k / lignes)) % colonnes, 8, 3, { type: 'poste' });
  }
  lieu(1, 2, 8, -6, { type: 'estaminet', nom: 'La Burette' });
  lieu(2 % lignes, 5 % colonnes, -8, 6, { type: 'estaminet', nom: 'Au Seau' });
  lieu(0, 3, 3, -8, { type: 'fontaine' });
  lieu(lignes - 1, 2, 3, 9, { type: 'fontaine' });
  lieu(1, colonnes - 1, 7, 0, { type: 'criee' });
  lieu(lignes - 1, colonnes - 1, 7, 7, { type: 'bureau', nom: "Étude de l'Huissier" });
  return { nom: "Presses, quartier d'essai", rues, noeuds, aretes, lieux, population: { nombre } };
}
