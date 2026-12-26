// Matières continues calculées une fois, repliées sans couture ; les nœuds les font ensuite varier.
import { Alea, ajoute, boucleSansCouture, bruit, bruitBrun, contact, crete, filtre, gain, marche, resonne, sansContinu, vide } from './dsp';
import type { Signal } from './dsp';
import { arc, vapeur } from './souffles';
import { dent } from './percussions';

export type NomMatiere = 'vapeur' | 'fuite' | 'foyer' | 'dynamo' | 'vent' | 'grondement' | 'frottement' | 'dents' | 'arc';

const cale = (s: Signal, c = 0.7): Signal => gain(s, c / Math.max(1e-6, crete(s)));

export const MATIERES: Record<NomMatiere, (sr: number, al: Alea) => Signal> = {
  vapeur(sr, al) {
    return cale(boucleSansCouture(vapeur(sr, al, 6.9, 2500), sr, 0.6));
  },

  fuite(sr, al) {
    const s = bruit(Math.round(sr * 5.9), al);
    const m = marche(s.length, sr, al, 0.014);
    const lent = marche(s.length, sr, al, 0.3);
    for (let i = 0; i < s.length; i++) s[i] = s[i]! * Math.max(0.1, 1 + 0.4 * m[i]! + 0.3 * lent[i]!);
    filtre(s, sr, 'haut', 2600, 0.7);
    // le sifflement d'une lèvre de joint, qui cherche sa note
    const sif = s.slice();
    const f = marche(s.length, sr, al, 0.45);
    filtre(sif, sr, 'bande', (t) => 4700 + 380 * f[Math.min(f.length - 1, Math.round(t * sr))]!, 22);
    ajoute(s, sif, sr, 0, 3);
    return cale(boucleSansCouture(s, sr, 0.5));
  },

  foyer(sr, al) {
    const s = bruitBrun(Math.round(sr * 8.3), al);
    filtre(s, sr, 'bas', 420, 0.7);
    sansContinu(s, sr, 35);
    const m = marche(s.length, sr, al, 0.085);
    const n = marche(s.length, sr, al, 0.6);
    for (let i = 0; i < s.length; i++) s[i] = s[i]! * Math.max(0.15, 1 + 0.55 * m[i]! + 0.25 * n[i]!);
    cale(s, 0.6);
    // le tirage : l'air aspiré sous la grille
    const tirage = bruit(s.length, al);
    const d = marche(s.length, sr, al, 0.22);
    filtre(tirage, sr, 'bande', (t) => 760 + 260 * d[Math.min(d.length - 1, Math.round(t * sr))]!, 1.3);
    ajoute(s, tirage, sr, 0, 0.11);
    return cale(boucleSansCouture(s, sr, 0.8));
  },

  dynamo(sr, al) {
    const duree = 5.6;
    const s = vide(sr, duree);
    const n = s.length;
    // arbre à 23,4 tr/s : balourd, lames du collecteur, encoches. Chaque partiel respire à part.
    const rot = 23.4;
    const bloc = 64;
    for (const [h, a] of [[2, 0.4], [3, 0.2], [5, 0.12], [11, 0.1], [12.02, 0.14], [24.05, 0.08], [36, 0.09], [36.11, 0.06]] as const) {
      // l'amplitude et le régime ne sont recalculés que tous les 64 échantillons
      const m = marche(Math.ceil(n / bloc), sr / bloc, al, al.entre(0.09, 0.4));
      const j = marche(Math.ceil(n / bloc), sr / bloc, al, 0.05);
      let ph = al.entre(0, 6.28);
      let x = Math.sin(ph), y = Math.cos(ph);
      for (let k = 0; k < m.length; k++) {
        const w = (2 * Math.PI * rot * h * (1 + 0.005 * j[k]!)) / sr;
        const c = Math.cos(w), d = Math.sin(w);
        const g = a * Math.max(0, 0.65 + 0.6 * m[k]!);
        const fin = Math.min(n, (k + 1) * bloc);
        for (let i = k * bloc; i < fin; i++) {
          s[i] = s[i]! + x * g;
          const t = x * c + y * d;
          y = y * c - x * d;
          x = t;
        }
        ph += w * bloc;
      }
    }
    // les balais crépitent à chaque lame
    let t = 0;
    while (t < duree) {
      const i = Math.round(t * sr);
      const a = Math.pow(al.suivant(), 3) * 1.7;
      for (let k = 0; k < 40 && i + k < n; k++) s[i + k] = s[i + k]! + a * (al.suivant() - 0.5) * Math.exp(-k / 11);
      t += (1 / (rot * 36)) * al.entre(0.5, 2.2);
    }
    const air = bruit(n, al);
    filtre(air, sr, 'bande', 720, 0.6);
    const b = marche(n, sr, al, 1 / rot);
    for (let i = 0; i < n; i++) air[i] = air[i]! * (0.75 + 0.45 * b[i]!);
    ajoute(s, air, sr, 0, 1.0);
    // le bâti de fonte répond
    const bati = s.slice();
    filtre(bati, sr, 'bande', 187, 7);
    ajoute(s, bati, sr, 0, 0.7);
    return cale(boucleSansCouture(s, sr, 0.4));
  },

  vent(sr, al) {
    // bruit rose approché
    const s = bruit(Math.round(sr * 9.7), al);
    let a = 0, b = 0, c = 0;
    for (let i = 0; i < s.length; i++) {
      const w = s[i]!;
      a = 0.99765 * a + w * 0.099046;
      b = 0.963 * b + w * 0.2965164;
      c = 0.57 * c + w * 1.0526913;
      s[i] = a + b + c + w * 0.1848;
    }
    sansContinu(s, sr, 45);
    return cale(boucleSansCouture(s, sr, 1.2));
  },

  grondement(sr, al) {
    const s = bruitBrun(Math.round(sr * 11.3), al);
    filtre(s, sr, 'bas', 130, 0.8);
    sansContinu(s, sr, 26);
    const m = marche(s.length, sr, al, 0.7);
    for (let i = 0; i < s.length; i++) s[i] = s[i]! * (1 + 0.4 * m[i]!);
    cale(s, 0.5);
    // pompes et pilons de la Chaudière-mère, à travers la roche
    let t = 0.3;
    while (t < 10.6) {
      const g = al.entre(0.04, 0.16);
      resonne(s, sr, t, [[al.entre(34, 44), 1, 0.8], [al.entre(55, 70), 0.6, 0.6], [al.entre(105, 150), 0.25, 0.35]], contact(sr, al.entre(0.012, 0.03)), g);
      t += al.entre(0.45, 1.6);
    }
    // la masse des conduites : un souffle moyen très sourd
    const c = bruit(s.length, al);
    filtre(c, sr, 'bande', 240, 0.7);
    ajoute(s, c, sr, 0, 0.09);
    return cale(boucleSansCouture(s, sr, 1.5));
  },

  frottement(sr, al) {
    const s = bruit(Math.round(sr * 4.7), al);
    const m = marche(s.length, sr, al, 0.006);
    const n = marche(s.length, sr, al, 0.11);
    for (let i = 0; i < s.length; i++) s[i] = s[i]! * Math.max(0, 0.6 + 0.6 * m[i]! + 0.35 * n[i]!);
    filtre(s, sr, 'bande', 1500, 0.8);
    filtre(s, sr, 'pic', 640, 6, 9);
    filtre(s, sr, 'pic', 2750, 8, 7);
    return cale(boucleSansCouture(s, sr, 0.4));
  },

  dents(sr, al) {
    // train de dents à 80 par seconde ; une roue de 23 dents, excentrée, avec une dent usée
    const s = vide(sr, 4.6);
    const coups = [0, 1, 2, 3, 4].map((v) => dent(sr, al, v));
    let t = 0;
    for (let k = 0; t < 4.55; k++) {
      const x = (k % 23) / 23;
      let g = 0.62 + 0.28 * Math.sin(2 * Math.PI * x) + al.entre(-0.14, 0.14);
      if (k % 23 === 7) g *= 1.7;
      ajoute(s, coups[al.entier(5)]!, sr, t, g);
      t += (1 / 80) * (1 + 0.07 * Math.sin(2 * Math.PI * x + 1) + al.entre(-0.05, 0.05));
    }
    return cale(boucleSansCouture(s, sr, 0.3));
  },

  arc(sr, al) {
    return cale(boucleSansCouture(arc(sr, al, 5.3), sr, 0.3));
  },
};
