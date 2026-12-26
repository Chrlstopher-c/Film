// Découverte des modules : tout fichier src/<dossier>/<nom>.module.ts est chargé et installé, dans l'ordre de son champ « ordre ».
import type { Jeu, Module } from './jeu'
export interface Definition { nom: string; ordre?: number; installer(jeu: Jeu): Promise<Module | void> | Module | void }
const fichiers = import.meta.glob('../*/*.module.ts') as Record<string, () => Promise<{ default: Definition }>>
export async function installerModules(jeu: Jeu, suivi: (nom: string) => void = () => { }): Promise<string[]> {
  const L: Definition[] = []; await Promise.all(Object.entries(fichiers).map(async ([f, c]) => { try { L.push((await c()).default) } catch (e) { console.error('module illisible', f, e) } })); L.sort((a, b) => (a.ordre ?? 50) - (b.ordre ?? 50)); const faits: string[] = []
  for (const d of L) { suivi(d.nom); try { const m = await d.installer(jeu); if (m) jeu.brancher(m); faits.push(d.nom) } catch (e) { console.error('module en panne', d.nom, e) } } return faits
}
