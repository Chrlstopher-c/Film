// Le moteur : voix limitées et priorisées, spatialisation, réverbération, limiteur.
import { Alea } from './dsp';
import { Banque } from './banque';
import { Ambiance } from './ambiance';
import type { EtatAmbiance } from './ambiance';
import { lieuDe } from './ambiance';
import { FABRIQUES, repetition } from './boucles';
import type { Nappe, Reglages } from './boucles';
import { COUPS, NAPPES, estCoup, estNappe } from './catalogue';
import type { NomSon } from './catalogue';
import { LIEUX, Reverbe } from './reverbe';
import type { Lieu } from './reverbe';
import { Chaine, audibilite, distance, vecteur } from './spatial';
import type { Placement, Position, Vecteur } from './spatial';
import { synthetiserVoix, timbreDe } from './voix';
import type { NomVoix, Syllabe, Timbre, Ton } from './voix';

export const VOIX_MAX = 48;

/** Niveau de l'ambiance sous les bruitages, et ce qu'il en reste quand un Ouvré parle tout près. */
const AMBIANCE = 0.75;
const SOUS_LA_VOIX = 0.42;

export interface OptionsSon extends Reglages {
  /** Sans position, le son est « dans la tête » (interface, héros). */
  position?: Position;
  volume?: number;
  /** Durée d'une nappe jouée une seule fois (s). */
  duree?: number;
  priorite?: number;
  /** 0 à découvert, 1 derrière un mur. */
  occlusion?: number;
  /** Départ différé (s). */
  retard?: number;
  /** Distance de référence, part réverbérée : pour sortir du réglage du catalogue. */
  portee?: number;
  envoi?: number;
}

export interface Poignee {
  readonly nom: string;
  /** Vrai tant que le son n'est ni fini ni arrêté (même mis en sommeil). */
  readonly actif: boolean;
  /** Vrai quand il occupe une voix. */
  readonly audible: boolean;
  arreter(fondu?: number): void;
  position(p: Position): void;
  volume(v: number): void;
  occlusion(o: number): void;
  regler(r: Reglages): void;
}

export interface OptionsParole extends Pick<OptionsSon, 'volume' | 'occlusion' | 'retard' | 'priorite' | 'hauteur'> {
  ton?: Ton;
  graine?: number;
}

export interface Enonce extends Poignee {
  /** Durée totale en secondes. */
  readonly duree: number;
  /** Instants des syllabes, comptés depuis le départ. */
  readonly syllabes: Syllabe[];
}

interface Voie extends Placement {
  nom: string;
  priorite: number;
  debut: number;
  fin: number;
  /** Une nappe peut dormir puis revenir ; un son bref est perdu s'il est volé. */
  durable: boolean;
  morte: boolean;
  reglages: Reglages;
  chaine: Chaine | null;
  nappe: Nappe | null;
  source: AudioBufferSourceNode | null;
  fabrique: ((sortie: AudioNode, t: number) => Nappe) | null;
}

interface Replique { tampon: AudioBuffer; syllabes: Syllabe[] }

export const INERTE: Poignee = {
  nom: '', actif: false, audible: false, arreter() {}, position() {}, volume() {}, occlusion() {}, regler() {},
};

/** Courbe de sécurité : linéaire jusqu'à 0,7, puis s'écrase sans jamais dépasser 0,98. */
function courbe(): Float32Array<ArrayBuffer> {
  const c = new Float32Array(2049);
  for (let i = 0; i < c.length; i++) {
    const x = (i / 1024 - 1) * 3;
    const a = Math.abs(x);
    c[i] = Math.sign(x) * (a <= 0.7 ? a : 0.7 + 0.28 * Math.tanh((a - 0.7) / 0.28));
  }
  return c;
}

export class MoteurSon {
  readonly ctx: BaseAudioContext;
  readonly banque: Banque;
  private readonly melange: GainNode;
  private readonly busEffets: GainNode;
  private readonly busAmbiance: GainNode;
  private readonly retrait: GainNode;
  private finParole = 0;
  private readonly reverbe: Reverbe;
  private readonly amb: Ambiance;
  private voies: Voie[] = [];
  private tombes: { a: number; chaine: Chaine }[] = [];
  private ecoute: Vecteur = [0, 0, 0];
  private ecouteBouge = false;
  private horloge: ReturnType<typeof setInterval> | null = null;
  private compte = 0;
  private lieuForce: Lieu | null = null;
  private clefAmbiance = '';
  private repliques = new Map<string, Replique>();

