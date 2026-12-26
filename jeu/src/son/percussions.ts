// Recettes des sons de choc : modes inharmoniques amortis excités par un contact, plus le grain du métal.
import { Alea, ajoute, bords, bruit, contact, enveloppe, filtre, grain, marche, percussif, resonne, varie, vide } from './dsp';
import type { Mode, Signal } from './dsp';

export type Recette = (sr: number, alea: Alea, variante: number) => Signal;

const ENCLUME: Mode[] = [[1180, 0.5, 1.1], [1189, 0.4, 0.9], [2063, 0.34, 0.6], [2885, 0.3, 0.45], [3420, 0.2, 0.36], [4512, 0.22, 0.24], [6150, 0.13, 0.16], [7830, 0.08, 0.1]];
const CLOCHE: Mode[] = [[0.5, 0.28, 2.6], [1, 1, 2.0], [1.004, 0.7, 1.9], [1.19, 0.5, 1.5], [1.5, 0.3, 1.1], [2.0, 0.6, 1.2], [2.51, 0.3, 0.8], [2.66, 0.22, 0.65], [3.01, 0.2, 0.55], [4.16, 0.13, 0.35], [5.43, 0.08, 0.22]];
/** Barre libre aux deux bouts : tuyaux, barreaux, pinces. */
const BARRE = [1, 2.756, 5.404, 8.933, 13.34];

/** Plaque de tôle : modes serrés, toujours les mêmes pour une même plaque, à peine retouchés à chaque coup. */
function plaque(graine: number, f0: number, n: number, t60: number): Mode[] {
  const a = new Alea(graine);
  const m: Mode[] = [];
  let f = f0;
  for (let i = 0; i < n; i++) {
    // les modes très graves rayonnent mal : on les retient, la tôle reste du métal
    m.push([f, (a.entre(0.25, 1) * Math.min(1, Math.sqrt(f / 380))) / Math.sqrt(1 + i * 0.12), t60 * a.entre(0.35, 1.2) / (1 + i * 0.07)]);
    f *= a.entre(1.07, 1.24);
  }
  return m;
}

/** Frottement saccadé (collé-glissé) : train d'impulsions irrégulier dans des résonances. */
export function grince(sr: number, alea: Alea, duree: number, rythme: (t: number) => number, modes: Mode[], rugueux = 0.35): Signal {
  const force = vide(sr, duree);
  let t = 0.004;
  while (t < duree) {
    const i = Math.round(t * sr);
    if (i < force.length) force[i] = alea.entre(0.4, 1);
    t += (1 / Math.max(5, rythme(t))) * alea.autour(rugueux);
  }
  filtre(force, sr, 'bas', 5000, 0.7);
  const s = vide(sr, duree);
  resonne(s, sr, 0, modes, force, 3);
  return enveloppe(s, sr, (x) => Math.min(1, x / 0.06) * Math.min(1, Math.max(0, duree - x) / 0.12));
}

export const marteauLeger: Recette = (sr, al) => {
  const s = vide(sr, 1.4);
  const f = contact(sr, 0.00016 * al.autour(0.3));
  resonne(s, sr, 0, varie(ENCLUME, al), f);
  resonne(s, sr, 0, varie([[262, 0.5, 0.09], [417, 0.3, 0.07]], al, 0.05), contact(sr, 0.0012));
  ajoute(s, grain(sr, al, 0.014, 4300, 0.8), sr, 0, 0.45);
  // le marteau rebondit une fois sur l'enclume, pas toujours de la même façon
  if (al.suivant() < 0.75) resonne(s, sr, al.entre(0.085, 0.14), varie(ENCLUME, al, 0.003), f, al.entre(0.08, 0.2));
  return bords(s, sr, 0.15);
};

export const marteauLourd: Recette = (sr, al) => {
  const s = vide(sr, 1.6);
  const bas = ENCLUME.map(([f, a, t], i) => [f * 0.62, a * (i < 3 ? 0.55 : 0.3), t * 0.9] as const);
  resonne(s, sr, 0, varie(bas, al), contact(sr, 0.00055 * al.autour(0.25)));
  resonne(s, sr, 0, varie([[88, 1, 0.3], [147, 0.75, 0.24], [233, 0.55, 0.17], [389, 0.35, 0.12]], al, 0.03), contact(sr, 0.004));
  ajoute(s, grain(sr, al, 0.035, 1500, 0.6), sr, 0, 0.6);
  if (al.suivant() < 0.5) resonne(s, sr, al.entre(0.14, 0.2), varie(bas, al), contact(sr, 0.0006), 0.1);
  return bords(s, sr, 0.2);
};

