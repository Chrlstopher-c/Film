// Placement d'une voix : atténuation, air, occlusion, envoi dans la réverbération.

export type Position = { x: number; y: number; z: number } | readonly [number, number, number];
export type Vecteur = [number, number, number];

export const vecteur = (p: Position): Vecteur => ('x' in p ? [p.x, p.y, p.z] : [p[0], p[1], p[2]]);

export const distance = (a: Vecteur, b: Vecteur): number => Math.hypot(a[0] - b[0], a[1] - b[1], a[2] - b[2]);

export interface Placement {
  position: Vecteur | null;
  portee: number;
  envoi: number;
  niveau: number;
  volume: number;
  occlusion: number;
}

/** Ce que l'auditeur en perçoit, de 0 à 1 : sert à choisir les voix à garder. */
export function audibilite(p: Placement, ecoute: Vecteur): number {
  const d = p.position ? distance(p.position, ecoute) : 0;
  return p.volume * Math.min(1, p.portee / Math.max(p.portee, d)) * (1 - 0.6 * p.occlusion);
}

/** Entrée → fondu → volume → passe-bas → (panoramique vers le sec) et (envoi vers la réverbération). */
export class Chaine {
  readonly entree: GainNode;
  private readonly vol: GainNode;
  private readonly filtre: BiquadFilterNode;
  private readonly envoi: GainNode;
  private panner: PannerNode | null = null;
  private readonly ctx: BaseAudioContext;
  private readonly p: Placement;
  private readonly sec: AudioNode;

  constructor(ctx: BaseAudioContext, p: Placement, sec: AudioNode, reverbe: AudioNode, ecoute: Vecteur, t: number) {
    this.ctx = ctx;
    this.p = p;
    this.sec = sec;
    this.entree = ctx.createGain();
    this.vol = ctx.createGain();
    this.filtre = ctx.createBiquadFilter();
    this.filtre.type = 'lowpass';
    this.filtre.Q.value = 0.5;
    this.envoi = ctx.createGain();
    this.entree.connect(this.vol);
    this.vol.connect(this.filtre);
    if (p.position) this.spatialiser(p.position, t);
    else this.filtre.connect(sec);
    this.filtre.connect(this.envoi);
    this.envoi.connect(reverbe);
    this.actualiser(ecoute, t, true);
  }

  private spatialiser(v: Vecteur, t: number): void {
    const n = this.ctx.createPanner();
    n.panningModel = 'equalpower';
    n.distanceModel = 'inverse';
    n.refDistance = this.p.portee;
    n.rolloffFactor = 1;
    this.panner = n;
    this.filtre.connect(n);
    n.connect(this.sec);
    this.poser(v, t, true);
  }

  private poser(v: Vecteur, t: number, tout_de_suite = false): void {
    const n = this.panner;
    if (!n) return;
    if (n.positionX) {
      [n.positionX, n.positionY, n.positionZ].forEach((param, i) => {
        if (tout_de_suite) param.value = v[i]!;
        else param.setTargetAtTime(v[i]!, t, 0.03);
      });
    } else n.setPosition(v[0], v[1], v[2]);
  }

  placer(v: Vecteur, ecoute: Vecteur, t: number): void {
    this.p.position = v;
    if (this.panner) this.poser(v, t);
    else {
      this.filtre.disconnect(this.sec);
      this.spatialiser(v, t);
    }
    this.actualiser(ecoute, t);
  }

  /** Recalcule ce qui dépend de la distance et de l'obstacle. */
  actualiser(ecoute: Vecteur, t: number, tout_de_suite = false): void {
    const p = this.p;
    const d = p.position ? distance(p.position, ecoute) : 0;
    const loin = Math.max(0, d - p.portee);
    // l'air mange les aigus au loin ; un mur les coupe franchement
    let f = 19000 / (1 + loin / 45);
    f = Math.exp(Math.log(f) * (1 - p.occlusion) + Math.log(380) * p.occlusion);
    const volume = p.volume * p.niveau * (1 - 0.55 * p.occlusion);
    // le son réfléchi décroît moins vite que le son direct : au loin on n'entend plus que la rue
    const envoi = p.envoi * (p.portee / (p.portee + 0.35 * loin));
    const regle = (param: AudioParam, v: number): void => {
      if (tout_de_suite) param.value = v;
      else param.setTargetAtTime(v, t, 0.05);
    };
    regle(this.filtre.frequency, Math.min(f, this.ctx.sampleRate * 0.45));
    regle(this.vol.gain, volume);
    regle(this.envoi.gain, envoi);
  }

  eteindre(t: number, fondu: number): void {
    this.entree.gain.setTargetAtTime(0, t, Math.max(0.003, fondu / 4));
  }

  apparaitre(t: number, fondu: number): void {
    this.entree.gain.setValueAtTime(0, t);
    this.entree.gain.linearRampToValueAtTime(1, t + fondu);
  }

  liberer(): void {
    for (const n of [this.entree, this.vol, this.filtre, this.envoi, this.panner]) n?.disconnect();
  }
}
