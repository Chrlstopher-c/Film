// Vapeur, air, huile, électricité, sirènes : bruit turbulent filtré et colonnes d'air.
import { Alea, ajoute, bords, bruit, contact, crete, enveloppe, filtre, gain, grain, marche, percussif, resonne, sature, varie, vide } from './dsp';
import type { Signal } from './dsp';
import { grince } from './percussions';
import type { Recette } from './percussions';

/** Vapeur : bruit secoué par deux turbulences (rapide et lente), jamais un souffle lisse. */
export function vapeur(sr: number, al: Alea, duree: number, centre: number | ((t: number) => number), clair = 1): Signal {
  const s = bruit(Math.round(sr * duree), al);
  const vite = marche(s.length, sr, al, 0.009);
  const lent = marche(s.length, sr, al, 0.075);
  for (let i = 0; i < s.length; i++) s[i] = s[i]! * Math.max(0.05, 1 + 0.55 * vite[i]! + 0.3 * lent[i]!);
  const haut = typeof centre === 'function' ? (t: number) => centre(t) * 0.33 : centre * 0.33;
  filtre(s, sr, 'haut', haut, 0.7);
  filtre(s, sr, 'pic', centre, 1.1, 7);
  const deux = typeof centre === 'function' ? (t: number) => centre(t) * 2.3 : centre * 2.3;
  filtre(s, sr, 'pic', deux, 2.2, 5 * clair);
  filtre(s, sr, 'bas', Math.min(sr * 0.42, 9500 * clair), 0.6);
  return s;
}

export const jetVapeur: Recette = (sr, al) => {
  const d = al.entre(1.0, 1.4);
  const s = vapeur(sr, al, d, (t) => 2900 * (1 - 0.25 * t), 1);
  enveloppe(s, sr, (t) => Math.min(1, t / 0.014) * (t < d * 0.45 ? 1 : Math.pow(Math.max(0, (d - t) / (d * 0.55)), 1.8)));
  ajoute(s, grain(sr, al, 0.03, 800, 0.7), sr, 0, 0.8);
  resonne(s, sr, 0, [[143, 0.25, 0.09], [391, 0.18, 0.07]], contact(sr, 0.002));
  return bords(s, sr, 0.05, 0.002);
};

export const soupape: Recette = (sr, al) => {
  const s = vide(sr, 2.7);
  // le clapet se soulève
  resonne(s, sr, 0, varie([[186, 0.8, 0.12], [540, 0.5, 0.14], [1340, 0.35, 0.18], [2790, 0.22, 0.14]], al), contact(sr, 0.0005));
  // il broute sur son siège avant de s'ouvrir franchement
  const jet = vapeur(sr, al, 2.2, (t) => 3300 - 800 * t);
  const derive = marche(jet.length, sr, al, 0.11);
  let ph = 0;
  for (let i = 0; i < jet.length; i++) {
    const t = i / sr;
    ph += (17 + 16 * Math.min(1, t / 0.9) + 4 * derive[i]!) / sr;
    const broute = Math.max(0, 1 - t / 1.1);
    jet[i] = jet[i]! * (1 - broute * 0.85 * (0.5 + 0.5 * Math.cos(2 * Math.PI * ph)));
  }
  enveloppe(jet, sr, (t) => Math.min(1, t / 0.03) * (t < 1.5 ? 1 : Math.max(0, (2.2 - t) / 0.7)));
  ajoute(s, jet, sr, 0.03, 0.55);
  let t = 0.05;
  for (let i = 0; i < 18; i++) {
    resonne(s, sr, t, varie([[1340, 0.2, 0.05], [2790, 0.14, 0.04]], al, 0.02), contact(sr, 0.0002), 1 - i / 20);
    t += al.entre(0.035, 0.065) * (1 - i * 0.022);
  }
  const fin = 2.28;
  resonne(s, sr, fin, varie([[196, 0.5, 0.12], [560, 0.3, 0.1], [1380, 0.2, 0.1]], al), contact(sr, 0.0004));
  return bords(s, sr, 0.12);
};

