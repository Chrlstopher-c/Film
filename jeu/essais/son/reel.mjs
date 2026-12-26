// Essais en temps réel : façade Son, horloge, vol de voix, déplacements, réverbération, et boucles non répétitives.
import { readFileSync, writeFileSync } from 'node:fs';
import { createRequire } from 'node:module';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { execSync } from 'node:child_process';
import { construire } from './construire.mjs';

const ici = dirname(fileURLToPath(import.meta.url));
const { chromium } = createRequire(import.meta.url)(join(execSync('npm root -g').toString().trim(), 'playwright'));
const navigateur = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--autoplay-policy=no-user-gesture-required'] });
const page = await navigateur.newPage();
const erreurs = [];
page.on('pageerror', (e) => erreurs.push(e.message));
page.on('console', (m) => { if (m.type() === 'error' || m.type() === 'warning') erreurs.push(m.text()); });
await page.setContent('<!doctype html><meta charset="utf-8"><title>essais son</title>');
await page.addScriptTag({ content: readFileSync(construire(), 'utf8') });

const reel = await page.evaluate(async () => {
  const { Son } = SonModule;
  const pause = (ms) => new Promise((r) => setTimeout(r, ms));
  const inerte = Son.parler('Qui va là ?', 'porte');
  const sortie = { avant_demarrage_duree_s: Math.round(inerte.duree * 100) / 100 };
  const t0 = performance.now();
  await Son.demarrer();
  sortie.demarrage_ms = Math.round(performance.now() - t0);
  const m = Son.moteur;
  // on mesure le temps passé à programmer, sur le fil principal
  let cumul = 0, pire = 0;
  const vrai = m.programmer.bind(m);
  m.programmer = (j) => { const a = performance.now(); vrai(j); const d = performance.now() - a; cumul += d; pire = Math.max(pire, d); };
  // une sonde sur la sortie
  const sonde = m.ctx.createAnalyser();
  sonde.fftSize = 2048;
  m.melange.connect(sonde);
  const tampon = new Float32Array(2048);
  let crete = 0;
  const releve = setInterval(() => { sonde.getFloatTimeDomainData(tampon); for (const v of tampon) crete = Math.max(crete, Math.abs(v)); }, 40);

  Son.ambiance({ hauteur: 8, interieur: 0, pression: 1, heure: 6, densite: 0.9 });
  const sons = [];
  for (let i = 0; i < 70; i++) {
    const noms = ['piston', 'engrenage', 'foyer', 'dynamo', 'pas_pave', 'marteau_leger', 'fuite', 'bielle', 'treuil', 'echappement'];
    sons.push(Son.boucle(noms[i % noms.length], { position: [(i % 7) * 3 - 9, 0, -2 - i] }));
  }
  const debut = m.ctx.currentTime, mur = performance.now();
  for (let k = 0; k < 160; k++) {
    Son.ecouteur([Math.sin(k / 20) * 5, 1.7, -k / 4], [0, 0, -1], [0, 1, 0]);
    sons[k % 70].position([k % 5, 0, -(k % 40)]);
    Son.ambiance({ heure: 6 + k / 400 });
    if (k % 7 === 0) Son.jouer('jet_vapeur', { position: [2, 1, -4] });
    if (k % 23 === 0) Son.jouer('tampon', { position: [1, 1, -2] });
    if (k % 31 === 0) Son.parler('Deux thermes. Pas un de moins !', 'postier', [0, 1.5, -3]);
    if (k === 60) Son.ambiance({ hauteur: -20, interieur: 1 });
    if (k === 110) Son.ambiance({ hauteur: 130, interieur: 0, pression: 0.1 });
    if (k === 80) { sons[0].regler({ cadence: 6 }); sons[1].regler({ cadence: 90 }); sons[2].occlusion(1); }
    await pause(50);
  }
  const s = Son.stats();
  sortie.horloge_audio_pc = Math.round(((m.ctx.currentTime - debut) / ((performance.now() - mur) / 1000)) * 100);
  sortie.programmation_pc_fil_principal = Math.round((cumul / (performance.now() - mur)) * 1000) / 10;
  sortie.programmation_pire_ms = Math.round(pire * 10) / 10;
  sortie.voix = s.voix; sortie.endormies = s.endormies; sortie.couches = s.couches;
  sortie.crete_avant_limiteur = Math.round(crete * 100) / 100;
  for (const x of sons) x.arreter(0.1);
  await pause(600);
  sortie.apres_arret = Son.stats();
  sortie.actifs_apres_arret = sons.filter((x) => x.actif).length;
  clearInterval(releve);
  Son.arreter();
  return sortie;
});
console.log(JSON.stringify(reel));