export const pilon: Recette = (sr, al) => {
  const s = vide(sr, 2.8);
  resonne(s, sr, 0, varie([[41, 1, 1.3], [57, 0.9, 1.1], [83, 0.7, 0.9], [129, 0.55, 0.6], [204, 0.4, 0.45]], al, 0.02), contact(sr, 0.011));
  resonne(s, sr, 0, varie(plaque(77, 260, 18, 0.55), al), contact(sr, 0.001), 0.14);
  ajoute(s, grain(sr, al, 0.09, 900, 0.5), sr, 0, 0.9);
  const sol = bruit(Math.round(sr * 1.6), al);
  filtre(sol, sr, 'bas', 140, 0.8);
  filtre(sol, sr, 'bas', 300, 0.6);
  enveloppe(sol, sr, percussif(0.01, 1.4));
  ajoute(s, sol, sr, 0.005, 1.4);
  // le piston remonte : échappement
  const ech = bruit(Math.round(sr * 1.5), al);
  filtre(ech, sr, 'bande', (t) => 2600 - 700 * t, 0.7);
  const m = marche(ech.length, sr, al, 0.022);
  for (let i = 0; i < ech.length; i++) ech[i] = ech[i]! * (1 + 0.55 * m[i]!);
  enveloppe(ech, sr, (t) => Math.min(1, t / 0.05) * Math.exp(-t * 2.6));
  ajoute(s, ech, sr, 0.5 * al.autour(0.08), 0.32);
  return bords(s, sr, 0.3);
};

export const rivet: Recette = (sr, al) => {
  const s = vide(sr, 0.6);
  resonne(s, sr, 0, varie(plaque(311, 190, 16, 0.28), al, 0.01), contact(sr, 0.0002), 0.4);
  resonne(s, sr, 0, varie([[1480, 0.4, 0.07], [3140, 0.55, 0.09], [5020, 0.32, 0.05]], al), contact(sr, 0.00012));
  ajoute(s, grain(sr, al, 0.012, 2600, 0.7), sr, 0, 0.8);
  return bords(s, sr, 0.08);
};

/** Rafale de riveteuse : la tête se forme, le son se resserre. */
export const rivetage: Recette = (sr, al) => {
  const coups = 15 + al.entier(9);
  const s = vide(sr, coups / 15 + 0.8);
  let t = 0;
  const base = plaque(311, 190, 14, 0.2);
  for (let k = 0; k < coups; k++) {
    const x = k / coups;
    const f = contact(sr, 0.00045 - 0.00028 * x);
    const g = (k < 2 ? 0.55 : 1) * al.autour(0.25);
    resonne(s, sr, t, varie(base.map(([fr, a, d]) => [fr * (1 + 0.05 * x), a, d] as const), al, 0.004, 0.5), f, 0.45 * g);
    resonne(s, sr, t, varie([[3140 * (1 + 0.06 * x), 0.3, 0.07], [5020, 0.18, 0.04]], al), f, g);
    ajoute(s, grain(sr, al, 0.01, 2000 + 1500 * x, 0.7), sr, t, 0.7 * g);
    t += (1 / (16.5 + 2 * x)) * al.autour(0.09);
  }
  return bords(s, sr, 0.15);
};

