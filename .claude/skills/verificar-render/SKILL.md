---
name: verificar-render
description: Controles automáticos antes y después del render final.
---

# verificar-render

- Antes: `node scripts/hf.mjs check <proyecto>` con 0 errores (zona segura, contraste, tamaño de texto, desbordes).
- Hoja de cuadros con un cuadro cada 2 s, más el cuadro 0 (tiene que tener algo).
- Después: 1080×1920, 30 fps, h264, yuv420p, sin cuadros negros ni silencios largos, sonoridad pareja.
- Antes del render largo, `node scripts/hf.mjs snapshot <proyecto> --at t1,t2,…`: saca cuadros sueltos en segundos y encuentra los errores sin esperar 20 minutos.
- Entrega liviana: `crf 24`, `maxrate 3M`, audio AAC 128k + `loudnorm`. 64 s quedaron en 5,7 MB.
- En una compu con poca memoria usar `--workers 2`: 10 s tardan unos 3 minutos (medido el 2026-11-18 en una Ryzen 5 5600U con 6 GB).
- Salida final en `videos/<tema>/`: `tema.mp4`, `caption.txt`, `portada.jpg`.