// contrôles précis : chiffres lus à voix haute, sous-titres, état, contexte prêté, spatialisation tardive
const controles = await page.evaluate(async () => {
  const { Son, MoteurSon, VOIX, analyser, synthetiserVoix } = SonModule;
  const rates = [];
  const verifie = (nom, ok, vu) => { if (!ok) rates.push(vu === undefined ? nom : `${nom} : ${vu}`); };
  const lu = (t) => analyser(t).map((g) => g.mots.join(' ') + g.ponct).join(' | ');
  for (const [t, attendu] of [
    ['La burette coûte 0,4 th.', 'la burette coûte zéro virgule quatre thermes.'],
    ['Solde : −1,6 th. Dette : 4 200 th.', 'solde: | moins un virgule six thermes. | dette: | quatre mille deux cent thermes.'],
    ['Relève à 5 h 15.', 'relève à cinq heures quinze.'],
    ['Matricule 0417.', 'matricule zéro quatre cent dix sept.'],
    ['Le 1er, à la 3e heure.', 'le premier, | à la troisième heure.'],
    ['−9 °C, 16 bar, 300 Wh, 25 %.', 'moins neuf degrés, | seize bar, | trois cent wattheures, | vingt cinq pour cent.'],
    ['PAS PLUS DE 8 A LA FILE', 'pas plus de huit a la file.'],
    ['Qui va là ?!', 'qui va là?'],
  ]) verifie('lecture', lu(t) === attendu, `${t} -> ${lu(t)}`);
  for (const v of Object.keys(VOIX)) {
    const muet = Son.parler('Deux thermes. Pas un de moins !', v, undefined, { graine: 7 });
    const vrai = synthetiserVoix('Deux thermes. Pas un de moins !', VOIX[v], 22050, 7);
    verifie('sous-titres sans son', Math.abs(muet.duree - vrai.duree) < 0.001 && muet.syllabes.length === vrai.syllabes.length, v);
  }
  verifie('voix inconnue', Son.parler('Oui.', 'personne').duree > 0);
  const prete = new AudioContext();
  const fin = Son.demarrer({ contexte: prete });
  verifie('pret avant calcul', Son.pret === false);
  await fin;
  verifie('pret après calcul', Son.pret === true);
  const p = Son.boucle('foyer');
  p.position([3, 0, -4]);
  verifie('position donnée après coup', p.actif);
  // la rue s'efface sous une réplique proche, puis revient
  const attendre = (ms) => new Promise((r) => setTimeout(r, ms));
  Son.ambiance({ hauteur: 8, pression: 1, heure: 12, densite: 0.7 });
  const retrait = Son.moteur.retrait.gain;
  const replique = Son.parler('Deux thermes. Pas un de moins !', 'postier', [0, 0, -2]);
  await attendre(500);
  verifie('rue effacée pendant la réplique', retrait.value < 0.45, retrait.value.toFixed(2));
  await attendre(replique.duree * 1000 + 1500);
  verifie('rue revenue après la réplique', retrait.value > 0.68, retrait.value.toFixed(2));
  Son.arreter();
  await attendre(400);
  verifie('contexte prêté resté ouvert', prete.state !== 'closed', prete.state);
  await prete.close();
  // une variante ne sort jamais deux fois de suite
  const m = new MoteurSon(new OfflineAudioContext(2, 22050, 22050));
  const al = { entier: (n) => Math.floor(Math.random() * n) };
  let avant = null, doublons = 0;
  for (let i = 0; i < 200; i++) { const b = m.banque.tirer('pas_pave', al, 1); if (b === avant) doublons++; avant = b; }
  verifie('variante répétée', doublons === 0, doublons);
  return { rates };
});
console.log(JSON.stringify(controles));
erreurs.push(...controles.rates);

// réverbération présente, et aucune nappe ne tourne en rond : autocorrélation de l'enveloppe sur 45 s
const boucles = await page.evaluate(async () => {
  const SR = 22050;
  const sortie = {};
  for (const lieu of ['rue', 'halle', 'galerie', 'salle', 'tuyau']) {
    const c = new OfflineAudioContext(2, SR * 6, SR);
    const m = new SonModule.MoteurSon(c);
    m.reverberation(lieu);
    m.jouer('marteau_leger', { retard: 0.5, envoi: 1 });
    const d = (await c.startRendering()).getChannelData(0);
    let dernier = 0;
    for (let i = 0; i < d.length; i++) if (Math.abs(d[i]) > 0.0005) dernier = i;
    sortie['queue_' + lieu + '_s'] = Math.round((dernier / SR - 0.5) * 100) / 100;
  }
  for (const nom of ['jet_vapeur', 'fuite', 'foyer', 'dynamo', 'vent', 'grondement', 'conduites', 'piston', 'engrenage', 'treuil', 'bielle']) {
    const c = new OfflineAudioContext(1, SR * 46, SR);
    const m = new SonModule.MoteurSon(c);
    m.boucle(nom);
    m.programmer(46);
    const d = (await c.startRendering()).getChannelData(0);
    // empreinte : l'enveloppe (tranches de 50 ms) comparée à elle-même, décalée de 2 à 20 s
    let pire = 0, retard = 0;
    const env = [];
    for (let i = 0; i + 1102 <= d.length; i += 1102) { let e = 0; for (let k = 0; k < 1102; k++) e += d[i + k] ** 2; env.push(Math.log(e / 1102 + 1e-9)); }
    const x = env.slice(40);
    // on retire la tendance lente (1 s) : ne reste que le grain, là où une boucle se trahirait
    const y = x.map((v, i) => {
      const a = Math.max(0, i - 10), b = Math.min(x.length, i + 11);
      let s = 0;
      for (let k = a; k < b; k++) s += x[k];
      return v - s / (b - a);
    });
    for (let l = 40; l <= 400; l++) {
      let ab = 0, aa = 0, bb = 0;
      for (let i = 0; i + l < y.length; i++) { ab += y[i] * y[i + l]; aa += y[i] ** 2; bb += y[i + l] ** 2; }
      const r = ab / Math.sqrt(aa * bb + 1e-12);
      if (r > pire) { pire = r; retard = l / 20; }
    }
    sortie[nom] = { correlation_max: Math.round(pire * 100) / 100, retard_s: retard };
  }
  return sortie;
});
console.log(JSON.stringify(boucles));
if (erreurs.length) console.log('ERREURS', [...new Set(erreurs)].slice(0, 20));
writeFileSync(join(ici, 'resultats-reel.json'), JSON.stringify({ reel, controles, boucles, erreurs }, null, 1));
await navigateur.close();
process.exit(erreurs.length ? 1 : 0);
