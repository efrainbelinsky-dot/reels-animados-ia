# SETUP

El agente (Claude Code) lee este archivo y hace la instalación solo. Al comprador solo se le pide lo que no puede hacer el agente:
iniciar sesión, dar permisos del sistema y pegar su clave de ElevenLabs.
Funciona en Windows, Mac y Linux.

1. Revisar: Node 22 o más, Python 3.10 o más, 10 GB libres y memoria disponible.
2. `npm install` en la carpeta del pack (instala `hyperframes@0.9.67` y `gsap@3.14.2`, con versiones fijas).
3. ffmpeg y ffprobe: si no están en el sistema, instalarlos (Windows: `winget install Gyan.FFmpeg`; Mac: `brew install ffmpeg`) o ponerlos en `.herramientas/bin/`. Los scripts usan primero esa carpeta y si no, los del sistema.
4. Navegador: HyperFrames usa el Chrome instalado o baja `chrome-headless-shell`.
5. Python: `pip install faster-whisper pillow numpy` (sacan el tiempo de cada palabra de la voz).
6. Voz: el comprador pega su clave de ElevenLabs en `.env` (`ELEVENLABS_API_KEY`). No se sube a ningún lado. Los sonidos de Mixkit se bajan con `.claude/skills/motion-educator/kit/audio/fetch.sh`.
7. Prueba: `node scripts/hf.mjs doctor` tiene que terminar sin errores. Si algo falla, `/doctor`.
