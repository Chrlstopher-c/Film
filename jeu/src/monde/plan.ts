// Plan du quartier : types, repère d'un placement, emprise des volumes de lumière. Partagé par le jeu et la cuisson (Node), donc sans dépendance.
export interface Placement { p: string; x: number; y: number; z: number; l?: number; e?: number; s?: number; o?: Record<string, any> }
export interface Gabarit { genre: string; dims: number[] }
export interface Plan { nom: string; gabarits: Record<string, Gabarit>; placements: Placement[]; vie: any; figurants?: { p: string; x: number; y: number; z: number; cap: number; c: string; q: number; h?: number[]; va?: number[] }[]; joueur: { x: number; y: number; z: number; cap: number } }
export const EMPRISE = { origine: [-84, -3, -104], dims: [224, 72, 240], cellule: .75 }
/** repère 3x4, ligne par ligne : lacet en degrés autour de la verticale, 0 = regarde le sud (+z), 90 = l'est (+x) */
export function repere(p: Placement): number[] { const a = (p.l ?? 0) * Math.PI / 180, e = p.e ?? 1, c = Math.cos(a) * e, s = Math.sin(a) * e; return [c, 0, s, p.x, 0, e, 0, p.y, -s, 0, c, p.z] }
export const point = (m: ArrayLike<number>, p: ArrayLike<number>): [number, number, number] => [m[0] * p[0] + m[1] * p[1] + m[2] * p[2] + m[3], m[4] * p[0] + m[5] * p[1] + m[6] * p[2] + m[7], m[8] * p[0] + m[9] * p[1] + m[10] * p[2] + m[11]]
export const vecteur = (m: ArrayLike<number>, p: ArrayLike<number>): [number, number, number] => { const x = m[0] * p[0] + m[1] * p[1] + m[2] * p[2], y = m[4] * p[0] + m[5] * p[1] + m[6] * p[2], z = m[8] * p[0] + m[9] * p[1] + m[10] * p[2], l = Math.hypot(x, y, z) || 1; return [x / l, y / l, z / l] }
/** ce qui bouge n'entre ni dans la lumière cuite ni dans les collisions fixes */
export const MOBILES = new Set(['creature', 'vehicule', 'menuaille'])
/** les lampes de ces groupes brûlent du charbon : elles survivent à une coupure de l'Artère */
export const FOYERS = new Set(['forge', 'braise', 'foyer', 'brasero', 'coulee'])
export const LOINTAINS = new Set(['cheminee_mere', 'silhouette_quartier', 'verriere_lointaine'])
