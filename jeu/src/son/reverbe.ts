// Réverbérations calculées : rue, halle, galerie, salle, tuyau.
import { Alea, ajoute, bruit, filtre, gain, graineDe, vide } from './dsp';
import type { Signal } from './dsp';

export type Lieu = 'rue' | 'halle' | 'galerie' | 'salle' | 'tuyau';
export const LIEUX: Lieu[] = ['rue', 'halle', 'galerie', 'salle', 'tuyau'];

interface Forme {
  duree: number;
  /** Durées de chute des graves et des aigus. */
  grave: number;
  aigu: number;
  /** Retard avant la queue diffuse, et temps qu'elle met à s'installer. */
  attente: number;
  montee: number;
  diffus: number;
  /** Échos distincts : retard (s), niveau, filtre passe-bas (Hz). */
  echos: (al: Alea) => [number, number, number][];
  retour: number;
}

const epars = (al: Alea, n: number, de: number, a: number, g: number, f: number): [number, number, number][] =>
  Array.from({ length: n }, () => { const t = al.entre(de, a); return [t, g * al.entre(0.4, 1) * (de / t) ** 0.5 * (al.suivant() < 0.5 ? -1 : 1), f * al.entre(0.6, 1.4)]; });

const FORMES: Record<Lieu, Forme> = {
  // ciel ouvert entre deux façades : des claques nettes, peu de queue
  rue: { duree: 1.5, grave: 1.3, aigu: 0.5, attente: 0.045, montee: 0.06, diffus: 0.16, retour: 0.8,
    echos: (al) => [[0.017, 0.55, 5200], [0.041, -0.42, 3800], [0.071, 0.36, 4200], [0.083, -0.24, 2600], [0.139, 0.2, 2800], ...epars(al, 9, 0.03, 0.32, 0.14, 3000)] },
  halle: { duree: 3.8, grave: 3.6, aigu: 1.5, attente: 0.038, montee: 0.11, diffus: 0.55, retour: 0.85,
    echos: (al) => epars(al, 18, 0.022, 0.16, 0.3, 4200) },
  // boyau de brique : écho battant entre deux parois à 4 m
  galerie: { duree: 2.9, grave: 2.6, aigu: 0.9, attente: 0.03, montee: 0.05, diffus: 0.4, retour: 0.9,
    echos: (al) => Array.from({ length: 22 }, (_, i): [number, number, number] => [0.0235 * (i + 1) * al.autour(0.012), 0.5 * Math.pow(0.86, i) * (i % 2 ? -1 : 1), 4200 * Math.pow(0.93, i)]) },
  salle: { duree: 0.75, grave: 0.6, aigu: 0.3, attente: 0.008, montee: 0.012, diffus: 0.42, retour: 0.8,
    echos: (al) => epars(al, 12, 0.004, 0.04, 0.45, 5200) },
  // 3 m de conduite : un peigne métallique
  tuyau: { duree: 1.7, grave: 1.5, aigu: 0.9, attente: 0.02, montee: 0.03, diffus: 0.08, retour: 0.9,
    echos: (al) => Array.from({ length: 80 }, (_, i): [number, number, number] => [0.0174 * (i + 1) * al.autour(0.0015), 0.7 * Math.pow(0.935, i) * (i % 2 ? -1 : 1), 6000 * Math.pow(0.975, i) + 500]) },
};

function voie(lieu: Lieu, sr: number, al: Alea): Signal {
  const f = FORMES[lieu];
  const s = vide(sr, f.duree);
  const queue = bruit(s.length, al);
  const haut = queue.slice();
  filtre(queue, sr, 'bas', 1400, 0.6);
  filtre(haut, sr, 'haut', 1400, 0.6);
  filtre(haut, sr, 'bas', 7500, 0.6);
  for (let i = 0; i < s.length; i++) {
    const t = i / sr - f.attente;
    if (t < 0) continue;
    const m = Math.min(1, t / f.montee);
    s[i] = f.diffus * m * (queue[i]! * Math.exp((-6.9 * t) / f.grave) + 0.7 * haut[i]! * Math.exp((-6.9 * t) / f.aigu));
  }
  for (const [t, g, fc] of f.echos(al)) {
    const e = vide(sr, 0.006);
    e[0] = g;
    filtre(e, sr, 'bas', fc, 0.6);
    ajoute(s, e, sr, t, 3);
  }
  filtre(s, sr, 'haut', 90, 0.7);
  return s;
}

/** Réponse impulsionnelle stéréo, d'énergie normée. */
export function reponse(lieu: Lieu, sr: number, graine = 417): [Signal, Signal] {
  const paire = [0, 1].map((c) => voie(lieu, sr, new Alea(graineDe(lieu) + graine + c * 977))) as [Signal, Signal];
  let e = 0;
  for (const s of paire) for (let i = 0; i < s.length; i++) e += s[i]! * s[i]!;
  const k = FORMES[lieu].retour / Math.sqrt(e / 2);
  for (const s of paire) gain(s, k);
  return paire;
}

/** Une seule convolution active à la fois, avec fondu quand on change de lieu. */
export class Reverbe {
  readonly entree: GainNode;
  lieu: Lieu | null = null;
  private readonly ctx: BaseAudioContext;
  private readonly sortie: AudioNode;
  private readonly convs = new Map<Lieu, { conv: ConvolverNode; niveau: GainNode; branche: boolean; minuteur: ReturnType<typeof setTimeout> | null }>();

  constructor(ctx: BaseAudioContext, sortie: AudioNode) {
    this.ctx = ctx;
    this.sortie = sortie;
    this.entree = ctx.createGain();
  }

  preparer(lieu: Lieu): { conv: ConvolverNode; niveau: GainNode; branche: boolean; minuteur: ReturnType<typeof setTimeout> | null } {
    let c = this.convs.get(lieu);
    if (!c) {
      const [g, d] = reponse(lieu, this.ctx.sampleRate);
      const tampon = this.ctx.createBuffer(2, g.length, this.ctx.sampleRate);
      tampon.getChannelData(0).set(g);
      tampon.getChannelData(1).set(d);
      const conv = this.ctx.createConvolver();
      conv.normalize = false;
      conv.buffer = tampon;
      const niveau = this.ctx.createGain();
      niveau.gain.value = 0;
      conv.connect(niveau);
      niveau.connect(this.sortie);
      c = { conv, niveau, branche: false, minuteur: null };
      this.convs.set(lieu, c);
    }
    return c;
  }

  changer(lieu: Lieu, t: number): void {
    if (lieu === this.lieu) return;
    const ancien = this.lieu;
    this.lieu = lieu;
    const neuf = this.preparer(lieu);
    if (neuf.minuteur) clearTimeout(neuf.minuteur);
    if (!neuf.branche) { this.entree.connect(neuf.conv); neuf.branche = true; }
    neuf.niveau.gain.setTargetAtTime(1, t, ancien ? 0.3 : 0.001);
    if (!ancien) neuf.niveau.gain.value = 1;
    const vieux = ancien ? this.convs.get(ancien) : undefined;
    if (vieux) {
      vieux.niveau.gain.setTargetAtTime(0, t, 0.3);
      // on débranche une fois la queue éteinte, pour ne pas payer deux convolutions
      vieux.minuteur = setTimeout(() => { if (vieux.branche) { this.entree.disconnect(vieux.conv); vieux.branche = false; } }, 2500);
    }
  }
}