/** Pas d'un pied de métal. `classe` 0 léger (~80 kg), 1 commun (~145 kg), 2 lourd (~350 kg). */
export function pas(surface: 'pave' | 'tole' | 'grille' | 'escalier', classe: 0 | 1 | 2): Recette {
  return (sr, al) => {
    const s = vide(sr, surface === 'pave' ? 0.45 : 0.85);
    const lourd = [0.62, 1, 1.75][classe]!;
    const grave = Math.pow(lourd, -0.65);
    const talon = contact(sr, 0.0004 * lourd * al.autour(0.3));
    const pointe = al.entre(0.045, 0.085) * Math.sqrt(lourd);
    const poids = contact(sr, 0.0045 * lourd);
    const pied: Mode[] = [[1870 * grave, 0.09, 0.07], [3310 * grave, 0.06, 0.045]];
    if (surface === 'pave') {
      resonne(s, sr, 0, varie([[84 * grave, 0.45, 0.1], [137 * grave, 0.32, 0.075], [226 * grave, 0.22, 0.05]], al, 0.09), poids, lourd);
      for (const [t, g] of [[0, 1], [pointe, 0.55]] as const) {
        ajoute(s, grain(sr, al, 0.014, 2300 * al.autour(0.3), 1.1), sr, t, 1.1 * g);
        resonne(s, sr, t, varie([[1090, 0.42, 0.022], [2540, 0.34, 0.015], [4180, 0.2, 0.01]], al, 0.12), talon, g);
        resonne(s, sr, t, varie(pied, al, 0.04), talon, g);
      }
      const gravier = bruit(Math.round(sr * 0.11), al);
      filtre(gravier, sr, 'haut', 3200, 0.7);
      const m = marche(gravier.length, sr, al, 0.004);
      for (let i = 0; i < gravier.length; i++) gravier[i] = gravier[i]! * Math.max(0, m[i]!) * Math.exp((-i / gravier.length) * 3);
      ajoute(s, gravier, sr, 0.008, 0.16);
    } else if (surface === 'tole') {
      const p = plaque(901, 118 * Math.pow(lourd, -0.15), 20, 0.5);
      resonne(s, sr, 0, varie(p, al, 0.012, 0.6), talon, 0.6 * Math.sqrt(lourd));
      resonne(s, sr, pointe, varie(p, al, 0.012, 0.6), talon, 0.32 * Math.sqrt(lourd));
      resonne(s, sr, 0, [[72 * grave, 0.28, 0.12]], poids, lourd);
      ajoute(s, grain(sr, al, 0.01, 3000, 0.8), sr, 0, 0.7);
    } else if (surface === 'grille') {
      const barreaux: Mode[] = [];
      for (const f0 of [618, 655, 702]) BARRE.slice(0, 4).forEach((r, i) => barreaux.push([f0 * r, 0.3 / (1 + i * 0.6), 0.22 / (1 + i * 0.4)]));
      resonne(s, sr, 0, varie(barreaux, al, 0.008, 0.7), talon, 0.55 * Math.sqrt(lourd));
      resonne(s, sr, pointe, varie(barreaux, al, 0.008, 0.7), talon, 0.3);
      // le caillebotis tressaute dans son cadre
      let t = 0.012;
      for (let i = 0; i < 2 + classe * 2; i++) {
        t += al.entre(0.009, 0.03);
        resonne(s, sr, t, varie(barreaux, al, 0.02, 0.8), contact(sr, 0.00012), 0.14 * Math.exp(-i * 0.35));
      }
      resonne(s, sr, 0, [[96 * grave, 0.45, 0.09]], poids, lourd);
    } else {
      // marche de fonte creuse : la volée entière répond
      const marcheFonte = plaque(433, 176 * Math.pow(lourd, -0.12), 14, 0.42);
      resonne(s, sr, 0, varie(marcheFonte, al, 0.015, 0.5), contact(sr, 0.00045 * lourd), 0.66 * Math.sqrt(lourd));
      resonne(s, sr, 0, varie([[63 * grave, 0.36, 0.22], [101 * grave, 0.3, 0.17]], al, 0.05), poids, lourd);
      resonne(s, sr, pointe, varie(marcheFonte, al, 0.015), talon, 0.13);
      resonne(s, sr, al.entre(0.1, 0.16), varie([[540, 0.2, 0.2], [1230, 0.14, 0.12]], al, 0.02), talon, 0.4);
      ajoute(s, grain(sr, al, 0.012, 1800, 0.9), sr, 0, 0.7);
    }
    return bords(s, sr, 0.06);
  };
}

export const crampons: Recette = (sr, al) => {
  const s = vide(sr, 0.42);
  const n = 6 + al.entier(4);
  for (let i = 0; i < n; i++) {
    const t = i === 0 ? 0 : al.entre(0, 0.07);
    resonne(s, sr, t, varie([[2900, 0.3, 0.02], [4700, 0.25, 0.014], [7100, 0.15, 0.01]], al, 0.15, 0.6), contact(sr, 0.00009));
    ajoute(s, grain(sr, al, 0.008, al.entre(3000, 7000), 1.5), sr, t, 0.35);
  }
  const racle = bruit(Math.round(sr * 0.17), al);
  filtre(racle, sr, 'bande', 5200, 1.2);
  const m = marche(racle.length, sr, al, 0.006);
  for (let i = 0; i < racle.length; i++) racle[i] = racle[i]! * Math.max(0, 0.35 + m[i]!);
  enveloppe(racle, sr, (t) => Math.min(1, t / 0.03) * Math.exp(-t * 16));
  ajoute(s, racle, sr, 0.03, 0.55);
  resonne(s, sr, 0, [[92, 0.7, 0.09]], contact(sr, 0.005));
  return bords(s, sr, 0.05);
};

