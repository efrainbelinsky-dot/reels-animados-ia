---
name: objeto-isometrico
description: Construye objetos isométricos detallados que explican el concepto con su mecanismo, animados en el tiempo para video.
---

# objeto-isometrico

- Método (adaptado de anatomy, MIT): inventar un objeto cuyo mecanismo **es** la idea; listar de 40 a 150 piezas (base, estructura, mecanismo, controles, sujeto); proyección isométrica (azimut 45°, elevación 30°); 4 tonos por cara; **un solo acento** (ámbar).
- Fondo `#101010`. El color fuerte solo en interfaces reales.
- Para video: todo es función del tiempo (`render(t)`); nada de mouse ni `requestAnimationFrame`; azar siempre con semilla.
- Encuadre: el objeto en 1080 × ~1100 px, debajo del subtítulo.
- Línea de 1,5 a 2,5 px, para que aguante la compresión de Instagram.
- Ojo con GSAP en SVG: no animar un `<g>` que ya tiene `transform` en el atributo (se pisa y el objeto se corre). Envolverlo en otro `<g>` (lección de la prueba de humo del 2026-11-18).
- ⚠️ **Todo es motion graphic dibujado, nunca foto real**. El método híbrido de abajo NO se usa en este pack.
- **Método híbrido (descartado para este pack):** cuando un plano tiene manos, herramientas, agua o materiales, el código arma la escena y Codex la vuelve foto.
  1. Se arma la escena en código.
  2. Se saca el cuadro limpio, sin subtítulo, etiquetas ni HUD (una copia con `display: none` en esas capas + `hf.mjs snapshot --at`).
  3. Se le pasa a Codex con `-i`: "Editá @imagen 1. Usá esa misma imagen tal cual: el mismo encuadre… Cambiá solo los materiales para que parezca una foto macro real de estudio", con una línea por pieza (piel real con poros, birome de plástico, guante de lana, gotas de agua) y "sin textos, letras ni números".
  4. La foto vuelve como capa (`.macro`) con un empuje lento de cámara y temblor si aprieta.
  5. Las etiquetas, el HUD y el subtítulo van en capas de código **encima**, y siguen la cámara.
  - Como Codex conserva el encuadre, las etiquetas caen sobre la pieza correcta. Algunas fotos vuelven en otro tamaño: se escalan y se recortan a 1080×1920.
  - Las imágenes base son nuestras: no se copian fotos de la referencia.
- Verificación: nada atraviesa nada, ninguna línea queda suelta, primer plano 4× de cada unión.
