// L'interface du jeu : un instrument, des plaques, des jetons. Elle offre le service Ihm aux autres modules.
import './ihm.css'
import type { Jeu } from '../noyau/jeu'
import type { Cible, Messages } from '../noyau/bus'
import type { Ihm } from '../noyau/services'
import { accueil } from './accueil'
import { lireDocument, poserChoix, type Ligne } from './dialogues'
import { Instrument } from './instrument'
import { appliquer, chargerReglages, ouvrirPause, reprendreApresRechargement, sauvegarder, type Reglages } from './pause'
import { creer, Pile } from './pile'
import { Tactile } from './tactile'
import { chargerPolices, formeDe, jeton, texture, type Forme } from './tole'

type Mode = 'clavier' | 'manette' | 'doigt'
interface Jeton { el: HTMLElement; reste: number; cle: string }
const majuscule = (s: string) => s.charAt(0).toUpperCase() + s.slice(1)
/** une promesse qui attend un delai de jeu */
interface Delai { reste: number; fin: () => void }

export class Interface implements Ihm {
  racine = creer('div', 'ih'); reglages: Reglages = chargerReglages(); pile: Pile; instrument: Instrument; mode: Mode = matchMedia('(pointer: coarse)').matches ? 'doigt' : 'clavier'
  private reduit = matchMedia('(prefers-reduced-motion: reduce)').matches
  private hud = creer('div', 'ih-hud'); private inviteEl = creer('div', 'ih-invite'); private toucheEl = creer('span', 'ih-touche'); private inviteTexte = creer('span', 'ih-action')
  private sous = creer('div', 'ih-sous'); private sousQui = creer('b'); private sousTexte = creer('span'); private sousReste = 0; private sousCle = ''; /** une réplique de l'histoire tient la ligne */ private tenue = 0
  private pileAvis = creer('div', 'ih-avis'); private jetons: Jeton[] = []
  private bon = creer('div', 'ih-ordre'); private bonTitre = creer('h3'); private bonTexte = creer('p'); private bonDist = creer('span'); private bonReste = 0; private bonPos: { x: number; y: number; z: number } | null = null; private bonTic = 0; private immobile = 0
  private bandes = creer('div', 'ih-bandes'); private enCinema = false
  private noir = creer('div', 'ih-noir'); private fonduA = 0; private fonduDe = 0; private fonduVers = 0; private fonduT = 0; private fonduDuree = 0; private fonduFin: (() => void)[] = []
  private cartons = creer('div', 'ih-cartons'); private delais: Delai[] = []
  private tactile: Tactile | null = null
  private explicite: { texte: string; touche?: string } | null = null; private visee: Cible | null = null; private inviteCle = ''
  private dernierPouls = performance.now(); private commence = false; private avisDette: { t: number; genre: string }[] = []
  private desabonner: (() => void)[] = []; private restaurer: () => void = () => { }
  private surRedim = () => this.redimensionner()
  private surDepart = () => { if (!this.jeu.r.auto) sauvegarder(this.jeu) }
  private surTouche = () => this.changerMode('clavier')
  private surPointeur = (e: PointerEvent) => this.changerMode(e.pointerType === 'mouse' ? 'clavier' : 'doigt')