/** Une bulle qui sonne dans une flaque : fréquence montante. */
export const goutte: Recette = (sr, al) => {
  const s = vide(sr, 0.5);
  const bulle = (t0: number, f0: number, g: number, chute: number): void => {
    let ph = 0;
    const d = Math.round(t0 * sr);
    const n = Math.min(s.length - d, Math.round(chute * sr * 1.5));
    for (let i = 0; i < n; i++) {
      const t = i / sr;
      ph += (2 * Math.PI * f0 * (1 + 1.1 * (1 - Math.exp(-t / (chute * 0.6))))) / sr;
      s[d + i] = s[d + i]! + Math.sin(ph) * g * Math.min(1, t / 0.0015) * Math.exp((-6.9 * t) / chute);
    }
  };
  ajoute(s, grain(sr, al, 0.006, 5200, 0.8), sr, 0, 0.3);
  const f = al.entre(650, 1500);
  bulle(0.006, f, 0.8, al.entre(0.05, 0.09));
  if (al.suivant() < 0.6) bulle(al.entre(0.06, 0.14), f * al.entre(1.3, 2.1), 0.25, 0.04);
  return bords(s, sr, 0.05);
};

/** Poinçon du guichet à travers le livret de cuivre. */
export const tamponLivret: Recette = (sr, al) => {
  const s = vide(sr, 1.0);
  ajoute(s, grince(sr, al, 0.16, (t) => 70 + 300 * t, [[640, 0.5, 0.02], [1430, 0.3, 0.015]]), sr, 0, 0.12);
  const t0 = 0.19 * al.autour(0.08);
  resonne(s, sr, t0, varie([[112, 1, 0.14], [187, 0.7, 0.11], [423, 0.45, 0.09]], al, 0.03), contact(sr, 0.0028));
  // cisaillement du cuivre : une grappe de micro-ruptures
  for (let i = 0; i < 26; i++) {
    const t = t0 + al.entre(0, 0.028);
    ajoute(s, grain(sr, al, 0.004, al.entre(1800, 5200), 2), sr, t, al.entre(0.1, 0.45));
  }
  resonne(s, sr, t0 + 0.004, varie([[868, 0.22, 0.45], [1627, 0.18, 0.35], [2755, 0.14, 0.25], [4130, 0.08, 0.15]], al), contact(sr, 0.0002));
  const retour = t0 + al.entre(0.2, 0.26);
  resonne(s, sr, retour, varie([[310, 0.35, 0.08], [1190, 0.25, 0.1], [2870, 0.2, 0.06]], al, 0.02), contact(sr, 0.0004));
  let t = retour + 0.05;
  for (let i = 0; i < 6; i++) {
    t += al.entre(0.02, 0.07);
    resonne(s, sr, t, varie([[6200, 0.08, 0.02], [8900, 0.06, 0.015]], al, 0.2), contact(sr, 0.00006));
  }
  return bords(s, sr, 0.08);
};

export const guichet: Recette = (sr, al) => {
  const s = vide(sr, 1.9);
  // la tirette glisse sur sa platine
  const glisse = bruit(Math.round(sr * 0.42), al);
  filtre(glisse, sr, 'bande', (t) => 1300 + 900 * t, 1.4);
  const m = marche(glisse.length, sr, al, 0.011);
  for (let i = 0; i < glisse.length; i++) glisse[i] = glisse[i]! * Math.max(0.05, 0.6 + m[i]!);
  enveloppe(glisse, sr, (t) => Math.sin(Math.PI * Math.min(1, t / 0.42)));
  ajoute(s, glisse, sr, 0, 0.45);
  ajoute(s, grince(sr, al, 0.4, () => 130, [[1010, 0.4, 0.03], [2210, 0.25, 0.02]]), sr, 0.02, 0.1);
  resonne(s, sr, 0.43, varie([[236, 0.9, 0.1], [611, 0.5, 0.12], [1480, 0.3, 0.1]], al, 0.02), contact(sr, 0.0009));
  // les tambours tournent
  let t = 0.62;
  const n = 4 + al.entier(4);
  for (let i = 0; i < n; i++) {
    resonne(s, sr, t, varie([[1760, 0.3, 0.05], [3150, 0.2, 0.035], [520, 0.25, 0.05]], al, 0.03), contact(sr, 0.0002));
    ajoute(s, grain(sr, al, 0.006, 3800, 1), sr, t, 0.2);
    t += al.entre(0.07, 0.1);
  }
  resonne(s, sr, t + 0.12, varie(CLOCHE.map(([r, a, d]) => [r * 2350, a * 0.2, d * 0.3] as const), al, 0.003), contact(sr, 0.00018));
  return bords(s, sr, 0.1);
};

