// Arret : reglages, reprise d'une sauvegarde, recommencer. La sauvegarde vient du service recit.
import type { Jeu } from '../noyau/jeu'
import { creer, type Ecran, type Pile, type Prise } from './pile'
import { poserChoix } from './dialogues'
import { garderImage, LIMITES } from '../noyau/image'
import type { Carte } from '../noyau/carte'

/** ce que l'application de bureau offre à la page (bureau/pont.cjs) ; absent dans un navigateur */
const bureau = () => (window as unknown as { bureau?: { quitter(): void } }).bureau
/** une phrase sous le nom de la carte quand elle n'est pas à la hauteur */
function reproche(c: Carte): string {
  if (c.genre === 'logicielle') return 'Rendu logiciel : la carte graphique ne sert pas. Mettez son pilote à jour, puis relancez.'
  if (c.genre === 'integree') return 'Puce intégrée. S’il y a une carte dédiée : Windows, Paramètres, Système, Affichage, Graphiques, Performances élevées.'
  return ''
}

export interface Reglages { volume: number; sensibilite: number; soustitres: 'grands' | 'normaux' | 'aucun'; inversion: boolean }
const CLE = 'hautfourneau.reglages', SAUVE = 'hautfourneau.sauvegarde', REPRISE = 'hautfourneau.reprendre', QUALITE = 'hautfourneau.qualite'
const lire = (k: string, s: 'localStorage' | 'sessionStorage' = 'localStorage') => { try { return window[s].getItem(k) } catch { return null } }
/** faux si le stockage est refuse */
const ecrire = (k: string, v: string | null, s: 'localStorage' | 'sessionStorage' = 'localStorage') => { try { if (v === null) window[s].removeItem(k); else window[s].setItem(k, v); return true } catch { return false } }
/** une partie effacee ne doit pas se reecrire en quittant la page */
let effacee = false

export function chargerReglages(): Reglages {
  const d: Reglages = { volume: .8, sensibilite: 1, soustitres: 'normaux', inversion: false }
  try { const o = JSON.parse(lire(CLE) ?? '{}'); if (typeof o.volume === 'number') d.volume = Math.max(0, Math.min(1, o.volume)); if (typeof o.sensibilite === 'number') d.sensibilite = Math.max(.3, Math.min(2.5, o.sensibilite)); if (['grands', 'normaux', 'aucun'].includes(o.soustitres)) d.soustitres = o.soustitres; d.inversion = !!o.inversion } catch { /* reglages illisibles */ }
  return d
}
/** applique les reglages au jeu ; le son peut arriver plus tard */
export function appliquer(jeu: Jeu, r: Reglages) { jeu.entrees.sensibilite = r.sensibilite; jeu.services.son?.volume(r.volume) }
export function sauvegarder(jeu: Jeu) { if (effacee) return; try { const s = jeu.services.recit?.sauver(); if (s) ecrire(SAUVE, s) } catch (e) { console.error('sauvegarde', e) } }
/** apres un rechargement demande par l'interface (changement de qualite), revient ou l'on en etait */
export function reprendreApresRechargement(jeu: Jeu) { if (lire(REPRISE, 'sessionStorage')) { ecrire(REPRISE, null, 'sessionStorage'); charger(jeu) } }
function charger(jeu: Jeu): boolean { const s = lire(SAUVE); if (!s || !jeu.services.recit) return false; try { jeu.services.recit.charger(s); return true } catch (e) { console.error('reprise', e); return false } }

export interface Suites { /** un reglage a change */ change: () => void; /** ouvre le livret, s'il y a un corps */ livret?: () => void; /** une sauvegarde vient d'etre reprise : les messages de l'ancienne partie s'effacent */ reprise: () => void }