  constructor(public jeu: Jeu) {
    const R = this.racine; R.dataset.mode = this.mode; R.classList.toggle('ih-reduit', this.reduit)
    this.instrument = new Instrument(this.reduit)
    this.inviteEl.append(this.toucheEl, this.inviteTexte); this.inviteEl.setAttribute('aria-live', 'polite')
    this.sous.append(this.sousQui, this.sousTexte); this.sous.setAttribute('aria-live', 'polite'); this.pileAvis.setAttribute('aria-live', 'polite')
    this.bon.append(this.bonTitre, this.bonTexte, this.bonDist)
    this.bandes.append(creer('i'), creer('i'))
    this.inviteEl.addEventListener('pointerdown', e => { if (this.mode !== 'doigt' || !jeu.entrees.actif) return; e.preventDefault(); jeu.entrees.appuyer('KeyE') })
    this.hud.append(this.instrument.el, this.inviteEl, this.pileAvis, this.bon)
    // ordre des couches : monde, plaques, bandes, noir, textes, cartons, ecrans
    R.append(this.hud, this.bandes, this.noir, this.sous, this.cartons)
    document.body.appendChild(R)
    this.pile = new Pile(jeu, R)
    this.pile.perdue = () => { if (this.commence && !jeu.r.auto && !this.enCinema && !jeu.services.sequences?.enCours) { this.pile.retenirSouris(); this.ouvrirPause() } }

    const base = jeu.r.base
    for (const m of ['laiton', 'email', 'cuivre', 'fer'] as const) R.style.setProperty(`--ih-${m}`, `url(${texture(m)})`)
    chargerPolices(base).then(() => this.instrument.dessinerFonds())

    addEventListener('resize', this.surRedim); addEventListener('pagehide', this.surDepart); addEventListener('keydown', this.surTouche); addEventListener('pointerdown', this.surPointeur, true)
    this.redimensionner()

    // l'inversion verticale et la course au doigt se posent apres la lecture des entrees du coeur
    const E = jeu.entrees, origine = E.lire
    E.lire = () => { origine.call(E); if (this.reglages.inversion) E.regardY = -E.regardY; if (this.tactile?.court && E.actif) E.course = true }
    this.restaurer = () => { E.lire = origine }
    appliquer(jeu, this.reglages)

    const sur = <K extends keyof Messages>(k: K, f: (m: Messages[K]) => void) => this.desabonner.push(jeu.bus.sur(k, f))
    sur('viser', c => { this.visee = c; this.montrerInvite() })
    sur('parole', p => { const j = jeu.joueur?.pos; if (p.pos && j && Math.hypot(p.pos.x - j.x, p.pos.y - j.y, p.pos.z - j.z) > 28) return; const s = p.duree ?? 1.4 + p.texte.length * .06; if (p.recit) this.soustitre(p.qui, p.texte, s); else if (this.tenue <= 0 && !jeu.services.sequences?.enCours) this.ecrire(p.qui, p.texte, s) })
    sur('avis', a => this.avis(a.texte, a.genre))
    // montant > 0 : paye, < 0 : credite. Un changement sans avis donne tout de meme son jeton ; si le module a deja parle, on se tait.
    sur('dette', d => {
      if (!d.montant) return
      const genre = d.montant < 0 ? 'gain' : 'dette', depuis = performance.now() - 80; this.dernierMotif = d.motif; this.dernierInstant = performance.now()
      setTimeout(() => {
        const k = this.avisDette.findIndex(a => a.genre === genre && a.t >= depuis)
        if (k >= 0) { this.avisDette.splice(k, 1); return }
        this.avis(`${majuscule(d.motif)} : ${Math.abs(d.montant).toLocaleString('fr-FR', { maximumFractionDigits: 1 })} th`, genre, false)
      }, 60)
    })
    sur('objectif', o => { this.ordre(o) })
    sur('pret', () => this.pret())

    if (!jeu.r.auto) this.titre()
  }

  private dernierMotif = ''; private dernierInstant = -1e9

