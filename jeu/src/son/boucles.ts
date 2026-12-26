// Les nappes : sons qui durent. Chacune superpose des matières filtrées, secouées au hasard,
// et des chocs programmés avec une cadence irrégulière. Rien ne revient à l'identique.
import { Alea } from './dsp';
import type { Banque } from './banque';
import { COUPS } from './catalogue';
import type { FicheCoup, NomCoup } from './catalogue';
import type { NomMatiere } from './matieres';

export type NomNappe = 'jet_vapeur' | 'fuite' | 'piston' | 'bielle' | 'engrenage' | 'echappement' | 'treuil' | 'dynamo' | 'foyer'
  | 'arc_electrique' | 'verin' | 'volant_vanne' | 'foule' | 'vent' | 'grondement' | 'conduites' | 'lointain';

export interface Reglages {
  /** Répétitions par seconde : coups de piston, tours, dents, battements, pas. */
  cadence?: number;
  /** 0 à 1 : force, pression, ouverture. */
  intensite?: number;
  /** Multiplicateur de hauteur. */
  hauteur?: number;
  /** Masse en kilos (pas). */
  poids?: number;
}

export interface Nappe {
  /** Programme tout ce qui commence avant `jusqua` (secondes du contexte). */
  programmer(jusqua: number): void;
  regler(r: Reglages, t: number): void;
  /** Coupe les sources continues à l'instant `t`. */
  arreter(t: number): void;
}

export interface Poste {
  ctx: BaseAudioContext;
  sortie: AudioNode;
  banque: Banque;
  alea: Alea;
  t0: number;
  reglages: Reglages;
}

/** Outils communs à toutes les nappes. */
class Atelier {
  readonly ctx: BaseAudioContext;
  readonly al: Alea;
  private sources: AudioBufferSourceNode[] = [];
  private derive: number;
  readonly p: Poste;
  constructor(p: Poste) {
    this.p = p;
    this.ctx = p.ctx;
    this.al = p.alea;
    this.derive = p.t0;
  }

  /** Chaque boucle glisse un peu en hauteur, donc en phase : son motif ne retombe jamais au même endroit. */
  deriver(jusqua: number): void {
    if (this.derive < this.ctx.currentTime - 0.05) this.derive = this.ctx.currentTime;
    while (this.derive < jusqua) {
      for (const s of this.sources) s.detune.setTargetAtTime(this.al.entre(-90, 90), this.derive, 0.4);
      this.derive += this.al.entre(0.6, 1.8);
    }
  }

  gain(valeur: number, vers: AudioNode = this.p.sortie): GainNode {
    const g = this.ctx.createGain();
    g.gain.value = valeur;
    g.connect(vers);
    return g;
  }

  filtre(type: BiquadFilterType, f: number, q: number, vers: AudioNode): BiquadFilterNode {
    const n = this.ctx.createBiquadFilter();
    n.type = type;
    n.frequency.value = f;
    n.Q.value = q;
    n.connect(vers);
    return n;
  }

  pan(valeur: number, vers: AudioNode): StereoPannerNode {
    const n = this.ctx.createStereoPanner();
    n.pan.value = valeur;
    n.connect(vers);
    return n;
  }

  /** Matière en boucle, départ au hasard. */
  tourne(nom: NomMatiere, vitesse: number, vers: AudioNode): AudioBufferSourceNode {
    const s = this.ctx.createBufferSource();
    s.buffer = this.p.banque.matiere(nom);
    s.loop = true;
    s.playbackRate.value = vitesse * this.al.autour(0.05);
    s.connect(vers);
    s.start(this.p.t0, this.al.entre(0, s.buffer.duration));
    this.sources.push(s);
    return s;
  }

