# HERMES — Agent OS (desktop app)

## Run as a desktop app (dev)
    cd ~/Work-Official-Business-Package/hermes-app
    npm install        # one-time (downloads Electron, ~200MB)
    npm start          # launches HERMES as a native window

## Build a distributable macOS .app / .dmg
    npm run dist       # outputs to hermes-app/release/

Loads ../HERMES.html and all sibling modules (Memory Galaxy, Command Center,
Metricool Loop, LightRAG, Master Hub, Pitch, Vision, Stack). LightRAG live graph
needs the local server running (localhost:9621).