  // ------------------------------------------------------------ titre, debut, pause
  private titre() {
    const a = accueil(this.jeu.r.base)
    if (!a.ouvert) { this.commence = true; return }
    const jeu = this.jeu, pause = jeu.pause; jeu.pause = true; jeu.entrees.actif = false
    a.progres(.97, 'les habitants')
    a.auClic(() => {
      this.commence = true; jeu.pause = pause; this.pile.liberer()
      this.demarrerSon(); if (this.mode !== 'doigt') jeu.entrees.capturer()
      this.instrument.montrer(8)
    })
  }
  private demarrerSon() {
    const essayer = () => { const s = this.jeu.services.son; if (!s) return; s.demarrer().then(() => s.volume(this.reglages.volume)).catch(() => { }) }
    essayer()
    // une manette ne vaut pas un geste pour le navigateur : on reessaie au premier clic ou a la premiere touche
    const encore = () => { essayer(); removeEventListener('pointerdown', encore, true); removeEventListener('keydown', encore, true) }
    addEventListener('pointerdown', encore, true); addEventListener('keydown', encore, true)
  }
  private pretFait = false
  private pret() {
    if (this.pretFait) return
    this.pretFait = true; appliquer(this.jeu, this.reglages); reprendreApresRechargement(this.jeu)
    if (!this.jeu.r.auto) { const a = accueil(this.jeu.r.base); if (a.ouvert) a.entrer() }
    const o = this.jeu.services.recit?.objectif; if (o && !this.bonTitre.textContent) this.ordre(o)
  }
  ouvrirPause() { ouvrirPause(this.jeu, this.pile, this.reglages, { change: () => this.redimensionner(), livret: this.jeu.services.corps || this.jeu.services.recit ? () => this.livret() : undefined, reprise: () => this.oublier() }) }
  /** efface ce qui parlait de la partie qu'on quitte */
  private oublier() {
    this.sousReste = 0; this.tenue = 0; this.sous.classList.remove('ih-vu'); for (const j of this.jetons.splice(0)) j.el.remove(); this.avisDette.length = 0
    for (const d of this.delais.splice(0)) d.fin(); void this.fondu(0, 0); this.visee = null; this.explicite = null; this.montrerInvite(); this.instrument.oublier()
  }

  // ------------------------------------------------------------ service Ihm
  invite(texte: string | null, touche?: string) { this.explicite = texte === null ? null : { texte, touche }; if (texte === null) this.visee = null; this.montrerInvite() }
  private montrerInvite() {
    const t = this.explicite?.texte ?? this.visee?.nom ?? '', brut = this.explicite?.touche ?? 'E'
    const touche = this.mode === 'manette' && /^(E|KeyE)$/i.test(brut) ? 'A' : brut.replace(/^Key/, ''), cle = t + '|' + touche + '|' + this.mode
    if (cle === this.inviteCle) return
    this.inviteCle = cle
    // un geste en cours (pourcentage, veille) se regarde : aucune touche a presser
    if (t) { this.inviteTexte.textContent = t; this.toucheEl.textContent = touche; this.toucheEl.hidden = this.mode === 'doigt' || /(\d %|^Veille · \d+ h)$/.test(t) }
    this.inviteEl.classList.toggle('ih-vu', !!t); this.inviteEl.classList.toggle('ih-explicite', !!this.explicite); this.tactile?.agir.classList.toggle('ih-offert', !!t); this.ranger()
  }
  /** appelé par le service : la ligne est tenue pour toute sa durée */
  soustitre(qui: string, texte: string, secondes: number) { this.tenue = texte ? secondes : 0; this.ecrire(qui, texte, secondes) }
  private ecrire(qui: string, texte: string, secondes: number) {
    const cle = qui + '|' + texte
    if (cle === this.sousCle && this.sousReste > 0) { this.sousReste = Math.max(this.sousReste, secondes); return }
    this.sousCle = cle; this.sousQui.textContent = qui; this.sousTexte.textContent = texte; this.sousQui.hidden = !qui; this.sousReste = secondes
    this.sous.classList.toggle('ih-vu', !!texte && this.reglages.soustitres !== 'aucun'); this.ranger()
  }
  avis(texte: string, genre = 'info', externe = true) {
    const t = performance.now()
    if (externe && (genre === 'dette' || genre === 'gain')) { this.avisDette.push({ t, genre }); if (this.avisDette.length > 8) this.avisDette.shift() }
    const cle = genre + texte, deja = this.jetons.find(j => j.cle === cle)
    if (deja) { deja.reste = 5; return }
    const forme: Forme = genre === 'dette' ? formeDe(texte + ' ' + (t - this.dernierInstant < 200 ? this.dernierMotif : '')) : genre === 'gain' ? 'frappe' : genre === 'danger' ? 'danger' : genre === 'objectif' ? 'objectif' : 'info'
    const el = creer('div', `ih-un ih-g-${genre}`); el.innerHTML = jeton(forme); el.append(creer('span', '', texte)); this.pileAvis.prepend(el)
    this.jetons.push({ el, reste: genre === 'objectif' || genre === 'danger' ? 7 : 4.5, cle })
    while (this.jetons.length > 4) this.jetons.shift()!.el.remove()
    if (genre === 'dette' || genre === 'gain') this.instrument.montrer(5)
  }
  choix(titre: string, options: string[]) { return poserChoix(this.pile, titre, options) }
  lire(titre: string, lignes: Ligne[], pied?: string) { return lireDocument(this.pile, titre, lignes, pied) }
  fondu(valeur: number, secondes: number): Promise<void> {
    for (const f of this.fonduFin.splice(0)) f()
    this.fonduDe = this.fonduA; this.fonduVers = Math.max(0, Math.min(1, valeur)); this.fonduT = 0; this.fonduDuree = Math.max(0, secondes)
    if (!this.fonduDuree) { this.noircir(this.fonduVers); return Promise.resolve() }
    return new Promise(ok => this.fonduFin.push(ok))
  }
  private noircir(v: number) { this.fonduA = v; this.noir.style.opacity = v.toFixed(3); this.noir.style.visibility = v > 0 ? 'visible' : 'hidden' }
  cinema(oui: boolean) { this.enCinema = oui; this.racine.classList.toggle('ih-cinema', oui) }
  carton(titre: string, sous = '', secondes = 4): Promise<void> {
    const el = creer('div', 'ih-carton'); if (sous) el.append(creer('p', '', sous)); el.append(creer('h2', '', titre), creer('i'))
    el.style.setProperty('--ih-duree', secondes + 's'); this.cartons.replaceChildren(el)
    return new Promise(ok => this.delais.push({ reste: secondes, fin: () => { el.remove(); ok() } }))
  }