export const purge: Recette = (sr, al) => {
  const s = vide(sr, 3.1);
  resonne(s, sr, 0, varie([[97, 1, 0.22], [181, 0.6, 0.16], [433, 0.35, 0.12]], al, 0.02), contact(sr, 0.003));
  const jet = vapeur(sr, al, 2.6, (t) => 2600 * Math.exp(-t * 0.45), 1);
  enveloppe(jet, sr, (t) => Math.min(1, t / 0.008) * Math.pow(Math.max(0, 1 - t / 2.6), 1.4));
  ajoute(s, jet, sr, 0.01, 0.85);
  // l'eau condensée crache avec la vapeur
  let t = 0.02;
  while (t < 1.5) {
    ajoute(s, grain(sr, al, al.entre(0.004, 0.022), al.entre(400, 3000), 1.4), sr, t, al.entre(0.15, 0.95) * (1 - t / 1.8));
    t += al.entre(0.006, 0.07) * (1 + t);
  }
  for (let i = 0; i < 5; i++) {
    const tg = al.entre(1.9, 2.95);
    resonne(s, sr, tg, [[al.entre(900, 2200), 0.12, 0.05]], contact(sr, 0.0003));
  }
  return bords(s, sr, 0.15);
};

/** Un coup d'échappement de locomotive : souffle dans la cheminée et claquement du tiroir. */
export const coupPiston: Recette = (sr, al) => {
  const s = vide(sr, 0.65);
  const chute = al.entre(0.26, 0.34);
  const jet = bruit(Math.round(sr * 0.5), al);
  const m = marche(jet.length, sr, al, 0.012);
  for (let i = 0; i < jet.length; i++) jet[i] = jet[i]! * Math.max(0.1, 1 + 0.6 * m[i]!);
  const sec = jet.slice();
  const c = 620 * al.autour(0.1);
  filtre(jet, sr, 'bande', (t) => c * (1.25 - 0.5 * Math.min(1, t * 3)), 0.9);
  filtre(sec, sr, 'haut', 2400, 0.6);
  ajoute(jet, sec, sr, 0, 0.16);
  enveloppe(jet, sr, percussif(0.011, chute));
  ajoute(s, jet, sr, 0.006, 1.5);
  // la cheminée résonne
  resonne(s, sr, 0.006, varie([[78, 0.75, 0.24], [157, 0.55, 0.19], [238, 0.3, 0.14]], al, 0.025), contact(sr, 0.009));
  resonne(s, sr, 0, varie([[430, 0.25, 0.08], [1180, 0.18, 0.07], [2650, 0.1, 0.05]], al, 0.02), contact(sr, 0.0004));
  return bords(s, sr, 0.1);
};

export const verin: Recette = (sr, al) => {
  const s = vide(sr, 1.75);
  const clapet = (t: number, g: number): void => {
    resonne(s, sr, t, varie([[388, 0.6, 0.07], [1170, 0.45, 0.06], [2940, 0.25, 0.04]], al, 0.02), contact(sr, 0.0003), g);
  };
  clapet(0, 0.9);
  // l'huile force dans l'orifice : sifflement qui se tend
  const huile = bruit(Math.round(sr * 1.25), al);
  const m = marche(huile.length, sr, al, 0.02);
  for (let i = 0; i < huile.length; i++) huile[i] = huile[i]! * Math.max(0.2, 1 + 0.4 * m[i]!);
  const tendu = huile.slice();
  filtre(huile, sr, 'bande', (t) => 1500 + 500 * t, 2.2);
  filtre(tendu, sr, 'bande', (t) => 520 + 230 * t + 25 * Math.sin(t * 61), 14);
  ajoute(huile, tendu, sr, 0, 2.2);
  enveloppe(huile, sr, (t) => Math.min(1, t / 0.09) * Math.min(1, (1.25 - t) / 0.05) * (0.6 + 0.4 * (t / 1.25)));
  ajoute(s, huile, sr, 0.04, 0.55);
  // la pompe à engrenages cogne derrière
  let t = 0.05;
  while (t < 1.26) {
    resonne(s, sr, t, varie([[96, 0.3, 0.05], [211, 0.2, 0.04]], al, 0.05), contact(sr, 0.002));
    t += al.entre(0.052, 0.062);
  }
  resonne(s, sr, 1.3, varie([[87, 1, 0.22], [203, 0.7, 0.18], [715, 0.35, 0.12], [1610, 0.2, 0.08]], al, 0.02), contact(sr, 0.0016));
  ajoute(s, grain(sr, al, 0.02, 900, 0.7), sr, 1.3, 0.5);
  clapet(al.entre(1.4, 1.5), 0.45);
  return bords(s, sr, 0.1);
};

