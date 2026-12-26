// Ambiance en couches, dosée par la hauteur, l'intérieur, la pression du réseau, l'heure et la foule.
import { Alea } from './dsp';
import type { Banque } from './banque';
import { FABRIQUES, repetition } from './boucles';
import type { Nappe, Poste, Reglages } from './boucles';
import { NAPPES, COUPS } from './catalogue';
import type { Lieu } from './reverbe';

export interface EtatAmbiance {
  /** Mètres : Galeries < 0, Étage de Cendre 0-25, Presses 25-70, Arcades 70-120, Verrière au-delà (K-V02). */
  hauteur: number;
  /** 0 dehors, 1 dedans. */
  interieur: number | boolean;
  /** Pression du réseau du quartier, 0 (vanne fermée) à 1. */
  pression: number;
  /** Heure de 0 à 24. */
  heure: number;
  /** Foule, 0 à 1. */
  densite: number;
  /** Force un type de réverbération. */
  lieu?: Lieu;
}

export const ETAT_INITIAL: EtatAmbiance = { hauteur: 8, interieur: 0, pression: 1, heure: 12, densite: 0.5 };

const rampe = (a: number, b: number, x: number): number => {
  const t = Math.min(1, Math.max(0, (x - a) / (b - a)));
  return t * t * (3 - 2 * t);
};

export function lieuDe(e: EtatAmbiance): Lieu {
  if (e.lieu) return e.lieu;
  if (e.hauteur < -2) return 'galerie';
  if (Number(e.interieur) > 0.5) return e.densite > 0.6 ? 'halle' : 'salle';
  return 'rue';
}

/** Activité selon l'heure : relèves entre 5 h 15 et 6 h 30, le matin et le soir. */
export function activite(heure: number): number {
  const h = ((heure % 24) + 24) % 24;
  const jour = rampe(4.8, 6.6, h) * (1 - rampe(19, 21.5, h));
  const releve = Math.max(0, 1 - Math.abs(h - 5.9) / 0.8) + Math.max(0, 1 - Math.abs(h - 17.9) / 0.8);
  return 0.32 + 0.68 * jour + 0.25 * releve;
}

/** Les sifflets de relève sont graves aux Galeries, aigus à la Verrière. */
export const hauteurSireneStrate = (hauteur: number): number => 0.75 + 0.6 * rampe(-60, 180, hauteur);

export type Couche = 'grondement' | 'vent' | 'foule' | 'conduites' | 'lointain' | 'gouttes' | 'horloge' | 'froid';

export interface Dose { volume: number; reglages: Reglages }

export function dosage(e: EtatAmbiance): Record<Couche, Dose> {
  const h = e.hauteur;
  const dedans = Math.min(1, Math.max(0, Number(e.interieur)));
  const p = Math.min(1, Math.max(0, e.pression));
  const act = activite(e.heure);
  const nuit = 1 - rampe(4.5, 7, e.heure) * (1 - rampe(18.5, 21, e.heure));
  // plus on monte, plus c'est silencieux (R-S04)
  const calme = 1 - 0.72 * rampe(25, 150, h);
  const sous = h < -2;
  const foule = e.densite * Math.min(1, act) * (0.35 + 0.65 * calme);
  const pont = (volume: number, reglages: Reglages = {}): Dose => ({ volume, reglages });
  return {
    grondement: pont((0.15 + 0.85 * p) * (0.2 + 0.8 * calme) * (1 - 0.45 * dedans) * (sous ? 1.15 : 1), { intensite: 0.35 + 0.65 * p }),
    vent: pont((1 - 0.9 * dedans) * (sous ? 0.06 : 0.45 + 0.55 * rampe(0, 90, h) - 0.45 * rampe(110, 160, h)) * (1 + 0.25 * nuit), { intensite: 0.25 + 0.45 * rampe(0, 100, h) + 0.2 * nuit - 0.3 * rampe(110, 160, h) }),
    foule: pont(e.densite > 0.02 ? (0.35 + 0.65 * foule) * (0.4 + 0.6 * calme) : 0, { cadence: 16 * foule * (0.4 + 0.6 * p), intensite: 0.5 + 0.5 * foule }),
    conduites: pont(p * p * (0.3 + 0.7 * calme) * (1 - 0.3 * dedans), { intensite: p }),
    lointain: pont((0.25 + 0.75 * act) * p * calme * (1 - 0.6 * dedans), { intensite: act * p }),
    gouttes: pont(sous ? 0.9 : h < 25 ? 0.25 * (1 - dedans * 0.5) : 0, { cadence: sous ? 2.2 : 0.7 }),
    horloge: pont(dedans > 0.5 && h > -2 ? 0.28 * dedans * (1 - 0.6 * e.densite) : 0, { cadence: 5 }),
    froid: pont((1 - rampe(0.1, 0.65, p)) * 0.9, { cadence: 2.5 }),
  };
}