  constructor(ctx: BaseAudioContext, options: { graine?: number; volume?: number; limiteur?: boolean } = {}) {
    this.ctx = ctx;
    this.banque = new Banque(ctx, options.graine ?? 417);
    this.melange = ctx.createGain();
    this.melange.gain.value = options.volume ?? 0.9;
    if (options.limiteur === false) this.melange.connect(ctx.destination);
    else {
      const lim = ctx.createDynamicsCompressor();
      lim.threshold.value = -3;
      lim.knee.value = 0;
      lim.ratio.value = 20;
      lim.attack.value = 0.002;
      lim.release.value = 0.22;
      // le compresseur du navigateur rajoute son propre gain : on le retire, puis on borne
      const rattrape = ctx.createGain();
      rattrape.gain.value = Math.pow(10, -(0.6 * 2.85) / 20) / 3;
      const forme = ctx.createWaveShaper();
      forme.curve = courbe();
      this.melange.connect(lim);
      lim.connect(rattrape);
      rattrape.connect(forme);
      forme.connect(ctx.destination);
    }
    this.busEffets = ctx.createGain();
    this.busEffets.connect(this.melange);
    this.busAmbiance = ctx.createGain();
    this.retrait = ctx.createGain();
    this.retrait.gain.value = AMBIANCE;
    this.busAmbiance.connect(this.retrait);
    this.retrait.connect(this.melange);
    this.reverbe = new Reverbe(ctx, this.melange);
    this.reverbe.changer('rue', 0);
    this.amb = new Ambiance(ctx, this.banque, this.busAmbiance, this.reverbe.entree);
  }

  /** Calcule banque et réverbérations par petites tranches. */
  async preparer(tranche = 10): Promise<void> {
    await this.banque.preparer(tranche);
    for (const l of LIEUX) {
      await new Promise((r) => setTimeout(r, 0));
      this.reverbe.preparer(l);
    }
  }

  /** En temps réel : programme les évènements un peu à l'avance, dix fois par seconde. */
  demarrerHorloge(): void {
    if (this.horloge !== null) return;
    this.horloge = setInterval(() => {
      const cache = typeof document !== 'undefined' && document.hidden;
      this.programmer(this.ctx.currentTime + (cache ? 1.6 : 0.3));
    }, 90);
  }

  /** Programme tout jusqu'à l'instant donné. À appeler à la main en rendu hors ligne. */
  programmer(jusqua: number): void {
    const t = this.ctx.currentTime;
    this.voies = this.voies.filter((v) => {
      if (v.morte) return false;
      if (v.fin > t) return true;
      this.faireTaire(v, 0.02);
      v.morte = true;
      return false;
    });
    this.tombes = this.tombes.filter((x) => {
      if (t < x.a) return true;
      x.chaine.liberer();
      return false;
    });
    this.arbitrer();
    if (this.ecouteBouge) {
      for (const v of this.voies) v.chaine?.actualiser(this.ecoute, t);
      this.ecouteBouge = false;
    }
    for (const v of this.voies) v.nappe?.programmer(Math.min(jusqua, v.fin - 0.02));
    this.amb.programmer(jusqua);
  }

  private score(v: Voie): number {
    return v.priorite + 4 * Math.min(1, audibilite(v, this.ecoute));
  }

  private get budget(): number {
    return VOIX_MAX - this.amb.nombre;
  }

  private faireTaire(v: Voie, fondu: number): void {
    const t = this.ctx.currentTime;
    if (v.chaine) {
      v.chaine.eteindre(t, fondu);
      this.tombes.push({ a: t + fondu * 2 + 0.05, chaine: v.chaine });
    }
    v.nappe?.arreter(t + fondu * 1.5);
    if (v.source) {
      try { v.source.stop(Math.max(t + fondu * 1.5, v.debut)); } catch { /* déjà arrêtée */ }
    }
    v.chaine = null;
    v.nappe = null;
    v.source = null;
  }

  private reveiller(v: Voie, fondu: number): void {
    const t = Math.max(this.ctx.currentTime, v.debut);
    v.chaine = new Chaine(this.ctx, v, this.busEffets, this.reverbe.entree, this.ecoute, t);
    if (fondu > 0) v.chaine.apparaitre(t, fondu);
    v.nappe = v.fabrique!(v.chaine.entree, t);
    if (v.fin < Infinity) v.chaine.entree.gain.setTargetAtTime(0, Math.max(t, v.fin - 0.25), 0.05);
  }