export const volantVanne: Recette = (sr, al) => {
  const s = vide(sr, 2.7);
  // trois ou quatre reprises de la main, chaque fois un grincement différent
  let t = 0.02;
  const reprises = 3 + al.entier(2);
  for (let i = 0; i < reprises; i++) {
    const d = al.entre(0.3, 0.52);
    const base = al.entre(180, 330);
    const g = grince(sr, al, d, (x) => base * (0.75 + 0.55 * Math.sin((Math.PI * x) / d)), [[al.entre(820, 990), 0.5, 0.05], [1730, 0.4, 0.04], [2610, 0.25, 0.03], [373, 0.4, 0.07]], 0.12);
    gain(g, 0.3 / Math.max(0.01, crete(g)));
    ajoute(s, g, sr, t);
    for (let k = 0; k < 3; k++) resonne(s, sr, t + al.entre(0, d), varie([[1320, 0.2, 0.05], [3050, 0.14, 0.03]], al, 0.05), contact(sr, 0.00012));
    t += d + al.entre(0.06, 0.16);
    if (t > 2.0) break;
  }
  // l'eau et la vapeur s'ébranlent dans la conduite
  const flux = vapeur(sr, al, 1.8, 1100, 0.45);
  enveloppe(flux, sr, (x) => Math.pow(x / 1.8, 2) * Math.min(1, (1.8 - x) / 0.3));
  ajoute(s, flux, sr, 0.7, 0.09);
  resonne(s, sr, Math.min(t, 2.25), varie([[132, 0.9, 0.25], [287, 0.6, 0.2], [760, 0.3, 0.15]], al), contact(sr, 0.0018));
  return bords(s, sr, 0.1);
};

export const tubePneumatique: Recette = (sr, al) => {
  const s = vide(sr, 2.6);
  // clapet d'envoi
  resonne(s, sr, 0, varie([[268, 0.7, 0.08], [905, 0.45, 0.07], [2300, 0.2, 0.05]], al), contact(sr, 0.0005));
  const air = bruit(Math.round(sr * 2.0), al);
  const m = marche(air.length, sr, al, 0.03);
  for (let i = 0; i < air.length; i++) air[i] = air[i]! * Math.max(0.2, 1 + 0.45 * m[i]!);
  const tube = air.slice();
  filtre(air, sr, 'bande', (t) => 380 + 800 * Math.pow(t / 2, 1.5), 1.6);
  // résonance du tube de laiton
  filtre(tube, sr, 'bande', 412, 18);
  ajoute(air, tube, sr, 0, 2.6);
  enveloppe(air, sr, (t) => Math.min(1, t / 0.22) * Math.min(1, (2 - t) / 0.12));
  ajoute(s, air, sr, 0.05, 0.75);
  // la cartouche cogne dans les coudes, de plus en plus vite
  let t = 0.2;
  let pas = 0.27;
  while (t < 1.82) {
    resonne(s, sr, t, varie([[412, 0.45, 0.12], [1135, 0.35, 0.09], [2225, 0.2, 0.06]], al, 0.015), contact(sr, 0.0004), 0.35 + (t / 1.8) * 0.5);
    t += pas * al.autour(0.18);
    pas *= 0.84;
    pas = Math.max(0.07, pas);
  }
  resonne(s, sr, 2.03, varie([[104, 1, 0.16], [233, 0.6, 0.12], [690, 0.3, 0.08]], al), contact(sr, 0.004));
  resonne(s, sr, 2.14, varie([[905, 0.3, 0.09], [2300, 0.18, 0.05]], al), contact(sr, 0.0002));
  return bords(s, sr, 0.1);
};

/** Arc en courant continu : crachotements irréguliers, aucun ronflement de secteur. */
export function arc(sr: number, al: Alea, duree: number): Signal {
  const s = vide(sr, duree);
  let t = 0;
  let ouvert = true;
  let bascule = al.entre(0.05, 0.2);
  while (t < duree) {
    const i = Math.round(t * sr);
    const n = 1 + al.entier(30);
    const a = Math.pow(al.suivant(), 2) * (ouvert ? 1 : 0.08) * (al.suivant() < 0.5 ? -1 : 1);
    for (let k = 0; k < n && i + k < s.length; k++) s[i + k] = s[i + k]! + a * (al.suivant() * 1.6 - 0.8) * Math.exp(-k / 8);
    t += al.entre(0.00012, 0.0022) * (ouvert ? 1 : 4);
    if (t > bascule) { ouvert = !ouvert; bascule = t + (ouvert ? al.entre(0.03, 0.22) : al.entre(0.008, 0.07)); }
  }
  const fond = bruit(s.length, al);
  const m = marche(s.length, sr, al, 0.004);
  for (let i = 0; i < s.length; i++) fond[i] = fond[i]! * Math.pow(Math.max(0, m[i]!), 2);
  filtre(fond, sr, 'haut', 3500, 0.7);
  ajoute(s, fond, sr, 0, 0.35);
  filtre(s, sr, 'haut', 700, 0.7);
  filtre(s, sr, 'pic', 3100, 1.2, 8);
  return s;
}