export const porteFonte: Recette = (sr, al) => {
  const s = vide(sr, 2.6);
  const fonte: Mode[] = [[152, 0.8, 0.3], [301, 0.5, 0.25], [687, 0.35, 0.2], [1415, 0.25, 0.14]];
  resonne(s, sr, 0, varie(fonte, al, 0.02), contact(sr, 0.0008));
  resonne(s, sr, al.entre(0.13, 0.18), varie(fonte, al, 0.02), contact(sr, 0.0012), 0.7);
  const rythme = al.entre(34, 55);
  ajoute(s, grince(sr, al, 1.7, (t) => rythme * (1 + 1.3 * Math.sin((Math.PI * t) / 1.7)), [[388, 0.6, 0.09], [433, 0.4, 0.08], [947, 0.4, 0.06], [1622, 0.2, 0.05]], 0.22), sr, 0.34, 0.3);
  const souffle = bruit(Math.round(sr * 1.7), al);
  filtre(souffle, sr, 'bas', 260, 0.7);
  enveloppe(souffle, sr, (t) => Math.sin((Math.PI * t) / 1.7));
  ajoute(s, souffle, sr, 0.34, 0.25);
  resonne(s, sr, 2.08, varie([[71, 1, 0.3], [139, 0.6, 0.25], [352, 0.3, 0.15]], al, 0.03), contact(sr, 0.006), 0.7);
  return bords(s, sr, 0.12);
};

export const porteClaque: Recette = (sr, al) => {
  const s = vide(sr, 2.4);
  const air = bruit(Math.round(sr * 0.18), al);
  filtre(air, sr, 'bas', 500, 0.7);
  enveloppe(air, sr, (t) => Math.pow(t / 0.18, 2));
  ajoute(s, air, sr, 0, 0.3);
  resonne(s, sr, 0.18, varie([[54, 1, 1.4], [93, 0.9, 1.1], [157, 0.7, 0.85], [243, 0.5, 0.7], [391, 0.35, 0.55], [612, 0.24, 0.4], [938, 0.15, 0.3]], al, 0.012), contact(sr, 0.0042));
  resonne(s, sr, 0.18, varie(plaque(52, 330, 14, 0.4), al), contact(sr, 0.0004), 0.38);
  ajoute(s, grain(sr, al, 0.05, 1700, 0.5), sr, 0.18, 0.9);
  const loquet = 0.18 + al.entre(0.09, 0.14);
  resonne(s, sr, loquet, varie([[820, 0.3, 0.15], [1910, 0.22, 0.1], [3340, 0.12, 0.07]], al), contact(sr, 0.0002));
  resonne(s, sr, loquet + al.entre(0.05, 0.08), varie([[835, 0.15, 0.1], [1930, 0.1, 0.07]], al), contact(sr, 0.0002));
  return bords(s, sr, 0.3);
};

export const clocheTram: Recette = (sr, al) => {
  const s = vide(sr, 2.8);
  const note = 905 * al.autour(0.004);
  const modes = CLOCHE.map(([r, a, t]) => [r * note, a, t] as const);
  const coups: [number, number][] = [[0, 0.8], [al.entre(0.29, 0.36), 1]];
  for (const [t, g] of coups) {
    resonne(s, sr, t, varie(modes, al, 0.0012, 0.3), contact(sr, 0.00024 * al.autour(0.2)), g);
    ajoute(s, grain(sr, al, 0.007, 3600, 1), sr, t, 0.3 * g);
  }
  return bords(s, sr, 0.4);
};