  /** Répartit les voix disponibles entre les nappes, des plus utiles aux moins utiles. */
  private arbitrer(): void {
    const durables = this.voies.filter((v) => v.durable && !v.morte);
    if (!durables.length) return;
    let libres = this.budget - this.voies.filter((v) => !v.durable && !v.morte && v.chaine).length;
    durables.sort((a, b) => this.score(b) - this.score(a));
    const gardees: Voie[] = [];
    for (const v of durables) {
      const entendu = audibilite(v, this.ecoute) > (v.chaine ? 0.009 : 0.012);
      if (entendu && libres > 0) { libres--; gardees.push(v); } else if (v.chaine) this.faireTaire(v, 0.08);
    }
    for (const v of gardees) if (!v.chaine) this.reveiller(v, this.ctx.currentTime > v.debut + 0.05 ? 0.15 : 0);
  }

  /** Trouve une place pour un son bref, en volant la voix la moins utile. */
  private place(neuve: Voie): boolean {
    const t = neuve.debut;
    const occupees = this.voies.filter((v) => !v.morte && v.chaine && v.fin > t && v.debut <= t);
    if (occupees.length < this.budget) return true;
    let faible = occupees[0]!;
    for (const v of occupees) if (this.score(v) < this.score(faible)) faible = v;
    if (this.score(faible) > this.score(neuve)) return false;
    this.faireTaire(faible, 0.025);
    if (!faible.durable) faible.morte = true;
    return true;
  }

  private voie(nom: string, o: OptionsSon, base: { portee: number; envoi: number; priorite: number; niveau: number }): Voie {
    return {
      nom,
      position: o.position ? vecteur(o.position) : null,
      portee: o.portee ?? base.portee,
      envoi: o.envoi ?? base.envoi,
      priorite: o.priorite ?? base.priorite,
      niveau: base.niveau,
      volume: o.volume ?? 1,
      occlusion: o.occlusion ?? 0,
      debut: this.ctx.currentTime + (o.retard ?? 0),
      fin: Infinity,
      durable: false,
      morte: false,
      reglages: { ...(o.cadence !== undefined && { cadence: o.cadence }), ...(o.intensite !== undefined && { intensite: o.intensite }), ...(o.hauteur !== undefined && { hauteur: o.hauteur }), ...(o.poids !== undefined && { poids: o.poids }) },
      chaine: null, nappe: null, source: null, fabrique: null,
    };
  }

  private poignee(v: Voie): Poignee {
    const moteur = this;
    return {
      nom: v.nom,
      get actif() { return !v.morte && v.fin > moteur.ctx.currentTime; },
      get audible() { return !!v.chaine && this.actif; },
      arreter(fondu = 0.15) {
        if (v.morte) return;
        moteur.faireTaire(v, fondu);
        v.morte = true;
      },
      position(p) {
        const q = vecteur(p);
        if (v.position && distance(q, v.position) < 0.05) return;
        if (v.chaine) v.chaine.placer(q, moteur.ecoute, moteur.ctx.currentTime);
        else v.position = q;
      },
      volume(x) { v.volume = x; v.chaine?.actualiser(moteur.ecoute, moteur.ctx.currentTime); },
      occlusion(o) { v.occlusion = Math.min(1, Math.max(0, o)); v.chaine?.actualiser(moteur.ecoute, moteur.ctx.currentTime); },
      regler(r) {
        Object.assign(v.reglages, r);
        v.nappe?.regler(r, moteur.ctx.currentTime);
        if (v.source && r.hauteur) v.source.playbackRate.setTargetAtTime(r.hauteur, moteur.ctx.currentTime, 0.05);
      },
    };
  }

  private lancer(v: Voie, tampon: AudioBuffer, vitesse: number): boolean {
    v.fin = v.debut + tampon.duration / vitesse;
    if (!this.place(v)) return false;
    v.chaine = new Chaine(this.ctx, v, this.busEffets, this.reverbe.entree, this.ecoute, v.debut);
    const s = this.ctx.createBufferSource();
    s.buffer = tampon;
    s.playbackRate.value = vitesse;
    s.connect(v.chaine.entree);
    const chaine = v.chaine;
    s.onended = () => { v.morte = true; chaine.liberer(); };
    s.start(v.debut);
    v.source = s;
    this.voies.push(v);
    return true;
  }

