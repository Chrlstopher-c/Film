// Point d'entrée du son (contrat, section 6). Tout est synthétisé, rien n'est téléchargé.
import { INERTE, MoteurSon } from './moteur';
import type { Enonce, OptionsParole, OptionsSon, Poignee } from './moteur';
import type { EtatAmbiance } from './ambiance';
import type { NomSon } from './catalogue';
import type { Lieu } from './reverbe';
import type { Position } from './spatial';
import { decouper, timbreDe } from './voix';
import type { NomVoix, Timbre, Ton } from './voix';

let moteur: MoteurSon | null = null;
let attente: Promise<void> | null = null;
let prete = false;
/** Un contexte fourni par le jeu reste à lui : on ne le ferme pas. */
let aMoi = true;

/** Sans moteur, la réplique garde sa durée : les sous-titres marchent quand même. */
function muet(texte: string, voix: NomVoix | Timbre, o: OptionsParole = {}): Enonce {
  const { syllabes, duree } = decouper(texte, timbreDe(voix), o.graine, o.ton);
  const v = o.hauteur ?? 1;
  return Object.assign({ duree: duree / v, syllabes: syllabes.map((s) => ({ ...s, debut: s.debut / v, duree: s.duree / v })) }, INERTE);
}

/** resume() ne vaut que pour un contexte vivant : un contexte hors ligne le refuse tant qu'il ne rend pas. */
function reprendre(ctx: BaseAudioContext): void {
  if ('startRendering' in ctx) return;
  (ctx as AudioContext).resume?.()?.catch(() => { /* pas encore de geste du joueur */ });
}

export const Son = {
  /** À appeler depuis un geste du joueur (clic, touche). La promesse se résout quand tout est calculé. */
  demarrer(options: { graine?: number; volume?: number; contexte?: AudioContext } = {}): Promise<void> {
    if (moteur) {
      reprendre(moteur.ctx);
      return attente!;
    }
    aMoi = !options.contexte;
    const ctx = options.contexte ?? new AudioContext({ latencyHint: 'interactive' });
    reprendre(ctx);
    const m = new MoteurSon(ctx, options);
    moteur = m;
    m.demarrerHorloge();
    attente = m.preparer().then(() => { if (moteur === m) prete = true; });
    return attente;
  },
  /** Vrai quand la banque et les réverbérations sont calculées. */
  get pret(): boolean { return prete; },
  get moteur(): MoteurSon | null { return moteur; },
  jouer(nom: NomSon, options?: OptionsSon): Poignee { return moteur ? moteur.jouer(nom, options) : INERTE; },
  boucle(nom: NomSon, options?: OptionsSon): Poignee { return moteur ? moteur.boucle(nom, options) : INERTE; },
  ambiance(etat: Partial<EtatAmbiance>): void { moteur?.ambiance(etat); },
  parler(texte: string, voix: NomVoix | Timbre, position?: Position, options?: OptionsParole): Enonce {
    return moteur ? moteur.parler(texte, voix, position, options) : muet(texte, voix, options);
  },
  preparerParole(texte: string, voix: NomVoix | Timbre, ton?: Ton, graine?: number): void { moteur?.preparerParole(texte, voix, ton, graine); },
  ecouteur(position: Position, avant?: Position, haut?: Position): void { moteur?.ecouteur(position, avant, haut); },
  couperAmbiance(): void { moteur?.couperAmbiance(); },
  reverberation(lieu: Lieu | null): void { moteur?.reverberation(lieu); },
  volume(v: number): void { moteur?.volume(v); },
  volumeAmbiance(v: number): void { moteur?.volumeAmbiance(v); },
  volumeEffets(v: number): void { moteur?.volumeEffets(v); },
  stats() { return moteur?.stats() ?? null; },
  arreter(): void {
    if (!moteur) return;
    moteur.arreter();
    if (aMoi) void (moteur.ctx as AudioContext).close?.();
    moteur = null;
    attente = null;
    prete = false;
  },
};

export { MoteurSon, VOIX_MAX } from './moteur';
export type { Enonce, OptionsParole, OptionsSon, Poignee } from './moteur';
export { NOMS_SONS, COUPS, NAPPES } from './catalogue';
export type { NomSon, NomCoup } from './catalogue';
export type { NomNappe, Reglages } from './boucles';
export { activite, dosage, hauteurSireneStrate, lieuDe } from './ambiance';
export type { EtatAmbiance } from './ambiance';
export { LIEUX } from './reverbe';
export type { Lieu } from './reverbe';
export type { Position } from './spatial';
export { VOIX, analyser, decouper, enLettres, lireChiffres, syllabes, synthetiserVoix } from './voix';
export type { NomVoix, Syllabe, Timbre, Ton, Organe } from './voix';