export const chocTole: Recette = (sr, al, v) => {
  const s = vide(sr, 1.8);
  resonne(s, sr, 0, varie(plaque(1200 + v, 92 + 14 * v, 34, 1.2), al), contact(sr, 0.00035), 0.42);
  ajoute(s, grain(sr, al, 0.02, 2300, 0.6), sr, 0, 0.7);
  return bords(s, sr, 0.3);
};

export const chocTuyau: Recette = (sr, al, v) => {
  const s = vide(sr, 2.6);
  const f0 = 171 * (1 + v * 0.015);
  const modes: Mode[] = BARRE.flatMap((r, i) => [
    [f0 * r, [0.35, 0.6, 0.55, 0.42, 0.3][i]!, 2.2 / (1 + i * 0.45)] as const,
    [f0 * r * 1.0047, [0.22, 0.4, 0.35, 0.26, 0.18][i]!, 1.8 / (1 + i * 0.45)] as const,
  ]);
  modes.push([f0 * 2.02, 0.25, 0.7], [f0 * 4.05, 0.18, 0.45]);
  resonne(s, sr, 0, varie(modes, al, 0.0015), contact(sr, 0.00018 * al.autour(0.3)));
  ajoute(s, grain(sr, al, 0.012, 3400, 0.9), sr, 0, 0.6);
  return bords(s, sr, 0.4);
};

export const chocGrille: Recette = (sr, al, v) => {
  const s = vide(sr, 1.3);
  const m: Mode[] = [];
  for (let k = 0; k < 7; k++) BARRE.slice(0, 3).forEach((r, i) => m.push([(410 + 37 * k + 9 * v) * r, 0.22 / (1 + i), 0.55 / (1 + i * 0.5)]));
  resonne(s, sr, 0, varie(m, al, 0.004, 0.7), contact(sr, 0.0003));
  let t = 0;
  for (let i = 0; i < 5; i++) {
    t += al.entre(0.02, 0.05) * (1 - i * 0.12);
    resonne(s, sr, t, varie(m, al, 0.02, 0.9), contact(sr, 0.00015), 0.3 * Math.exp(-i * 0.4));
  }
  ajoute(s, grain(sr, al, 0.012, 3200, 0.8), sr, 0, 0.35);
  return bords(s, sr, 0.2);
};

// --- petits chocs, utilisés par les trains d'engrenages, treuils, chaînes et horloges ---

export const dent: Recette = (sr, al) => {
  const s = vide(sr, 0.09);
  resonne(s, sr, 0, varie([[870, 0.25, 0.05], [2340, 0.5, 0.045], [3720, 0.35, 0.03], [5940, 0.25, 0.018]], al, 0.035, 0.5), contact(sr, 0.00011 * al.autour(0.4)));
  ajoute(s, grain(sr, al, 0.004, 4800, 1.2), sr, 0, 0.3);
  return bords(s, sr, 0.01);
};

export const cliquet: Recette = (sr, al) => {
  const s = vide(sr, 0.18);
  resonne(s, sr, 0, varie([[462, 0.6, 0.09], [1275, 0.45, 0.075], [2910, 0.3, 0.05], [4600, 0.15, 0.03]], al, 0.025), contact(sr, 0.00025));
  resonne(s, sr, al.entre(0.012, 0.024), varie([[1310, 0.25, 0.04], [2980, 0.2, 0.03]], al, 0.05), contact(sr, 0.0001));
  ajoute(s, grain(sr, al, 0.008, 2600, 1), sr, 0, 0.35);
  return bords(s, sr, 0.02);
};

export const maillon: Recette = (sr, al) => {
  const s = vide(sr, 0.16);
  let t = 0;
  for (let i = 0; i < 1 + al.entier(3); i++) {
    resonne(s, sr, t, varie([[1730, 0.4, 0.07], [3380, 0.35, 0.05], [5270, 0.2, 0.035]], al, 0.18, 0.6), contact(sr, 0.0001), al.entre(0.4, 1));
    t += al.entre(0.008, 0.03);
  }
  return bords(s, sr, 0.02);
};

