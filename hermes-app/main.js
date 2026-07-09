const { app, BrowserWindow, shell } = require('electron');
const path = require('path');
const http = require('http');
const os = require('os');
const fs = require('fs');
const { spawn } = require('child_process');

// Boot the LightRAG server if it isn't already responding, so the WebUI launches in-OS.
function ensureLightRAG() {
  const req = http.get('http://localhost:9621/health', { timeout: 1500 }, () => {});
  req.on('error', () => {
    const dir = path.join(os.homedir(), 'AI_Projects', 'LightRAG');
    const bin = path.join(dir, '.venv', 'bin', 'lightrag-server');
    try {
      if (!fs.existsSync(bin)) return;
      const out = fs.openSync(path.join(dir, 'lightrag-server.log'), 'a');
      spawn(bin, [], { cwd: dir, detached: true, stdio: ['ignore', out, out] }).unref();
      console.log('HERMES: starting LightRAG server…');
    } catch (e) { console.log('HERMES: could not start LightRAG —', e.message); }
  });
  req.on('timeout', () => req.destroy());
}

function createWindow() {
  const win = new BrowserWindow({
    width: 1440, height: 900, minWidth: 900, minHeight: 600,
    backgroundColor: '#06070b',
    titleBarStyle: 'hiddenInset',
    title: 'HERMES — Agent OS',
    webPreferences: { contextIsolation: true }
  });
  // Load the OS shell from the package root (one level up)
  win.loadFile(path.join(__dirname, '..', 'HERMES.html'));
  // open external http(s) links in the real browser, keep local nav in-app
  win.webContents.setWindowOpenHandler(({ url }) => {
    if (url.startsWith('http')) { shell.openExternal(url); return { action: 'deny' }; }
    return { action: 'allow' };
  });
}

app.whenReady().then(() => {
  ensureLightRAG();
  createWindow();
  app.on('activate', () => { if (BrowserWindow.getAllWindows().length === 0) createWindow(); });
});
app.on('window-all-closed', () => { if (process.platform !== 'darwin') app.quit(); });
