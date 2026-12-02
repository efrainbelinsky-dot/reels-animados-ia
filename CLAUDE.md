# Motor explicativo (nombre provisorio)

Hacés reels verticales 9:16 de motion graphics explicativos **en español**: un tema entra y sale un reel terminado.
El motor de render es HyperFrames (HTML + GSAP → MP4, cuadro por cuadro). Encima van nuestras reglas, medidas sobre
los reels explicativos con más vistas de Instagram.

## La cadena (siempre en este orden)
1. `investigar-y-verificar` → `videos/<tema>/investigacion.md`
2. `guion-paradoja` → `videos/<tema>/guion.md` (5 hooks para elegir)
3. `voz-y-palabras` → `voz.mp3` + `palabras.json`
4. `plano-de-escenas` → `plano.json` (cada acento anclado a una palabra)
5. **Piloto:** se renderizan los primeros 5 s y se muestran antes de seguir
6. Escenas: `objeto-isometrico`, `subtitulo-y-etiquetas`, `ritmo-y-curvas`
7. `revision-anti-ia` + `verificar-render`
8. Render final: `tema.mp4`, `caption.txt`, `portada.jpg`


## motion-educator: el motor 3D (se usa siempre)
Skill en `.claude/skills/motion-educator/` (repo zeative/motion-educator, MIT). El espacio de trabajo es `estudio-3d/`. Se corre con `node scripts/me.mjs tools/<herramienta>.mjs films/<NOMBRE> ...`: el script pone el ffmpeg de `.herramientas/bin` en el PATH.
- **Objetos que se explican** (celular, birome, chip, guante, gota, dedo): se arman como réplicas 3D con `kit/engine/parts3d.js` y `stage3d.js`, con cámara dirigida (órbita, empuje, macro con foco, vista explotada, corte) y etiquetas pegadas a la pieza. La imagen de Codex en capas queda solo para lo que el 3D no pueda hacer bien.
- **El escenario**: grafito con un solo acento (`kit/engine/stage.js`), paneles de vidrio, tipografía de metal y polvo. Coincide con la paleta de la competencia (L3).
- **Antes de construir**: la guía de escenas pasa `node scripts/me.mjs tools/storyboard.mjs films/NOMBRE --png`, con cero errores.
- **Antes de entregar**: `tools/check.mjs` (hojas de cuadros, tiempo congelado, volumen) y un revisor que no armó el video, siguiendo `references/review.md`.
- **Leer solo la referencia del paso**: `references/look.md` (estética), `detail.md` (réplicas y cámara), `engine.md` y `motion.md` (cómo se arma), `storyboard.md`, `review.md`.
- **Lo que se adapta a este proyecto**:
  - la voz y el guion siguen nuestras skills (`guion-paradoja`, `voz-y-palabras`), en español rioplatense;
  - el subtítulo y la caja de la palabra clave siguen `subtitulo-y-etiquetas`;
  - el render final se mide igual con `scripts/desarme.py` y se puntúa con `puntaje-reel`.
- **Cómo se combinan los dos motores** (probado el 2026-11-19 con la grilla del celular):
  1. la toma 3D se arma como película corta en `estudio-3d/films/<toma>/` (`film.js` con `createStage3D` y `createParts`, la cámara en `space.cam`);
  2. se renderiza con `node scripts/me.mjs tools/render.mjs films/<toma> --fps 30 --jobs 1`;
  3. se corta en planos con ffmpeg;
  4. entra al reel de HyperFrames como `<video muted data-start data-duration data-track-index>`, dentro de la escena, con un velo oscuro arriba para el subtítulo y las etiquetas en SVG encima.
- **Videos dentro del reel**: cada `<video>` lleva `id` (si no, HyperFrames no lo dibuja), va en yuv420p (el renderizado de motion-educator sale en yuvj420p: se recodifica con `-pix_fmt yuv420p`) y nunca va adentro de un elemento con `matrix3d`: se pone en la escena, en su lugar exacto.
- **En Windows con GPU, `--jobs 1` siempre**: con varios navegadores a la vez falla `Page.captureScreenshot`. 6,4 s de 3D tardan unos 2,5 minutos.
- **Licencias**: el código es MIT (aviso en `LICENCIAS/`). Los sonidos de Mixkit no se redistribuyen: el comprador los baja con `kit/audio/fetch.sh`. Las tipografías son de fontsource (OFL).

## Reglas que no se discuten
- **Cada escena de objeto se arma con la skill `escena-3d-animada`: render 3D estilizado separado en capas y todo en movimiento (L2).**
- **Todo es motion graphic dibujado y animado.** Nada de fotos reales, macros realistas ni personas reales.
- Vertical 1080×1920 a 30 fps. Nada de texto fuera de la banda 168–1330 px.
- Determinista: nada de `Date.now()`, `Math.random()` sin semilla, timers ni red durante el render.
- GSAP se carga desde `assets/vendor/gsap.min.js`, nunca desde internet.
- Cada dato que se dice o se muestra tiene su fuente en `investigacion.md`. Lo que no se verificó no va.
- El estilo sale de `estilo/estilo.json`. No se inventa otro.
- Para renderizar se usa `node scripts/hf.mjs <comando>`, que fija ffmpeg y ffprobe y apaga la telemetría.

## Antes de publicar
- `puntaje-reel`: sobre 100; por debajo de 75 no se publica. Las reglas salen de la biblia de motion (medida en 99 reels).

## Comandos
- `/explicar <tema>`: la cadena completa.
- `/doctor`: revisa la compu y arregla lo que pueda.
