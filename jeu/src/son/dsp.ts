// Outils de calcul sonore : hasard, modes amortis, filtres, enveloppes. Aucun nœud Web Audio ici.

/** Hasard reproductible (mulberry32). */
export class Alea {
  private etat: number;
  constructor(graine: number) { this.etat = graine >>> 0; }
  suivant(): number {
    let t = (this.etat = (this.etat + 0x6d2b79f5) >>> 0);
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  }
  /** Valeur entre a et b. */
  entre(a: number, b: number): number { return a + (b - a) * this.suivant(); }
  /** Facteur 1 ± p, pour les micro-variations. */
  autour(p: number): number { return 1 + p * (2 * this.suivant() - 1); }
  entier(n: number): number { return Math.floor(this.suivant() * n); }
}

export function graineDe(texte: string): number {
  let h = 2166136261;
  for (let i = 0; i < texte.length; i++) h = Math.imul(h ^ texte.charCodeAt(i), 16777619);
  return h >>> 0;
}

export type Signal = Float32Array;

export function vide(sr: number, duree: number): Signal {
  return new Float32Array(Math.max(1, Math.round(sr * duree)));
}

export function bruit(n: number, alea: Alea): Signal {
  const s = new Float32Array(n);
  for (let i = 0; i < n; i++) s[i] = alea.suivant() * 2 - 1;
  return s;
}

/** Bruit brun (grave), centré. */
export function bruitBrun(n: number, alea: Alea): Signal {
  const s = new Float32Array(n);
  let v = 0;
  for (let i = 0; i < n; i++) {
    v = v * 0.996 + (alea.suivant() * 2 - 1) * 0.09;
    s[i] = v;
  }
  return s;
}

/** Courbe aléatoire lisse entre -1 et 1, un nouveau point tous les `pas` secondes (irrégulier). */
export function marche(n: number, sr: number, alea: Alea, pas: number): Signal {
  const s = new Float32Array(n);
  let a = alea.entre(-1, 1);
  let i = 0;
  while (i < n) {
    const b = alea.entre(-1, 1);
    const long = Math.max(2, Math.round(pas * sr * alea.entre(0.5, 1.5)));
    for (let k = 0; k < long && i < n; k++, i++) {
      const x = k / long;
      s[i] = a + (b - a) * x * x * (3 - 2 * x);
    }
    a = b;
  }
  return s;
}

export function ajoute(dest: Signal, src: Signal, sr: number, debut = 0, gain = 1): void {
  const d = Math.round(debut * sr);
  const fin = Math.min(src.length, dest.length - d);
  for (let i = Math.max(0, -d); i < fin; i++) dest[d + i] = dest[d + i]! + src[i]! * gain;
}

export function gain(s: Signal, g: number): Signal {
  for (let i = 0; i < s.length; i++) s[i] = s[i]! * g;
  return s;
}

/** Multiplie par une enveloppe fonction du temps en secondes. */
export function enveloppe(s: Signal, sr: number, f: (t: number) => number): Signal {
  const bloc = 16;
  let a = f(0);
  for (let i = 0; i < s.length; i += bloc) {
    const b = f((i + bloc) / sr);
    const fin = Math.min(bloc, s.length - i);
    for (let k = 0; k < fin; k++) s[i + k] = s[i + k]! * (a + ((b - a) * k) / bloc);
    a = b;
  }
  return s;
}

/** Attaque puis chute exponentielle (t60 en secondes). */
export function percussif(attaque: number, t60: number): (t: number) => number {
  return (t) => (t < attaque ? t / attaque : Math.exp((-6.9 * (t - attaque)) / t60));
}

export type GenreFiltre = 'bas' | 'haut' | 'bande' | 'pic';

/** Biquad (formules RBJ). La fréquence peut suivre le temps. */
export function filtre(s: Signal, sr: number, genre: GenreFiltre, f: number | ((t: number) => number), q = 0.707, db = 0): Signal {
  let b0 = 1, b1 = 0, b2 = 0, a1 = 0, a2 = 0;
  const regle = (freq: number): void => {
    const w = (2 * Math.PI * Math.min(sr * 0.45, Math.max(10, freq))) / sr;
    const c = Math.cos(w);
    const al = Math.sin(w) / (2 * q);
    let a0 = 1 + al;
    if (genre === 'bas') { b0 = (1 - c) / 2; b1 = 1 - c; b2 = b0; a1 = -2 * c; a2 = 1 - al; }
    else if (genre === 'haut') { b0 = (1 + c) / 2; b1 = -(1 + c); b2 = b0; a1 = -2 * c; a2 = 1 - al; }
    else if (genre === 'bande') { b0 = al; b1 = 0; b2 = -al; a1 = -2 * c; a2 = 1 - al; }
    else {
      const A = Math.pow(10, db / 40);
      a0 = 1 + al / A;
      b0 = 1 + al * A; b1 = -2 * c; b2 = 1 - al * A; a1 = -2 * c; a2 = 1 - al / A;
    }
    b0 /= a0; b1 /= a0; b2 /= a0; a1 /= a0; a2 /= a0;
  };
  const mobile = typeof f === 'function';
  if (!mobile) regle(f);
  let x1 = 0, x2 = 0, y1 = 0, y2 = 0;
  for (let i = 0; i < s.length; i++) {
    if (mobile && (i & 63) === 0) regle(f(i / sr));
    const x = s[i]!;
    const y = b0 * x + b1 * x1 + b2 * x2 - a1 * y1 - a2 * y2;
    x2 = x1; x1 = x; y2 = y1; y1 = y;
    s[i] = y;
  }
  return s;
}

