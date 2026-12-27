// npm run paquet : un dossier avec l'exécutable de la plateforme courante, dans jeu/sortie/.
import fs from 'node:fs'
import path from 'node:path'
import { packager } from '@electron/packager'
import { construire, JEU } from './construire.mjs'

construire()
const sortie = path.join(JEU, 'sortie'), prep = path.join(sortie, '.prep'), lu = f => JSON.parse(fs.readFileSync(path.join(JEU, f), 'utf8'))
// l'application ne contient que le jeu construit et les fichiers de bureau/ : aucun module à embarquer
fs.rmSync(prep, { recursive: true, force: true }); fs.mkdirSync(prep, { recursive: true })
fs.cpSync(path.join(JEU, 'dist'), path.join(prep, 'dist'), { recursive: true })
for (const f of ['principal.cjs', 'pont.cjs', 'icone.png']) fs.copyFileSync(path.join(JEU, 'bureau', f), path.join(prep, f))
fs.writeFileSync(path.join(prep, 'package.json'), JSON.stringify({ name: 'hautfourneau', productName: 'Hautfourneau', version: lu('package.json').version, main: 'principal.cjs' }))
const faits = await packager({ dir: prep, out: sortie, name: 'Hautfourneau', platform: process.platform, arch: process.arch, electronVersion: lu('node_modules/electron/package.json').version, icon: path.join(JEU, 'bureau', 'icone'), asar: true, prune: false, overwrite: true })
fs.rmSync(prep, { recursive: true, force: true })
const exe = { win32: 'Hautfourneau.exe', darwin: 'Hautfourneau.app', linux: 'Hautfourneau' }[process.platform]
for (const d of faits) console.log('Exécutable : ' + path.join(d, exe))
