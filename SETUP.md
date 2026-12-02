# SETUP

El agente (Claude Code) lee este archivo y hace la instalación solo. Al comprador solo se le pide lo que no puede hacer el agente:
iniciar sesión, dar permisos del sistema y pegar su clave de ElevenLabs.
Funciona en Windows, Mac y Linux.

## En Mac (hacer esto primero)
1. Herramientas de Apple (traen `git`): `xcode-select --install` y aceptar la ventana que aparece.
2. Homebrew, si no está: `/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"` (pide la contraseña de la Mac: la escribe el usuario).
3. `brew install node python@3.12 ffmpeg`
4. Python en Mac no deja usar `pip install` suelto ("externally-managed-environment"). Usar un entorno propio del pack:
   `python3 -m venv .venv && source .venv/bin/activate && pip install faster-whisper pillow numpy opencv-python`
   y correr los scripts de Python con `.venv/bin/python` (por ejemplo `.venv/bin/python scripts/palabras.py …`).
5. En Mac `python` no existe: siempre `python3` o `.venv/bin/python`.
Después seguir con los pasos de abajo (saltando lo que ya quedó instalado).

## Pasos

1. Revisar: Node 22 o más, Python 3.10 o más, 10 GB libres y memoria disponible.
2. `npm install` en la carpeta del pack (instala `hyperframes@0.9.67` y `gsap@3.14.2`, con versiones fijas).
3. ffmpeg y ffprobe: si no están en el sistema, instalarlos (Windows: `winget install Gyan.FFmpeg`; Mac: `brew install ffmpeg`) o ponerlos en `.herramientas/bin/`. Los scripts usan primero esa carpeta y si no, los del sistema.
4. Navegador: HyperFrames usa el Chrome instalado o baja `chrome-headless-shell`.
5. Python: `pip install faster-whisper pillow numpy opencv-python` (sacan el tiempo de cada palabra de la voz y miden el render). En Mac, con el `.venv` de arriba.
6. Voz: el comprador pega su clave de ElevenLabs en `.env` (`ELEVENLABS_API_KEY`). No se sube a ningún lado. Los sonidos de Mixkit se bajan con `.claude/skills/motion-educator/kit/audio/fetch.sh`.
7. Prueba: `node scripts/hf.mjs doctor` tiene que terminar sin errores. Si algo falla, `/doctor`.
