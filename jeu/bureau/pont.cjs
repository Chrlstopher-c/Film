// La seule chose que la page reçoit de l'application : le droit de la fermer.
const { contextBridge, ipcRenderer } = require('electron')
contextBridge.exposeInMainWorld('bureau', { quitter: () => ipcRenderer.send('quitter') })
