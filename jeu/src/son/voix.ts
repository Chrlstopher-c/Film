// Voix des Ouvrés : un texte français devient une prosodie jouée par un organe mécanique.
import { Alea, ajoute, bords, bruit, contact, crete, filtre, gain, graineDe, grain, marche, resonne, varie } from './dsp';
import type { Mode, Signal } from './dsp';
import { grince } from './percussions';

export type Organe = 'anche' | 'soufflet' | 'sifflet' | 'volets' | 'cloche' | 'chaine' | 'vapeur' | 'disque';

export interface Timbre {
  organe: Organe;
  /** Note de base en Hz. */
  hauteur: number;
  /** Syllabes par seconde. */
  debit: number;
  /** 0 lisse, 1 très encrassé. */
  rugosite: number;
  /** Ampleur de la mélodie (1 = normale). */
  etendue: number;
  /** Échelle des formants : petit corps > 1, gros corps < 1. */
  taille: number;
  /** Niveau de sortie et distance de référence en mètres. */
  niveau: number;
  portee: number;
}

export const VOIX = {
  postier: { organe: 'anche', hauteur: 152, debit: 3.3, rugosite: 0.45, etendue: 0.8, taille: 0.92, niveau: 0.62, portee: 4 },
  huissier: { organe: 'anche', hauteur: 84, debit: 2.7, rugosite: 0.6, etendue: 0.55, taille: 0.74, niveau: 0.65, portee: 5 },
  actionnaire: { organe: 'anche', hauteur: 285, debit: 2.5, rugosite: 0.05, etendue: 0.65, taille: 1.3, niveau: 0.3, portee: 2 },
  jarre: { organe: 'soufflet', hauteur: 112, debit: 3.0, rugosite: 0.35, etendue: 0.9, taille: 0.85, niveau: 0.55, portee: 3 },
  colosse: { organe: 'soufflet', hauteur: 52, debit: 1.8, rugosite: 0.7, etendue: 0.5, taille: 0.5, niveau: 0.9, portee: 25 },
  porte: { organe: 'volets', hauteur: 226, debit: 4.6, rugosite: 0.35, etendue: 1.2, taille: 1.1, niveau: 0.55, portee: 4 },
  crieur: { organe: 'disque', hauteur: 196, debit: 4.1, rugosite: 0.2, etendue: 1.25, taille: 1.0, niveau: 0.72, portee: 12 },
  coursier: { organe: 'disque', hauteur: 355, debit: 6.3, rugosite: 0.45, etendue: 1.1, taille: 1.35, niveau: 0.55, portee: 5 },
  enfant: { organe: 'cloche', hauteur: 640, debit: 4.9, rugosite: 0.05, etendue: 1.4, taille: 1.45, niveau: 0.4, portee: 3 },
  veilleur: { organe: 'sifflet', hauteur: 530, debit: 3.4, rugosite: 0.5, etendue: 1.15, taille: 1.0, niveau: 0.42, portee: 6 },
  chauffeur: { organe: 'vapeur', hauteur: 116, debit: 4.0, rugosite: 0.6, etendue: 0.85, taille: 0.82, niveau: 0.62, portee: 4 },
  bras: { organe: 'chaine', hauteur: 290, debit: 5.2, rugosite: 0.5, etendue: 0.9, taille: 1.0, niveau: 0.6, portee: 5 },
} as const satisfies Record<string, Timbre>;

export type NomVoix = keyof typeof VOIX;

/** Un nom inconnu venu des données ne doit pas faire tomber le jeu : il parle comme un postier. */
export const timbreDe = (v: NomVoix | Timbre): Timbre => (typeof v === 'string' ? VOIX[v] ?? VOIX.postier : v);
export type Ton = 'neutre' | 'question' | 'ordre' | 'hesitation';

export interface Syllabe {
  debut: number;
  duree: number;
  texte: string;
  /** 0 volets fermés, 1 grands ouverts : pour animer le diaphragme. */
  ouverture: number;
}

type Consonne = 'choc' | 'souffle' | 'nasale' | 'liquide' | 'aucune';
type Voyelle = 'a' | 'e' | 'ai' | 'i' | 'o' | 'u' | 'ou' | 'eu' | 'an' | 'on' | 'in' | 'neutre';

const FORMANTS: Record<Voyelle, [number, number, number]> = {
  a: [760, 1220, 1], ai: [560, 1800, 0.75], e: [420, 2000, 0.55], i: [290, 2350, 0.3], o: [460, 860, 0.7], u: [310, 1750, 0.35],
  ou: [320, 740, 0.3], eu: [430, 1420, 0.55], an: [660, 980, 0.9], on: [450, 720, 0.6], in: [640, 1620, 0.7], neutre: [500, 1450, 0.5],
};