  /** Un choc à l'instant `t`. */
  choc(nom: NomCoup, t: number, gain: number, vitesse = 1, vers: AudioNode = this.p.sortie, classe = 0): void {
    const s = this.ctx.createBufferSource();
    s.buffer = this.p.banque.tirer(nom, this.al, classe);
    s.playbackRate.value = vitesse;
    const g = this.gain(gain * COUPS[nom].niveau, vers);
    s.connect(g);
    s.onended = () => g.disconnect();
    s.start(Math.max(t, this.ctx.currentTime));
  }

  couper(t: number): void {
    for (const s of this.sources) s.stop(t);
    this.sources = [];
  }
}

/** Fait errer un paramètre : une nouvelle cible à intervalles inégaux. */
class Errance {
  private t: number;
  base: number;
  private readonly param: AudioParam;
  private readonly al: Alea;
  private readonly ecart: number;
  private readonly pas: number;
  constructor(param: AudioParam, al: Alea, t0: number, base: number, ecart: number, pas: number) {
    this.param = param;
    this.al = al;
    this.t = t0;
    this.base = base;
    this.ecart = ecart;
    this.pas = pas;
    param.value = base;
  }
  avance(jusqua: number): void {
    while (this.t < jusqua) {
      this.param.setTargetAtTime(this.base * this.al.autour(this.ecart), this.t, this.pas * 0.35);
      this.t += this.pas * this.al.entre(0.4, 1.6);
    }
  }
}

/** Une horloge d'évènements irréguliers. */
class Battue {
  t: number;
  n = 0;
  constructor(t0: number) { this.t = t0; }
  avance(jusqua: number, maintenant: number, fait: (t: number, n: number) => number): void {
    // après un onglet en veille, on ne rejoue pas les coups manqués
    if (this.t < maintenant - 0.05) this.t = maintenant;
    while (this.t < jusqua) this.t += Math.max(0.004, fait(this.t, this.n++));
  }
}

const borne = (x: number | undefined, defaut: number, min: number, max: number): number => Math.min(max, Math.max(min, x ?? defaut));

type Fabrique = (a: Atelier, r: Reglages) => Omit<Nappe, 'arreter'>;

/** Nappe faite d'un son percussif répété à une cadence donnée. */
export function repetition(nom: NomCoup): (p: Poste) => Nappe {
  return habille((a, r) => {
    const fiche: FicheCoup = COUPS[nom];
    const b = new Battue(a.p.t0);
    let reg = { ...r };
    return {
      programmer(jusqua) {
        b.avance(jusqua, a.ctx.currentTime, (t) => {
          const cadence = borne(reg.cadence, fiche.cadence, 0.02, 40);
          let classe = 0;
          let vitesse = (reg.hauteur ?? 1) * a.al.autour(fiche.etendue ?? 0.025);
          if (fiche.recettes.length === 3) {
            const kg = borne(reg.poids, 145, 40, 600);
            classe = kg < 105 ? 0 : kg < 230 ? 1 : 2;
            vitesse *= Math.pow([80, 145, 350][classe]! / kg, 0.12);
          }
          const pair = b.n % 2 ? 0.86 : 1;
          const vers = fiche.epars ? a.pan(a.al.entre(-fiche.epars, fiche.epars), a.p.sortie) : a.p.sortie;
          const force = fiche.epars ? a.al.entre(0.35, 1.2) : a.al.autour(0.18);
          a.choc(nom, t, borne(reg.intensite, 1, 0, 1.5) * force * (nom.startsWith('pas_') ? pair : 1), vitesse, vers, classe);
          // très irrégulier : des intervalles de hasard pur, avec des silences et des grappes
          const attente = fiche.gigue > 0.5 ? Math.min(3, Math.max(0.12, -Math.log(1 - a.al.suivant()))) : a.al.autour(fiche.gigue);
          return (1 / cadence) * attente;
        });
      },
      regler(n) { reg = { ...reg, ...n }; },
    };
  });
}

function habille(f: Fabrique): (p: Poste) => Nappe {
  return (p) => {
    const a = new Atelier(p);
    const n = f(a, p.reglages);
    return { programmer: (j) => { n.programmer(j); a.deriver(j); }, regler: (r, t) => n.regler(r, t), arreter: (t) => a.couper(t) };
  };
}