  /** Joue un son une fois. Une nappe est jouée pendant `duree` secondes. */
  jouer(nom: NomSon, o: OptionsSon = {}): Poignee {
    if (estNappe(nom)) return this.boucle(nom, { ...o, duree: o.duree ?? NAPPES[nom].duree });
    if (!estCoup(nom)) return INERTE;
    this.nettoyer();
    const fiche = COUPS[nom];
    const v = this.voie(nom, o, fiche);
    const al = new Alea(this.banque.graine + ++this.compte * 7919);
    al.suivant();
    let classe = 0;
    let vitesse = (o.hauteur ?? 1) * al.autour(fiche.etendue ?? (nom.startsWith('sirene') || nom === 'cloche_tram' ? 0.004 : 0.03));
    if (fiche.recettes.length === 3) {
      const kg = o.poids ?? 145;
      classe = kg < 105 ? 0 : kg < 230 ? 1 : 2;
      vitesse *= Math.pow([80, 145, 350][classe]! / kg, 0.12);
    }
    v.volume *= (o.intensite ?? 1) * al.autour(0.08);
    return this.lancer(v, this.banque.tirer(nom, al, classe), vitesse) ? this.poignee(v) : INERTE;
  }

  /** Son continu (nappe) ou répété (son bref à une cadence). */
  boucle(nom: NomSon, o: OptionsSon = {}): Poignee {
    if (!estNappe(nom) && !estCoup(nom)) return INERTE;
    this.nettoyer();
    // un son bref mis en boucle applique déjà son niveau à chaque coup : ne pas l'atténuer deux fois
    const fiche = estNappe(nom) ? NAPPES[nom] : { ...COUPS[nom], niveau: 1 };
    const v = this.voie(nom, o, fiche);
    v.durable = true;
    if (o.duree !== undefined) v.fin = v.debut + o.duree;
    const fabrique = estNappe(nom) ? FABRIQUES[nom] : repetition(nom);
    const graine = this.banque.graine + ++this.compte * 7919;
    v.fabrique = (sortie, t) => fabrique({ ctx: this.ctx, sortie, banque: this.banque, alea: new Alea(graine), t0: t, reglages: v.reglages });
    this.voies.push(v);
    this.arbitrer();
    v.nappe?.programmer(Math.min(this.ctx.currentTime + 0.3, v.fin - 0.02));
    return this.poignee(v);
  }

  /** Fait parler un Ouvré : voir `VOIX` pour les timbres. */
  parler(texte: string, voix: NomVoix | Timbre, position?: Position, o: OptionsParole = {}): Enonce {
    this.nettoyer();
    const timbre = timbreDe(voix);
    const r = this.replique(texte, timbre, o.ton, o.graine);
    const tampon = r.tampon;
    const v = this.voie('parole', { ...o, ...(position && { position }) }, { portee: timbre.portee, envoi: 0.25, priorite: 8, niveau: timbre.niveau });
    const vitesse = o.hauteur ?? 1;
    const p = this.lancer(v, tampon, vitesse) ? this.poignee(v) : INERTE;
    // une réplique qu'on doit comprendre : la rue s'efface le temps qu'elle dure
    if (p !== INERTE && audibilite(v, this.ecoute) > 0.3) this.effacerLaRue(v.debut, v.fin);
    const syllabes = r.syllabes.map((s) => ({ ...s, debut: s.debut / vitesse, duree: s.duree / vitesse }));
    return Object.defineProperties({ duree: tampon.duration / vitesse, syllabes } as Enonce, Object.getOwnPropertyDescriptors(p));
  }

  private effacerLaRue(debut: number, fin: number): void {
    const g = this.retrait.gain;
    const t = this.ctx.currentTime;
    this.finParole = Math.max(this.finParole, fin);
    g.cancelScheduledValues(t);
    g.setTargetAtTime(AMBIANCE * SOUS_LA_VOIX, Math.max(t, debut - 0.1), 0.08);
    g.setTargetAtTime(AMBIANCE, this.finParole, 0.4);
  }

