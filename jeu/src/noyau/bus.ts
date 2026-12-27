// Messages entre modules. Un module publie ce qui arrive, les autres écoutent : personne n'appelle personne.
export interface Messages {
  pret: undefined
  /** le joueur vise quelque chose d'utilisable (null : plus rien) */
  viser: Cible | null
  /** le joueur a agi sur une cible */
  agir: Cible
  /** texte d'un habitant ou de la rue, affiché en sous-titre et vocalisé */
  parole: { qui: string; texte: string; voix?: string; pos?: { x: number; y: number; z: number }; duree?: number; /** réplique de l'histoire ou d'une séquence : un passant ne la recouvre pas */ recit?: boolean }
  /** message bref en coin d'écran : gain, perte, objectif */
  avis: { texte: string; genre?: 'info' | 'dette' | 'gain' | 'danger' | 'objectif' }
  dette: { montant: number; motif: string; solde: number }
  objectif: { titre: string; texte: string; pos?: { x: number; y: number; z: number } } | null
  coupure: { rue: number; ouverte: boolean }
  sequence: { id: string; debut: boolean }
  etape: string
  reglage: { nom: string; valeur: number | string | boolean }
  pause: boolean
}
export interface Cible { action: string; nom: string; pos: { x: number; y: number; z: number }; info: Record<string, any>; distance: number }
type Fn<K extends keyof Messages> = (m: Messages[K]) => void
export class Bus {
  private l = new Map<string, Set<any>>()
  sur<K extends keyof Messages>(k: K, f: Fn<K>): () => void { let s = this.l.get(k); if (!s) this.l.set(k, s = new Set()); s.add(f); return () => s!.delete(f) }
  dire<K extends keyof Messages>(k: K, ...m: Messages[K] extends undefined ? [] : [Messages[K]]) { const s = this.l.get(k); if (s) for (const f of [...s]) try { f(m[0]) } catch (e) { console.error(`message ${k}`, e) } }
}