export function ouvrirPause(jeu: Jeu, pile: Pile, r: Reglages, suites: Suites): void {
  if (pile.ecrans.some(e => e.pause)) return
  const el = creer('div', 'ih-ecran ih-ecran-pause'), tole = creer('div', 'ih-tole ih-menu ih-laiton'), corps = creer('div', 'ih-reglages')
  el.setAttribute('role', 'dialog'); el.setAttribute('aria-label', 'Arrêt')
  // les boutons viennent avant les reglages : la navigation suit l'ordre a l'ecran
  const prises: Prise[] = [], boutons: Prise[] = [], dejaEnPause = jeu.pause
  let fait = false
  const fermer = () => { if (fait) return; fait = true; pile.retirer(ecran); if (!dejaEnPause) { jeu.pause = false; jeu.bus.dire('pause', false) } }
  const ecran: Ecran = { el, prises, i: 0, retour: fermer, pause: true }
  const dire = (nom: string, valeur: number | string | boolean) => { ecrire(CLE, JSON.stringify(r)); appliquer(jeu, r); suites.change(); jeu.bus.dire('reglage', { nom, valeur }) }
  const image = creer('div', 'ih-reglages ih-image'); let ou = corps
  const rang = (nom: string, classe = '') => { const l = creer('div', 'ih-rang ' + classe); l.tabIndex = 0; l.setAttribute('aria-label', nom); const v = creer('div', 'ih-valeur'); l.append(creer('span', 'ih-nom', nom), v); ou.append(l); return { l, v } }
  /** quelques crans : on clique un cran, ou gauche et droite */
  const crans = <T extends string | boolean | number>(nom: string, choix: [T, string][], lit: () => T, met: (x: T) => void) => {
    const { l, v } = rang(nom), B = choix.map(([x, t]) => { const b = creer('button', 'ih-cran', t); b.type = 'button'; b.tabIndex = -1; b.onclick = e => { e.stopPropagation(); met(x); montrer() }; v.append(b); return b })
    const montrer = () => B.forEach((b, i) => b.setAttribute('aria-pressed', String(choix[i][0] === lit())))
    const k = () => Math.max(0, choix.findIndex(c => c[0] === lit()))
    montrer(); prises.push({ el: l, ajuster: s => { met(choix[Math.max(0, Math.min(choix.length - 1, k() + s))][0]); montrer() }, activer: () => { met(choix[(k() + 1) % choix.length][0]); montrer() } })
  }
  const reglette = (nom: string, min: number, max: number, pas: number, lit: () => number, met: (x: number) => void, ecrit: (x: number) => string) => {
    const { l, v } = rang(nom), c = creer('input'), t = creer('output')
    c.type = 'range'; c.min = String(min); c.max = String(max); c.step = String(pas); c.value = String(lit()); c.tabIndex = -1; c.setAttribute('aria-label', nom); t.textContent = ecrit(lit())
    const pose = (x: number) => { met(Math.max(min, Math.min(max, x))); c.value = String(lit()); t.textContent = ecrit(lit()) }
    c.oninput = () => pose(+c.value); v.append(c, t); prises.push({ el: l, ajuster: s => pose(+(lit() + s * pas).toFixed(3)) })
  }
  reglette('Volume', 0, 1, .05, () => r.volume, x => { r.volume = x; dire('volume', x) }, x => String(Math.round(x * 100)))
  reglette('Sensibilité', .3, 2.5, .1, () => r.sensibilite, x => { r.sensibilite = x; dire('sensibilite', x) }, x => x.toFixed(1).replace('.', ','))
  crans('Sous-titres', [['aucun', 'Aucun'], ['normaux', 'Normaux'], ['grands', 'Grands']], () => r.soustitres, x => { r.soustitres = x; dire('soustitres', x) })
  crans('Regard vertical', [[false, 'Droit'], [true, 'Inversé']], () => r.inversion, x => { r.inversion = x; dire('inversion', x) })
  ou = image; image.append(creer('h3', 'ih-nom', 'Image'))
  const qualite = () => jeu.r.qualite
  crans('Qualité', [['legere', 'Légère'], ['moyenne', 'Moyenne'], ['haute', 'Haute'], ['ultra', 'Ultra']], qualite, x => {
    if (x === jeu.r.qualite) return
    poserChoix(pile, 'Changer la qualité recharge le quartier.', ['Recharger maintenant'], 'Revenir').then(k => {
      if (k !== 0) return
      jeu.bus.dire('reglage', { nom: 'qualite', valeur: x }); sauvegarder(jeu); ecrire(REPRISE, '1', 'sessionStorage')
      // l'adresse l'emporte sur le choix garde : on l'efface, sauf si rien n'a pu etre garde
      const u = new URL(location.href); if (ecrire(QUALITE, x)) u.searchParams.delete('q'); else u.searchParams.set('q', x)
      if (u.href === location.href) location.reload(); else location.href = u.href
    })
  })
  const I = jeu.image, note = (nom: string, valeur: number | boolean) => { garderImage(I); jeu.bus.dire('reglage', { nom, valeur }); suivre() }
  reglette('Échelle de rendu', 50, 200, 5, () => Math.round(I.echelle * 100), x => { if (x / 100 === I.echelle) return; I.echelle = x / 100; note('echelle', I.echelle) }, x => x + '\u00a0%')
  crans('Résolution dynamique', [[true, 'Oui'], [false, 'Non']], () => I.dynamique, x => { I.dynamique = x; note('dynamique', x) })
  crans('Images par seconde', LIMITES.map(n => [n, n ? String(n) : 'Sans limite'] as [number, string]), () => I.limite, x => { I.limite = x; note('limite', x) })
  reglette('Champ de vision', 45, 90, 1, () => I.champ, x => { I.champ = x; note('champ', x) }, x => x + '°')
  // la carte vraiment utilisée, et la taille d'image qu'elle calcule en ce moment
  const fiche = creer('div', 'ih-carte'), taille = creer('p'); let suivre = () => { }
  if (jeu.carte) {
    fiche.append(creer('p', '', 'Carte graphique : ' + jeu.carte.nom), taille); const mal = reproche(jeu.carte); if (mal) { const p = creer('p', 'ih-reproche', mal); p.setAttribute('role', 'alert'); fiche.append(p) }
    image.append(fiche)
  }
  suivre = () => { const m = jeu.moteur; taille.textContent = `Image calculée : ${m.L} × ${m.H}` + (jeu.resolution && jeu.resolution.cran ? ` (dynamique : ${Math.round(jeu.resolution.facteur * 100)}\u00a0%)` : '') }
  suivre()
  const actions = creer('div', 'ih-actions')
  const bouton = (texte: string, f: () => void, classe = '') => { const b = creer('button', 'ih-bouton ' + classe, texte); b.type = 'button'; actions.append(b); boutons.push({ el: b, activer: f }); return b }
  bouton('Reprendre', fermer, 'ih-principal')
  const o = jeu.services.recit?.objectif
  // au doigt comme a la manette, le livret s'ouvre d'ici
  if (suites.livret) bouton('Lire le livret', suites.livret)
  // une sequence en cours appartient a la partie qu'on quitte
  const reprise = bouton('Reprendre la dernière sauvegarde', () => { jeu.services.sequences?.passer(); if (charger(jeu)) { suites.reprise(); fermer() } })
  if (!jeu.services.recit || !lire(SAUVE)) { reprise.disabled = true; boutons.pop() }
  bouton('Recommencer à 5 h 40', () => { poserChoix(pile, 'La sauvegarde sera effacée.', ['Recommencer à 5 h 40'], 'Revenir').then(k => { if (k !== 0) return; effacee = true; ecrire(SAUVE, null); location.reload() }) })
  if (bureau()) bouton('Quitter le jeu', () => { sauvegarder(jeu); bureau()!.quitter() })
  prises.unshift(...boutons)
  tole.append(creer('h2', '', 'Arrêt'))
  if (o) { const p = creer('p', 'ih-bon'); p.append(creer('b', '', o.titre), ' ', o.texte); tole.append(p) }
  const colonnes = creer('div', 'ih-colonnes'), gauche = creer('div'); gauche.append(actions, corps); colonnes.append(gauche, image)
  tole.classList.add('ih-large')
  tole.append(colonnes, creer('p', 'ih-pied ih-touches', 'ZQSD ou WASD\u00a0marcher · Maj\u00a0courir · E\u00a0agir · V\u00a0vue · Tab\u00a0ou\u00a0L\u00a0livret · P\u00a0arrêt'))
  el.append(tole)
  if (!dejaEnPause) { jeu.pause = true; jeu.bus.dire('pause', true) }
  pile.ouvrir(ecran)
}
