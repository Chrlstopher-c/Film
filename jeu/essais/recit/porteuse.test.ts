// Au timbre d'un poste, la porteuse vient, se fait payer son déplacement et vend un kilo.
import test from 'node:test'
import assert from 'node:assert/strict'
import { monter } from './banc.ts'

test('la porteuse appelée au timbre arrive, sert un kilo et l’inscrit', async () => {
  const b = await monter(['trafic', 'corps', 'interactions', 'porteuse'])
  try {
    const { jeu } = b, c = jeu.services.corps as any
    jeu.jour.heure = 12
    c.reserves.vapeur *= 0.4
    // le poste de Mathurine est au sud de la rue, sur le circuit
    jeu.joueur.aller(-30.6, 0, 3.2, 0)
    for (let i = 0; i < 5; i++) await b.pas()
    const dette = c.dette
    jeu.bus.dire('agir', { action: 'porteuse', nom: '', pos: jeu.joueur.pos, distance: 0, info: { x: -30.6, z: 4.75 } })
    assert.ok(b.journal.some(l => /Timbre frappé/.test(l.texte)), b.journal.map(l => l.texte).join(' | '))
    assert.ok(c.dette > dette, 'déplacement facturé')
    let servie = false
    const suivi: string[] = []
    for (let i = 0; i < 6000 && !servie; i++) {
      await b.pas(.05)
      const v = jeu.services.trafic!.vehicules.find(v => v.nom.startsWith('porteuse_de_vapeur'))!
      if (i % 200 === 0) suivi.push(`${(i * .05) | 0}s ${v.pos.x.toFixed(0)};${v.pos.z.toFixed(0)} v${v.vitesse.toFixed(1)}`)
      if (i % 20 === 0 && v.vitesse < 0.3 && Math.hypot(v.pos.x + 30.6, v.pos.z - 4.75) < 42) {
        const avant = c.vapeur; jeu.bus.dire('agir', { action: 'kilo', nom: '', pos: v.pos, distance: 0, info: {} }); servie = c.vapeur > avant
      }
    }
    assert.ok(servie, suivi.join(' | '))
  } finally { await b.fermer() }
})
