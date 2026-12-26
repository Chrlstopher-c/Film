// Rendu hors ligne de chaque son dans Chromium : niveaux, saturation, silence, durée, coût processeur.
// Usage : node rendu.mjs [dossier_wav] [filtre]
import { mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { createRequire } from 'node:module';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { execSync } from 'node:child_process';
import { construire } from './construire.mjs';

const ici = dirname(fileURLToPath(import.meta.url));
const { chromium } = createRequire(import.meta.url)(join(execSync('npm root -g').toString().trim(), 'playwright'));
const dossierWav = process.argv[2] || null;
const motif = process.argv[3] ? new RegExp(process.argv[3]) : null;
if (dossierWav) mkdirSync(dossierWav, { recursive: true });

const navigateur = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--autoplay-policy=no-user-gesture-required'] });
const page = await navigateur.newPage();
const erreurs = [];
page.on('pageerror', (e) => erreurs.push(e.message));
page.on('console', (m) => { if (m.type() === 'error' || m.type() === 'warning') erreurs.push(m.text()); });
await page.setContent('<!doctype html><meta charset="utf-8"><title>essais son</title>');
await page.addScriptTag({ content: readFileSync(construire(), 'utf8') });

await page.evaluate(() => {
  const SR = 44100;
  const S = globalThis.SonModule;
  // un scénario reçoit le moteur et programme ses sons ; on rend puis on mesure
  globalThis.rendre = async (nom, duree, scenario, garder) => {
    const ctx = new OfflineAudioContext(2, Math.round(SR * duree), SR);
    const m = new S.MoteurSon(ctx);
    const t0 = performance.now();
    new Function('m', 'S', 'd', scenario)(m, S, duree);
    m.programmer(duree);
    const prepare = performance.now() - t0;
    const voix = m.stats().voix;
    const t1 = performance.now();
    const b = await ctx.startRendering();
    const calcul = performance.now() - t1;
    const g = b.getChannelData(0), dr = b.getChannelData(1);
    let crete = 0, somme = 0, nan = 0, debut = -1, fin = 0, ecretes = 0;
    for (let i = 0; i < g.length; i++) {
      const v = Math.max(Math.abs(g[i]), Math.abs(dr[i]));
      if (!Number.isFinite(v)) { nan++; continue; }
      if (v > crete) crete = v;
      if (v >= 0.995) ecretes++;
      if (v > 0.002) { if (debut < 0) debut = i; fin = i; }
    }
    for (let i = Math.max(0, debut); i <= fin; i++) somme += (g[i] * g[i] + dr[i] * dr[i]) / 2;
    const dB = (x) => Math.round(200 * Math.log10(Math.max(1e-7, x))) / 10;
    // efficace par tranches de 100 ms : creux et bosses
    const tranches = [];
    for (let i = 0; i + SR / 10 <= g.length; i += SR / 10) {
      let e = 0;
      for (let k = 0; k < SR / 10; k++) e += g[i + k] * g[i + k];
      tranches.push(Math.sqrt(e / (SR / 10)));
    }
    let pcm = null;
    if (garder) {
      const o = new Int16Array(g.length * 2);
      for (let i = 0; i < g.length; i++) {
        o[2 * i] = Math.max(-1, Math.min(1, g[i])) * 32767;
        o[2 * i + 1] = Math.max(-1, Math.min(1, dr[i])) * 32767;
      }
      const u = new Uint8Array(o.buffer);
      let s = '';
      for (let i = 0; i < u.length; i += 32768) s += String.fromCharCode.apply(null, u.subarray(i, i + 32768));
      pcm = btoa(s);
    }
    return {
      nom, duree, crete_dB: dB(crete), moyen_dB: dB(Math.sqrt(somme / Math.max(1, fin - Math.max(0, debut) + 1))),
      audible_s: debut < 0 ? 0 : Math.round(((fin - debut) / SR) * 100) / 100, ecretes, nan, voix,
      preparation_ms: Math.round(prepare), rendu_ms: Math.round(calcul), charge_pc: Math.round((calcul / (duree * 1000)) * 1000) / 10,
      tranches, pcm,
    };
  };
});

const wav = (pcm, sr = 44100) => {
  const d = Buffer.from(pcm, 'base64');
  const e = Buffer.alloc(44);
  e.write('RIFF', 0); e.writeUInt32LE(36 + d.length, 4); e.write('WAVEfmt ', 8); e.writeUInt32LE(16, 16); e.writeUInt16LE(1, 20); e.writeUInt16LE(2, 22);
  e.writeUInt32LE(sr, 24); e.writeUInt32LE(sr * 4, 28); e.writeUInt16LE(4, 32); e.writeUInt16LE(16, 34); e.write('data', 36); e.writeUInt32LE(d.length, 40);
  return Buffer.concat([e, d]);
};

const noms = await page.evaluate(() => ({
  coups: Object.entries(SonModule.COUPS).map(([n, f]) => [n, f.portee]),
  nappes: Object.entries(SonModule.NAPPES).map(([n, f]) => [n, f.portee]),
  voix: Object.keys(SonModule.VOIX),
}));

const cas = [];
const longs = { sirene_equipe: 6.5, cor_colosse: 8, pilon: 3.5 };
for (const [n, portee] of noms.coups) cas.push([n, longs[n] ?? 3.6, `m.jouer('${n}', { position: [0, 0, -${portee}] })`]);
for (const [n, portee] of noms.nappes) cas.push([`nappe_${n}`, n === 'lointain' ? 16 : 8, `m.boucle('${n}', { position: [0, 0, -${portee}] })`]);
const phrase = 'Votre vanne est ouverte. Qui a payé le joint ? Fermez la purge ! Euh... je crois que non.';
for (const v of noms.voix) cas.push([`voix_${v}`, 19, `const e = m.parler(${JSON.stringify(phrase)}, '${v}', [0, 0, -SonModule.VOIX.${v}.portee]); if (e.duree > d) console.warn('voix coupée', e.duree)`]);
for (const [n, ton] of [['question', 'Tu as vu la clé de neuf millimètres ?'], ['ordre', 'Fermez la vanne, tout de suite !'], ['hesitation', 'Je... euh... je ne sais pas... peut-être.'], ['neutre', 'La relève commence à cinq heures et quart.']]) {
  cas.push([`ton_${n}`, 6, `m.parler(${JSON.stringify(ton)}, 'postier', [0, 0, -4])`]);
}
const ambiances = {
  cendre_midi: { hauteur: 8, interieur: 0, pression: 1, heure: 12, densite: 0.8 },
  cendre_nuit_coupee: { hauteur: 8, interieur: 0, pression: 0.05, heure: 2, densite: 0.1 },
  galerie: { hauteur: -30, interieur: 1, pression: 0.8, heure: 12, densite: 0.2 },
  salle: { hauteur: 30, interieur: 1, pression: 1, heure: 21, densite: 0.2 },
  verriere: { hauteur: 150, interieur: 0, pression: 1, heure: 12, densite: 0.2 },
};
for (const [n, e] of Object.entries(ambiances)) cas.push([`ambiance_${n}`, 14, `m.ambiance(${JSON.stringify(e)})`]);
cas.push(['charge_100_voix', 6, `
  const noms = Object.keys(S.COUPS);
  for (let i = 0; i < 40; i++) m.boucle(noms[(i * 7) % noms.length], { position: [(i % 9) - 4, 0, -2 - (i % 13)] });
  for (const n of Object.keys(S.NAPPES)) m.boucle(n, { position: [2, 0, -3] });
  for (let i = 0; i < 50; i++) m.jouer(noms[i % noms.length], { position: [0, 0, -3], retard: (i % 10) * 0.2 });
  m.ambiance({ hauteur: 8, pression: 1, heure: 12, densite: 1 });
`]);

const resultats = [];
for (const [nom, duree, scenario] of cas) {
  if (motif && !motif.test(nom)) continue;
  const r = await page.evaluate(([n, d, s, g]) => rendre(n, d, s, g), [nom, duree, scenario, !!dossierWav]);
  if (r.pcm) writeFileSync(join(dossierWav, `${nom}.wav`), wav(r.pcm));
  delete r.pcm;
  const defauts = [];
  if (r.nan) defauts.push('valeurs invalides');
  if (r.ecretes) defauts.push(`saturation (${r.ecretes})`);
  if (r.crete_dB < -36) defauts.push('presque muet');
  if (r.audible_s < 0.04) defauts.push('silence');
  if (nom.startsWith('charge') && r.voix > 48) defauts.push('plus de 48 voix');
  r.defauts = defauts;
  resultats.push(r);
  console.log(`${nom.padEnd(28)} crête ${String(r.crete_dB).padStart(6)}  moyen ${String(r.moyen_dB).padStart(6)}  audible ${String(r.audible_s).padStart(5)} s  charge ${String(r.charge_pc).padStart(5)} %  voix ${r.voix} ${defauts.join(', ')}`);
}

// mesures globales : temps de calcul de la banque, plus longue tranche, gain du limiteur à bas niveau, limite des voix
const global = await page.evaluate(async () => {
  const ctx = new OfflineAudioContext(2, 44100, 44100);
  const m = new SonModule.MoteurSon(ctx);
  let pire = 0, dernier = performance.now(), fini = false;
  const veille = () => { const t = performance.now(); pire = Math.max(pire, t - dernier); dernier = t; if (!fini) setTimeout(veille, 0); };
  setTimeout(veille, 0);
  const t0 = performance.now();
  await m.preparer(10);
  fini = true;
  const total = performance.now() - t0;
  const gainLim = [];
  for (const amp of [0.05, 0.3, 1, 3]) {
    const c = new OfflineAudioContext(2, 44100, 44100);
    const x = new SonModule.MoteurSon(c, { volume: 1 });
    const o = c.createOscillator();
    o.frequency.value = 440;
    const g = c.createGain();
    g.gain.value = amp;
    o.connect(g);
    g.connect(x.melange);
    o.start();
    const b = (await c.startRendering()).getChannelData(0);
    let crete = 0;
    for (let i = 22050; i < b.length; i++) crete = Math.max(crete, Math.abs(b[i]));
    gainLim.push({ entree: amp, sortie: Math.round(crete * 1000) / 1000 });
  }
  const c = new OfflineAudioContext(2, 44100, 44100);
  const x = new SonModule.MoteurSon(c);
  for (let i = 0; i < 80; i++) x.boucle('foyer', { position: [i % 5, 0, -1 - i] });
  const boucles = x.stats();
  const vole = [];
  for (let i = 0; i < 10; i++) vole.push(x.jouer('sirene_equipe', { position: [0, 0, -5] }).audible);
  const apres = x.stats();
  const phrase = 'Le compte est public, affiché, légal. La dette monte chaque jour travaillé.';
  const t1 = performance.now();
  for (let i = 0; i < 10; i++) x.parler(phrase, 'huissier', [0, 0, -2], { graine: i });
  const parole = (performance.now() - t1) / 10;
  return { banque_calcul_ms: m.stats().calculBanque, banque_total_ms: Math.round(total), pire_tranche_ms: Math.round(pire), limiteur: gainLim, voix_80_boucles: boucles, sirenes_par_dessus: vole.filter(Boolean).length, apres_vol: apres, parole_ms: Math.round(parole) };
});
console.log(JSON.stringify(global));
if (erreurs.length) console.log('ERREURS', [...new Set(erreurs)].slice(0, 20));
if (!motif) writeFileSync(join(ici, 'resultats.json'), JSON.stringify({ global, sons: resultats.map(({ tranches, ...r }) => r), erreurs }, null, 1));
await navigateur.close();
const rates = resultats.filter((r) => r.defauts.length).length;
console.log(`${resultats.length} rendus, ${rates} avec défaut, ${erreurs.length} messages`);
process.exit(rates || erreurs.length ? 1 : 0);