  private replique(texte: string, timbre: Timbre, ton?: Ton, graine = 0): Replique {
    const clef = [...Object.values(timbre), ton ?? '', graine, texte].join('|');
    let r = this.repliques.get(clef);
    if (!r) {
      const s = synthetiserVoix(texte, timbre, this.ctx.sampleRate, graine, ton);
      const tampon = this.ctx.createBuffer(1, s.signal.length, this.ctx.sampleRate);
      tampon.getChannelData(0).set(s.signal);
      r = { tampon, syllabes: s.syllabes };
      if (this.repliques.size >= 48) this.repliques.delete(this.repliques.keys().next().value!);
      this.repliques.set(clef, r);
    }
    return r;
  }

  /** Calcule une réplique d'avance (quelques dizaines de ms), pour qu'elle parte sans à-coup. */
  preparerParole(texte: string, voix: NomVoix | Timbre, ton?: Ton, graine = 0): void {
    this.replique(texte, timbreDe(voix), ton, graine);
  }

  private nettoyer(): void {
    const t = this.ctx.currentTime;
    if (this.voies.length > 64) this.voies = this.voies.filter((v) => !v.morte && v.fin > t);
  }

  /** Peut être appelé à chaque image : on ne retouche les couches que si l'état a vraiment changé. */
  ambiance(etat: Partial<EtatAmbiance>): void {
    const n = { ...this.amb.etat, ...etat };
    const clef = [Math.round(n.hauteur), Math.round(Number(n.interieur) * 20), Math.round(n.pression * 50), Math.round(n.heure * 20), Math.round(n.densite * 50), n.lieu].join(' ');
    if (clef === this.clefAmbiance) return;
    this.clefAmbiance = clef;
    const t = this.ctx.currentTime;
    const e = this.amb.regler(etat, t);
    this.reverbe.changer(this.lieuForce ?? lieuDe(e), t);
    this.amb.programmer(t + 0.3);
  }

  /** Fait taire l'ambiance (menu, séquence) ; le prochain `ambiance` la relance. */
  couperAmbiance(): void {
    this.amb.arreter(this.ctx.currentTime);
    this.clefAmbiance = '';
  }

  /** Impose la réverbération (null : suit l'ambiance). */
  reverberation(lieu: Lieu | null): void {
    this.lieuForce = lieu;
    this.reverbe.changer(lieu ?? lieuDe(this.amb.etat), this.ctx.currentTime);
  }

  /** Place les oreilles, en général la caméra, une fois par image. */
  ecouteur(position: Position, avant: Position = [0, 0, -1], haut: Position = [0, 1, 0]): void {
    const p = vecteur(position), a = vecteur(avant), h = vecteur(haut);
    const l = this.ctx.listener;
    if (l.positionX) {
      l.positionX.value = p[0]; l.positionY.value = p[1]; l.positionZ.value = p[2];
      l.forwardX.value = a[0]; l.forwardY.value = a[1]; l.forwardZ.value = a[2];
      l.upX.value = h[0]; l.upY.value = h[1]; l.upZ.value = h[2];
    } else {
      l.setPosition(p[0], p[1], p[2]);
      l.setOrientation(a[0], a[1], a[2], h[0], h[1], h[2]);
    }
    if (Math.hypot(p[0] - this.ecoute[0], p[1] - this.ecoute[1], p[2] - this.ecoute[2]) > 0.2) {
      this.ecoute = p;
      this.ecouteBouge = true;
    }
  }

  volume(v: number): void { this.melange.gain.setTargetAtTime(v, this.ctx.currentTime, 0.05); }
  volumeAmbiance(v: number): void { this.busAmbiance.gain.setTargetAtTime(v, this.ctx.currentTime, 0.1); }
  volumeEffets(v: number): void { this.busEffets.gain.setTargetAtTime(v, this.ctx.currentTime, 0.1); }

  stats(): { voix: number; endormies: number; couches: number; calculBanque: number } {
    const t = this.ctx.currentTime;
    const vivantes = this.voies.filter((v) => !v.morte && v.fin > t);
    return { voix: vivantes.filter((v) => v.chaine).length, endormies: vivantes.filter((v) => !v.chaine).length, couches: this.amb.nombre, calculBanque: Math.round(this.banque.calcul) };
  }

  arreter(): void {
    if (this.horloge !== null) clearInterval(this.horloge);
    this.horloge = null;
    for (const v of this.voies) { this.faireTaire(v, 0.05); v.morte = true; }
    this.voies = [];
    this.amb.arreter(this.ctx.currentTime);
    // le temps du fondu, puis plus rien n'atteint la sortie (contexte prêté par le jeu)
    if (typeof setTimeout === 'function') setTimeout(() => this.melange.disconnect(), 250);
  }
}