export const FABRIQUES: Record<NomNappe, (p: Poste) => Nappe> = {
  jet_vapeur: habille((a, r) => {
    let i = borne(r.intensite, 0.8, 0, 1);
    let h = r.hauteur ?? 1;
    const sortie = a.gain(0);
    const passe = a.filtre('peaking', 2400 * h, 1.2, sortie);
    passe.gain.value = 6;
    const s1 = a.tourne('vapeur', h, passe);
    a.tourne('vapeur', 0.71 * h, a.gain(0.6, sortie));
    const ef = new Errance(passe.frequency, a.al, a.p.t0, 2400 * h, 0.22, 0.16);
    const eg = new Errance(sortie.gain, a.al, a.p.t0, 0.25 + 0.75 * i, 0.16, 0.22);
    return {
      programmer(j) { ef.avance(j); eg.avance(j); },
      regler(n, t) {
        i = borne(n.intensite, i, 0, 1);
        if (n.hauteur) { h = n.hauteur; s1.playbackRate.setTargetAtTime(h, t, 0.1); ef.base = 2400 * h; }
        eg.base = 0.25 + 0.75 * i;
      },
    };
  }),

  fuite: habille((a, r) => {
    let i = borne(r.intensite, 0.6, 0, 1);
    const sortie = a.gain(0);
    let h = r.hauteur ?? 1;
    const s1 = a.tourne('fuite', h, sortie);
    const s2 = a.tourne('vapeur', 1.7 * h, a.filtre('highpass', 5000, 0.7, a.gain(0.18, sortie)));
    const eg = new Errance(sortie.gain, a.al, a.p.t0, 0.3 + 0.7 * i, 0.22, 0.4);
    const crachat = new Battue(a.p.t0 + 0.4);
    return {
      programmer(j) {
        eg.avance(j);
        crachat.avance(j, a.ctx.currentTime, (t) => {
          a.choc('jet_vapeur_bref', t, 0.12 * i, a.al.entre(2, 3.2));
          return a.al.entre(0.7, 4);
        });
      },
      regler(n, t) {
        i = borne(n.intensite, i, 0, 1);
        eg.base = 0.3 + 0.7 * i;
        if (n.hauteur) { h = n.hauteur; s1.playbackRate.setTargetAtTime(h, t, 0.1); s2.playbackRate.setTargetAtTime(1.7 * h, t, 0.1); }
      },
    };
  }),

  piston: habille((a, r) => {
    let cad = borne(r.cadence, 2.6, 0.3, 14);
    let i = borne(r.intensite, 0.8, 0, 1);
    let h = r.hauteur ?? 1;
    const souffle = a.gain(0.05);
    a.tourne('vapeur', 0.8, a.filtre('lowpass', 2600, 0.6, souffle));
    const b = new Battue(a.p.t0);
    // quatre échappements par tour de roue, jamais égaux
    const accent = [1, 0.7, 0.86, 0.62];
    // la pression et la charge flottent : le régime aussi
    let derive = 0;
    return {
      programmer(j) {
        b.avance(j, a.ctx.currentTime, (t, n) => {
          const vite = Math.min(1.45, Math.max(0.85, Math.pow(cad / 2.6, 0.3)));
          derive = 0.9 * derive + a.al.entre(-0.016, 0.016);
          a.choc('coup_piston', t, accent[n % 4]! * (0.45 + 0.55 * i) * (1 - 3 * derive) * a.al.autour(0.18), h * vite * a.al.autour(0.05));
          if (n % 2 === 0) a.choc('coup_bielle', t + (0.45 * a.al.autour(0.08)) / cad, 0.3 * a.al.entre(0.4, 1.4), h * a.al.autour(0.06));
          return (1 / cad) * (1 + derive) * a.al.autour(0.025) * (n % 4 === 0 ? 1.03 : 0.99);
        });
      },
      regler(n, t) {
        cad = borne(n.cadence, cad, 0.3, 14);
        i = borne(n.intensite, i, 0, 1);
        h = n.hauteur ?? h;
        souffle.gain.setTargetAtTime(0.03 + 0.05 * i, t, 0.2);
      },
    };
  }),

  bielle: habille((a, r) => {
    let cad = borne(r.cadence, 1.6, 0.1, 8);
    let i = borne(r.intensite, 0.8, 0, 1);
    let h = r.hauteur ?? 1;
    const glisse = a.gain(0.0);
    const bande = a.filtre('bandpass', 700, 0.8, glisse);
    a.tourne('frottement', 0.55, bande);
    const b = new Battue(a.p.t0);
    let derive = 0;
    return {
      programmer(j) {
        b.avance(j, a.ctx.currentTime, (t, n) => {
          derive = 0.88 * derive + a.al.entre(-0.022, 0.022);
          const demi = (0.5 / cad) * (1 + derive);
          const aller = n % 2 === 0;
          const force = (aller ? 0.95 : 0.6) * (0.5 + 0.5 * i) * a.al.entre(0.65, 1.15);
          a.choc('coup_bielle', t, force, h * (aller ? 1 : 1.19) * a.al.autour(0.06));
          // le jeu dans le palier : de temps en temps la clavette retape
          if (a.al.suivant() < 0.14) a.choc('coup_bielle', t + a.al.entre(0.035, 0.09), 0.25 * force, h * a.al.entre(1.25, 1.6));
          // le patin frotte d'un bout à l'autre de la glissière
          glisse.gain.setTargetAtTime(0.2 * i * a.al.autour(0.2), t + demi * 0.12, demi * 0.18);
          glisse.gain.setTargetAtTime(0.015, t + demi * 0.6, demi * 0.14);
          bande.frequency.setTargetAtTime((aller ? 900 : 620) * h, t, demi * 0.3);
          return demi * a.al.autour(0.02) * (aller ? 1.04 : 0.96);
        });
      },
      regler(n) { cad = borne(n.cadence, cad, 0.1, 8); i = borne(n.intensite, i, 0, 1); h = n.hauteur ?? h; },
    };
  }),

  engrenage: habille((a, r) => {
    let dps = borne(r.cadence, 14, 0.5, 220);
    let i = borne(r.intensite, 0.8, 0, 1);
    let h = r.hauteur ?? 1;
    const train = a.gain(0);
    const source = a.tourne('dents', 1, train);
    const huile = a.gain(0.02);
    a.tourne('frottement', 0.4 * h, a.filtre('lowpass', 1200, 0.7, huile));
    const seuil = 32;
    const regle = (t: number): void => {
      const rapide = dps > seuil;
      train.gain.setTargetAtTime(rapide ? 0.32 * i : 0, t, 0.05);
      source.playbackRate.setTargetAtTime(Math.min(2.7, Math.max(0.4, dps / 80)) * Math.pow(h, 0.5), t, 0.1);
      huile.gain.setTargetAtTime(0.008 + 0.05 * i * Math.min(1, dps / 60), t, 0.1);
    };
    regle(a.p.t0);
    const b = new Battue(a.p.t0);
    return {
      programmer(j) {
        b.avance(j, a.ctx.currentTime, (t, n) => {
          if (dps > seuil) return 0.1;
          // roue de 17 dents, un peu excentrée, une dent ébréchée
          const x = (n % 17) / 17;
          a.choc('dent', t, i * (0.75 + 0.25 * Math.sin(6.283 * x)) * a.al.autour(0.2) * (n % 17 === 5 ? 1.6 : 1), h * a.al.autour(0.03));
          return (1 / dps) * (1 + 0.08 * Math.sin(6.283 * x + 1) + a.al.entre(-0.05, 0.05));
        });
      },
      regler(n, t) { dps = borne(n.cadence, dps, 0.5, 220); i = borne(n.intensite, i, 0, 1); h = n.hauteur ?? h; regle(t); },
    };
  }),

  echappement: habille((a, r) => {
    // 5 battements par seconde : balancier à 2,5 Hz (K-C05). Le froid le ralentit.
    let cad = borne(r.cadence, 5, 0.5, 12);
    let h = r.hauteur ?? 1;
    let i = borne(r.intensite, 1, 0, 1);
    const b = new Battue(a.p.t0);
    return {
      programmer(j) {
        b.avance(j, a.ctx.currentTime, (t, n) => {
          const tac = n % 2 === 1;
          a.choc(tac ? 'tac' : 'tic', t, i * a.al.autour(0.08), h * a.al.autour(0.004));
          return (1 / cad) * (tac ? 0.985 : 1.015) * a.al.autour(0.004);
        });
      },
      regler(n) { cad = borne(n.cadence, cad, 0.5, 12); h = n.hauteur ?? h; i = borne(n.intensite, i, 0, 1); },
    };
  }),

  treuil: habille((a, r) => {
    let cad = borne(r.cadence, 7, 0.5, 30);
    let i = borne(r.intensite, 0.8, 0, 1);
    let h = r.hauteur ?? 1;
    const geint = a.gain(0.08);
    const bande = a.filtre('bandpass', 210, 7, geint);
    a.tourne('frottement', 0.3, bande);
    const tambour = a.gain(0.07);
    a.tourne('grondement', 2.2, tambour);
    const ef = new Errance(bande.frequency, a.al, a.p.t0, 210 * h, 0.3, 0.35);
    const cliquets = new Battue(a.p.t0);
    const chaine = new Battue(a.p.t0);
    return {
      programmer(j) {
        ef.avance(j);
        cliquets.avance(j, a.ctx.currentTime, (t) => {
          a.choc('cliquet', t, i * a.al.autour(0.2), h * a.al.autour(0.03));
          return (1 / cad) * a.al.autour(0.09);
        });
        chaine.avance(j, a.ctx.currentTime, (t) => {
          a.choc('maillon', t, i * a.al.entre(0.3, 1.1), h * a.al.entre(0.65, 1.15));
          return (1 / cad) * a.al.entre(0.15, 0.9);
        });
      },
      regler(n, t) {
        cad = borne(n.cadence, cad, 0.5, 30);
        i = borne(n.intensite, i, 0, 1);
        h = n.hauteur ?? h;
        geint.gain.setTargetAtTime(0.1 * i, t, 0.1);
        ef.base = 210 * h;
      },
    };
  }),

  dynamo: habille((a, r) => {
    let cad = borne(r.cadence, 1, 0.1, 2);
    let i = borne(r.intensite, 0.8, 0, 1);
    const sortie = a.gain(0.3 + 0.7 * i);
    let h = r.hauteur ?? 1;
    const s1 = a.tourne('dynamo', cad * h, sortie);
    // une seconde machine voisine, jamais tout à fait au même régime : battements lents
    const s2 = a.tourne('dynamo', cad * h * 0.987, a.gain(0.45, sortie));
    const e1 = new Errance(s1.playbackRate, a.al, a.p.t0, cad * h, 0.006, 0.8);
    const e2 = new Errance(s2.playbackRate, a.al, a.p.t0, cad * h * 0.987, 0.009, 1.1);
    const eg = new Errance(sortie.gain, a.al, a.p.t0, 0.3 + 0.7 * i, 0.09, 0.5);
    return {
      programmer(j) { e1.avance(j); e2.avance(j); eg.avance(j); },
      regler(n) {
        cad = borne(n.cadence, cad, 0.1, 2);
        i = borne(n.intensite, i, 0, 1);
        h = n.hauteur ?? h;
        e1.base = cad * h;
        e2.base = cad * h * 0.987;
        eg.base = 0.3 + 0.7 * i;
      },
    };
  }),

  foyer: habille((a, r) => {
    let i = borne(r.intensite, 0.7, 0, 1);
    const sortie = a.gain(0.35 + 0.65 * i);
    const porte = a.filtre('lowpass', 1100 + 2600 * i, 0.5, sortie);
    a.tourne('foyer', 1, porte);
    a.tourne('foyer', 0.63, a.gain(0.55, porte));
    const eg = new Errance(sortie.gain, a.al, a.p.t0, 0.35 + 0.65 * i, 0.14, 0.3);
    const craque = new Battue(a.p.t0);
    return {
      programmer(j) {
        eg.avance(j);
        craque.avance(j, a.ctx.currentTime, (t) => {
          a.choc('morceau_charbon', t, Math.pow(a.al.suivant(), 2) * (0.5 + i), a.al.entre(0.8, 2.2), a.pan(a.al.entre(-0.3, 0.3), a.p.sortie));
          return a.al.suivant() < 0.3 ? a.al.entre(0.01, 0.06) : a.al.entre(0.08, 0.7) / (0.5 + i);
        });
      },
      regler(n, t) {
        i = borne(n.intensite, i, 0, 1);
        eg.base = 0.35 + 0.65 * i;
        porte.frequency.setTargetAtTime(1100 + 2600 * i, t, 0.3);
      },
    };
  }),

  arc_electrique: habille((a, r) => {
    let i = borne(r.intensite, 0.8, 0, 1);
    const sortie = a.gain(0);
    const source = a.tourne('arc', r.hauteur ?? 1, sortie);
    const b = new Battue(a.p.t0);
    return {
      programmer(j) {
        b.avance(j, a.ctx.currentTime, (t) => {
          // le balai accroche puis lâche
          const d = a.al.entre(0.04, 0.35);
          sortie.gain.setTargetAtTime(a.al.entre(0.4, 1) * i, t, 0.004);
          sortie.gain.setTargetAtTime(0.02 * i, t + d, 0.01);
          if (a.al.suivant() < 0.25) a.choc('arc_bref', t, 0.35 * i, a.al.entre(0.9, 1.6));
          return d + a.al.entre(0.02, 0.4) * (1.2 - i);
        });
      },
      regler(n, t) { i = borne(n.intensite, i, 0, 1); if (n.hauteur) source.playbackRate.setTargetAtTime(n.hauteur, t, 0.1); },
    };
  }),

  verin: (p) => repetition('verin_course')(p),
  volant_vanne: (p) => repetition('vanne_tour')(p),

  foule: habille((a, r) => {
    let cad = borne(r.cadence, 9, 0, 30);
    let i = borne(r.intensite, 0.8, 0, 1);
    const b = new Battue(a.p.t0);
    const lointain = a.filtre('lowpass', 1900, 0.5, a.p.sortie);
    const proche = a.filtre('lowpass', 6500, 0.5, a.p.sortie);
    const rumeur = a.gain(0.05 * i);
    a.tourne('grondement', 3.1, a.filtre('bandpass', 420, 0.8, rumeur));
    // chaque marcheur garde sa cadence, sa place et son poids
    const marcheurs = Array.from({ length: 7 }, () => ({
      b: new Battue(a.p.t0 + a.al.entre(0, 0.8)),
      cad: a.al.entre(1.1, 2.3),
      pan: a.pan(a.al.entre(-0.9, 0.9), a.al.suivant() < 0.35 ? proche : lointain),
      classe: a.al.entier(3),
      sol: (['pas_pave', 'pas_pave', 'pas_pave', 'pas_tole', 'pas_grille'] as const)[a.al.entier(5)]!,
      force: a.al.entre(0.2, 0.7),
    }));
    return {
      programmer(j) {
        const actifs = Math.round(Math.min(7, cad * 0.75));
        for (let k = 0; k < actifs; k++) {
          const m = marcheurs[k]!;
          m.b.avance(j, a.ctx.currentTime, (t, n) => {
            a.choc(m.sol, t, m.force * i * (n % 2 ? 0.85 : 1), a.al.autour(0.05), m.pan, m.classe);
            return (1 / m.cad) * a.al.autour(0.07);
          });
        }
        b.avance(j, a.ctx.currentTime, (t) => {
          if (cad <= 0) return 0.5;
          const vers = a.pan(a.al.entre(-1, 1), a.al.suivant() < 0.3 ? proche : lointain);
          const g = a.al.entre(0.15, 0.7) * i;
          const x = a.al.suivant();
          if (x < 0.2) for (let k = 0; k < 6; k++) a.choc('dent', t + k * a.al.entre(0.05, 0.07), g, a.al.entre(0.6, 1.2), vers);
          else if (x < 0.34) a.choc('jet_vapeur_bref', t, g * 0.45, a.al.entre(1.1, 2.4), vers);
          else if (x < 0.5) a.choc('maillon', t, g, a.al.entre(0.6, 1.2), vers);
          else if (x < 0.64) a.choc('rivet', t, g * 0.35, a.al.entre(0.7, 1.3), vers);
          else if (x < 0.72) a.choc('choc_tole', t, g * 0.25, a.al.entre(0.9, 1.6), vers);
          else if (x < 0.8) a.choc('marteau_leger', t, g * 0.25, a.al.entre(0.7, 1.2), vers);
          else if (x < 0.86) a.choc('verin_course', t, g * 0.4, a.al.entre(1, 1.6), vers);
          else {
            const s = a.ctx.createBufferSource();
            s.buffer = a.p.banque.murmure(a.al.entier(6));
            s.playbackRate.value = a.al.entre(0.82, 1.15);
            const v = a.gain(g * 0.4, vers);
            s.connect(v);
            s.onended = () => v.disconnect();
            s.start(t);
          }
          return a.al.entre(0.3, 1.7) / Math.max(0.5, cad * 0.55);
        });
      },
      regler(n, t) {
        cad = borne(n.cadence, cad, 0, 30);
        i = borne(n.intensite, i, 0, 1);
        rumeur.gain.setTargetAtTime(0.05 * i, t, 0.5);
      },
    };
  }),

  vent: habille((a, r) => {
    let i = borne(r.intensite, 0.5, 0, 1);
    const corps = a.gain(0);
    const bande = a.filtre('bandpass', 380, 0.7, a.pan(-0.3, corps));
    const bande2 = a.filtre('bandpass', 620, 1.1, a.pan(0.4, corps));
    a.tourne('vent', 1, bande);
    a.tourne('vent', 1.13, bande2);
    // l'air qui siffle entre deux tôles, seulement dans les rafales
    const siffle = a.gain(0);
    const note = a.filtre('bandpass', 1150, 24, a.pan(a.al.entre(-0.6, 0.6), siffle));
    a.tourne('vent', 1.7, note);
    const f1 = new Errance(bande.frequency, a.al, a.p.t0, 260 + 320 * i, 0.4, 1.6);
    const f2 = new Errance(bande2.frequency, a.al, a.p.t0, 480 + 500 * i, 0.45, 1.1);
    const fn = new Errance(note.frequency, a.al, a.p.t0, 1150, 0.18, 0.9);
    const rafale = new Battue(a.p.t0);
    return {
      programmer(j) {
        f1.avance(j); f2.avance(j); fn.avance(j);
        rafale.avance(j, a.ctx.currentTime, (t) => {
          const d = a.al.entre(0.8, 3.2);
          const x = Math.pow(a.al.suivant(), 1.6);
          corps.gain.setTargetAtTime((0.25 + 1.5 * x) * (0.3 + 0.7 * i), t, d * 0.3);
          siffle.gain.setTargetAtTime(x > 0.45 ? 1.6 * x * i : 0, t, d * 0.25);
          return d;
        });
      },
      regler(n) {
        i = borne(n.intensite, i, 0, 1);
        f1.base = 260 + 320 * i;
        f2.base = 480 + 500 * i;
      },
    };
  }),

  grondement: habille((a, r) => {
    let i = borne(r.intensite, 0.7, 0, 1);
    const sortie = a.gain(0.2 + 0.8 * i);
    const s1 = a.tourne('grondement', 1, a.pan(-0.25, sortie));
    a.tourne('grondement', 0.79, a.pan(0.25, sortie));
    const eg = new Errance(sortie.gain, a.al, a.p.t0, 0.2 + 0.8 * i, 0.15, 1.8);
    return {
      programmer(j) { eg.avance(j); },
      regler(n, t) {
        i = borne(n.intensite, i, 0, 1);
        eg.base = 0.2 + 0.8 * i;
        if (n.hauteur) s1.playbackRate.setTargetAtTime(n.hauteur, t, 0.5);
      },
    };
  }),

  conduites: habille((a, r) => {
    let i = borne(r.intensite, 0.7, 0, 1);
    const sortie = a.gain(i);
    const a1 = a.filtre('bandpass', 900, 2.2, a.pan(-0.6, sortie));
    const a2 = a.filtre('bandpass', 2100, 3, a.pan(0.65, sortie));
    a.tourne('vapeur', 0.55, a1);
    a.tourne('vapeur', 0.83, a.gain(0.6, a2));
    const e1 = new Errance(a1.frequency, a.al, a.p.t0, 800, 0.35, 0.9);
    const e2 = new Errance(a2.frequency, a.al, a.p.t0, 2100, 0.3, 0.7);
    const coups = new Battue(a.p.t0 + 1);
    return {
      programmer(j) {
        e1.avance(j); e2.avance(j);
        // coups de bélier et dilatations
        coups.avance(j, a.ctx.currentTime, (t) => {
          const vers = a.pan(a.al.entre(-0.8, 0.8), sortie);
          if (a.al.suivant() < 0.55) a.choc('choc_tuyau', t, a.al.entre(0.06, 0.25), a.al.entre(0.55, 1.3), vers);
          else a.choc('jet_vapeur_bref', t, a.al.entre(0.1, 0.4), a.al.entre(0.9, 1.8), vers);
          return a.al.entre(1.5, 6);
        });
      },
      regler(n, t) { i = borne(n.intensite, i, 0, 1); sortie.gain.setTargetAtTime(i, t, 0.4); },
    };
  }),

  lointain: habille((a, r) => {
    let i = borne(r.intensite, 0.7, 0, 1);
    const air = a.filtre('lowpass', 1500, 0.5, a.p.sortie);
    const b = new Battue(a.p.t0 + a.al.entre(0.2, 1.5));
    return {
      programmer(j) {
        b.avance(j, a.ctx.currentTime, (t) => {
          const vers = a.pan(a.al.entre(-0.95, 0.95), air);
          const g = a.al.entre(0.12, 0.42) * i;
          const x = a.al.suivant();
          if (x < 0.22) { const p = a.al.entre(0.45, 0.8); for (let k = 0; k < 3 + a.al.entier(5); k++) a.choc('marteau_lourd', t + k * p * a.al.autour(0.05), g * 0.8, a.al.autour(0.05), vers); }
          else if (x < 0.34) a.choc('pilon', t, g, a.al.entre(0.8, 1), vers);
          else if (x < 0.46) a.choc('rivetage', t, g * 0.6, a.al.autour(0.1), vers);
          else if (x < 0.55) a.choc('cloche_tram', t, g * 0.55, a.al.autour(0.03), vers);
          else if (x < 0.59) a.choc('cor_colosse', t, g * 0.8, a.al.entre(0.92, 1.05), vers);
          else if (x < 0.72) a.choc('porte_fonte_claque', t, g * 0.6, a.al.entre(0.8, 1.2), vers);
          else if (x < 0.86) a.choc('choc_tuyau', t, g * 0.7, a.al.entre(0.5, 1.1), vers);
          else a.choc('purge', t, g * 0.6, a.al.entre(0.8, 1.2), vers);
          return a.al.entre(1.4, 6.5) / (0.4 + i);
        });
      },
      regler(n) { i = borne(n.intensite, i, 0, 1); },
    };
  }),
};