const UNITES = ['zéro', 'un', 'deux', 'trois', 'quatre', 'cinq', 'six', 'sept', 'huit', 'neuf', 'dix', 'onze', 'douze', 'treize', 'quatorze', 'quinze', 'seize', 'dix sept', 'dix huit', 'dix neuf'];
const DIZAINES = ['', '', 'vingt', 'trente', 'quarante', 'cinquante', 'soixante', 'soixante', 'quatre vingt', 'quatre vingt'];

/** Nombre entier en toutes lettres (jusqu'à 999 999 999). */
export function enLettres(n: number): string {
  if (n < 20) return UNITES[n]!;
  if (n < 100) {
    const d = Math.floor(n / 10);
    let u = n % 10;
    if (d === 7 || d === 9) u += 10;
    return DIZAINES[d] + (u ? (u === 1 && d < 7 ? ' et ' : u === 11 && d === 7 ? ' et ' : ' ') + UNITES[u] : '');
  }
  if (n < 1000) {
    const c = Math.floor(n / 100);
    return (c > 1 ? UNITES[c] + ' ' : '') + 'cent' + (n % 100 ? ' ' + enLettres(n % 100) : '');
  }
  if (n < 1e6) {
    const m = Math.floor(n / 1000);
    return (m > 1 ? enLettres(m) + ' ' : '') + 'mille' + (n % 1000 ? ' ' + enLettres(n % 1000) : '');
  }
  if (n < 1e9) {
    const m = Math.floor(n / 1e6);
    return enLettres(m) + (m > 1 ? ' millions' : ' million') + (n % 1e6 ? ' ' + enLettres(n % 1e6) : '');
  }
  return String(n).split('').map((c) => UNITES[Number(c)]).join(' ');
}

const VOY = 'aàâäeéèêëiîïoôöuùûüyœæ';
const NOYAUX: [string, Voyelle, boolean][] = [
  ['eau', 'o', false], ['aî', 'ai', false], ['ain', 'in', true], ['aim', 'in', true], ['ein', 'in', true], ['oin', 'in', true], ['ien', 'in', true], ['œu', 'eu', false],
  ['eu', 'eu', false], ['eû', 'eu', false], ['au', 'o', false], ['ou', 'ou', false], ['où', 'ou', false], ['oû', 'ou', false], ['oi', 'a', false], ['ai', 'ai', false], ['ei', 'ai', false],
  ['an', 'an', true], ['am', 'an', true], ['en', 'an', true], ['em', 'an', true], ['on', 'on', true], ['om', 'on', true], ['in', 'in', true], ['im', 'in', true], ['yn', 'in', true], ['un', 'in', true], ['um', 'in', true],
];
const SIMPLES: Record<string, Voyelle> = { a: 'a', à: 'a', â: 'a', ä: 'a', e: 'neutre', é: 'e', è: 'ai', ê: 'ai', ë: 'ai', i: 'i', î: 'i', ï: 'i', y: 'i', o: 'o', ô: 'o', ö: 'o', u: 'u', ù: 'u', û: 'u', ü: 'u', œ: 'eu', æ: 'e' };
const PLEINS_EN_ENT = new Set(['vent', 'cent', 'dent', 'argent', 'accident', 'absent', 'content', 'moment', 'comment', 'parent', 'urgent', 'agent', 'souvent', 'pourtant', 'lent', 'talent', 'serpent', 'présent']);

const SYMBOLES: Record<string, string> = {
  th: 'thermes', TH: 'thermes', Th: 'thermes', kg: 'kilos', g: 'grammes', t: 'tonnes', km: 'kilomètres', m: 'mètres', 'm³': 'mètres cubes', cm: 'centimètres', mm: 'millimètres',
  L: 'litres', mL: 'millilitres', s: 'secondes', min: 'minutes', W: 'watts', kW: 'kilowatts', MW: 'mégawatts', Wh: 'wattheures', kWh: 'kilowattheures', V: 'volts', A: 'ampères', Ah: 'ampères heures',
};
const SYMBOLE = new RegExp(`(\\d)\\s*(${Object.keys(SYMBOLES).sort((a, b) => b.length - a.length).join('|')})(?![\\p{L}³])`, 'gu');

/** « 05 » se lit « zéro cinq », comme le matricule « 0417 ». */
const lireEntier = (n: string): string => {
  const zeros = n.length - n.replace(/^0+(?=\d)/, '').length;
  return 'zéro '.repeat(zeros) + enLettres(Number(n));
};

