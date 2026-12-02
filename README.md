# Reels Animados IA

Reels verticales 9:16 de **motion graphics explicativos en español**: le pasás un tema y tu IA (Claude Code) investiga,
escribe el guion, pone la voz, anima cada escena en la palabra exacta y te entrega el reel terminado.

## Qué necesitás

- Una compu (probado en Windows; en Mac usa las mismas herramientas).
- **Claude Code** (viene con el plan Pro de Claude o superior).
- Una cuenta de **ElevenLabs** para la voz (necesitás tu clave de API).
- Unos 10 GB libres en el disco.

No hace falta saber programar: la instalación la hace Claude Code.

## Cómo arrancar

1. Bajá el repo. Sin instalar nada: entrá a
   https://github.com/efrainbelinsky-dot/reels-animados-ia/archive/refs/heads/main.zip ,
   descomprimí el .zip y listo. (Si tenés `git`: `git clone https://github.com/efrainbelinsky-dot/reels-animados-ia.git`.)
2. Abrí esa carpeta con **Claude Code** (no con el chat común de Claude: tiene que poder correr comandos en tu compu) y decile: **"Instalá todo siguiendo SETUP.md"**. En Mac, Claude va a usar la sección "En Mac" del SETUP.
   Va a instalar Node, Python, ffmpeg y las dependencias que falten, y te va a pedir tu clave de ElevenLabs
   (queda en un archivo `.env` que no se sube a ningún lado).
3. Hacé tu primer reel:
   ```
   /explicar Cómo sabe tu celular que lo tocaste
   ```
   Se frena dos veces para que elijas: después del guion (elegís el gancho entre 5) y después de los primeros 5 segundos.
4. El reel queda en `videos/<tema>/`: el video, el texto para la publicación y la portada.

Si algo no anda: `/doctor`.

## Qué hay adentro

- `CLAUDE.md`: la cadena de trabajo que sigue Claude, paso por paso.
- `.claude/skills/`: las skills de cada paso (investigar, guion, voz, plano de escenas, 3D, subtítulos, ritmo, revisión).
- `motor/` y `estudio-3d/`: el render (HyperFrames + GSAP y el motor 3D).
- `estilo/`: el estilo visual (paleta, tipografías y reglas medidas sobre reels explicativos de alto alcance).
- `scripts/`: herramientas (tiempos de cada palabra, medición del render, etc.).

## Licencias

El código propio y el de terceros va con sus licencias en `LICENCIAS/` y el detalle en `AVISOS.md`.
Los sonidos de Mixkit no se incluyen: se bajan con el comando que trae la carpeta.
GSAP tiene licencia propia ("no charge"): revisala antes de usarlo para algo comercial.
