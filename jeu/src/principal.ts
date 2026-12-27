// Entrée du jeu. ?auto=1 : conduit par un script (captures, essais), sans boucle ni interface.
import { Jeu } from './noyau/jeu'
import { installerModules } from './noyau/modules'
import { accueil } from './interface/accueil'
import { QUALITES } from './rendu/moteur'
import { lireCarte } from './noyau/carte'
import { Chrono } from './noyau/chrono'
import { Resolution } from './noyau/resolution'
const P = new URLSearchParams(location.search), cv = document.getElementById('c') as HTMLCanvasElement, auto = P.has('auto'), tactile = matchMedia('(pointer: coarse)').matches, garde = (() => { try { return localStorage.getItem('hautfourneau.qualite') } catch { return null } })()
// dans l'application de bureau, le premier lancement prend Ultra sur une carte dédiée, Haute sinon
const carte = auto ? null : lireCarte(), voulue = P.get('q') ?? garde ?? ('bureau' in window ? (carte?.genre === 'dediee' ? 'ultra' : 'haute') : tactile ? 'legere' : 'haute'), q = voulue in QUALITES ? voulue : 'haute'
const jeu = new Jeu(cv, { qualite: q, base: P.get('base') ?? './', taille: +(P.get('taille') ?? (q === 'legere' ? 512 : 1024)), auto }); jeu.carte = carte; (window as any).jeu = jeu
if (auto) {
  ;(window as any).pret = (async () => { await jeu.charger(() => { }); const modules = await installerModules(jeu); jeu.minuterie = false; return { modules, absentes: jeu.monde.absentes, poses: jeu.monde.poses.length, triangles: jeu.monde.collisions.triangles, sources: jeu.moteur.sources.length } })()
  /** une image : { l, h, pos, cible, fov, heure, avance (s simulées), images, courant } */
  ;(window as any).filmer = async (o: any) => {
    if (cv.width !== o.l || cv.height !== o.h) { cv.style.width = o.l + 'px'; cv.style.height = o.h + 'px'; jeu.tailler(o.l, o.h) } if (o.heure !== undefined) jeu.jour.heure = o.heure; if (o.courant !== undefined) jeu.jour.courant = jeu.jour.tension = o.courant; if (o.joueur) jeu.joueur.aller(o.joueur[0], o.joueur[1], o.joueur[2], (o.joueur[3] ?? 0) * Math.PI / 180); jeu.cameraTenue = !!o.pos
    let t = o.avance ?? 0; while (t > 0) { jeu.avancer(Math.min(.05, t)); t -= .05 } jeu.moteur.couper(); const n = o.images ?? 6; for (let i = 0; i < n; i++) { jeu.avancer(o.pas ?? 0); if (o.pos) jeu.viser(o.pos, o.cible, o.fov ?? 55); jeu.dessiner(o.pas ?? 0) } if (o.expo) { jeu.moteur.expoAuto = false; jeu.moteur.exposition = o.expo } const k = document.createElement('canvas'); k.width = o.l; k.height = o.h; k.getContext('2d')!.drawImage(cv, 0, 0); return k.toDataURL('image/jpeg', .92)
  }
} else {
  // résolution : pixels de l'écran × échelle choisie × résolution dynamique (noyau/resolution.ts)
  const gl = jeu.moteur.rendu.getContext() as WebGL2RenderingContext, res = jeu.resolution = new Resolution(q), chrono = jeu.chrono = new Chrono(gl), maxi = gl.getParameter(gl.MAX_RENDERBUFFER_SIZE) as number
  let calme = 0, creux = false, avant = 0
  const t = () => {
    // 100 % = les pixels de l'écran en haute et ultra ; les puces intégrées gardent un plafond, les profils légers aussi
    const faible = carte?.genre === 'integree' || carte?.genre === 'logicielle', base = q === 'legere' || q === 'moyenne' ? Math.min(devicePixelRatio, 1) : Math.min(devicePixelRatio, faible ? 1.5 : 4)
    cv.style.width = '100vw'; cv.style.height = '100vh'; jeu.tailler(innerWidth, innerHeight, Math.min(base * jeu.image.echelle * res.facteur, maxi / Math.max(innerWidth, innerHeight))); calme = Math.max(calme, 2)
  }; t()
  const dessiner = jeu.dessiner.bind(jeu); jeu.dessiner = (dt: number) => { const m = performance.now(); if (m - avant > 250) creux = true; avant = m; chrono.debut(); dessiner(dt); chrono.fin() }
  const etat = document.createElement('div'); etat.style.cssText = 'position:fixed;right:10px;top:8px;font:12px/1.4 monospace;color:#e5d3a6;text-shadow:0 1px 2px #000;pointer-events:none;z-index:50;display:none'; document.body.append(etat); addEventListener('keydown', e => { if (e.code === 'KeyI') etat.style.display = etat.style.display === 'none' ? '' : 'none' })
  const veiller = () => { calme = 8; return setInterval(() => {
    const gpu = chrono.relever(), sequence = !!jeu.services.sequences?.enCours || jeu.cameraTenue
    // chargements, à-coups, séquences, arrêt, fenêtre cachée : rien de tout cela ne dit ce que la machine sait tenir
    if (sequence) calme = 3
    const ignorer = document.hidden || jeu.pause || sequence || creux || calme > 0; creux = false; if (calme > 0 && !sequence) calme--
    if (jeu.image.dynamique && res.mesurer({ ips: jeu.ips, gpu, cible: Math.min(jeu.image.limite || 60, 60), ignorer })) t()
    etat.textContent = `${jeu.ips.toFixed(0)} images/s${gpu === null ? '' : `, GPU ${gpu.toFixed(1)} ms`}, ${cv.width} × ${cv.height}, qualité ${q}`
  }, 1000) }
  jeu.bus.sur('reglage', ({ nom }) => { if (nom === 'echelle' || nom === 'dynamique') { if (!jeu.image.dynamique || nom === 'echelle') res.raz(); t() } })
  addEventListener('resize', t); document.getElementById('etat')?.remove()
  const a = accueil(jeu.r.base); a.auClic(() => { jeu.entrees.capturer(); jeu.services.son?.demarrer() })
  jeu.charger((x, quoi) => a.progres(x * .96, quoi)).then(() => installerModules(jeu)).then(() => { a.progres(1); return a.entrer() }).then(() => { cv.addEventListener('click', () => jeu.entrees.capturer()); jeu.lancer(); jeu.bus.dire('pret'); veiller() }).catch(e => { console.error(e); a.progres(0, 'La chaudière ne monte pas : ' + (e?.message ?? e)) })
}
