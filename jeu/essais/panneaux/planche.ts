// Planche d'essai : compose l'atlas puis l'affiche sous une lampe rasante (couleur, rugosité, métal, relief).
// Paramètres : ?leger  ?cat=tarif  ?ids=a,b  &zoom=2  ?pages (montre les trois calques bruts)
import { composerPanneaux, normaleDepuisHauteur, type DonneesPanneaux, type Panneau, type AtlasPanneaux } from '../../src/monde/panneaux';

const q = new URLSearchParams(location.search);
const etat = document.getElementById('etat')!;
const planche = document.getElementById('planche')!;

const TITRES: Record<string, string> = {
  plaque_rue: 'Plaques de rue', enseigne: 'Enseignes', tarif: 'Tarifs', consigne: 'Consignes nées d’un accident',
  tram: 'Tramway et heures', coupure: 'Avis de coupure', refonte: 'Avis de refonte', reclame: 'Réclames',
  menu: 'Estaminet', graffiti: 'Gravures à la pointe', propriete: 'Propriété', cote: 'Cotes d’horloger', livret: 'Livrets de cuivre',
};

function eclairer(atlas: AtlasPanneaux, p: Panneau, normales: HTMLCanvasElement): HTMLCanvasElement {
  const { x, y, largeur: l, hauteur: t } = p.px;
  const page = atlas.pages[p.page]!;
  const lire = (c: HTMLCanvasElement) => c.getContext('2d')!.getImageData(x, y, l, t);
  const img = lire(page.couleur), mr = lire(page.rugositeMetal).data, n = lire(normales).data;
  const d = img.data;
  const L = [-0.45, 0.62, 0.64] as const;
  const H = [-0.25, 0.34, 0.906] as const;
  for (let i = 0; i < d.length; i += 4) {
    const nx = n[i]! / 127.5 - 1, ny = n[i + 1]! / 127.5 - 1, nz = n[i + 2]! / 127.5 - 1;
    const rug = mr[i + 1]! / 255, met = mr[i + 2]! / 255;
    const diffus = 0.42 + 0.9 * Math.max(0, nx * L[0] + ny * L[1] + nz * L[2]);
    const spec = Math.pow(Math.max(0, nx * H[0] + ny * H[1] + nz * H[2]), 6 + (1 - rug) * 70) * (1 - rug) * 0.55;
    for (let k = 0; k < 3; k++) {
      const c = d[i + k]!;
      d[i + k] = c * diffus * (1 - met * 0.12) + spec * (met * c * 1.2 + (1 - met) * 120);
    }
  }
  const sortie = document.createElement('canvas');
  sortie.width = l; sortie.height = t;
  sortie.getContext('2d')!.putImageData(img, 0, 0);
  return sortie;
}

async function principal(): Promise<void> {
  const donnees: DonneesPanneaux = await (await fetch('../../donnees/panneaux.json')).json();
  const debut = performance.now();
  const atlas = await composerPanneaux(donnees, {
    polices: '../../public/polices/', modeLeger: q.has('leger'),
    progres: (a, b) => { etat.textContent = `composition ${a} / ${b}`; },
  });
  const duree = Math.round(performance.now() - debut);
  const normales = atlas.pages.map((_, i) => normaleDepuisHauteur(atlas, i));
  const bilan = `${atlas.liste.length} panneaux, ${atlas.pages.length} page(s) de ${atlas.pages[0]!.taille} px, composés en ${duree} ms`;
  etat.textContent = bilan;
  (window as unknown as { bilan: unknown }).bilan = {
    bilan, duree, pages: atlas.pages.length,
    hauteurUtile: atlas.pages.map((_, i) => Math.max(...atlas.liste.filter((p) => p.page === i).map((p) => p.px.y + p.px.hauteur))),
  };

  if (q.has('pages')) {
    atlas.pages.forEach((page, i) => {
      for (const c of [page.couleur, page.rugositeMetal, page.hauteur, normales[i]!]) {
        c.style.cssText = 'width:600px;display:inline-block;margin:4px;background:#345';
        planche.append(c);
      }
    });
    document.body.dataset['pret'] = '1';
    return;
  }

  const ids = q.get('ids')?.split(',');
  const cat = q.get('cat')?.split(',');
  const zoom = Number(q.get('zoom') ?? 1);
  const choix = atlas.liste.filter((p) => (!ids || ids.includes(p.id)) && (!cat || cat.includes(p.def.categorie ?? '')));
  for (const [clef, titre] of Object.entries(TITRES)) {
    const groupe = choix.filter((p) => p.def.categorie === clef);
    if (!groupe.length) continue;
    const h = document.createElement('h2');
    h.textContent = `${titre} (${groupe.length})`;
    const rang = document.createElement('div');
    rang.className = 'rang';
    planche.append(h, rang);
    for (const p of groupe) {
      const eclaire = eclairer(atlas, p, normales[p.page]!);
      // taille d'affichage : suit la taille réelle, bornée pour rester lisible
      let large = Math.min(720, Math.max(190, p.largeur * 420));
      const rapport = p.hauteur / p.largeur;
      if (large * rapport > 440) large = 440 / rapport;
      large = Math.min(large * zoom, p.px.largeur * Math.max(1, zoom * 0.8));
      const vue = document.createElement('canvas');
      vue.width = Math.round(large); vue.height = Math.round(large * rapport);
      const x = vue.getContext('2d')!;
      x.imageSmoothingQuality = 'high';
      x.drawImage(eclaire, 0, 0, vue.width, vue.height);
      const fig = document.createElement('figure');
      const leg = document.createElement('figcaption');
      leg.textContent = `${p.id} · ${Math.round(p.largeur * 100)} × ${Math.round(p.hauteur * 100)} cm`;
      fig.append(vue, leg);
      rang.append(fig);
    }
  }
  document.body.dataset['pret'] = '1';
}

principal().catch((e: unknown) => {
  etat.textContent = String(e);
  console.error(e);
  document.body.dataset['pret'] = 'erreur';
});