const FABRIQUE_DE: Record<Couche, (p: Poste) => Nappe> = {
  grondement: FABRIQUES.grondement, vent: FABRIQUES.vent, foule: FABRIQUES.foule, conduites: FABRIQUES.conduites, lointain: FABRIQUES.lointain,
  gouttes: repetition('goutte'), horloge: FABRIQUES.echappement, froid: repetition('contraction'),
};

const NIVEAU: Record<Couche, [number, number]> = {
  grondement: [NAPPES.grondement.niveau, NAPPES.grondement.envoi],
  vent: [NAPPES.vent.niveau, NAPPES.vent.envoi],
  foule: [NAPPES.foule.niveau, NAPPES.foule.envoi],
  conduites: [NAPPES.conduites.niveau, NAPPES.conduites.envoi],
  lointain: [NAPPES.lointain.niveau, NAPPES.lointain.envoi],
  gouttes: [1.6, COUPS.goutte.envoi],
  horloge: [0.5, 0.3],
  froid: [0.8, 0.5],
};

interface Active { nappe: Nappe; fondu: GainNode; envoi: GainNode; coupeA: number | null }

export class Ambiance {
  etat: EtatAmbiance = { ...ETAT_INITIAL };
  private couches = new Map<Couche, Active>();
  private readonly ctx: BaseAudioContext;
  private readonly banque: Banque;
  private readonly sec: AudioNode;
  private readonly reverbe: AudioNode;

  constructor(ctx: BaseAudioContext, banque: Banque, sec: AudioNode, reverbe: AudioNode) {
    this.ctx = ctx;
    this.banque = banque;
    this.sec = sec;
    this.reverbe = reverbe;
  }

  get nombre(): number { return this.couches.size; }

  regler(e: Partial<EtatAmbiance>, t: number): EtatAmbiance {
    this.etat = { ...this.etat, ...e };
    const d = dosage(this.etat);
    for (const nom of Object.keys(d) as Couche[]) {
      const { volume, reglages } = d[nom];
      const [niveau, envoi] = NIVEAU[nom];
      let c = this.couches.get(nom);
      if (volume > 0.01) {
        if (!c) {
          const fondu = this.ctx.createGain();
          fondu.gain.value = 0;
          fondu.connect(this.sec);
          const env = this.ctx.createGain();
          env.gain.value = envoi;
          fondu.connect(env);
          env.connect(this.reverbe);
          const nappe = FABRIQUE_DE[nom]({ ctx: this.ctx, sortie: fondu, banque: this.banque, alea: new Alea(this.banque.graine + nom.length * 131 + nom.charCodeAt(0)), t0: t, reglages: reglages });
          c = { nappe, fondu, envoi: env, coupeA: null };
          this.couches.set(nom, c);
        } else c.nappe.regler(reglages, t);
        c.coupeA = null;
        c.fondu.gain.setTargetAtTime(volume * niveau, t, 0.6);
      } else if (c && c.coupeA === null) {
        c.coupeA = t + 2.5;
        c.fondu.gain.setTargetAtTime(0, t, 0.5);
      }
    }
    return this.etat;
  }

  programmer(jusqua: number): void {
    for (const [nom, c] of this.couches) {
      if (c.coupeA !== null && this.ctx.currentTime > c.coupeA) {
        c.nappe.arreter(this.ctx.currentTime);
        c.fondu.disconnect();
        c.envoi.disconnect();
        this.couches.delete(nom);
      } else c.nappe.programmer(jusqua);
    }
  }

  arreter(t: number): void {
    for (const c of this.couches.values()) {
      c.fondu.gain.setTargetAtTime(0, t, 0.05);
      c.nappe.arreter(t + 0.3);
      // débrancher après le fondu, sinon les nœuds restent accrochés à la sortie
      if (typeof setTimeout === 'function') setTimeout(() => { c.fondu.disconnect(); c.envoi.disconnect(); }, 600);
    }
    this.couches.clear();
  }
}
