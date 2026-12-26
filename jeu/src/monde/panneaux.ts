// Panneaux du quartier : tous les textes de jeu/donnees/panneaux.json dessinés dans des atlas Canvas 2D.
// Trois calques par page : couleur (sRGB, alpha = découpe), rugosité et métal (V = rugosité, B = métal,
// convention three.js) et hauteur (gris 128 = plan de la plaque, 40 niveaux par millimètre).
// Aucune dépendance. Déterministe : même donnée, même image.

export type StylePanneau =
  | 'email_blanc' | 'email_bleu' | 'email_noir' | 'laiton_grave' | 'fonte_relief'
  | 'fer_blanc_embouti' | 'peint_mur' | 'tole_pochoir' | 'livret_cuivre';
export type NomPolice =
  | 'gothique' | 'serif' | 'serif_gras' | 'serif_ital' | 'condense' | 'condense_gras'
  | 'pochoir' | 'pochoir_fin' | 'slab' | 'pointe' | 'poincon';
export type NomPicto = 'pince' | 'roue' | 'crochet' | 'volant' | 'burette' | 'cloche' | 'clef' | 'thermometre' | 'seau';
export type Sens = 'gauche' | 'droite' | 'haut' | 'bas';

export interface LignePanneau {
  texte: string;
  /** hauteur de capitale (ou de picto, flèche, filet, rangée de trous), en mètres ; grossie jusqu'à 1,6 fois s'il reste de la place */
  taille: number;
  police: NomPolice;
  couleur: string;
  /** seconde colonne alignée à droite, reliée par des points de conduite */
  droite?: string;
  slogan?: boolean;
  /** interlettrage en cadratins */
  approche?: number;
  filet?: 'simple' | 'double';
  picto?: NomPicto;
  fleche?: Sens;
  /** poinçons du livret : [ronds, carrés, fentes] */
  trous?: [number, number, number];
}

export interface DefPanneau {
  id: string;
  categorie?: string;
  style: StylePanneau;
  largeur: number;
  hauteur: number;
  lignes: LignePanneau[];
  qui: string;
  pourquoi: string;
  forme?: 'rect' | 'arrondi' | 'rond';
  /** couleur de fond ; null sur peint_mur ou graffiti : décalque sans fond */
  fond?: string | null;
  cadre?: 'filet' | 'aucun';
  vis?: 'fendue' | 'carree' | 'aucune';
  fixation?: 'vis' | 'rivets' | 'anneaux' | 'aucune';
  picto?: NomPicto;
  /** 0 neuf, 1 ruiné */
  age?: number;
  graine?: number;
}

export interface DonneesPanneaux { version: number; quartier: string; unites?: string; panneaux: DefPanneau[] }

export interface Panneau {
  id: string;
  page: number;
  /** convention three.js (flipY) : v0 en bas, v1 en haut */
  uv: { u0: number; v0: number; u1: number; v1: number };
  px: { x: number; y: number; largeur: number; hauteur: number };
  /** taille réelle en mètres */
  largeur: number;
  hauteur: number;
  pxParMetre: number;
  /** plus petite hauteur de capitale dessinée, en mètres (lisible jusqu'à environ 250 fois cette distance) */
  capMin: number;
  /** vrai si la découpe exige au moins alphaTest (formes, coins arrondis, décalques) */
  transparent: boolean;
  /**
   * lettres seules, sans support : à poser sur un mur en mélange alpha, légèrement devant lui.
   * Activer premultiplyAlpha sur la texture et la matière, sinon liseré sombre au loin.
   */
  decalque: boolean;
  def: DefPanneau;
}

export interface PageAtlas {
  couleur: HTMLCanvasElement;
  rugositeMetal: HTMLCanvasElement;
  hauteur: HTMLCanvasElement;
  taille: number;
}

export interface AtlasPanneaux {
  pages: PageAtlas[];
  panneaux: Map<string, Panneau>;
  liste: Panneau[];
}

export interface OptionsPanneaux {
  /** pages de 2048 et demi-densité */
  modeLeger?: boolean;
  /** dossier des woff2, terminé par une barre oblique */
  polices?: string;
  /** false : les réclames peintes n'emportent pas leur brique (décalques) */
  brique?: boolean;
  /** facteur supplémentaire sur la densité de pixels */
  densite?: number;
  progres?: (faits: number, total: number) => void;
}

/** niveaux de gris par millimètre dans le calque de hauteur */
export const NIVEAUX_PAR_MM = 40;

// ------------------------------------------------------------------------------------------------ polices
const POLICES: Record<Exclude<NomPolice, 'pointe' | 'poincon'>, [string, string]> = {
  gothique: ['PnGothique', 'league-gothic-400-normal.woff2'],
  serif: ['PnSerif', 'old-standard-tt-400-normal.woff2'],
  serif_gras: ['PnSerifGras', 'old-standard-tt-700-normal.woff2'],
  serif_ital: ['PnSerifItal', 'old-standard-tt-400-italic.woff2'],
  condense: ['PnCondense', 'barlow-condensed-500-normal.woff2'],
  condense_gras: ['PnCondenseGras', 'barlow-condensed-700-normal.woff2'],
  pochoir: ['PnPochoir', 'stardos-stencil-700-normal.woff2'],
  pochoir_fin: ['PnPochoirFin', 'stardos-stencil-400-normal.woff2'],
  slab: ['PnSlab', 'alfa-slab-one-400-normal.woff2'],
};

let chargement: Promise<void> | null = null;
export function chargerPolices(base = 'polices/'): Promise<void> {
  if (!chargement) {
    chargement = Promise.all(Object.values(POLICES).map(async ([famille, fichier]) => {
      const face = new FontFace(famille, `url("${base}${fichier}")`);
      await face.load();
      document.fonts.add(face);
    })).then(() => undefined).catch((e) => { chargement = null; throw e; });
  }
  return chargement;
}

// ------------------------------------------------------------------------------------------------ outils
type Ctx = CanvasRenderingContext2D;
type Alea = () => number;

