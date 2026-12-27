// Questions posees au joueur et documents a lire : des toles eclairees, pas des fenetres.
import { creer, type Ecran, type Pile } from './pile'
import { formeDe, jeton } from './tole'

export function poserChoix(pile: Pile, titre: string, options: string[], laisser = 'S’en aller'): Promise<number> {
  return new Promise(ok => {
    const el = creer('div', 'ih-ecran ih-ecran-choix'), tole = creer('div', 'ih-tole ih-question'), liste = creer('div', 'ih-options')
    el.setAttribute('role', 'dialog'); el.setAttribute('aria-label', titre)
    tole.append(creer('h2', '', titre), liste); el.append(tole)
    let fait = false
    const ecran: Ecran = { el, prises: [], i: 0, retour: () => finir(-1), numeros: true }
    const finir = (k: number) => { if (fait) return; fait = true; pile.retirer(ecran); ok(k) }
    options.forEach((o, k) => { const b = creer('button', 'ih-option'); b.type = 'button'; b.append(creer('span', 'ih-num', String(k + 1)), creer('span', '', o)); liste.append(b); ecran.prises.push({ el: b, activer: () => finir(k) }) })
    const partir = creer('button', 'ih-partir', laisser); partir.type = 'button'; liste.append(partir); ecran.prises.push({ el: partir, activer: () => finir(-1) })
    pile.ouvrir(ecran)
  })
}

export interface Ligne { g: string; d?: string; ton?: 'dette' | 'gain' | 'note' }
export function lireDocument(pile: Pile, titre: string, lignes: Ligne[], pied?: string, ferme?: string[]): Promise<void> {
  return new Promise(ok => {
    const sorte = /livret|compte|dette/i.test(titre) ? 'cuivre' : /plaque|bon |convocation|arr[eê]t/i.test(titre) ? 'laiton' : 'email'
    const el = creer('div', 'ih-ecran ih-ecran-lire'), tole = creer('div', `ih-tole ih-document ih-${sorte}`), corps = creer('div', 'ih-lignes')
    el.setAttribute('role', 'dialog'); el.setAttribute('aria-label', titre)
    for (const l of lignes) {
      const p = creer('p', 'ih-ligne' + (l.ton ? ' ih-' + l.ton : '') + (l.d === undefined ? ' ih-seule' : ''))
      // sur le livret, chaque ligne de dette porte son poincon
      if (sorte === 'cuivre' && /^[+−-]/.test(l.d ?? '')) { const s = creer('span', 'ih-trou'); s.innerHTML = jeton(l.ton === 'gain' ? 'frappe' : formeDe(l.g)); p.append(s) }
      p.append(creer('span', 'ih-g', l.g)); if (l.d !== undefined) p.append(creer('span', 'ih-conduite'), creer('span', 'ih-d', l.d)); corps.append(p)
    }
    const b = creer('button', 'ih-fermer', 'Refermer'); b.type = 'button'
    tole.append(creer('h2', '', titre), corps); if (pied) tole.append(creer('p', 'ih-pied', pied)); tole.append(b); el.append(tole)
    let fait = false
    const finir = () => { if (fait) return; fait = true; pile.retirer(ecran); ok() }
    const ecran: Ecran = { el, prises: [{ el: b, activer: finir }], i: 0, retour: finir, defile: corps, ferme }
    pile.ouvrir(ecran)
  })
}
