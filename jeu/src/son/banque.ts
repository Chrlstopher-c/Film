// Banque de tampons : tout est calculé au démarrage, par petites tranches, ou à la demande.
import { Alea, graineDe, normalise, sansContinu } from './dsp';
import { COUPS } from './catalogue';
import type { NomCoup } from './catalogue';
import { MATIERES } from './matieres';
import type { NomMatiere } from './matieres';
import { VOIX, synthetiserVoix } from './voix';

// bribes courtes : la synthèse de voix est le calcul le plus cher de la banque
const MURMURES = ['le joint', 'deux thermes', 'il gèle', 'ta hanche', 'qui a la clé ?', 'pas plus'];
const PARLEURS = ['jarre', 'chauffeur', 'coursier', 'porte', 'postier', 'veilleur'] as const;

export class Banque {
  private coups = new Map<string, AudioBuffer>();
  private matieres = new Map<NomMatiere, AudioBuffer>();
  private murmures: AudioBuffer[] = [];
  private attente: Promise<void> | null = null;
  private derniers = new Map<NomCoup, number>();
  /** Temps de calcul cumulé, en millisecondes. */
  calcul = 0;
  readonly ctx: BaseAudioContext;
  readonly graine: number;

  constructor(ctx: BaseAudioContext, graine = 417) {
    this.ctx = ctx;
    this.graine = graine;
  }

  private range(donnees: Float32Array): AudioBuffer {
    const b = this.ctx.createBuffer(1, donnees.length, this.ctx.sampleRate);
    b.getChannelData(0).set(donnees);
    return b;
  }

  private chrono<T>(f: () => T): T {
    const t = performance.now();
    const r = f();
    this.calcul += performance.now() - t;
    return r;
  }

  /** Variante `v` d'un son percussif (classe de poids `c` pour les pas). */
  coup(nom: NomCoup, v: number, c = 0): AudioBuffer {
    const fiche = COUPS[nom];
    const classe = Math.min(c, fiche.recettes.length - 1);
    const cle = `${nom}:${classe}:${v % fiche.variantes}`;
    let b = this.coups.get(cle);
    if (!b) {
      b = this.chrono(() => {
        const sr = this.ctx.sampleRate;
        const s = fiche.recettes[classe]!(sr, new Alea(graineDe(cle) + this.graine), v % fiche.variantes);
        return this.range(normalise(sansContinu(s, sr), fiche.crete));
      });
      this.coups.set(cle, b);
    }
    return b;
  }

  /** Une variante au hasard, jamais deux fois la même de suite (sinon le pas devient une mitraille). */
  tirer(nom: NomCoup, al: Alea, c = 0): AudioBuffer {
    const n = COUPS[nom].variantes;
    const avant = this.derniers.get(nom);
    let v = al.entier(avant === undefined || n < 2 ? n : n - 1);
    if (avant !== undefined && n > 1 && v >= avant) v++;
    this.derniers.set(nom, v);
    return this.coup(nom, v, c);
  }

  matiere(nom: NomMatiere): AudioBuffer {
    let b = this.matieres.get(nom);
    if (!b) {
      b = this.chrono(() => this.range(MATIERES[nom](this.ctx.sampleRate, new Alea(graineDe(nom) + this.graine))));
      this.matieres.set(nom, b);
    }
    return b;
  }

  /** Bribes de conversation pour les foules. */
  murmure(i: number): AudioBuffer {
    const k = i % MURMURES.length;
    let b = this.murmures[k];
    if (!b) {
      b = this.chrono(() => this.range(synthetiserVoix(MURMURES[k]!, VOIX[PARLEURS[k % PARLEURS.length]!], this.ctx.sampleRate, k).signal));
      this.murmures[k] = b;
    }
    return b;
  }

  private travaux(): (() => void)[] {
    const t: (() => void)[] = [];
    // d'abord ce qu'on entend dès la première seconde
    for (const m of Object.keys(MATIERES) as NomMatiere[]) t.push(() => void this.matiere(m));
    const noms = (Object.keys(COUPS) as NomCoup[]).sort((a, b) => COUPS[b].priorite - COUPS[a].priorite);
    for (let v = 0; v < 8; v++) {
      for (const n of v === 0 ? noms : noms.filter((x) => v < COUPS[x].variantes)) {
        for (let c = 0; c < COUPS[n].recettes.length; c++) t.push(() => void this.coup(n, v, c));
      }
    }
    for (let i = 0; i < MURMURES.length; i++) t.push(() => void this.murmure(i));
    return t;
  }

  /** Calcule toute la banque sans bloquer l'image : au plus `tranche` ms de suite. */
  preparer(tranche = 10): Promise<void> {
    if (this.attente) return this.attente;
    const file = this.travaux();
    let i = 0;
    this.attente = new Promise((fini) => {
      const avance = (): void => {
        const t = performance.now();
        do { file[i++]!(); } while (i < file.length && performance.now() - t < tranche);
        if (i < file.length) setTimeout(avance, 0);
        else fini();
      };
      setTimeout(avance, 0);
    });
    return this.attente;
  }
}