const ordinal = (n: number): string => enLettres(n).replace(/cinq$/, 'cinqu').replace(/neuf$/, 'neuv').replace(/e$/, '') + 'ième';

/** Prix, heures, matricules, unités : tout ce qui s'écrit en chiffres sur une plaque se dit en mots. */
export function lireChiffres(texte: string): string {
  // sur une plaque toute en capitales, « A » veut dire « à », pas « ampères »
  const capitales = !/\p{Ll}/u.test(texte);
  return texte
    .replace(/[\u00a0\u202f]/g, ' ')
    .replace(/(\d) (?=\d{3}(?!\d))/g, '$1')
    .replace(/[nN]°\s*/g, ' numéro ')
    .replace(/°\s*[cC]?/g, ' degrés ')
    .replace(/%/g, ' pour cent ')
    .replace(/\+/g, ' plus ')
    .replace(/(^|[\s(:])[−-](?=\d)/g, '$1 moins ')
    .replace(/(\d+)\s*[hH](?!\p{L})(?:\s*(\d{1,2})(?!\d))?/gu, (_, h: string, m?: string) =>
      ` ${Number(h) === 1 ? 'une heure' : `${lireEntier(h)} heures`} ${m && Number(m) ? enLettres(Number(m)) : ''} `)
    .replace(/(?<!\d)1\s*(?:er)(?!\p{L})/gu, ' premier ')
    .replace(/(?<!\d)1\s*(?:re|ère)(?!\p{L})/gu, ' première ')
    .replace(/(\d+)(?:e|ème)(?!\p{L})/gu, (_, n: string) => ` ${ordinal(Number(n))} `)
    .replace(SYMBOLE, (tout, d: string, u: string) => (capitales && u.length === 1 ? tout : `${d} ${SYMBOLES[u]}`))
    .replace(/(\d+),(\d+)/g, (_, a: string, b: string) => ` ${lireEntier(a)} virgule ${lireEntier(b)} `)
    .replace(/\d+/g, (n) => ` ${lireEntier(n)} `);
}

interface Phoneme { texte: string; voyelle: Voyelle; consonne: Consonne }

function classe(c: string): Consonne {
  if (!c) return 'aucune';
  if (/^(ch|ph)/.test(c)) return 'souffle';
  const x = c[0]!;
  if ('pbtdkgqc'.includes(x)) return 'choc';
  if ('fvszjçx'.includes(x)) return 'souffle';
  if ('mn'.includes(x)) return 'nasale';
  if ('lr'.includes(x)) return 'liquide';
  return 'aucune';
}

/** Découpe un mot en syllabes prononcées. */
export function syllabes(mot: string): Phoneme[] {
  let m = mot.toLowerCase();
  if (m.length > 5 && m.endsWith('ent') && !m.endsWith('ment') && !PLEINS_EN_ENT.has(m)) m = m.slice(0, -3) + 'e';
  if (m.length > 3 && (m.endsWith('er') || m.endsWith('ez'))) m = m.slice(0, -2) + 'é';
  const nu = m.replace(/s$/, '');
  if (nu.length > 2 && nu.endsWith('e') && !VOY.includes(nu[nu.length - 2]!) && [...nu.slice(0, -1)].some((c) => VOY.includes(c))) m = nu.slice(0, -1);
  const out: Phoneme[] = [];
  let attaque = '';
  let i = 0;
  while (i < m.length) {
    const c = m[i]!;
    // « qu » et « gu » ne font pas de voyelle
    if (c === 'u' && /[qg]$/.test(attaque) && VOY.includes(m[i + 1] ?? '')) { i++; continue; }
    if (!VOY.includes(c)) { attaque += c; i++; continue; }
    let noyau: [string, Voyelle] = [c, SIMPLES[c] ?? 'neutre'];
    for (const [g, v, nasal] of NOYAUX) {
      if (!m.startsWith(g, i)) continue;
      const apres = m[i + g.length] ?? '';
      if (nasal && apres && (VOY.includes(apres) || apres === 'n' || apres === 'm')) continue;
      noyau = [g, v];
      break;
    }
    out.push({ texte: attaque + noyau[0], voyelle: noyau[1], consonne: classe(attaque.slice(-2) === 'ch' ? 'ch' : attaque.slice(-1)) });
    attaque = '';
    i += noyau[0].length;
  }
  const dernier = out[out.length - 1];
  if (dernier) dernier.texte += attaque;
  else out.push({ texte: mot, voyelle: 'neutre', consonne: classe(m) });
  return out;
}

export interface Note {
  debut: number; duree: number; texte: string; voyelle: Voyelle; consonne: Consonne;
  /** Écart en demi-tons au début et à la fin. */
  h0: number; h1: number;
  force: number; attaque: number; debutMot: boolean; debutGroupe: boolean;
}

interface Groupe { mots: string[]; ponct: string }

export function analyser(texte: string): Groupe[] {
  const prep = lireChiffres(texte).toLowerCase()
    .replace(/\.{2,}/g, '…')
    .replace(/[’']/g, '');
  const groupes: Groupe[] = [];
  let mots: string[] = [];
  for (const j of prep.match(/[a-zàâäéèêëîïôöùûüçœæ]+|[.!?…,;:—]/g) ?? []) {
    if (/[.!?…,;:—]/.test(j)) {
      const prec = groupes[groupes.length - 1];
      // « ?! » reste une question
      if (!mots.length) { if (prec && prec.ponct !== '?' && /[!?…]/.test(j)) prec.ponct = j; continue; }
      groupes.push({ mots, ponct: j });
      mots = [];
    } else mots.push(j);
  }
  if (mots.length) groupes.push({ mots, ponct: '.' });
  return groupes;
}

/** Place les syllabes dans le temps avec leur mélodie. La ponctuation décide du contour. */
export function prosodie(texte: string, voix: Timbre, al: Alea, ton?: Ton): Note[] {
  const notes: Note[] = [];
  const groupes = analyser(texte);
  const base = 1 / voix.debit;
  const e = voix.etendue;
  let t = 0.04;
  groupes.forEach((g, ig) => {
    const hesite = ton === 'hesitation' || g.ponct === '…' || g.mots.some((m) => m === 'euh' || m === 'heu' || m === 'hm');
    // la question se voit à la fin de la phrase, pas à la virgule
    const question = ton === 'question' || (!ton && g.ponct === '?');
    const ordre = ton === 'ordre' || (!ton && g.ponct === '!');
    const suspendu = /[,;:—]/.test(g.ponct);
    const syl: (Phoneme & { debutMot: boolean; finMot: boolean })[] = [];
    for (const m of g.mots) syllabes(m).forEach((s, i, tous) => syl.push({ ...s, debutMot: i === 0, finMot: i === tous.length - 1 }));
    const n = syl.length;
    syl.forEach((s, i) => {
      const x = n > 1 ? i / (n - 1) : 1;
      const dernier = i === n - 1;
      let duree = base * al.autour(0.14) * (s.finMot ? 1.12 : 0.92);
      let h0 = 2 - 4 * x + (s.finMot ? 1.3 : 0) + al.entre(-0.8, 0.8);
      let h1 = h0 - 0.6;
      let force = 0.85 + (s.finMot ? 0.15 : 0);
      let attaque = 0.014;
      if (dernier) duree *= 1.4;
      if (ordre) {
        duree *= dernier ? 1.0 : 0.76;
        h0 = 5 - 4.5 * x + al.entre(-0.4, 0.4);
        h1 = dernier ? h0 - 6 : h0 - 1;
        force = 1.25;
        attaque = 0.004;
      } else if (question) {
        if (i === n - 2) { h0 = 0; h1 = 2.5; }
        if (dernier) { h0 = 1.5; h1 = 9; duree *= 1.15; force = 1; }
      } else if (hesite) {
        duree *= al.entre(1.15, 1.75);
        h0 = -0.5 + al.entre(-1.8, 1.8) - 2 * x;
        h1 = h0 + al.entre(-1.6, 1.2);
        force = al.entre(0.5, 0.85);
        attaque = 0.035;
        if (dernier) { duree *= 1.3; h1 = h0 - 3.5; force = 0.55; }
      } else if (dernier) {
        if (suspendu) { h0 = 0.5; h1 = 3; } else { h0 = -2.5; h1 = -6; force = 0.8; }
      }
      if (s.voyelle === 'neutre' && !dernier) duree *= 0.75;
      notes.push({ debut: t, duree, texte: s.texte, voyelle: s.voyelle, consonne: s.consonne, h0: h0 * e, h1: h1 * e, force, attaque, debutMot: s.debutMot, debutGroupe: i === 0 });
      t += duree;
      if (s.finMot && !dernier) {
        t += base * (ordre ? 0.08 : 0.18) * al.autour(0.5);
        if (hesite && al.suivant() < 0.4) t += al.entre(0.18, 0.45);
      }
    });
    if (ig < groupes.length - 1) t += suspendu ? 0.2 : g.ponct === '…' ? 0.65 : ordre ? 0.26 : 0.46;
  });
  return notes;
}

const scie = (ph: number, dph: number): number => {
  let v = 2 * ph - 1;
  if (ph < dph) { const x = ph / dph; v -= x + x - x * x - 1; }
  else if (ph > 1 - dph) { const x = (ph - 1) / dph; v -= x * x + x + x + 1; }
  return v;
};

/** Saturation de l'anche : approximation rapide de tanh. */
const doux = (x: number): number => (x > 3 ? 1 : x < -3 ? -1 : (x * (27 + x * x)) / (27 + 9 * x * x));

interface Pistes { f0: Float32Array; amp: Float32Array; f1: Float32Array; f2: Float32Array; souffle: Float32Array }

function pistes(notes: Note[], voix: Timbre, sr: number, n: number, al: Alea): Pistes {
  const f0 = new Float32Array(n).fill(voix.hauteur);
  const amp = new Float32Array(n);
  const f1 = new Float32Array(n).fill(500);
  const f2 = new Float32Array(n).fill(1400);
  const souffle = new Float32Array(n);
  const jit = marche(n, sr, al, 0.007);
  let p1 = 500, p2 = 1400;
  for (const note of notes) {
    const d = Math.round(note.debut * sr);
    const L = Math.round(note.duree * sr);
    let [c1, c2] = FORMANTS[note.voyelle];
    c1 *= voix.taille; c2 *= voix.taille;
    const depart2 = note.consonne === 'nasale' ? 260 : note.consonne === 'liquide' ? c2 * 0.7 : p2;
    const queue = Math.round(0.04 * sr);
    // glissé de hauteur par produit successif : une puissance par note, pas par échantillon
    let f = voix.hauteur * Math.pow(2, note.h0 / 12);
    const raison = Math.pow(2, (note.h1 - note.h0) / (12 * Math.max(1, L)));
    const grain0 = voix.rugosite * 0.035;
    for (let k = 0; k < L + queue && d + k < n; k++) {
      const i = d + k;
      const x = Math.min(1, k / L);
      const glisse = Math.min(1, k / (0.045 * sr));
      f1[i] = p1 + (c1 - p1) * glisse;
      f2[i] = depart2 + (c2 - depart2) * glisse;
      f0[i] = f * (1 + jit[i]! * grain0);
      if (k < L) f *= raison;
      const t = k / sr;
      let a = Math.min(1, t / note.attaque) * (1 - 0.3 * x) * (k < L ? 1 : Math.max(0, 1 - (k - L) / queue));
      if (note.consonne === 'liquide' && t < 0.07) a *= 0.65 + 0.35 * Math.cos(2 * Math.PI * 34 * t);
      amp[i] = Math.max(amp[i]!, a * note.force);
    }
    p1 = c1; p2 = c2;
    if (note.consonne === 'souffle') {
      const s = Math.round(0.075 * sr);
      for (let k = 0; k < s; k++) {
        const i = d - Math.round(s * 0.55) + k;
        if (i >= 0 && i < n) souffle[i] = Math.sin((Math.PI * k) / s) * note.force;
      }
    }
  }
  // entre deux syllabes d'un même souffle, la note tient
  let dernier = voix.hauteur;
  for (let i = 0; i < n; i++) { if (amp[i]! > 0) dernier = f0[i]!; else f0[i] = dernier; }
  return { f0, amp, f1, f2, souffle };
}

function formants(src: Signal, p: Pistes, sr: number, q1: number, q2: number, g1: number, g2: number): Signal {
  const a = src.slice();
  const b = src.slice();
  const lit = (piste: Float32Array) => (t: number): number => piste[Math.min(piste.length - 1, Math.round(t * sr))]!;
  filtre(a, sr, 'bande', lit(p.f1), q1);
  filtre(b, sr, 'bande', lit(p.f2), q2);
  for (let i = 0; i < a.length; i++) a[i] = a[i]! * g1 + b[i]! * g2;
  return a;
}

/** Résonance étroite qui suit la note, au rang donné. */
const suit = (s: Signal, sr: number, f0: Float32Array, rang: number, q: number): Signal =>
  filtre(s, sr, 'bande', (t) => f0[Math.min(f0.length - 1, Math.round(t * sr))]! * rang, q);

const fois = (s: Signal, amp: Float32Array): Signal => {
  for (let i = 0; i < s.length; i++) s[i] = s[i]! * amp[i]!;
  return s;
};

/** Claquements, souffles et bruits propres à l'organe, posés sur les consonnes. */
function consonnes(out: Signal, notes: Note[], sr: number, al: Alea, clac: Mode[], force: number): void {
  for (const note of notes) {
    if (note.consonne === 'choc') {
      resonne(out, sr, note.debut, varie(clac, al, 0.05), contact(sr, 0.0002), force * note.force);
      ajoute(out, grain(sr, al, 0.012, al.entre(1800, 3600), 1.2), sr, note.debut, force * 0.7 * note.force);
    } else if (note.consonne === 'nasale') {
      resonne(out, sr, note.debut, [[210, 0.6, 0.06]], contact(sr, 0.004), force * 0.6);
    }
  }
}

/** Découpage d'une réplique sans la synthétiser : sous-titres et animation, avec ou sans son. */
export function decouper(texte: string, voix: Timbre, graine = 0, ton?: Ton): { al: Alea; notes: Note[]; syllabes: Syllabe[]; duree: number } {
  const al = new Alea(graineDe(texte + voix.organe + voix.hauteur) + graine);
  const notes = prosodie(texte, voix, al, ton);
  const fin = notes.reduce((m, x) => Math.max(m, x.debut + x.duree), 0);
  const queue = voix.organe === 'cloche' || voix.organe === 'chaine' ? 0.7 : 0.25;
  const syllabes = notes.map((x) => ({ debut: x.debut, duree: x.duree, texte: x.texte, ouverture: FORMANTS[x.voyelle][2] * Math.min(1, x.force) }));
  return { al, notes, syllabes, duree: fin + queue };
}

/** Synthèse d'une réplique entière. Rend le signal et le découpage pour animer l'Ouvré. */
export function synthetiserVoix(texte: string, voix: Timbre, sr: number, graine = 0, ton?: Ton): { signal: Signal; syllabes: Syllabe[]; duree: number } {
  const { al, notes, syllabes: decoupage, duree } = decouper(texte, voix, graine, ton);
  const fin = notes.reduce((m, x) => Math.max(m, x.debut + x.duree), 0);
  const n = Math.round(duree * sr);
  const p = pistes(notes, voix, sr, n, al);
  let out: Signal = new Float32Array(n);
  const src = new Float32Array(n);
  const r = voix.rugosite;

  if (voix.organe === 'anche') {
    const grum = marche(n, sr, al, 0.011);
    let a = 0, b = 0;
    for (let i = 0; i < n; i++) {
      const d = p.f0[i]! / sr;
      a += d; a -= Math.floor(a);
      b += d * 1.0083; b -= Math.floor(b);
      src[i] = doux((scie(a, d) + 0.7 * scie(b, d)) * (1.1 + r)) * (1 + r * 0.6 * grum[i]!) * p.amp[i]!;
    }
    out = formants(src, p, sr, 5, 7, 2.6, 2.0);
    ajoute(out, filtre(src.slice(), sr, 'bas', 700, 0.7), sr, 0, 0.35);
    // la condensation bave dans la lame
    let t = al.entre(0.1, 0.6);
    while (r > 0.3 && t < fin) {
      const i = Math.round(t * sr);
      const g = grain(sr, al, al.entre(0.02, 0.05), al.entre(700, 1600), 9);
      ajoute(out, g, sr, t, r * p.amp[i]! * 1.6);
      t += al.entre(0.25, 0.9);
    }
    consonnes(out, notes, sr, al, [[1250, 0.25, 0.025], [2900, 0.15, 0.015]], 0.5);
  } else if (voix.organe === 'soufflet') {
    const air = bruit(n, al);
    let a = 0;
    for (let i = 0; i < n; i++) {
      const d = p.f0[i]! / sr;
      a += d; a -= Math.floor(a);
      const pouls = a < 0.5 ? 1 : 0.35;
      src[i] = (scie(a, d) * 0.55 + air[i]! * (0.5 + r) * pouls) * p.amp[i]!;
    }
    out = formants(src, p, sr, 3, 4, 2.4, 1.1);
    ajoute(out, filtre(src.slice(), sr, 'bas', 380, 0.8), sr, 0, 0.6);
    // le soufflet de toile geint quand il reprend de l'air
    for (const note of notes) {
      if (!note.debutGroupe) continue;
      const g = grince(sr, al, 0.22, (t) => 45 + 130 * t, [[voix.hauteur * 3.1, 0.5, 0.05], [voix.hauteur * 5.7, 0.3, 0.04]], 0.3);
      ajoute(out, g, sr, Math.max(0, note.debut - 0.06), 0.13 / Math.max(0.05, crete(g)));
    }
    consonnes(out, notes, sr, al, [[420, 0.3, 0.03], [990, 0.2, 0.02]], 0.35);
  } else if (voix.organe === 'sifflet') {
    const glou = marche(n, sr, al, 0.021);
    const bulle = marche(n, sr, al, 0.033);
    let a = 0, vow = 1;
    for (let i = 0; i < n; i++) {
      if ((i & 63) === 0) vow = Math.pow(p.f2[i]! / 1400, 0.22);
      a += (p.f0[i]! * vow * (1 + r * 0.09 * glou[i]!)) / sr;
      const x = 2 * Math.PI * a;
      const eau = 1 - r * 0.9 * Math.max(0, bulle[i]!);
      src[i] = (Math.sin(x) + 0.22 * Math.sin(2 * x) + 0.07 * Math.sin(3 * x)) * eau * p.amp[i]!;
    }
    out = src.slice();
    const air = fois(bruit(n, al), p.amp);
    const lit = (t: number): number => p.f0[Math.min(n - 1, Math.round(t * sr))]! * 2;
    filtre(air, sr, 'bande', lit, 6);
    ajoute(out, air, sr, 0, 0.9);
    for (const note of notes) {
      if (note.consonne !== 'choc' && !note.debutMot) continue;
      resonne(out, sr, note.debut, [[voix.hauteur * al.entre(0.8, 1.9), 0.5, 0.035]], contact(sr, 0.002), 0.6);
    }
  } else if (voix.organe === 'volets') {
    const air = bruit(n, al);
    const irr = marche(n, sr, al, 0.04);
    let a = 0, v = 0;
    for (let i = 0; i < n; i++) {
      const d = p.f0[i]! / sr;
      a += d; a -= Math.floor(a);
      v += (p.f0[i]! / 6.3) * (1 + r * 0.5 * irr[i]!) / sr; v -= Math.floor(v);
      const volet = v < 0.62 ? 1 : 0.12;
      src[i] = (scie(a, d) * 0.75 + air[i]! * 0.2) * volet * p.amp[i]!;
    }
    out = formants(src, p, sr, 8, 10, 3.0, 3.2);
    // le conduit derrière les volets suit la note : sans lui, on n'entend ni question ni ordre
    ajoute(out, suit(src.slice(), sr, p.f0, 2, 6), sr, 0, 2.6);
    const nez = filtre(src.slice(), sr, 'bande', 2650 * voix.taille, 9);
    ajoute(out, nez, sr, 0, 2.2);
    for (const note of notes) {
      resonne(out, sr, note.debut, varie([[1520, 0.16, 0.022], [3480, 0.1, 0.015]], al, 0.06), contact(sr, 0.00015), note.force);
    }
    consonnes(out, notes, sr, al, [[880, 0.3, 0.03], [2250, 0.25, 0.02]], 0.45);
  } else if (voix.organe === 'vapeur') {
    const air = bruit(n, al);
    const m = marche(n, sr, al, 0.006);
    let a = 0;
    for (let i = 0; i < n; i++) {
      a += p.f0[i]! / sr; a -= Math.floor(a);
      const bat = Math.pow(0.5 + 0.5 * Math.cos(2 * Math.PI * a), 2.2);
      src[i] = air[i]! * (0.18 + bat) * (1 + r * 0.6 * m[i]!) * p.amp[i]!;
    }
    out = formants(src, p, sr, 9, 11, 5, 4.2);
    ajoute(out, filtre(src.slice(), sr, 'haut', 3800, 0.7), sr, 0, 0.14);
    // le bec du tuyau siffle la note : le souffle seul ne porte pas l'intonation
    ajoute(out, suit(fois(bruit(n, al), p.amp), sr, p.f0, 4, 30), sr, 0, 45);
    consonnes(out, notes, sr, al, [[640, 0.35, 0.04], [1780, 0.2, 0.025]], 0.55);
  } else if (voix.organe === 'disque') {
    const air = bruit(n, al);
    let a = 0;
    let lance = 0;
    let prochain = 0;
    const departs = notes.filter((x) => x.debutGroupe).map((x) => Math.round(x.debut * sr));
    for (let i = 0; i < n; i++) {
      if (i === departs[prochain]) { lance = 0; prochain++; }
      lance += 1 / sr;
      // le disque prend ses tours à chaque reprise
      const tours = 1 - 0.35 * Math.exp(-lance / 0.05);
      const d = (p.f0[i]! * tours) / sr;
      a += d; a -= Math.floor(a);
      const trou = a < 0.2 ? Math.sin((Math.PI * a) / 0.2) : -0.125;
      src[i] = (trou * 1.6 + air[i]! * (0.08 + r * 0.3) * (a < 0.3 ? 1 : 0.3)) * p.amp[i]!;
    }
    out = formants(src, p, sr, 4, 6, 1.7, 1.8);
    const pav = filtre(src.slice(), sr, 'bande', 1180 * voix.taille, 3.5);
    ajoute(out, pav, sr, 0, 1.3);
    ajoute(out, filtre(src.slice(), sr, 'haut', 1800, 0.7), sr, 0, 0.3);
    consonnes(out, notes, sr, al, [[1720, 0.25, 0.02], [3900, 0.15, 0.012]], 0.4);
  } else if (voix.organe === 'cloche') {
    for (const note of notes) {
      // la frappe prend le milieu de la glissade, sinon la question ne monte pas
      const f = voix.hauteur * Math.pow(2, (note.h0 + note.h1) / 24);
      const [, c2] = FORMANTS[note.voyelle];
      const clair = Math.min(1, c2 / 2300);
      const modes: Mode[] = [[f, 0.6, 0.55], [f * 1.003, 0.4, 0.5], [f * 2.32, 0.15 + 0.3 * clair, 0.3], [f * 4.25, 0.05 + 0.16 * clair, 0.16], [f * 6.63, 0.06 * clair, 0.08]];
      resonne(out, sr, note.debut, varie(modes, al, 0.0015, 0.2), contact(sr, note.consonne === 'choc' ? 0.0001 : 0.0009), 0.35 * note.force);
      if (note.debutMot) ajoute(out, grain(sr, al, 0.006, 7000, 2), sr, note.debut, 0.05);
    }
    // le verre chante tant que la syllabe dure (frotté plus que frappé)
    let a = 0;
    for (let i = 0; i < n; i++) {
      a += p.f0[i]! / sr;
      const x = 2 * Math.PI * a;
      src[i] = (Math.sin(x) + 0.12 * Math.sin(2.32 * x)) * p.amp[i]!;
    }
    ajoute(out, src, sr, 0, 0.45);
  } else {
    // chaîne : chaque syllabe est une grappe de maillons dont les anneaux sonnent sur la voyelle
    for (const note of notes) {
      const [c1, c2] = FORMANTS[note.voyelle];
      const k = Math.pow(2, (note.h0 + note.h1) / 24);
      const coups = 2 + Math.round(note.duree * 26);
      for (let i = 0; i < coups; i++) {
        const t = note.debut + (i / coups) * note.duree * al.autour(0.12);
        const g = (i === 0 ? 1 : al.entre(0.15, 0.55)) * note.force;
        const modes: Mode[] = [[c1 * 1.5 * k, 0.4, 0.06], [c2 * 1.4 * k, 0.35, 0.045], [voix.hauteur * k * 2, 0.3, 0.07], [4300 * k, 0.12, 0.02]];
        resonne(out, sr, t, varie(modes, al, 0.02, 0.5), contact(sr, 0.00018), g * 0.5);
      }
      if (note.debutMot) resonne(out, sr, note.debut, varie([[173, 0.8, 0.22], [477, 0.4, 0.16]], al, 0.02), contact(sr, 0.002), 0.45);
    }
  }

  // les chuintantes sont un jet, quel que soit l'organe
  const jet = bruit(n, al);
  filtre(jet, sr, 'haut', voix.organe === 'volets' ? 3600 : 2500, 0.8);
  ajoute(out, fois(jet, p.souffle), sr, 0, voix.organe === 'volets' ? 0.4 : 0.17);

  filtre(out, sr, 'haut', Math.max(30, voix.hauteur * 0.55), 0.7);
  // niveau calé sur l'énergie de la voix, les claquements restant bornés
  let somme = 0, compte = 0;
  for (let i = 0; i < n; i++) if (p.amp[i]! > 0.3) { somme += out[i]! * out[i]!; compte++; }
  const eff = compte ? Math.sqrt(somme / compte) : 0;
  if (eff > 0) gain(out, 0.2 / eff);
  for (let i = 0; i < n; i++) {
    const v = out[i]!;
    const a = Math.abs(v);
    if (a > 0.55) out[i] = Math.sign(v) * (0.55 + 0.4 * Math.tanh((a - 0.55) / 0.4));
  }
  bords(out, sr, 0.03, 0.002);
  return { signal: out, syllabes: decoupage, duree: n / sr };
}