export const arcElectrique: Recette = (sr, al) => {
  const d = al.entre(0.5, 0.95);
  const s = arc(sr, al, d);
  enveloppe(s, sr, (t) => Math.min(1, (d - t) / 0.06) * (1 - 0.4 * (t / d)));
  ajoute(s, grain(sr, al, 0.02, 2200, 0.5), sr, 0, 1.4);
  resonne(s, sr, 0, varie([[1630, 0.3, 0.08], [3870, 0.2, 0.05]], al, 0.03), contact(sr, 0.00012));
  return bords(sature(s, 1.6), sr, 0.03);
};

/** Sifflet d'équipe à vapeur : trois cloches de sifflet légèrement fausses, pression qui monte puis retombe. */
export const sireneEquipe: Recette = (sr, al) => {
  const duree = 4.6;
  const s = vide(sr, duree);
  const n = s.length;
  const pression = (t: number): number => Math.min(1, t / 0.55) * (t < 3.5 ? 1 : Math.max(0, 1 - (t - 3.5) / 1.05));
  const houle = marche(n, sr, al, 0.13);
  const trem = marche(n, sr, al, 0.035);
  for (const [f, g] of [[233, 1], [294.5, 0.8], [351, 0.65]] as const) {
    const fa = f * al.autour(0.004);
    let ph = al.entre(0, 1);
    const air = bruit(n, al);
    filtre(air, sr, 'bande', fa * 2.01, 8);
    for (let i = 0; i < n; i++) {
      const t = i / sr;
      const p = pression(t);
      // la note grimpe avec la pression et chevrote avec elle
      const freq = fa * (0.84 + 0.16 * Math.sqrt(p)) * (1 + 0.006 * houle[i]! + 0.0025 * trem[i]!);
      ph += freq / sr;
      const x = 2 * Math.PI * ph;
      // harmoniques par récurrence : un seul sinus et un seul cosinus par échantillon
      const h1 = Math.sin(x), c = 2 * Math.cos(x);
      const h2 = c * h1, h3 = c * h2 - h1, h4 = c * h3 - h2, h5 = c * h4 - h3;
      const corps = h1 + 0.42 * h2 + 0.3 * h3 + 0.12 * h4 + 0.07 * h5;
      s[i] = s[i]! + g * p * p * (corps * (1 + 0.09 * trem[i]!) + air[i]! * 3.5);
    }
  }
  const souffle = vapeur(sr, al, duree, 2400, 0.8);
  enveloppe(souffle, sr, (t) => pression(t));
  ajoute(s, souffle, sr, 0, 0.22);
  sature(gain(s, 1 / Math.max(0.01, crete(s))), 1.3);
  return bords(s, sr, 0.2, 0.004);
};

/** Cor de colosse : anche géante au fond d'un pavillon, deux tuyaux qui battent. */
export const corColosse: Recette = (sr, al) => {
  const duree = 6.2;
  const s = vide(sr, duree);
  const n = s.length;
  const env = (t: number): number => Math.pow(Math.min(1, t / 1.1), 1.6) * (t < 4.4 ? 1 : Math.max(0, 1 - (t - 4.4) / 1.6));
  const houle = marche(n, sr, al, 0.3);
  const grumeau = marche(n, sr, al, 0.018);
  for (const [f, g] of [[43.7, 1], [44.55, 0.8], [65.8, 0.3]] as const) {
    let ph = al.entre(0, 1);
    for (let i = 0; i < n; i++) {
      const t = i / sr;
      const freq = f * (0.93 + 0.07 * Math.min(1, t / 1.4)) * (1 - 0.06 * Math.max(0, t - 4.6) / 1.6) * (1 + 0.004 * houle[i]!);
      ph += freq / sr;
      ph -= Math.floor(ph);
      // impulsion d'anche : ouverture brève, riche en harmoniques
      const anche = ph < 0.32 ? Math.sin((Math.PI * ph) / 0.32) : -0.22;
      s[i] = s[i]! + g * anche * (1 + 0.16 * grumeau[i]!);
    }
  }
  const pavillon = s.slice();
  const metal = s.slice();
  filtre(pavillon, sr, 'bande', (t) => 150 + 130 * env(t), 2.4);
  filtre(metal, sr, 'bande', (t) => 380 + 260 * env(t), 4);
  filtre(s, sr, 'bas', 620, 0.7);
  ajoute(s, pavillon, sr, 0, 2.2);
  ajoute(s, metal, sr, 0, 1.3);
  const air = bruit(n, al);
  filtre(air, sr, 'bande', 520, 0.8);
  ajoute(s, air, sr, 0, 0.3);
  enveloppe(s, sr, env);
  sature(gain(s, 1 / Math.max(0.01, crete(s))), 1.8);
  return bords(s, sr, 0.3, 0.01);
};