  // ------------------------------------------------------------ ordre de travail (objectif)
  private ordre(o: Messages['objectif']) {
    this.bonPos = o?.pos ?? null
    if (!o) { this.bonReste = 0; this.bonTitre.textContent = ''; this.bon.classList.remove('ih-vu'); return }
    // le meme ordre dont le compte avance garde sa distance a l'ecran
    if (this.bonTitre.textContent !== o.titre) this.bonDist.textContent = ''
    this.bonTitre.textContent = o.titre; this.bonTexte.textContent = o.texte; this.bonReste = 9; this.bonTic = 0
  }

  // ------------------------------------------------------------ livret
  /** le seul livret du jeu : Tab ou L, ou le bouton de l'arret. Sans corps, les comptes du recit suffisent */
  private livret() {
    const c = this.jeu.services.corps, compte = (this.jeu.services.recit as { compte?: { dette: number; avoir: number } } | undefined)?.compte
    if (!c && !compte) return
    const n = (v: number) => v.toLocaleString('fr-FR', { maximumFractionDigits: 1 })
    const L: Ligne[] = [{ g: 'Dû à la Fonderie', d: n(c?.dette ?? compte!.dette) + ' th', ton: 'dette' }]
    if (c) L.push({ g: 'En poche', d: n(c.jetons) + ' th' })
    if (compte?.avoir) L.push({ g: 'Avoir au Magasin', d: n(compte.avoir) + ' th', ton: 'gain' })
    // du plus recent au plus ancien, chaque jour coiffe de son total
    const lignes = c?.lignes ?? [], aujourdhui = (c as { jour?: number } | undefined)?.jour
    let jour: number | null = null, tete = 0, somme = 0
    const clore = () => { if (jour !== null) L[tete] = { g: jour === aujourdhui ? 'Aujourd’hui, jusqu’ici' : `Jour ${jour}, au total`, d: `${n(Math.abs(somme))} th de ${somme > 0 ? 'plus' : 'moins'}`, ton: somme > 0 ? 'dette' : 'gain' } }
    for (let i = lignes.length - 1; i >= 0 && i >= lignes.length - 40; i--) {
      const l = lignes[i], m = Math.floor(l.heure * 60)
      if (l.jour !== jour) { clore(); jour = l.jour; somme = 0; tete = L.push({ g: '' }) - 1 }
      somme += l.montant
      L.push({ g: `${Math.floor(m / 60)} h ${String(m % 60).padStart(2, '0')} · ${majuscule(l.motif)}`, d: (l.montant > 0 ? '+' : '−') + n(Math.abs(l.montant)), ton: l.montant > 0 ? 'dette' : 'gain' })
    }
    clore()
    if (!lignes.length) L.push({ g: 'Aucune ligne neuve. L’ancien solde court toujours.', ton: 'note' })
    void lireDocument(this.pile, 'Livret du 0417', L, 'Propriété de la Fonderie. Rature : interdite.', ['Tab', 'KeyL'])
  }

