import { defineConfig } from 'vite'
// Sortie en fichiers simples, chemins relatifs : le jeu s'ouvre depuis n'importe quel dossier
export default defineConfig({ base: './', build: { target: 'es2022', assetsInlineLimit: 0, chunkSizeWarningLimit: 2000, rollupOptions: { input: { index: 'index.html', visionneuse: 'visionneuse.html' } } }, server: { host: '127.0.0.1' } })
