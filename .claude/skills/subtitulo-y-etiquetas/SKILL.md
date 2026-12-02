---
name: subtitulo-y-etiquetas
description: El subtítulo palabra por palabra y las etiquetas técnicas, con el estilo medido.
---

# subtitulo-y-etiquetas

- Arriba, centrado, a `top: 300px` (16–24 % del cuadro). De 1 a 4 palabras por pantalla, en 1 o 2 líneas.
- La palabra que se dice: blanca, Poppins 700. Las ya dichas: gris `#707070`, 500.
- Las palabras que todavía no se dijeron **no ocupan lugar** (`display: none` hasta que entran), así el renglón se centra a medida que crece (lección de la prueba de humo).
- Cada palabra aparece de 0 a 2 cuadros antes de oírse.
- Palabra clave (`*clave*` del guion) con marco de acento. Emoji al lado del sustantivo cuando suma.
- Etiquetas: IBM Plex Mono, MAYÚSCULAS, espaciado 6 px, línea fina que **termina en un punto sobre la pieza**.
- **Cuadro 0 = portada:** la primera palabra del hook ya está escrita en el cuadro 0, sin fundido (lección del piloto del 2026-11-18).
- **El contenedor del subtítulo va `position: absolute` con su `z-index`**: si no, el velo le pasa por encima y lo oscurece (lección del reel completo).
- **Velo arriba:** un degradé de `#101010` sobre los primeros ~560 px protege el subtítulo cuando la cámara se acerca y el objeto pasa por debajo.
- Números en monoespaciada. Texto de lectura de 28 px o más.