function graineDe(texte: string, sel = 0): number {
  let h = 2166136261 ^ sel;
  for (let i = 0; i < texte.length; i++) h = Math.imul(h ^ texte.charCodeAt(i), 16777619);
  return h >>> 0;
}
function hasard(graine: number): Alea {
  let a = graine;
  return () => {
    a = (a + 0x6d2b79f5) | 0;
    let t = Math.imul(a ^ (a >>> 15), 1 | a);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}
const borne = (v: number, a: number, b: number): number => Math.min(b, Math.max(a, v));

/** `relue` : canvas dont on relit les pixels (hauteur), gardé en mémoire centrale */
function toile(l: number, h: number, relue = false): [HTMLCanvasElement, Ctx] {
  const c = document.createElement('canvas');
  c.width = l; c.height = h;
  const x = c.getContext('2d', relue ? { willReadFrequently: true } : undefined);
  if (!x) throw new Error('Canvas 2D indisponible');
  return [c, x];
}

/** rugosité et métal encodés pour roughnessMap (V) et metalnessMap (B) */
const rm = (rugosite: number, metal: number, a = 1): string =>
  `rgba(255,${Math.round(rugosite * 255)},${Math.round(metal * 255)},${a})`;
/** hauteur en millimètres par rapport au plan de la plaque */
const ht = (mm: number, a = 1): string => {
  const v = Math.round(borne(128 + mm * NIVEAUX_PAR_MM, 0, 255));
  return `rgba(${v},${v},${v},${a})`;
};
function teinte(hex: string, f: number): string {
  const n = parseInt(hex.slice(1), 16);
  const m = (c: number) => Math.round(borne(f >= 0 ? c + (255 - c) * f : c * (1 + f), 0, 255));
  return `rgb(${m(n >> 16)},${m((n >> 8) & 255)},${m(n & 255)})`;
}
const rgba = (hex: string, a: number): string => {
  const n = parseInt(hex.slice(1), 16);
  return `rgba(${n >> 16},${(n >> 8) & 255},${n & 255},${a})`;
};

/** les trois calques d'un panneau, peints avec les mêmes tracés */
interface Calques {
  c: Ctx; r: Ctx; h: Ctx;
  l: number; t: number;
  pxm: number;
}
interface Peinture { c?: string | CanvasGradient; r?: string | CanvasGradient; h?: string | CanvasGradient }
/** une forme sait se tracer, épaissie de `gras` pixels, avec le style déjà posé */
type Forme = (x: Ctx, gras: number) => void;

function poser(k: Calques, p: Peinture, forme: Forme, gras = 0, dx = 0, dy = 0): void {
  for (const [x, v] of [[k.c, p.c], [k.r, p.r], [k.h, p.h]] as const) {
    if (v === undefined) continue;
    x.save();
    x.translate(dx, dy);
    x.fillStyle = v; x.strokeStyle = v;
    x.lineJoin = 'round'; x.lineCap = 'round';
    forme(x, gras);
    x.restore();
  }
}
const chemin = (p: Path2D): Forme => (x, gras) => {
  x.fill(p);
  if (gras > 0) { x.lineWidth = 2 * gras; x.stroke(p); }
};
function rectangle(a: number, b: number, l: number, h: number): Forme {
  const p = new Path2D(); p.rect(a, b, l, h); return chemin(p);
}
function disque(cx: number, cy: number, r: number): Forme {
  const p = new Path2D(); p.arc(cx, cy, r, 0, 7); return chemin(p);
}
function patate(cx: number, cy: number, r: number, al: Alea, n = 11, aplati = 1): Path2D {
  const p = new Path2D();
  const a0 = al() * 6.3;
  for (let i = 0; i < n; i++) {
    const a = a0 + (i / n) * Math.PI * 2;
    const d = r * (0.45 + al() * 0.85);
    const x = cx + Math.cos(a) * d, y = cy + Math.sin(a) * d * aplati;
    if (i) p.lineTo(x, y); else p.moveTo(x, y);
  }
  p.closePath();
  return p;
}

// grain : une tuile de bruit calculée une fois
let tuileGrain: HTMLCanvasElement | null = null;
function grain(x: Ctx, l: number, h: number, force: number, echelle: number, al: Alea): void {
  if (!tuileGrain) {
    const [c, g] = toile(256, 256);
    const img = g.createImageData(256, 256);
    const a = hasard(417);
    for (let i = 0; i < img.data.length; i += 4) {
      const v = a() < 0.5 ? 0 : 255;
      img.data[i] = img.data[i + 1] = img.data[i + 2] = v;
      img.data[i + 3] = Math.round(a() * a() * 255);
    }
    g.putImageData(img, 0, 0);
    tuileGrain = c;
  }
  const motif = x.createPattern(tuileGrain, 'repeat');
  if (!motif) return;
  motif.setTransform(new DOMMatrix().translate(al() * 256, al() * 256).scale(echelle));
  x.save();
  x.globalCompositeOperation = 'source-atop';
  x.globalAlpha = force;
  x.fillStyle = motif;
  x.fillRect(0, 0, l, h);
  x.restore();
}

/** grandes taches molles (patine, suie) */
function taches(x: Ctx, l: number, h: number, couleur: string, n: number, rayon: number, a: number, al: Alea): void {
  x.save();
  x.globalCompositeOperation = 'source-atop';
  for (let i = 0; i < n; i++) {
    const cx = al() * l, cy = al() * h, r = rayon * (0.3 + al());
    const g = x.createRadialGradient(cx, cy, 0, cx, cy, r);
    g.addColorStop(0, rgba(couleur, a * (0.4 + al() * 0.6)));
    g.addColorStop(1, rgba(couleur, 0));
    x.fillStyle = g;
    x.fillRect(cx - r, cy - r, 2 * r, 2 * r);
  }
  x.restore();
}

// ------------------------------------------------------------------------------------------------ écriture à la pointe
// Alphabet à un seul trait (grille 4 × 6, y vers le bas) pour les graffitis gravés et les poinçons.
const TRAITS: Record<string, string> = {
  A: '0,6 2,0 4,6;0.8,4 3.2,4', B: '0,0 0,6 2.8,6 4,5 4,4 2.8,3 0,3;0,0 2.6,0 3.6,1 3.6,2 2.6,3',
  C: '4,1 3,0 1,0 0,1 0,5 1,6 3,6 4,5', D: '0,0 0,6 2.5,6 4,4.5 4,1.5 2.5,0 0,0', E: '4,0 0,0 0,6 4,6;0,3 3,3',
  F: '4,0 0,0 0,6;0,3 3,3', G: '4,1 3,0 1,0 0,1 0,5 1,6 3,6 4,5 4,3 2.2,3', H: '0,0 0,6;4,0 4,6;0,3 4,3',
  I: '0.4,0 0.4,6', J: '3.4,0 3.4,5 2.4,6 1,6 0,5', K: '0,0 0,6;4,0 0,3.6;1.4,2.7 4,6', L: '0,0 0,6 3.6,6',
  M: '0,6 0,0 2.5,3.4 5,0 5,6', N: '0,6 0,0 4,6 4,0', O: '1,0 3,0 4,1.5 4,4.5 3,6 1,6 0,4.5 0,1.5 1,0',
  P: '0,6 0,0 3,0 4,1 4,2 3,3 0,3', Q: '1,0 3,0 4,1.5 4,4.5 3,6 1,6 0,4.5 0,1.5 1,0;2.6,4.4 4.4,6.4',
  R: '0,6 0,0 3,0 4,1 4,2 3,3 0,3;2,3 4,6', S: '4,0.8 3,0 1,0 0,1 0,2 1,3 3,3 4,4 4,5 3,6 1,6 0,5.2',
  T: '0,0 4,0;2,0 2,6', U: '0,0 0,5 1,6 3,6 4,5 4,0', V: '0,0 2,6 4,0', W: '0,0 1.3,6 2.7,1.6 4.1,6 5.4,0',
  X: '0,0 4,6;4,0 0,6', Y: '0,0 2,3 4,0;2,3 2,6', Z: '0,0 4,0 0,6 4,6',
  '0': '1,0 3,0 4,1.5 4,4.5 3,6 1,6 0,4.5 0,1.5 1,0', '1': '0.6,1.4 2.2,0 2.2,6', '2': '0,1.2 1,0 3,0 4,1 4,2 0,6 4,6',
  '3': '0,0 4,0 1.8,2.6 3,2.6 4,3.6 4,5 3,6 1,6 0,5', '4': '3,6 3,0 0,4 4.2,4', '5': '4,0 0.4,0 0,2.8 3,2.6 4,3.6 4,5 3,6 0,6',
  '6': '3.6,0 1.4,1 0,3.4 0,5 1,6 3,6 4,5 4,3.8 3,2.8 1,2.8 0,3.8', '7': '0,0 4,0 1.4,6', '8': '1,0 3,0 4,1 4,2 3,3 1,3 0,2 0,1 1,0;1,3 0,4 0,5 1,6 3,6 4,5 4,4 3,3',
  '9': '4,2.2 3,3.2 1,3.2 0,2.2 0,1 1,0 3,0 4,1 4,2.6 2.6,5 0.8,6',
  '.': '0.3,5.6 0.5,6', ',': '0.7,5.5 0.1,6.8', ':': '0.3,1.9 0.5,2.3;0.3,5.6 0.5,6', "'": '0.8,0 0.2,1.6',
  '-': '0.2,3 2.6,3', '=': '0.2,2.2 3.6,2.2;0.2,4 3.6,4', x: '0.3,2.4 3.1,5.6;3.1,2.4 0.3,5.6', '/': '0,6 3.4,0',
  '·': '0.6,2.8 0.8,3.2', '?': '0,1 1,0 3,0 4,1 4,2 2,3.2 2,4.2;2,5.6 2.1,6', '!': '0.4,0 0.4,4.2;0.4,5.6 0.5,6',
  e: '0.2,4 2.8,4 2.8,3 2,2.2 1,2.2 0.2,3 0.2,5.2 1,6 2.2,6 2.8,5.5',
};
const ACCENTS: Record<string, [string, string]> = {
  É: ['E', '1.4,-1.4 3,-2.5'], È: ['E', '1.4,-2.5 3,-1.4'], Ê: ['E', '0.8,-1.4 2,-2.5 3.2,-1.4'],
  À: ['A', '1,-2.5 2.6,-1.4'], Ç: ['C', '2.2,6 2,6.8 2.8,7.4 1.6,7.8'], Î: ['I', '-0.8,-1.4 0.4,-2.5 1.6,-1.4'],
  Ô: ['O', '0.8,-1.4 2,-2.5 3.2,-1.4'], Û: ['U', '0.8,-1.4 2,-2.5 3.2,-1.4'],
};
const largeurGlyphe = (g: string): number => Math.max(0.8, ...g.split(/[ ;]/).map((p) => Number(p.split(',')[0])));

/** polylignes d'un texte, en pixels, ligne de base à y = 0 ; `cap` = hauteur de capitale */
function traitsDe(texte: string, cap: number, al?: Alea): { lignes: [number, number][][]; largeur: number } {
  const u = cap / 6;
  const lignes: [number, number][][] = [];
  let x = 0;
  for (const car of texte.replace(/’/g, "'").replace(/\u00a0|\u202f/g, ' ')) {
    if (car === ' ') { x += 3 * u; continue; }
    const acc = ACCENTS[car];
    const g = TRAITS[acc ? acc[0] : car] ?? TRAITS[car.toUpperCase()];
    if (!g) continue;
    const def = acc ? `${g};${acc[1]}` : g;
    const saut = al ? (al() - 0.5) * u * 0.9 : 0, pente = al ? (al() - 0.6) * 0.16 : 0, echelle = al ? 0.9 + al() * 0.2 : 1;
    for (const trait of def.split(';')) {
      lignes.push(trait.split(' ').map((p) => {
        const [a, b] = p.split(',').map(Number) as [number, number];
        const py = (b - 6) * u * echelle;
        return [x + a * u - py * pente, py + saut] as [number, number];
      }));
    }
    x += (largeurGlyphe(g) + 2.1) * u;
  }
  return { lignes, largeur: Math.max(0, x - 2.1 * u) };
}

// ------------------------------------------------------------------------------------------------ pictogrammes et flèches
// Aucune main : des pinces, des roues, des crochets. Carré unité centré, mis à l'échelle par `s`.
function picto(nom: NomPicto, cx: number, cy: number, s: number): Forme {
  const p = new Path2D();
  const m = new DOMMatrix([s, 0, 0, s, cx, cy]);
  const ajoute = (q: Path2D) => p.addPath(q, m);
  const poly = (...pts: number[]) => {
    const q = new Path2D();
    q.moveTo(pts[0]!, pts[1]!);
    for (let i = 2; i < pts.length; i += 2) q.lineTo(pts[i]!, pts[i + 1]!);
    q.closePath(); ajoute(q);
  };
  const rond = (x: number, y: number, r: number, trou = false) => {
    const q = new Path2D(); q.arc(x, y, r, 0, Math.PI * 2, trou); ajoute(q);
  };
  const anneau = (x: number, y: number, r1: number, r2: number) => { rond(x, y, r1); rond(x, y, r2, true); };
  const arc = (x: number, y: number, r: number, ep: number, a0: number, a1: number) => {
    const q = new Path2D();
    q.arc(x, y, r + ep / 2, a0, a1); q.arc(x, y, r - ep / 2, a1, a0, true); q.closePath(); ajoute(q);
  };
  const barre = (x0: number, y0: number, x1: number, y1: number, ep: number) => {
    const d = Math.hypot(x1 - x0, y1 - y0) || 1, nx = (-(y1 - y0) / d) * ep / 2, ny = ((x1 - x0) / d) * ep / 2;
    poly(x0 - nx, y0 - ny, x1 - nx, y1 - ny, x1 + nx, y1 + ny, x0 + nx, y0 + ny);
  };
  switch (nom) {
    case 'pince':
      for (const g of [1, -1]) {
        const mors = [-0.07, 0.13, -0.33, 0.01, -0.4, -0.2, -0.3, -0.39, -0.04, -0.49, -0.04, -0.39, -0.12, -0.35,
          -0.07, -0.29, -0.18, -0.27, -0.14, -0.21, -0.24, -0.17, -0.2, -0.07, -0.02, 0.04];
        const pts = mors.map((v, i) => (i % 2 ? v : v * g));
        if (g < 0) {
          const inv: number[] = [];
          for (let i = pts.length - 2; i >= 0; i -= 2) inv.push(pts[i]!, pts[i + 1]!);
          poly(...inv);
        } else poly(...pts);
      }
      anneau(0, 0.11, 0.13, 0.045);
      poly(-0.09, 0.22, 0.09, 0.22, 0.11, 0.38, -0.11, 0.38);
      poly(-0.18, 0.39, 0.18, 0.39, 0.18, 0.49, -0.18, 0.49);
      break;
    case 'roue':
      for (let i = 0; i < 12; i++) {
        const a = (i / 12) * Math.PI * 2;
        const q = (da: number, r: number) => [Math.cos(a + da) * r, Math.sin(a + da) * r] as const;
        poly(...q(-0.14, 0.37), ...q(-0.09, 0.48), ...q(0.09, 0.48), ...q(0.14, 0.37));
      }
      anneau(0, 0, 0.39, 0.29);
      for (let i = 0; i < 4; i++) barre(0, 0, Math.cos(i * 1.571 + 0.4) * 0.31, Math.sin(i * 1.571 + 0.4) * 0.31, 0.07);
      anneau(0, 0, 0.12, 0.045);
      break;
    case 'crochet':
      anneau(0.09, -0.36, 0.14, 0.06);
      poly(0.02, -0.25, 0.16, -0.25, 0.19, -0.1, -0.01, -0.1);
      barre(0.09, -0.14, 0.09, 0.15, 0.14);
      arc(-0.12, 0.15, 0.21, 0.14, 0, Math.PI);
      barre(-0.33, 0.16, -0.33, 0.03, 0.14);
      poly(-0.4, 0.04, -0.26, 0.04, -0.27, -0.2);
      break;
    case 'volant':
      anneau(0, 0, 0.47, 0.36);
      for (let i = 0; i < 5; i++) barre(0, 0, Math.cos(i * 1.2566 - 1.57) * 0.39, Math.sin(i * 1.2566 - 1.57) * 0.39, 0.075);
      anneau(0, 0, 0.14, 0.05);
      break;
    case 'burette':
      poly(-0.28, 0.02, 0.14, 0.02, 0.18, 0.4, -0.32, 0.4);
      poly(-0.2, -0.1, 0.06, -0.1, 0.12, 0.0, -0.26, 0.0);
      barre(0.02, -0.06, 0.45, -0.4, 0.055);
      arc(-0.3, 0.14, 0.14, 0.055, Math.PI * 0.6, Math.PI * 1.6);
      rond(0.46, -0.28, 0.035); poly(0.43, -0.29, 0.46, -0.37, 0.49, -0.29);
      break;
    case 'cloche':
      poly(-0.07, -0.36, 0.07, -0.36, 0.2, -0.26, 0.25, 0.06, 0.4, 0.24, -0.4, 0.24, -0.25, 0.06, -0.2, -0.26);
      barre(-0.44, 0.27, 0.44, 0.27, 0.06);
      rond(0, 0.38, 0.07); anneau(0, -0.41, 0.075, 0.03);
      break;
    case 'clef':
      barre(-0.26, -0.36, 0.26, -0.36, 0.12);
      rond(-0.28, -0.36, 0.08); rond(0.28, -0.36, 0.08);
      barre(0, -0.34, 0, 0.22, 0.11);
      poly(-0.16, 0.18, 0.16, 0.18, 0.16, 0.48, -0.16, 0.48);
      poly(-0.065, 0.31, -0.065, 0.44, 0.065, 0.44, 0.065, 0.31);
      break;
    case 'thermometre': {
      const q = new Path2D();
      q.moveTo(-0.09, 0.16); q.lineTo(-0.09, -0.38); q.arc(0, -0.38, 0.09, Math.PI, 0); q.lineTo(0.09, 0.16);
      q.arc(0, 0.29, 0.17, -0.98, Math.PI + 0.98); q.closePath(); ajoute(q);
      for (let i = 0; i < 5; i++) barre(0.15, -0.34 + i * 0.11, i % 2 ? 0.24 : 0.31, -0.34 + i * 0.11, 0.035);
      break;
    }
    case 'seau':
      poly(-0.32, -0.08, 0.32, -0.08, 0.23, 0.45, -0.23, 0.45);
      barre(-0.35, -0.08, 0.35, -0.08, 0.06);
      arc(0, -0.08, 0.31, 0.04, Math.PI, Math.PI * 2);
      poly(-0.22, -0.1, -0.14, -0.22, -0.03, -0.17, -0.02, -0.1); poly(0, -0.1, 0.08, -0.25, 0.2, -0.19, 0.22, -0.1);
      break;
  }
  return chemin(p);
}

function fleche(sens: Sens, cx: number, cy: number, s: number): Forme {
  const long = sens === 'gauche' || sens === 'droite' ? 3.4 : 1.1;
  const L = (s * long) / 2, e = s * 0.11;
  const pts: [number, number][] = [
    [-L, -e], [L - s * 0.55, -e], [L - s * 0.68, -s * 0.45], [L, 0], [L - s * 0.68, s * 0.45], [L - s * 0.55, e], [-L, e],
    [-L + s * 0.08, 0],
  ];
  const a = { droite: 0, bas: Math.PI / 2, gauche: Math.PI, haut: -Math.PI / 2 }[sens];
  const p = new Path2D();
  pts.forEach(([x, y], i) => {
    const X = cx + x * Math.cos(a) - y * Math.sin(a), Y = cy + x * Math.sin(a) + y * Math.cos(a);
    if (i) p.lineTo(X, Y); else p.moveTo(X, Y);
  });
  p.closePath();
  return chemin(p);
}

// ------------------------------------------------------------------------------------------------ supports
interface Plan {
  def: DefPanneau;
  al: Alea;
  age: number;
  /** découpe extérieure, en pixels */
  contour: Path2D;
  vis: [number, number][];
  rayonVis: number;
  marge: [number, number];
  decalque: boolean;
}

const FOND: Record<StylePanneau, string> = {
  email_blanc: '#e4ddca', email_bleu: '#1a3866', email_noir: '#151413', laiton_grave: '#a98438',
  fonte_relief: '#383431', fer_blanc_embouti: '#6e2a1f', peint_mur: '#7c3424', tole_pochoir: '#4a544e',
  livret_cuivre: '#a0603a',
};
const emaille = (s: StylePanneau) => s === 'email_blanc' || s === 'email_bleu' || s === 'email_noir';

function preparer(k: Calques, def: DefPanneau, brique: boolean): Plan {
  const al = hasard(graineDe(def.id, def.graine ?? 0));
  const age = def.age ?? 0.45;
  const { l, t, pxm } = k;
  const s = def.style;
  const petit = Math.min(l, t);
  const contour = new Path2D();
  const forme = def.forme ?? 'rect';
  if (forme === 'rond') contour.arc(l / 2, t / 2, petit / 2, 0, 7);
  else {
    const r = forme === 'arrondi' ? petit * 0.14 : emaille(s) || s === 'fer_blanc_embouti' || s === 'livret_cuivre' ? 0.006 * pxm : 0;
    contour.roundRect(0, 0, l, t, r);
  }
  const decalque = def.fond === null || (s === 'peint_mur' && !brique);

  const fixation = def.fixation ?? (s === 'peint_mur' ? 'aucune' : s === 'livret_cuivre' ? 'anneaux'
    : s === 'fer_blanc_embouti' || s === 'tole_pochoir' ? 'rivets' : 'vis');
  const rv = borne(Math.min(def.largeur, def.hauteur) * 0.028, 0.0028, 0.011) * pxm;
  const vis: [number, number][] = [];
  if ((fixation === 'vis' || fixation === 'rivets') && def.vis !== 'aucune') {
    const d = rv * 2.1;
    if (forme === 'rond') vis.push([l / 2 - petit / 2 + d, t / 2], [l / 2 + petit / 2 - d, t / 2]);
    else if (def.hauteur < 0.17 || def.largeur < 0.25) vis.push([d, t / 2], [l - d, t / 2]);
    else {
      vis.push([d, d], [l - d, d], [d, t - d], [l - d, t - d]);
      if (def.largeur > 1.3) vis.push([l / 2, d], [l / 2, t - d]);
    }
  }
  const retrait = s === 'fer_blanc_embouti' || (emaille(s) && def.cadre === 'filet') ? 0.11
    : s === 'laiton_grave' || s === 'fonte_relief' ? 0.1 : 0.065;
  let mx = Math.max(petit * Math.max(0.075, retrait), vis.length ? rv * 3.4 : 0);
  const my = Math.max(petit * retrait, vis.length ? rv * 1.5 : 0);
  if (forme === 'rond') mx = (l - petit) / 2 + petit * 0.15;
  const plan: Plan = { def, al, age, contour, vis, rayonVis: rv, marge: [mx, forme === 'rond' ? petit * 0.14 : my], decalque };

  if (!decalque) fondDe(k, plan);
  return plan;
}

function fondDe(k: Calques, plan: Plan): void {
  const { c, r, h, l, t, pxm } = k;
  const { def, al, age, contour } = plan;
  const s = def.style;
  const mm = pxm / 1000;
  const petit = Math.min(l, t);
  const fond = def.fond ?? FOND[s];
  for (const x of [c, r, h]) { x.save(); x.clip(contour); }

  if (s === 'peint_mur') {
    brique(k, al);
  } else if (s === 'laiton_grave' || s === 'livret_cuivre') {
    const g = c.createLinearGradient(0, 0, l * 0.4, t);
    g.addColorStop(0, teinte(fond, -0.22)); g.addColorStop(0.45, teinte(fond, 0.1)); g.addColorStop(1, teinte(fond, -0.3));
    c.fillStyle = g; c.fillRect(0, 0, l, t);
    r.fillStyle = rm(0.42, 0.95); r.fillRect(0, 0, l, t);
    // polissage au centre, là où passe le chiffon
    for (const [x, v] of [[c, 'rgba(255,226,150,0.42)'], [r, rm(0.2, 1, 0.95)]] as const) {
      x.save(); x.translate(l / 2, t / 2); x.scale(l * 0.55, t * 0.55);
      const p = x.createRadialGradient(0, 0, 0, 0, 0, 1);
      p.addColorStop(0, v); p.addColorStop(1, x === c ? 'rgba(255,226,150,0)' : rm(0.2, 1, 0));
      x.fillStyle = p; x.fillRect(-1, -1, 2, 2); x.restore();
    }
    // stries de brunissage
    for (let i = 0; i < t * 0.7; i++) {
      const y = al() * t, x0 = al() * l - l * 0.2;
      c.fillStyle = al() < 0.5 ? 'rgba(255,235,180,0.10)' : 'rgba(40,22,0,0.10)';
      c.fillRect(x0, y, l * (0.15 + al() * 0.6), 1);
    }
    taches(c, l, t, '#3c2410', 14, petit * 0.35, 0.3 * (0.5 + age), al);
    taches(c, l, t, s === 'livret_cuivre' ? '#3f7a66' : '#4c6a4e', Math.round(8 * age), petit * 0.16, 0.45, al);
  } else {
    c.fillStyle = fond; c.fillRect(0, 0, l, t);
    if (emaille(s)) {
      r.fillStyle = rm(0.17, 0); r.fillRect(0, 0, l, t);
      taches(c, l, t, s === 'email_blanc' ? '#8a7650' : '#000000', 10, petit * 0.6, 0.13, al);
    } else if (s === 'fonte_relief') {
      r.fillStyle = rm(0.62, 0.75); r.fillRect(0, 0, l, t);
      taches(c, l, t, '#0c0a09', 12, petit * 0.4, 0.45, al);
      taches(c, l, t, '#7a3c18', Math.round(14 * age), petit * 0.2, 0.4, al);
      grain(c, l, t, 0.22, 1.6, al); grain(h, l, t, 0.12, 2, al); grain(r, l, t, 0.06, 2, al);
    } else if (s === 'fer_blanc_embouti') {
      r.fillStyle = rm(0.42, 0.08); r.fillRect(0, 0, l, t);
      taches(c, l, t, '#000000', 10, petit * 0.5, 0.2, al);
      taches(c, l, t, '#d8c9a0', 6, petit * 0.5, 0.1, al);
    } else {
      r.fillStyle = rm(0.52, 0.25); r.fillRect(0, 0, l, t);
      taches(c, l, t, '#111111', 12, petit * 0.45, 0.25, al);
      taches(c, l, t, '#8a4a1e', Math.round(18 * age), petit * 0.14, 0.55, al);
      // rayures de manutention
      for (let i = 0; i < 26 * age; i++) {
        const x0 = al() * l, y0 = al() * t, a = al() * 6.3, d = petit * (0.04 + al() * 0.25);
        c.strokeStyle = 'rgba(205,200,190,0.28)'; c.lineWidth = Math.max(0.7, 0.5 * mm);
        c.beginPath(); c.moveTo(x0, y0); c.lineTo(x0 + Math.cos(a) * d, y0 + Math.sin(a) * d * 0.4); c.stroke();
      }
    }
  }
  grain(c, l, t, s === 'peint_mur' ? 0.16 : 0.07, 1, al);
  for (const x of [c, r, h]) x.restore();
}

/** appareil anglais : une assise de panneresses, une de boutisses */
function brique(k: Calques, al: Alea): void {
  const { c, r, h, l, t, pxm } = k;
  const mm = pxm / 1000;
  const hb = 65 * mm, lb = 215 * mm, j = Math.max(1, 10 * mm);
  c.fillStyle = '#4b423a'; c.fillRect(0, 0, l, t);
  r.fillStyle = rm(0.95, 0); r.fillRect(0, 0, l, t);
  h.fillStyle = ht(-2.2); h.fillRect(0, 0, l, t);
  const tons = ['#6d3426', '#7a3a27', '#5f3027', '#824430', '#4f2b25', '#6a3a2e'];
  for (let rang = 0, y = -al() * hb; y < t; rang++, y += hb + j) {
    const long = rang % 2 ? (lb - j) / 2 : lb;
    for (let x = -lb + (rang % 2 ? long * 0.5 : 0) + al() * 3; x < l; x += long + j) {
      const ton = tons[Math.floor(al() * tons.length)]!;
      const q = new Path2D(); q.roundRect(x, y, long + al() * 2 - 1, hb + al() * 2 - 1, 3 * mm);
      c.fillStyle = teinte(ton, al() * 0.12 - 0.1); c.fill(q);
      h.fillStyle = ht(al() * 0.6 - 0.3); h.fill(q);
    }
  }
  taches(c, l, t, '#120d0a', 26, Math.min(l, t) * 0.25, 0.45, al);
  taches(c, l, t, '#c9bfae', 7, Math.min(l, t) * 0.18, 0.14, al);
  grain(h, l, t, 0.14, 2, al);
}

// ------------------------------------------------------------------------------------------------ pose de l'encre
/** pose une forme (lettre, filet, picto, flèche) selon la technique du support */
function encrer(k: Calques, plan: Plan, forme: Forme, couleur: string, cap: number): void {
  const mm = k.pxm / 1000;
  const b = borne(cap * 0.042, 0.35, Math.max(0.35, 2.4 * mm));
  const s = plan.def.style;
  switch (s) {
    case 'laiton_grave': {
      // lèvre claire sous la gravure, puis creux noirci ; trait engraissé, sinon les déliés se perdent au loin
      const gras = borne(cap * 0.022, 0.55, 1.6 * mm);
      poser(k, { c: cap < 30 ? 'rgba(255,230,160,0.4)' : 'rgba(255,230,160,0.65)' }, forme, gras, 0, Math.max(1, b * 0.8));
      poser(k, { h: ht(-0.3) }, forme, gras + b * 0.7);
      poser(k, { c: couleur, r: rm(0.62, 0.15), h: ht(-0.7) }, forme, gras);
      break;
    }
    case 'livret_cuivre':
      poser(k, { c: 'rgba(255,205,160,0.6)' }, forme, 0, 0, Math.max(1, b * 0.6));
      poser(k, { c: couleur, r: rm(0.6, 0.3), h: ht(-0.6) }, forme);
      break;
    case 'fonte_relief':
      poser(k, { c: 'rgba(0,0,0,0.6)' }, forme, b * 0.9, b * 0.8, b * 1.3);
      poser(k, { c: teinte(couleur, -0.55), r: rm(0.55, 0.8), h: ht(0.9) }, forme, b * 1.1);
      poser(k, { h: ht(1.7) }, forme, b * 0.4);
      poser(k, { c: couleur, r: rm(0.3, 0.95), h: ht(2.3) }, forme);
      break;
    case 'fer_blanc_embouti':
      poser(k, { c: 'rgba(0,0,0,0.5)' }, forme, b * 0.5, b * 0.7, b * 1.2);
      poser(k, { h: ht(0.45) }, forme, b * 1.4);
      poser(k, { c: 'rgba(196,196,186,0.55)', r: rm(0.35, 0.85, 0.7), h: ht(0.9) }, forme, b * 0.55);
      poser(k, { c: couleur, r: rm(0.4, 0.08), h: ht(1.3) }, forme);
      break;
    case 'tole_pochoir':
      poser(k, { c: rgba(couleur, 0.18) }, forme, b * 1.6);
      poser(k, { c: couleur, r: rm(0.55, 0), h: ht(0.12) }, forme);
      break;
    case 'peint_mur':
      poser(k, { c: 'rgba(30,14,8,0.45)' }, forme, b * 0.5, b, b * 1.2);
      poser(k, { c: rgba(couleur, 0.95), r: rm(0.72, 0, 0.9) }, forme);
      break;
    default:
      poser(k, { c: couleur, r: rm(0.2, 0), h: ht(0.12) }, forme);
  }
}

/** gravure à la pointe : trait tremblé qui met le support à nu */
function griffer(k: Calques, plan: Plan, lignes: [number, number][][], couleur: string, cap: number, ox: number, oy: number): void {
  const al = plan.al;
  const e = Math.max(1.1, cap * 0.085);
  const s = plan.def.style;
  const mur = s === 'peint_mur';
  for (const [decal, alpha, ep] of [[0, 1, 1], [1, 0.55, 0.45]] as const) {
    const p = new Path2D();
    const tremble = () => (al() - 0.5) * cap * 0.14;
    for (const l of lignes) {
      let px = 0, py = 0;
      l.forEach(([x, y], i) => {
        const X = ox + x + tremble() + decal * e * 0.6;
        const Y = oy + y + tremble() - decal * e * 0.3;
        if (!i) p.moveTo(X, Y);
        else p.quadraticCurveTo((px + X) / 2 + tremble(), (py + Y) / 2 + tremble(), X, Y);
        // la pointe dérape au bout du trait
        if (i === l.length - 1 && al() < 0.45) p.lineTo(X + (X - px) * 0.14, Y + (Y - py) * 0.14);
        px = X; py = Y;
      });
    }
    const trait: Forme = (x) => { x.lineWidth = e * ep; x.stroke(p); };
    if (!decal) poser(k, { c: 'rgba(0,0,0,0.6)' }, trait, 0, -e * 0.35, -e * 0.45);
    poser(k, { c: rgba(couleur, alpha), r: mur ? rm(0.9, 0) : rm(0.38, 0.8), h: ht(mur ? -0.8 : -0.4) }, trait);
  }
}

/** chiffres et lettres poinçonnés point par point dans le cuivre */
function poinconner(k: Calques, lignes: [number, number][][], couleur: string, cap: number, ox: number, oy: number): void {
  const r = Math.max(0.9, cap * 0.078);
  const pas = r * 2.05;
  for (const l of lignes) {
    for (let i = 1; i < l.length; i++) {
      const [x0, y0] = l[i - 1]!, [x1, y1] = l[i]!;
      const n = Math.max(1, Math.round(Math.hypot(x1 - x0, y1 - y0) / pas));
      for (let j = i > 1 ? 1 : 0; j <= n; j++) {
        const x = ox + x0 + ((x1 - x0) * j) / n, y = oy + y0 + ((y1 - y0) * j) / n;
        poser(k, { c: 'rgba(255,214,170,0.55)' }, disque(x, y + r * 0.55, r));
        poser(k, { c: couleur, r: rm(0.6, 0.3), h: ht(-0.8) }, disque(x, y, r));
      }
    }
  }
}

/** rangée de poinçons du livret : rond Ø 2, carré 2 × 2, fente 1 × 4, au pas de 3 mm */
function percer(k: Calques, trous: [number, number, number], cy: number, x0: number, x1: number): void {
  const mm = k.pxm / 1000;
  const sortes = [...Array<number>(trous[0]).fill(0), ...Array<number>(trous[1]).fill(1), ...Array<number>(trous[2]).fill(2)];
  const pas = Math.min(4.4 * mm, (x1 - x0) / Math.max(12, sortes.length));
  const u = pas / 3.6;
  sortes.forEach((s, i) => {
    const x = x0 + (i + 0.5) * pas;
    const f = s === 0 ? disque(x, cy, 1.25 * u) : s === 1 ? rectangle(x - 1.2 * u, cy - 1.2 * u, 2.4 * u, 2.4 * u)
      : rectangle(x - 0.65 * u, cy - 2.4 * u, 1.3 * u, 4.8 * u);
    poser(k, { c: 'rgba(255,215,170,0.8)' }, f, 0, 0, Math.max(1, u * 0.6));
    poser(k, { c: '#0d0705', r: rm(0.95, 0), h: ht(-2) }, f);
  });
}

// ------------------------------------------------------------------------------------------------ mise en page
/** espaces insécables et apostrophe française, à la composition seulement */
const typo = (s: string): string => s
  .replace(/ ([?!;:»])/g, '\u00a0$1').replace(/« /g, '«\u00a0')
  .replace(/'/g, '’').replace(/(\d) (\d{3})/g, '$1\u00a0$2');

const rapports = new Map<string, number>();
/** hauteur de capitale rapportée au corps, mesurée sur la police chargée */
function rapportCap(x: Ctx, famille: string): number {
  let v = rapports.get(famille);
  if (v === undefined) {
    x.font = `100px ${famille}`;
    v = x.measureText('H').actualBoundingBoxAscent / 100 || 0.7;
    rapports.set(famille, v);
  }
  return v;
}

interface Texte { forme: (x: number, base: number) => Forme; largeur: number }
function texteEn(c: Ctx, famille: string, corps: number, texte: string, approche: number): Texte {
  const font = `${corps}px ${famille}`;
  c.font = font;
  const sp = approche * corps;
  const lettres = [...texte];
  const decal = sp ? lettres.map((_, i) => c.measureText(lettres.slice(0, i).join('')).width + i * sp) : [0];
  const largeur = c.measureText(texte).width + sp * (lettres.length - 1);
  return {
    largeur,
    forme: (x0, base) => (x, gras) => {
      x.font = font; x.textBaseline = 'alphabetic'; x.textAlign = 'left';
      x.lineWidth = 2 * gras; x.miterLimit = 2;
      (sp ? lettres : [texte]).forEach((m, i) => {
        if (gras > 0) x.strokeText(m, x0 + decal[i]!, base);
        x.fillText(m, x0 + decal[i]!, base);
      });
    },
  };
}

const estTrait = (p: NomPolice): p is 'pointe' | 'poincon' => p === 'pointe' || p === 'poincon';

/** coupe en deux lignes équilibrées une phrase qui devrait être écrasée pour tenir */
function replier(c: Ctx, li: LignePanneau, cap: number, larg: number): LignePanneau[] {
  if (!li.texte || li.droite || li.approche || estTrait(li.police)) return [li];
  const [famille] = POLICES[li.police as keyof typeof POLICES];
  c.font = `${cap / rapportCap(c, famille)}px ${famille}`;
  const mesure = (t: string) => c.measureText(t).width;
  // un nombre reste avec son unité, la ponctuation double avec son mot
  const lie = li.texte.replace(/ ([/=]) /g, '\u00a0$1\u00a0').replace(/ ([?!;:»·])/g, '\u00a0$1').replace(/« /g, '«\u00a0')
    .replace(/(\d) (?=(?:th|TH|h|bar|kg|m|cm|V|W|s|min|°C|%|jours|heures|secondes)(?![\p{L}]))/gu, '$1\u00a0');
  if (mesure(lie) <= larg * 1.08) return [li];
  const mots = lie.split(' ');
  if (mots.length < 3) return [li];
  let mieux = 1, score = Infinity;
  for (let i = 1; i < mots.length; i++) {
    const a = mots.slice(0, i).join(' '), b = mots.slice(i).join(' ');
    const v = Math.max(mesure(a), mesure(b)) * (/[,.:;?!»·]$/.test(a) ? 0.72 : 1);
    if (v < score) { score = v; mieux = i; }
  }
  // pas de point médian pendu en fin de ligne
  const debut = mots.slice(0, mieux).join(' ').replace(/\u00a0·$/, '');
  return [{ ...li, texte: debut }, { ...li, texte: mots.slice(mieux).join(' ') }];
}
function hauteurLigne(li: LignePanneau): number {
  if (li.filet || li.picto || li.fleche) return li.filet ? 1 : 1.06;
  if (li.trous) return 1.7;
  return estTrait(li.police) ? 1.45 : 1.4;
}

/** largeur qu'occupe une ligne sans être resserrée, en pixels */
function largeurDe(c: Ctx, li: LignePanneau, cap: number): number {
  if (li.filet || li.trous) return 0;
  if (li.picto) return cap;
  if (li.fleche) return cap * (li.fleche === 'gauche' || li.fleche === 'droite' ? 3.4 : 1);
  if (estTrait(li.police)) return traitsDe(typo(li.texte), cap).largeur;
  const [famille] = POLICES[li.police];
  const corps = cap / rapportCap(c, famille);
  const app = li.approche ?? 0;
  const g = texteEn(c, famille, corps, typo(li.texte), app).largeur;
  return li.droite ? g + texteEn(c, famille, corps, typo(li.droite), app).largeur + cap * 0.9 : g;
}

/** tout grossir d'un même facteur (hiérarchie gardée) tant que chaque ligne tient sans être écrasée */
function ajuster(c: Ctx, def: DefPanneau, source: LignePanneau[], pxm: number, larg: number, haut: number): { lignes: LignePanneau[]; facteur: number } {
  const plier = (f: number) => source.flatMap((li) => replier(c, li, li.taille * pxm * f, larg));
  // le livret est poinçonné au pas de la machine : pas de grossissement
  if (def.style !== 'livret_cuivre') {
    for (let f = 1.6; f > 1.04; f -= 0.1) {
      const lignes = plier(f);
      const total = lignes.reduce((a, li) => a + li.taille * pxm * f * hauteurLigne(li), 0);
      if (total <= haut * 0.9 && lignes.every((li) => largeurDe(c, li, li.taille * pxm * f) <= larg * 0.98)) return { lignes, facteur: f };
    }
  }
  return { lignes: plier(1), facteur: 1 };
}

/** rend la plus petite capitale de texte réellement dessinée, en pixels */
function composer(k: Calques, plan: Plan): number {
  const { def } = plan;
  const { l, t, pxm, c } = k;
  let [x0, y0] = plan.marge;
  let x1 = l - x0;
  const y1 = t - y0;
  let lignes = [...def.lignes];

  // pictogramme d'enseigne : en colonne à gauche si le panneau est large, sinon en tête
  if (def.picto) {
    if (def.largeur / def.hauteur >= 1.25) {
      const s = Math.min((y1 - y0) * 0.62, (x1 - x0) * 0.2);
      encrer(k, plan, picto(def.picto, x0 + s * 0.55, t / 2, s), lignes[0]!.couleur, s * 0.2);
      x0 += s * 1.3;
    } else {
      lignes.unshift({ texte: '', taille: (def.hauteur * 0.24), police: 'gothique', couleur: lignes[0]!.couleur, picto: def.picto });
    }
  }

  const larg = x1 - x0, haut = y1 - y0;
  const ajuste = ajuster(c, def, lignes, pxm, larg, haut);
  lignes = ajuste.lignes;
  const tailles = lignes.map((li) => li.taille * pxm * ajuste.facteur);
  let capMin = Infinity;
  const total = lignes.reduce((a, li, i) => a + tailles[i]! * hauteurLigne(li), 0);
  const reduction = Math.min(1, haut / total);
  const libre = haut - total * reduction;
  const ecart = Math.min(libre / Math.max(1, lignes.length), tailles.reduce((a, b) => a + b, 0) / tailles.length * 0.55 * reduction);
  let y = y0 + (haut - total * reduction - ecart * (lignes.length - 1)) / 2;

  lignes.forEach((li, i) => {
    const cap = tailles[i]! * reduction;
    const bloc = cap * hauteurLigne(li);
    const milieu = y + bloc / 2;
    const cx = (x0 + x1) / 2;
    y += bloc + ecart;
    if (li.filet) {
      const e = Math.max(1, cap * 0.16);
      const d = larg * 0.04;
      if (li.filet === 'double') {
        encrer(k, plan, rectangle(x0 + d, milieu - e * 1.3, larg - 2 * d, e * 1.3), li.couleur, e * 4);
        encrer(k, plan, rectangle(x0 + d, milieu + e * 0.9, larg - 2 * d, e * 0.6), li.couleur, e * 4);
      } else encrer(k, plan, rectangle(x0 + d, milieu - e / 2, larg - 2 * d, e), li.couleur, e * 4);
    } else if (li.picto) {
      encrer(k, plan, picto(li.picto, cx, milieu, Math.min(cap, larg)), li.couleur, cap * 0.2);
    } else if (li.fleche) {
      encrer(k, plan, fleche(li.fleche, cx, milieu, cap), li.couleur, cap * 0.5);
    } else if (li.trous) {
      percer(k, li.trous, milieu, x0, x1);
    } else if (estTrait(li.police)) {
      const tremble = li.police === 'pointe' ? hasard(graineDe(def.id + li.texte)) : undefined;
      let tr = traitsDe(typo(li.texte), cap, tremble);
      let h = cap;
      if (tr.largeur > larg) { h = cap * (larg / tr.largeur); tr = traitsDe(typo(li.texte), h, tremble); }
      capMin = Math.min(capMin, h);
      const ox = cx - tr.largeur / 2, base = milieu + h / 2;
      if (li.police === 'pointe') griffer(k, plan, tr.lignes, li.couleur, h, ox, base);
      else poinconner(k, tr.lignes, li.couleur, h, ox, base);
    } else {
      const [famille] = POLICES[li.police as keyof typeof POLICES];
      let corps = cap / rapportCap(c, famille);
      const texte = typo(li.texte), droite = li.droite ? typo(li.droite) : '';
      const app = li.approche ?? 0;
      const mesure = () => {
        const g = texteEn(c, famille, corps, texte, app);
        const d = droite ? texteEn(c, famille, corps, droite, app) : null;
        return { g, d, w: g.largeur + (d ? d.largeur + cap * 0.9 : 0) };
      };
      let m = mesure();
      let serre = Math.min(1, larg / m.w);
      if (serre < 0.74) {
        corps *= serre / 0.74; serre = 0.74; m = mesure();
        serre = Math.min(1, larg / m.w);
      }
      const h = corps * rapportCap(c, famille);
      capMin = Math.min(capMin, h);
      const base = milieu + h / 2;
      // chasse resserrée autour de x0 ou du centre
      const ancre = droite ? x0 : cx;
      for (const x of [k.c, k.r, k.h]) { x.save(); x.translate(ancre, 0); x.scale(serre, 1); x.translate(-ancre, 0); }
      if (m.d) {
        const fin = x0 + larg / serre;
        encrer(k, plan, m.g.forme(x0, base), li.couleur, h);
        encrer(k, plan, m.d.forme(fin - m.d.largeur, base), li.couleur, h);
        const r = Math.max(0.8, h * 0.045);
        for (let x = x0 + m.g.largeur + h * 0.35; x < fin - m.d.largeur - h * 0.35; x += h * 0.34) {
          encrer(k, plan, disque(x, base - r, r), li.couleur, r * 6);
        }
      } else {
        encrer(k, plan, m.g.forme(cx - m.g.largeur / 2, base), li.couleur, h);
      }
      for (const x of [k.c, k.r, k.h]) x.restore();
    }
  });
  return capMin;
}

// ------------------------------------------------------------------------------------------------ cadres, usure, visserie
function cadre(k: Calques, plan: Plan): void {
  const { def, contour } = plan;
  if (plan.decalque || def.cadre === 'aucun' || def.style === 'peint_mur') return;
  const { l, t, pxm } = k;
  const mm = pxm / 1000;
  const petit = Math.min(l, t);
  const s = def.style;
  const bord = (retrait: number): Path2D => {
    const p = new Path2D();
    if (def.forme === 'rond') p.arc(l / 2, t / 2, petit / 2 - retrait, 0, 7);
    else p.roundRect(retrait, retrait, l - 2 * retrait, t - 2 * retrait, def.forme === 'arrondi' ? petit * 0.12 : retrait * 0.6);
    return p;
  };
  const trait = (p: Path2D, e: number): Forme => (x) => { x.lineWidth = e; x.stroke(p); };
  const clip = () => { for (const x of [k.c, k.r, k.h]) { x.save(); x.clip(contour); } };
  const fin = () => { for (const x of [k.c, k.r, k.h]) x.restore(); };
  clip();
  if (emaille(s)) {
    // chant : tôle nue là où l'émail s'arrête, puis bombé
    poser(k, { h: ht(-0.6) }, trait(contour, Math.max(3, 9 * mm)));
    poser(k, { c: '#2b211a', r: rm(0.7, 0.6), h: ht(-1.3) }, trait(contour, Math.max(2, 4 * mm)));
    if (def.cadre === 'filet') encrer(k, plan, trait(bord(petit * 0.055), Math.max(1.5, petit * 0.012)), def.lignes[0]!.couleur, petit * 0.02);
  } else if (s === 'laiton_grave') {
    const d = Math.max(3, petit * 0.035);
    encrer(k, plan, trait(bord(d), Math.max(1, petit * 0.008)), '#1f160a', petit * 0.03);
    if (petit > 90) encrer(k, plan, trait(bord(d + petit * 0.022), 1), '#1f160a', petit * 0.02);
    poser(k, { c: 'rgba(255,235,180,0.55)', h: ht(-0.8) }, trait(contour, Math.max(2, 3 * mm)));
  } else if (s === 'fonte_relief') {
    const e = Math.max(3, petit * 0.035), p = bord(e * 0.9);
    poser(k, { c: 'rgba(0,0,0,0.6)' }, trait(p, e * 1.5), 0, e * 0.3, e * 0.35);
    poser(k, { c: '#57514b', r: rm(0.45, 0.85), h: ht(1.4) }, trait(p, e));
    poser(k, { c: '#a59d92', r: rm(0.3, 0.95), h: ht(2.4) }, trait(p, e * 0.35));
  } else if (s === 'fer_blanc_embouti') {
    const e = Math.max(3, petit * 0.035);
    poser(k, { c: '#9d9d94', r: rm(0.36, 0.9) }, trait(contour, e));
    const p = bord(e * 1.25);
    poser(k, { c: 'rgba(0,0,0,0.45)' }, trait(p, e * 0.55), 0, 0, e * 0.25);
    poser(k, { h: ht(0.6) }, trait(p, e * 0.8));
    poser(k, { c: 'rgba(240,235,215,0.4)', h: ht(1.3) }, trait(p, e * 0.3));
  } else if (s === 'tole_pochoir') {
    poser(k, { c: 'rgba(0,0,0,0.45)', h: ht(-0.5) }, trait(contour, Math.max(3, 6 * mm)));
  } else if (s === 'livret_cuivre') {
    poser(k, { c: '#c99a45', r: rm(0.3, 1), h: ht(0.8) }, trait(contour, Math.max(3, 4 * mm)));
  }
  fin();
}

/** rouille qui descend sous un point */
function coulure(k: Calques, x: number, y: number, large: number, long: number, al: Alea, a: number): void {
  for (let i = 0; i < 3; i++) {
    const px = x + (al() - 0.5) * large, w = large * (0.18 + al() * 0.5), d = long * (0.35 + al() * 0.65);
    for (const [ctx, c0, c1] of [
      [k.c, `rgba(116,56,20,${a})`, 'rgba(116,56,20,0)'],
      [k.r, rm(0.75, 0.1, a), rm(0.75, 0.1, 0)],
    ] as const) {
      const g = ctx.createLinearGradient(0, y, 0, y + d);
      g.addColorStop(0, c0); g.addColorStop(1, c1);
      ctx.fillStyle = g;
      ctx.beginPath();
      ctx.moveTo(px - w / 2, y); ctx.lineTo(px + w / 2, y);
      ctx.lineTo(px + w * 0.18, y + d); ctx.lineTo(px - w * 0.18, y + d);
      ctx.fill();
    }
  }
}

/** éclat d'émail ou de peinture : halo de rouille, fer mis à nu */
function eclat(k: Calques, x: number, y: number, r: number, al: Alea): void {
  const graine = al() * 1e9;
  const forme = (f: number) => chemin(patate(x, y, r * f, hasard(graine), 13));
  poser(k, { c: 'rgba(132,66,22,0.75)', r: rm(0.6, 0.1), h: ht(-0.15) }, forme(1.35));
  poser(k, { c: 'rgba(235,230,215,0.35)' }, forme(1.08), 0, 0, -Math.max(0.6, r * 0.06));
  poser(k, { c: '#2a1d16', r: rm(0.72, 0.65), h: ht(-0.7) }, forme(1));
  poser(k, { c: 'rgba(140,72,30,0.8)', r: rm(0.85, 0.3) }, chemin(patate(x + r * 0.15, y + r * 0.15, r * 0.45, al, 9)));
}

function usure(k: Calques, plan: Plan): void {
  const { def, al, age, contour, rayonVis } = plan;
  const { c, r, h, l, t, pxm } = k;
  const mm = pxm / 1000;
  const s = def.style;
  const petit = Math.min(l, t);

  if (s === 'peint_mur') {
    if (!plan.decalque) taches(c, l, t, '#171310', 8, petit * 0.3, 0.3, al);
    return;
  }
  if (plan.decalque) return;
  for (const x of [c, r, h]) { x.save(); x.clip(contour); }

  if (emaille(s) || s === 'fer_blanc_embouti' || s === 'tole_pochoir') {
    const taille = Math.max(3, borne(petit * 0.028, 0, 14 * mm));
    // chocs sur les chants et les coins
    const n = Math.round(age * age * 14 + 1);
    for (let i = 0; i < n; i++) {
      const cote = Math.floor(al() * 4), u = al() < 0.4 ? (al() < 0.5 ? 0.02 : 0.98) : al();
      const x = cote < 2 ? u * l : cote === 2 ? 0 : l;
      const y = cote >= 2 ? u * t : cote === 0 ? 0 : t;
      eclat(k, x, y, taille * (0.4 + al() * al() * 1.6), al);
      if (al() < 0.25 && y < t * 0.3) coulure(k, x, y, taille, t * 0.4, al, 0.4 * age);
    }
    // gravillons en plein champ, rares
    for (let i = 0; i < age * 3 - 0.8; i++) eclat(k, al() * l, al() * t, taille * (0.15 + al() * 0.3), al);
  }
  for (const [x, y] of plan.vis) {
    if (s !== 'laiton_grave' && s !== 'fonte_relief' && al() < 0.25 + age) eclat(k, x, y, rayonVis * (1.2 + al() * age), al);
    if (al() < 0.35 + age) coulure(k, x, y + rayonVis * 0.6, rayonVis * 2, t * (0.12 + age * 0.5), al, 0.25 + age * 0.45);
  }
  // suie tombée d'en haut, crasse ramassée en bas
  for (const [a, b, force] of [[0, t * 0.3, 0.3], [t, t * 0.72, 0.4]] as const) {
    const g = c.createLinearGradient(0, a, 0, b);
    g.addColorStop(0, `rgba(20,15,10,${force * age})`); g.addColorStop(1, 'rgba(20,15,10,0)');
    c.fillStyle = g; c.fillRect(0, Math.min(a, b), l, Math.abs(a - b));
  }
  // mouchetures
  for (let i = 0; i < (l * t) / 900 * age; i++) {
    c.fillStyle = al() < 0.7 ? 'rgba(25,16,8,0.45)' : 'rgba(150,80,30,0.5)';
    const d = al() * al() * 2.4 + 0.5;
    c.fillRect(al() * l, al() * t, d, d);
  }
  for (const x of [c, r, h]) x.restore();
}

function visserie(k: Calques, plan: Plan): void {
  const { def, al, rayonVis: rv } = plan;
  if (plan.decalque) return;
  const s = def.style;
  const rivet = (def.fixation ?? '') === 'rivets' || (!def.fixation && (s === 'fer_blanc_embouti' || s === 'tole_pochoir'));
  const carree = def.vis === 'carree' || s === 'fonte_relief';
  const ton = s === 'laiton_grave' ? '#b8904a' : s === 'fonte_relief' ? '#8a837a' : '#8f8a80';
  for (const [x, y] of plan.vis) {
    poser(k, { c: 'rgba(0,0,0,0.55)' }, disque(x + rv * 0.2, y + rv * 0.3, rv * 1.3));
    poser(k, { c: '#1d1712', r: rm(0.7, 0.5), h: ht(-0.6) }, disque(x, y, rv * 1.22));
    const g = k.c.createRadialGradient(x - rv * 0.35, y - rv * 0.4, 0, x, y, rv * 1.1);
    g.addColorStop(0, teinte(ton, 0.55)); g.addColorStop(0.55, ton); g.addColorStop(1, teinte(ton, -0.6));
    poser(k, { c: g, r: rm(0.34, 0.95), h: ht(1.0) }, disque(x, y, rv));
    poser(k, { h: ht(1.7) }, disque(x, y, rv * 0.6));
    if (rivet) continue;
    if (carree) {
      const a = rv * 0.42;
      poser(k, { c: '#14100c', r: rm(0.8, 0.3), h: ht(0.1) }, rectangle(x - a, y - a, 2 * a, 2 * a));
    } else {
      const a = al() * Math.PI, p = new Path2D();
      p.moveTo(x - Math.cos(a) * rv * 0.92, y - Math.sin(a) * rv * 0.92);
      p.lineTo(x + Math.cos(a) * rv * 0.92, y + Math.sin(a) * rv * 0.92);
      poser(k, { c: '#14100c', r: rm(0.8, 0.3), h: ht(0.2) }, (ctx) => { ctx.lineWidth = rv * 0.3; ctx.stroke(p); });
    }
  }
  if (s === 'livret_cuivre' && (def.fixation ?? 'anneaux') === 'anneaux') {
    for (const v of [0.22, 0.78]) {
      const x = plan.marge[0] * 0.5, y = k.t * v, a = plan.marge[0] * 0.3;
      poser(k, { c: '#0d0705', r: rm(0.95, 0), h: ht(-2) }, disque(x, y, a));
      const p = new Path2D(); p.ellipse(x - a, y, a * 1.5, a * 0.55, 0, 0, 7);
      poser(k, { c: '#8f8a80', r: rm(0.3, 0.95), h: ht(2) }, (ctx) => { ctx.lineWidth = a * 0.55; ctx.stroke(p); });
    }
  }
}

/** réclame peinte : fond appliqué à la brosse, lettres, puis délavage qui rend la brique */
function peindreMur(k: Calques, plan: Plan): number {
  const { def, al, age } = plan;
  const { l, t, pxm } = k;
  const mm = pxm / 1000;
  const [cc, c] = toile(l, t), [cr, r] = toile(l, t), [, h] = toile(l, t);
  const couche: Calques = { c, r, h, l, t, pxm };
  const fond = def.fond;
  if (fond !== null) {
    const m = 30 * mm;
    const a = hasard(graineDe(def.id, 7));
    const p = new Path2D();
    const pts: [number, number][] = [];
    for (let i = 0; i <= 10; i++) pts.push([m + (i / 10) * (l - 2 * m), m + a() * m * 0.5]);
    for (let i = 10; i >= 0; i--) pts.push([m + (i / 10) * (l - 2 * m), t - m - a() * m * 0.5]);
    pts.forEach(([x, y], i) => { if (i) p.lineTo(x, y); else p.moveTo(x, y); });
    p.closePath();
    const couleur = fond ?? FOND.peint_mur;
    poser(couche, { c: couleur, r: rm(0.75, 0) }, chemin(p));
    c.save(); c.clip(p);
    // coups de brosse
    for (let i = 0; i < t / 3; i++) {
      c.fillStyle = al() < 0.5 ? 'rgba(255,240,220,0.05)' : 'rgba(0,0,0,0.07)';
      c.fillRect(al() * l - l * 0.3, al() * t, l * (0.2 + al() * 0.6), 1 + al() * 9 * mm);
    }
    c.restore();
    const f = new Path2D(); f.rect(m * 2.1, m * 2.1, l - m * 4.2, t - m * 4.2);
    poser(couche, { c: rgba(def.lignes[0]!.couleur, 0.85) }, (x) => { x.lineWidth = 8 * mm; x.stroke(f); });
    plan.marge = [Math.max(plan.marge[0], m * 3), Math.max(plan.marge[1], m * 2.8)];
  }
  const capMin = composer(couche, plan);

  // délavage : écailles, joints qui boivent la peinture, pluie
  for (const x of [c, r]) {
    const a = hasard(graineDe(def.id, 11));
    x.globalCompositeOperation = 'destination-out';
    for (let i = 0; i < age * 150; i++) {
      x.fillStyle = `rgba(0,0,0,${0.25 + a() * 0.6})`;
      x.fill(patate(a() * l, a() * t, (6 + a() * a() * 70) * mm, a, 12, 0.6));
    }
    for (let i = 0; i < l * t / 500 * age; i++) {
      x.fillStyle = `rgba(0,0,0,${0.3 + a() * 0.6})`;
      const d = a() * a() * 6 * mm + 1;
      x.fillRect(a() * l, a() * t, d, d * 0.7);
    }
    for (let i = 0; i < 14; i++) {
      const px = a() * l, w = (10 + a() * 60) * mm;
      x.fillStyle = `rgba(0,0,0,${0.12 * age})`;
      x.fillRect(px, a() * t * 0.5, w, t);
    }
    x.globalCompositeOperation = 'source-over';
  }
  if (!plan.decalque) {
    // les joints restent visibles sous la peinture
    const [masque, mc] = toile(l, t, true);
    mc.drawImage(k.h.canvas, 0, 0);
    const img = mc.getImageData(0, 0, l, t);
    for (let i = 0; i < img.data.length; i += 4) {
      const joint = img.data[i]! < 70;
      img.data[i + 3] = joint ? 60 : 0;
    }
    mc.putImageData(img, 0, 0);
    c.globalCompositeOperation = 'destination-out';
    c.drawImage(masque, 0, 0);
    c.globalCompositeOperation = 'source-over';
  }
  k.c.save(); k.c.globalAlpha = 0.96 - age * 0.14; k.c.drawImage(cc, 0, 0); k.c.restore();
  k.r.drawImage(cr, 0, 0);
  return capMin;
}

function dessiner(k: Calques, def: DefPanneau, brique_: boolean): { transparent: boolean; decalque: boolean; capMin: number } {
  const plan = preparer(k, def, brique_);
  let capMin: number;
  if (def.style === 'peint_mur') {
    capMin = def.lignes.some((li) => li.police === 'pointe') ? composer(k, plan) : peindreMur(k, plan);
  } else {
    cadre(k, plan);
    capMin = composer(k, plan);
  }
  usure(k, plan);
  visserie(k, plan);
  const transparent = plan.decalque || (def.forme ?? 'rect') !== 'rect' || def.style === 'livret_cuivre'
    || def.style === 'fer_blanc_embouti' || emaille(def.style);
  return { transparent, decalque: plan.decalque, capMin: capMin / k.pxm };
}

// ------------------------------------------------------------------------------------------------ atlas
const DENSITE: Record<StylePanneau, number> = {
  email_blanc: 700, email_bleu: 650, email_noir: 700, laiton_grave: 1500, fonte_relief: 900,
  fer_blanc_embouti: 700, peint_mur: 280, tole_pochoir: 700, livret_cuivre: 3600,
};

/** pixels par mètre : assez pour le plus petit texte, sans dépasser 1100 px de côté */
function densiteDe(def: DefPanneau): number {
  const textes = def.lignes.filter((li) => li.texte).map((li) => li.taille);
  const petit = textes.length ? Math.min(...textes) : 0.02;
  return Math.min(Math.max(DENSITE[def.style], 15 / petit), 1100 / Math.max(def.largeur, def.hauteur));
}

const GOUTTIERE = 6;

export async function composerPanneaux(donnees: DonneesPanneaux, options: OptionsPanneaux = {}): Promise<AtlasPanneaux> {
  await chargerPolices(options.polices);
  const taille = options.modeLeger ? 2048 : 4096;
  const facteur = (options.modeLeger ? 0.5 : 1) * (options.densite ?? 1);

  // placement en étagères, les plus hauts d'abord
  const placer = (f: number) => {
    const boites = donnees.panneaux.map((def) => {
      let pxm = densiteDe(def) * f;
      pxm = Math.min(pxm, (taille - 2 * GOUTTIERE) / Math.max(def.largeur, def.hauteur));
      return { def, pxm, l: Math.max(8, Math.round(def.largeur * pxm)), t: Math.max(8, Math.round(def.hauteur * pxm)), x: 0, y: 0, page: 0 };
    }).sort((a, b) => b.t - a.t || b.l - a.l);
    const etageres: { page: number; x: number; y: number; t: number }[] = [];
    let pages = 1, bas = 0;
    for (const b of boites) {
      const L = b.l + 2 * GOUTTIERE, T = b.t + 2 * GOUTTIERE;
      let e = etageres.find((s) => s.x + L <= taille && T <= s.t);
      if (!e) {
        if (bas + T > taille) { pages++; bas = 0; }
        e = { page: pages - 1, x: 0, y: bas, t: T };
        etageres.push(e);
        bas += T;
      }
      b.x = e.x + GOUTTIERE; b.y = e.y + GOUTTIERE; b.page = e.page;
      e.x += L;
    }
    return { boites, pages, reste: bas / taille };
  };
  // une page à peine entamée coûte autant qu'une pleine : resserrer un peu la densité pour l'éviter
  let plan = placer(facteur);
  for (let f = facteur * 0.96; f > facteur * 0.87 && plan.pages > 1 && plan.reste < 0.15; f *= 0.96) {
    const essai = placer(f);
    if (essai.pages < plan.pages) plan = essai;
  }
  const { boites, pages } = plan;

  const atlas: AtlasPanneaux = { pages: [], panneaux: new Map(), liste: [] };
  const ctxs: Ctx[][] = [];
  for (let i = 0; i < pages; i++) {
    const [couleur, c] = toile(taille, taille), [rugositeMetal, r] = toile(taille, taille), [hauteur, h] = toile(taille, taille, true);
    r.fillStyle = rm(0.8, 0); r.fillRect(0, 0, taille, taille);
    h.fillStyle = ht(0); h.fillRect(0, 0, taille, taille);
    atlas.pages.push({ couleur, rugositeMetal, hauteur, taille });
    ctxs.push([c, r, h]);
    await new Promise<void>((ok) => setTimeout(ok, 0));
  }

  let fait = 0;
  let reprise = performance.now();
  for (const b of boites) {
    const { def, l, t, x, y } = b;
    const [cc, c] = toile(l, t), [cr, r] = toile(l, t), [ch, h] = toile(l, t);
    r.fillStyle = rm(0.8, 0); r.fillRect(0, 0, l, t);
    h.fillStyle = ht(0); h.fillRect(0, 0, l, t);
    const nature = dessiner({ c, r, h, l, t, pxm: b.pxm }, def, options.brique ?? true);
    [cc, cr, ch].forEach((src, i) => {
      const dest = ctxs[b.page]![i]!;
      const g = GOUTTIERE - 1;
      // débord des bords pour les niveaux de mipmap
      dest.drawImage(src, 0, 0, 1, t, x - g, y, g, t);
      dest.drawImage(src, l - 1, 0, 1, t, x + l, y, g, t);
      dest.drawImage(src, 0, 0, l, 1, x, y - g, l, g);
      dest.drawImage(src, 0, t - 1, l, 1, x, y + t, l, g);
      dest.drawImage(src, x, y);
    });
    const p: Panneau = {
      id: def.id, page: b.page, largeur: def.largeur, hauteur: def.hauteur, pxParMetre: b.pxm, ...nature, def,
      px: { x, y, largeur: l, hauteur: t },
      uv: { u0: x / taille, v0: 1 - (y + t) / taille, u1: (x + l) / taille, v1: 1 - y / taille },
    };
    atlas.panneaux.set(def.id, p);
    fait++;
    options.progres?.(fait, boites.length);
    // rendre la main au navigateur sans geler l'image
    if (performance.now() - reprise > 12) {
      await new Promise<void>((ok) => setTimeout(ok, 0));
      reprise = performance.now();
    }
  }
  atlas.liste = donnees.panneaux.map((d) => atlas.panneaux.get(d.id)!);
  return atlas;
}

/** attribut uv d'un PlaneGeometry à un segment (haut gauche, haut droit, bas gauche, bas droit) */
export function uvPlan(p: Panneau): Float32Array {
  const { u0, v0, u1, v1 } = p.uv;
  return new Float32Array([u0, v1, u1, v1, u0, v0, u1, v0]);
}

/** carte de normales OpenGL (+Y) d'une page, calculée d'après sa hauteur */
export function normaleDepuisHauteur(atlas: AtlasPanneaux, page: number, force = 1): HTMLCanvasElement {
  const { hauteur, taille } = atlas.pages[page]!;
  const [sortie, x] = toile(taille, taille);
  x.fillStyle = 'rgb(128,128,255)';
  x.fillRect(0, 0, taille, taille);
  const lecture = hauteur.getContext('2d')!;
  for (const p of atlas.panneaux.values()) {
    if (p.page !== page) continue;
    const { x: px, y: py, largeur: l, hauteur: t } = p.px;
    const src = lecture.getImageData(px, py, l, t).data;
    const img = x.createImageData(l, t);
    // pente en mm par mm : différence centrée sur deux pixels
    const k = (force * p.pxParMetre) / 1000 / NIVEAUX_PAR_MM / 2;
    for (let j = 0; j < t; j++) {
      const haut = Math.max(0, j - 1) * l, bas = Math.min(t - 1, j + 1) * l, rang = j * l;
      for (let i = 0; i < l; i++) {
        const dx = (src[(rang + Math.min(l - 1, i + 1)) * 4]! - src[(rang + Math.max(0, i - 1)) * 4]!) * k;
        const dy = (src[(bas + i) * 4]! - src[(haut + i) * 4]!) * k;
        const n = 127.5 / Math.sqrt(dx * dx + dy * dy + 1);
        const o = (rang + i) * 4;
        img.data[o] = 127.5 - dx * n;
        img.data[o + 1] = 127.5 + dy * n;
        img.data[o + 2] = 127.5 + n;
        img.data[o + 3] = 255;
      }
    }
    x.putImageData(img, px, py);
  }
  return sortie;
}
