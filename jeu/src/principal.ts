// Entrée du jeu. ?auto=1 : conduit par un script (captures, essais), sans boucle ni interface.
import { Jeu } from './noyau/jeu'
import { installerModules } from './noyau/modules'
import { accueil } from './interface/accueil'
const P = new URLSearchParams(location.search), cv = document.getElementById('c') as HTMLCanvasElement, auto = P.has('auto'), tactile = matchMedia('(pointer: coarse)').matches, garde = (() => { try { return localStorage.getItem('hautfourneau.qualite') } catch { return null } })(), q = P.get('q') ?? garde ?? (tactile ? 'legere' : 'haute')
const jeu = new Jeu(cv, { qualite: q, base: P.get('base') ?? './', taille: +(P.get('taille') ?? (q === 'legere' ? 512 : 1024)), auto }); (window as any).jeu = jeu
if (auto) {
  ;(window as any).pret = (async () => { await jeu.charger(() => { }); const modules = await installerModules(jeu); jeu.minuterie = false; return { modules, absentes: jeu.monde.absentes, poses: jeu.monde.poses.length, triangles: jeu.monde.collisions.triangles, sources: jeu.moteur.sources.length } })()
  /** une image : { l, h, pos, cible, fov, heure, avance (s simulées), images, courant } */
  ;(window as any).filmer = async (o: any) => {
    if (cv.width !== o.l || cv.height !== o.h) { cv.style.width = o.l + 'px'; cv.style.height = o.h + 'px'; jeu.tailler(o.l, o.h) } if (o.heure !== undefined) jeu.jour.heure = o.heure; if (o.courant !== undefined) jeu.jour.courant = jeu.jour.tension = o.courant; if (o.joueur) jeu.joueur.aller(o.joueur[0], o.joueur[1], o.joueur[2], (o.joueur[3] ?? 0) * Math.PI / 180); jeu.cameraTenue = !!o.pos
    let t = o.avance ?? 0; while (t > 0) { jeu.avancer(Math.min(.05, t)); t -= .05 } jeu.moteur.couper(); const n = o.images ?? 6; for (let i = 0; i < n; i++) { jeu.avancer(o.pas ?? 0); if (o.pos) jeu.viser(o.pos, o.cible, o.fov ?? 55); jeu.dessiner(o.pas ?? 0) } if (o.expo) { jeu.moteur.expoAuto = false; jeu.moteur.exposition = o.expo } const k = document.createElement('canvas'); k.width = o.l; k.height = o.h; k.getContext('2d')!.drawImage(cv, 0, 0); return k.toDataURL('image/jpeg', .92)
  }
} else {
  // résolution adaptée à la machine : sous 40 images par seconde pendant trois secondes, un cran de moins (jamais plus de quatre)
  const CRANS = [1, .82, .66, .52]; let cran = 0, lent = 0; const t = () => { cv.style.width = '100vw'; cv.style.height = '100vh'; jeu.tailler(innerWidth, innerHeight, Math.min(devicePixelRatio, q === 'haute' ? 1.5 : 1) * CRANS[cran]) }; t()
  const etat = document.createElement('div'); etat.style.cssText = 'position:fixed;right:10px;top:8px;font:12px/1.4 monospace;color:#e5d3a6;text-shadow:0 1px 2px #000;pointer-events:none;z-index:50;display:none'; document.body.append(etat); addEventListener('keydown', e => { if (e.code === 'KeyI') etat.style.display = etat.style.display === 'none' ? '' : 'none' })
  const veiller = () => setInterval(() => { if (document.hidden || jeu.pause) { lent = 0; return } lent = jeu.ips < 40 ? lent + 1 : 0; if (lent >= 3 && cran < 3) { cran++; lent = -4; t() } etat.textContent = `${jeu.ips.toFixed(0)} images/s, ${cv.width} × ${cv.height}, qualité ${q}` }, 1000)
  addEventListener('resize', t); document.getElementById('etat')?.remove()
  const a = accueil(jeu.r.base); a.auClic(() => { jeu.entrees.capturer(); jeu.services.son?.demarrer() })
  jeu.charger((x, quoi) => a.progres(x * .96, quoi)).then(() => installerModules(jeu)).then(() => { a.progres(1); return a.entrer() }).then(() => { cv.addEventListener('click', () => jeu.entrees.capturer()); jeu.lancer(); jeu.bus.dire('pret'); veiller() }).catch(e => { console.error(e); a.progres(0, 'La chaudière ne monte pas : ' + (e?.message ?? e)) })
}
