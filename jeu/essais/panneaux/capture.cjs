// Capture de la planche : sert jeu/, traduit le TypeScript à la volée, photographie avec Chromium.
// Usage : NODE_PATH=$(npm root -g) node capture.cjs [sortie.png] [requete, ex. "cat=tarif&zoom=2"]
const http = require('http'), fs = require('fs'), path = require('path');
const ts = require('typescript');
const { chromium } = require('playwright');

const racine = path.resolve(__dirname, '../..');
const TYPES = { '.html': 'text/html', '.json': 'application/json', '.woff2': 'font/woff2', '.ts': 'text/javascript', '.js': 'text/javascript' };

const serveur = http.createServer((req, res) => {
  let f = path.join(racine, decodeURIComponent(req.url.split('?')[0]));
  if (!f.startsWith(racine)) { res.statusCode = 403; return res.end(); }
  if (!fs.existsSync(f) && fs.existsSync(f + '.ts')) f += '.ts';
  if (!fs.existsSync(f) || fs.statSync(f).isDirectory()) { res.statusCode = 404; return res.end(); }
  res.setHeader('content-type', TYPES[path.extname(f)] || 'application/octet-stream');
  if (f.endsWith('.ts')) {
    const js = ts.transpileModule(fs.readFileSync(f, 'utf8'), { compilerOptions: { target: ts.ScriptTarget.ES2022, module: ts.ModuleKind.ESNext } }).outputText;
    return res.end(js);
  }
  fs.createReadStream(f).pipe(res);
});

serveur.listen(0, '127.0.0.1', async () => {
  const sortie = path.resolve(process.argv[2] || path.join(__dirname, 'planche.png'));
  const requete = process.argv[3] || '';
  const nav = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const page = await nav.newPage({ viewport: { width: 1800, height: 1000 } });
  let erreurs = 0;
  page.on('console', (m) => { if (m.type() === 'error') { erreurs++; console.log('console:', m.text()); } });
  page.on('pageerror', (e) => { erreurs++; console.log('erreur:', e.message); });
  await page.goto(`http://127.0.0.1:${serveur.address().port}/essais/panneaux/planche.html?${requete}`);
  await page.waitForSelector('body[data-pret]', { timeout: 420000 });
  console.log(await page.evaluate(() => JSON.stringify(window.bilan)));
  await page.screenshot({ path: sortie, fullPage: true });
  console.log('capture :', sortie, '| erreurs :', erreurs);
  await nav.close();
  serveur.close();
});