/** Un mode : fréquence (Hz), amplitude, durée de chute à -60 dB (s). */
export type Mode = readonly [number, number, number];

/** Force de contact d'un choc : demi-cosinus d'aire unité. Plus le contact est long, plus le son est sourd. */
export function contact(sr: number, duree: number): Signal {
  const n = Math.max(1, Math.round(sr * duree));
  const s = new Float32Array(n);
  let somme = 0;
  for (let i = 0; i < n; i++) { s[i] = 1 - Math.cos((2 * Math.PI * (i + 0.5)) / n); somme += s[i]!; }
  return gain(s, 1 / somme);
}

/** Fait sonner des résonateurs amortis excités par `force` à partir de `debut`. */
export function resonne(dest: Signal, sr: number, debut: number, modes: readonly Mode[], force: Signal, g = 1): void {
  const d = Math.max(0, Math.round(debut * sr));
  const L = force.length;
  for (const [f, a, t60] of modes) {
    if (f >= sr * 0.45 || f <= 0) continue;
    const w = (2 * Math.PI * f) / sr;
    const r = Math.exp(-6.9 / (t60 * sr));
    const c1 = 2 * r * Math.cos(w);
    const c2 = r * r;
    const k = a * g * Math.sin(w);
    const fin = Math.min(dest.length - d, L + Math.round(t60 * sr));
    let y1 = 0, y2 = 0;
    for (let i = 0; i < fin; i++) {
      const y = c1 * y1 - c2 * y2 + (i < L ? force[i]! * k : 0);
      y2 = y1; y1 = y;
      dest[d + i] = dest[d + i]! + y;
    }
  }
}

/** Décale légèrement fréquences, amplitudes et durées : deux frappes ne sont jamais identiques. */
export function varie(modes: readonly Mode[], alea: Alea, pf = 0.006, pa = 0.35, pt = 0.2): Mode[] {
  return modes.map(([f, a, t]) => [f * alea.autour(pf), a * alea.autour(pa), t * alea.autour(pt)] as const);
}

/** Rafale de bruit filtré : le grain du contact. */
export function grain(sr: number, alea: Alea, duree: number, f: number, q: number, attaque = 0.0008): Signal {
  const s = bruit(Math.round(sr * duree), alea);
  filtre(s, sr, 'bande', f, q);
  return enveloppe(s, sr, percussif(attaque, duree * 0.9));
}

export function crete(s: Signal): number {
  let m = 0;
  for (let i = 0; i < s.length; i++) { const v = Math.abs(s[i]!); if (v > m) m = v; }
  return m;
}

export function normalise(s: Signal, cible = 0.9): Signal {
  const m = crete(s);
  return m > 0 ? gain(s, cible / m) : s;
}

/** Fondu à l'entrée (très court) et à la sortie, pour éviter les clics. */
export function bords(s: Signal, sr: number, sortie = 0.02, entree = 0.0005): Signal {
  const ne = Math.min(s.length, Math.round(sr * entree));
  for (let i = 0; i < ne; i++) s[i] = s[i]! * (i / ne);
  const ns = Math.min(s.length, Math.round(sr * sortie));
  for (let i = 0; i < ns; i++) s[s.length - 1 - i] = s[s.length - 1 - i]! * (i / ns);
  return s;
}

/** Replie la fin sur le début (fondu à puissance constante) : boucle sans couture. */
export function boucleSansCouture(s: Signal, sr: number, fondu = 0.5): Signal {
  const nf = Math.round(sr * fondu);
  const n = s.length - nf;
  const out = s.slice(0, n);
  for (let i = 0; i < nf; i++) {
    const x = (i / nf) * (Math.PI / 2);
    out[i] = s[i]! * Math.sin(x) + s[n + i]! * Math.cos(x);
  }
  return out;
}

/** Retire la composante continue et les infrasons. */
export function sansContinu(s: Signal, sr: number, f = 18): Signal {
  return filtre(s, sr, 'haut', f, 0.707);
}

/** Saturation douce, pour grossir un son sans l'écrêter. */
export function sature(s: Signal, k: number): Signal {
  const d = Math.tanh(k);
  for (let i = 0; i < s.length; i++) s[i] = Math.tanh(s[i]! * k) / d;
  return s;
}
