// L'application de bureau : une fenêtre plein écran qui sert le jeu construit (dist/) par son propre protocole.
// Aucun accès au réseau, aucune fonction de Node dans la page.
const { app, BrowserWindow, Menu, ipcMain, protocol, session } = require('electron')
const path = require('node:path'), fs = require('node:fs')

const SCHEMA = 'jeu', ACCUEIL = `${SCHEMA}://hautfourneau/index.html`
// empaqueté, dist/ est à côté de ce fichier ; depuis le dépôt, il est dans jeu/
const RACINE = [path.join(__dirname, 'dist'), path.join(__dirname, '..', 'dist')].find(d => fs.existsSync(path.join(d, 'index.html')))
const TYPES = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript; charset=utf-8', '.css': 'text/css; charset=utf-8', '.json': 'application/json', '.wasm': 'application/wasm', '.webp': 'image/webp', '.png': 'image/png', '.jpg': 'image/jpeg', '.svg': 'image/svg+xml', '.woff2': 'font/woff2' }
const POLITIQUE = "default-src 'self'; script-src 'self' 'wasm-unsafe-eval'; style-src 'self' 'unsafe-inline'; img-src 'self' data: blob:; font-src 'self' data:; media-src 'self' data: blob:; connect-src 'self' data: blob:; worker-src 'self' blob:"

// le même dossier de sauvegarde depuis le dépôt et depuis l'exécutable
app.setName('Hautfourneau')
// la carte dédiée, et rien qui ralentisse le jeu quand la fenêtre passe derrière
for (const s of ['force_high_performance_gpu', 'ignore-gpu-blocklist', 'enable-gpu-rasterization', 'disable-background-timer-throttling', 'disable-renderer-backgrounding', 'disable-backgrounding-occluded-windows']) app.commandLine.appendSwitch(s)
app.commandLine.appendSwitch('autoplay-policy', 'no-user-gesture-required')
// le protocole compte comme une origine sûre et stable : fetch y marche et les sauvegardes y restent
protocol.registerSchemesAsPrivileged([{ scheme: SCHEMA, privileges: { standard: true, secure: true, supportFetchAPI: true, stream: true, codeCache: true } }])

async function servir(requete) {
  const fichier = path.join(RACINE, decodeURIComponent(new URL(requete.url).pathname)), dedans = path.relative(RACINE, fichier)
  if (dedans.startsWith('..') || path.isAbsolute(dedans)) return new Response('refusé', { status: 403 })
  try { return new Response(await fs.promises.readFile(fichier), { headers: { 'content-type': TYPES[path.extname(fichier)] ?? 'application/octet-stream', 'content-security-policy': POLITIQUE } }) }
  catch { return new Response('introuvable', { status: 404 }) }
}

let fenetre = null
function ouvrir() {
  fenetre = new BrowserWindow({ width: 1280, height: 720, minWidth: 800, minHeight: 500, fullscreen: true, show: false, title: 'Hautfourneau', backgroundColor: '#0b0908', icon: path.join(__dirname, 'icone.png'),
    webPreferences: { preload: path.join(__dirname, 'pont.cjs'), contextIsolation: true, nodeIntegration: false, sandbox: true, backgroundThrottling: false, spellcheck: false } })
  fenetre.once('ready-to-show', () => fenetre.show())
  fenetre.on('page-title-updated', e => e.preventDefault())
  const w = fenetre.webContents
  w.setWindowOpenHandler(() => ({ action: 'deny' }))
  w.on('will-navigate', (e, u) => { if (!u.startsWith(SCHEMA + ':')) e.preventDefault() })
  // F11 bascule le plein écran ; Échap reste au jeu
  w.on('before-input-event', (e, t) => { if (t.type !== 'keyDown') return; if (t.key === 'F11') { e.preventDefault(); if (!t.isAutoRepeat) fenetre.setFullScreen(!fenetre.isFullScreen()) } else if (t.key === 'F4' && t.alt) { e.preventDefault(); fenetre.close() } })
  fenetre.on('close', () => session.defaultSession.flushStorageData())
  fenetre.on('closed', () => { fenetre = null })
  fenetre.loadURL(ACCUEIL)
}

if (!app.requestSingleInstanceLock()) app.quit()
else {
  app.on('second-instance', () => { if (fenetre) { if (fenetre.isMinimized()) fenetre.restore(); fenetre.focus() } })
  app.whenReady().then(() => {
    // sur Mac, Cmd+Q vit dans le menu ; ailleurs il n'y en a aucun
    Menu.setApplicationMenu(process.platform === 'darwin' ? Menu.buildFromTemplate([{ role: 'appMenu' }]) : null)
    protocol.handle(SCHEMA, servir)
    const s = session.defaultSession, permises = ['pointerLock', 'fullscreen']
    s.webRequest.onBeforeRequest((d, repondre) => repondre({ cancel: !/^(jeu|data|blob|devtools):/.test(d.url) }))
    s.setPermissionRequestHandler((_w, p, repondre) => repondre(permises.includes(p)))
    ouvrir()
  })
  ipcMain.on('quitter', e => { if (e.senderFrame?.url.startsWith(SCHEMA + ':')) fenetre?.close() })
  app.on('window-all-closed', () => app.quit())
}
