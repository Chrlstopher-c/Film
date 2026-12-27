// Ce que l'étape en cours du récit impose aux gestes : le rythme de sa porte et sa vanne. Lu dans ses données, sans toucher à son moteur.
import scenario from '../../donnees/recit.json' with { type: 'json' }

export interface Consigne { rythme?: { periode: number; ouvert: number }; coupure: boolean }
interface Decor { coupure?: boolean }
interface Etape { id: string; decor?: Decor | null; fin: { rythme?: { periode: number; ouvert: number } } }
const ETAPES = new Map<string, Consigne>()
for (const c of (scenario as unknown as { chapitres: { decor?: Decor | null; etapes: Etape[] }[] }).chapitres) for (const e of c.etapes) ETAPES.set(e.id, { rythme: e.fin.rythme, coupure: e.decor?.coupure ?? c.decor?.coupure ?? false })

export const consigne = (etape: string | undefined): Consigne | undefined => etape === undefined ? undefined : ETAPES.get(etape)