  // ------------------------------------------------------------ boucle
  private changerMode(m: Mode) {
    if (m === this.mode) return
    this.mode = m; this.racine.dataset.mode = m; this.inviteCle = ''; this.redimensionner(); this.montrerInvite()
  }
  /** une réplique longue monte jusqu'à l'invite : l'invite passe au-dessus. Mesuré aux seuls changements, jamais à chaque image */
  private ranger() {
    const e = this.inviteEl; e.style.top = ''
    // en cinéma l'invite est au coin : rien à déplacer
    if (!this.sous.classList.contains('ih-vu') || !e.classList.contains('ih-vu') || this.racine.classList.contains('ih-cinema')) return
    const s = this.sous.getBoundingClientRect(), r = e.getBoundingClientRect()
    if (r.bottom > s.top - 6 && r.top < s.bottom && r.right > s.left && r.left < s.right) e.style.top = Math.max(8, Math.round(s.top - r.height - 10)) + 'px'
  }
  private redimensionner() {
    const l = innerWidth, h = innerHeight, doigt = this.mode === 'doigt', e = Math.max(1, Math.min(3, Math.min(l / 1280, h / 720)))
    let L = Math.min(330, Math.max(216, l * .25)) * e
    L = Math.round(Math.min(L, l * (doigt ? .54 : .62), h * (doigt ? .62 : .8)))
    const R = this.racine
    R.style.fontSize = (15 + (e - 1) * 15 + (e === 1 && l >= 1000 ? 1 : 0)).toFixed(1) + 'px'
    R.style.setProperty('--ih-instr-l', L + 'px'); R.style.setProperty('--ih-instr-h', Math.round(L * 204 / 330) + 'px')
    R.classList.toggle('ih-etroit', l < 760); R.classList.toggle('ih-couche', l > h); R.classList.toggle('ih-doigt', doigt); R.dataset.sous = this.reglages.soustitres
    this.instrument.dimensionner(L, devicePixelRatio || 1)
    this.sous.classList.toggle('ih-vu', this.sousReste > 0 && this.reglages.soustitres !== 'aucun'); this.ranger()
    if ((doigt || this.jeu.entrees.tactile) && !this.tactile) { this.tactile = new Tactile(this.jeu, () => this.ouvrirPause()); this.racine.insertBefore(this.tactile.el, this.bandes.nextSibling) }
    if (this.tactile) this.tactile.el.hidden = !doigt
  }
  avancer(dt: number) {
    const jeu = this.jeu, maintenant = performance.now(), reel = Math.min(.1, (maintenant - this.dernierPouls) / 1000); this.dernierPouls = maintenant
    // le champ de vision choisi ; une séquence garde sa focale
    const k = jeu.moteur.camera; if (!jeu.r.auto && !jeu.cameraTenue && !jeu.services.sequences?.enCours && k.fov !== jeu.image.champ) { k.fov = jeu.image.champ; k.updateProjectionMatrix() }
    if (!this.pretFait && !jeu.r.auto) this.pret()
    // les textes attendent pendant l'arret ; en essai pilote, le temps simule fait foi
    const arrete = this.pile.ecrans.some(e => e.pause), pas = arrete || !this.commence && !jeu.r.auto ? 0 : dt > 0 ? dt : reel
    const manette = navigator.getGamepads?.()[0]
    if (manette && (manette.buttons.some(b => b.pressed) || Math.abs(manette.axes[0] ?? 0) > .4 || Math.abs(manette.axes[2] ?? 0) > .4)) this.changerMode('manette')
    if (jeu.entrees.tactile && !this.tactile) this.changerMode('doigt')

    this.pile.avancer(reel || dt)
    if (!this.pile.ecrans.length && jeu.entrees.actif && this.commence) {
      // pendant une sequence, Echap la passe : seul P arrete
      if (jeu.entrees.presse('KeyP') || !jeu.services.sequences?.enCours && jeu.entrees.presse('Escape')) this.ouvrirPause()
      else if (jeu.entrees.presse('Tab', 'KeyL') && !this.enCinema && !jeu.services.sequences?.enCours) this.livret()
    }

    const vit = jeu.joueur?.vitesse ?? 0
    this.instrument.avancer(dt, jeu.services.corps, vit < .06 && !jeu.cameraTenue, this.enCinema || !this.commence && !jeu.r.auto)

    if (this.tenue > 0) this.tenue -= pas
    if (this.sousReste > 0 && (this.sousReste -= pas) <= 0) { this.sous.classList.remove('ih-vu'); this.ranger() }
    const cache = this.enCinema ? 0 : pas
    for (let i = this.jetons.length - 1; i >= 0; i--) { const j = this.jetons[i]; if ((j.reste -= cache) <= 0) { this.jetons.splice(i, 1); j.el.classList.add('ih-parti'); setTimeout(() => j.el.remove(), 320) } }

    if (this.bonTitre.textContent) {
      this.immobile = vit < .06 ? this.immobile + cache : 0; if (this.bonReste > 0) this.bonReste -= cache
      const vu = this.bonReste > 0 || this.immobile > 3.5
      this.bon.classList.toggle('ih-vu', vu)
      // la distance se dit comme sur une borne : en metres
      if (vu && this.bonPos && jeu.joueur && (this.bonTic -= pas) <= 0) { this.bonTic = .5; const p = jeu.joueur.pos, d = Math.hypot(this.bonPos.x - p.x, this.bonPos.z - p.z), t = d > 3 ? `${Math.round(d)} M` : 'ICI'; if (this.bonDist.textContent !== t) this.bonDist.textContent = t }
    }

    if (this.fonduDuree > 0) {
      this.fonduT += pas; const k = Math.min(1, this.fonduT / this.fonduDuree); this.noircir(this.fonduDe + (this.fonduVers - this.fonduDe) * k)
      if (k >= 1) { this.fonduDuree = 0; for (const f of this.fonduFin.splice(0)) f() }
    }
    for (let i = this.delais.length - 1; i >= 0; i--) { const d = this.delais[i]; if ((d.reste -= pas) <= 0) { this.delais.splice(i, 1); d.fin() } }
    this.cartons.classList.toggle('ih-fige', arrete || !this.commence && !jeu.r.auto)
  }
  fermer() {
    for (const f of this.desabonner) f(); this.restaurer(); this.pile.fermer(); this.tactile?.fermer(); this.racine.remove()
    removeEventListener('resize', this.surRedim); removeEventListener('pagehide', this.surDepart); removeEventListener('keydown', this.surTouche); removeEventListener('pointerdown', this.surPointeur, true)
  }
}
