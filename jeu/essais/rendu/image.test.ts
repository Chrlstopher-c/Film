// Résolution dynamique, réglages d'image et reconnaissance de la carte graphique.
import test from 'node:test'
import assert from 'node:assert/strict'
import { Resolution } from '../../src/noyau/resolution.ts'
import { classer, nettoyer } from '../../src/noyau/carte.ts'
import { lireImage } from '../../src/noyau/image.ts'

const lent = { ips: 20, gpu: null, cible: 60, ignorer: false }, vif = { ...lent, ips: 60 }
const passer = (r: Resolution, m: Parameters<Resolution['mesurer']>[0], n: number) => { for (let i = 0; i < n; i++) r.mesurer(m) }

test('jamais sous 80 % en haute et en ultra, puis remonte à 100 %', () => {
  for (const q of ['haute', 'ultra']) { const r = new Resolution(q); passer(r, lent, 60); assert.equal(r.facteur, .8); passer(r, vif, 60); assert.equal(r.facteur, 1) }
  const l = new Resolution('legere'); passer(l, lent, 60); assert.equal(l.facteur, .6)
})
test('les chargements et les séquences ne comptent pas', () => {
  const r = new Resolution('haute'); passer(r, { ...lent, ignorer: true }, 60); assert.equal(r.facteur, 1)
  passer(r, lent, 2); r.mesurer({ ...lent, ignorer: true }); passer(r, lent, 2); assert.equal(r.facteur, 1)
})
test('une carte à l’aise devant un processeur lent garde la pleine résolution', () => {
  const r = new Resolution('haute'); passer(r, { ...lent, gpu: 6 }, 30); assert.equal(r.facteur, 1)
  passer(r, { ...lent, gpu: 25 }, 30); assert.equal(r.facteur, .8); passer(r, { ...vif, gpu: 6 }, 40); assert.equal(r.facteur, 1)
})
test('une remontée ratée fait attendre plus longtemps', () => {
  const r = new Resolution('haute'); passer(r, lent, 3); passer(r, vif, 5); assert.equal(r.facteur, 1); passer(r, lent, 3); assert.equal(r.attente, 10)
})
test('familles de cartes', () => {
  const cas: [string, string][] = [['ANGLE (NVIDIA, NVIDIA GeForce RTX 3060 Direct3D11 vs_5_0 ps_5_0, D3D11)', 'dediee'], ['ANGLE (AMD, AMD Radeon RX 6700 XT Direct3D11 vs_5_0 ps_5_0, D3D11)', 'dediee'], ['ANGLE (Intel, Intel(R) Arc(TM) A770 Graphics Direct3D11 vs_5_0 ps_5_0, D3D11)', 'dediee'], ['ANGLE (Apple, ANGLE Metal Renderer: Apple M2, Unspecified Version)', 'dediee'], ['ANGLE (Intel, Intel(R) UHD Graphics 620 Direct3D11 vs_5_0 ps_5_0, D3D11)', 'integree'], ['ANGLE (Intel, Intel(R) Arc(TM) Graphics Direct3D11 vs_5_0 ps_5_0, D3D11)', 'integree'], ['ANGLE (AMD, AMD Radeon(TM) Graphics Direct3D11 vs_5_0 ps_5_0, D3D11)', 'integree'], ['ANGLE (Google, Vulkan 1.3.0 (SwiftShader Device (Subzero) (0x0000C0DE)), SwiftShader driver)', 'logicielle']]
  for (const [nom, genre] of cas) assert.equal(classer(nom), genre, nom)
  assert.equal(nettoyer(cas[0][0]), 'NVIDIA GeForce RTX 3060'); assert.equal(nettoyer(cas[3][0]), 'Apple M2')
})
test('réglages d’image bornés', () => {
  assert.deepEqual(lireImage('{"echelle":9,"limite":75,"champ":10}'), { echelle: 2, dynamique: true, limite: 0, champ: 45 })
  assert.deepEqual(lireImage('pas du json'), { echelle: 1, dynamique: true, limite: 0, champ: 58 })
})