/** Un battement d'échappement : dégagement, impulsion, chute sur le repos. */
export function battement(tac: boolean): Recette {
  return (sr, al) => {
    const s = vide(sr, 0.14);
    const k = tac ? 0.84 : 1;
    const platine: Mode[] = [[2140 * k, 0.35, 0.03], [3960 * k, 0.5, 0.022], [5710 * k, 0.3, 0.014], [610 * k, 0.2, 0.045]];
    const f = contact(sr, 0.0001);
    resonne(s, sr, 0, varie(platine, al, 0.008), f, 0.25);
    resonne(s, sr, 0.0065 * al.autour(0.12), varie(platine, al, 0.008), f, 0.5);
    resonne(s, sr, 0.0155 * al.autour(0.08), varie(platine, al, 0.008), contact(sr, 0.00018), 1);
    resonne(s, sr, 0.0155, [[1180 * k, 0.12, 0.09]], contact(sr, 0.0003));
    ajoute(s, grain(sr, al, 0.005, 6200 * k, 1.5), sr, 0.0155, 0.25);
    return bords(s, sr, 0.02);
  };
}

/** Jeu dans un palier de bielle : un coup mat et le claquement de la clavette. */
export const coupBielle: Recette = (sr, al) => {
  const s = vide(sr, 0.5);
  resonne(s, sr, 0, varie([[118, 0.9, 0.16], [277, 0.7, 0.14], [634, 0.45, 0.13], [1390, 0.25, 0.09]], al, 0.02), contact(sr, 0.0016));
  resonne(s, sr, al.entre(0.016, 0.03), varie([[902, 0.3, 0.07], [2410, 0.2, 0.05]], al, 0.04), contact(sr, 0.0003));
  ajoute(s, grain(sr, al, 0.014, 1100, 0.8), sr, 0, 0.3);
  return bords(s, sr, 0.08);
};

export const bloc: Recette = (sr, al) => {
  // un morceau de charbon : mat, sec, sans résonance longue
  const s = vide(sr, 0.09);
  resonne(s, sr, 0, varie([[al.entre(700, 1900), 0.5, 0.016], [al.entre(2100, 3900), 0.35, 0.01]], al), contact(sr, 0.0002));
  ajoute(s, grain(sr, al, 0.01, al.entre(1200, 4000), 1.2), sr, 0, 0.6);
  return bords(s, sr, 0.01);
};

export const pelletage: Recette = (sr, al) => {
  const s = vide(sr, 1.9);
  const morceau = [0, 1, 2, 3, 4, 5].map((v) => bloc(sr, al, v));
  // la pelle entre dans le tas
  const racle = bruit(Math.round(sr * 0.55), al);
  filtre(racle, sr, 'bande', (t) => 1700 + 1800 * t, 0.9);
  const m = marche(racle.length, sr, al, 0.009);
  for (let i = 0; i < racle.length; i++) racle[i] = racle[i]! * Math.max(0.1, 0.55 + m[i]!);
  enveloppe(racle, sr, (t) => Math.min(1, t / 0.08) * Math.min(1, (0.55 - t) / 0.2));
  ajoute(s, racle, sr, 0, 0.55);
  for (let i = 0; i < 34; i++) ajoute(s, morceau[al.entier(6)]!, sr, al.entre(0.02, 0.5), al.entre(0.1, 0.5));
  resonne(s, sr, 0.04, varie([[506, 0.25, 0.22], [1145, 0.2, 0.18], [2230, 0.12, 0.12]], al), contact(sr, 0.0006));
  // la jetée dans le foyer
  const t1 = 0.82 * al.autour(0.06);
  for (let i = 0; i < 60; i++) {
    const x = Math.pow(al.suivant(), 1.8);
    ajoute(s, morceau[al.entier(6)]!, sr, t1 + x * 0.6, al.entre(0.2, 0.9) * (1 - x * 0.6));
  }
  resonne(s, sr, t1 - 0.03, varie([[512, 0.5, 0.35], [1152, 0.4, 0.28], [2246, 0.22, 0.18]], al), contact(sr, 0.0004));
  resonne(s, sr, t1, [[94, 0.6, 0.18]], contact(sr, 0.008));
  return bords(s, sr, 0.15);
};


/** Métal qui refroidit : la fonte tique quand la vapeur manque. */
export const contraction: Recette = (sr, al) => {
  const s = vide(sr, 0.5);
  resonne(s, sr, 0, varie([[al.entre(1300, 2600), 0.4, al.entre(0.08, 0.25)], [al.entre(3200, 5600), 0.25, 0.07]], al, 0.02), contact(sr, 0.00008));
  ajoute(s, grain(sr, al, 0.003, 5200, 1), sr, 0, 0.2);
  return bords(s, sr, 0.05);
};
