---
name: escena-3d-animada
description: Armar una escena con objetos 3D estilizados que se MUEVEN (no una imagen quieta con arcos encima). Usar en cada escena de objeto del reel: el dedo, la birome, un chip, un guante, una gota. Separa el render en capas, anima cada objeto y suma los efectos medidos en la competencia.
---

# Escena 3D animada

La imagen es solo el decorado. Todo lo que aparece en cuadro tiene que moverse (lección L2). Meta: 99 % o más de cuadros vivos, medido con `scripts/desarme.py`.

## Pasos
1. **Guía de composición con código**: un SVG simple con la posición de cada objeto y las capas del corte.
2. **Render**: Codex convierte la guía en un render 3D estilizado. No es una foto: nada de poros, piel ni texturas reales (L1). Sin textos y sin líneas de energía.
3. **Fondo limpio**: Codex edita su propio render y saca los objetos y sus reflejos. Todo lo demás queda igual y en el mismo lugar.
4. **Recortes**: cada objeto se recorta por color con OpenCV:
   - piel: R alto y R > B;
   - azul: B > R;
   - dorado: R > B y G alto.
   Después se toma el componente más grande, se cierran los huecos, se suaviza el borde y se funde la base donde el objeto apoya (unos 26 px). Cada objeto queda en un PNG de 1080×1920, en su lugar exacto.
5. **Composición** en capas: `#cam` contiene placa → campo (SVG) → objetos (div con el PNG) → frente (SVG). Afuera de la cámara van el polvo cercano, el velo, el sello y el subtítulo.

## Efectos obligatorios (medidos en DeW3kuNM2v5)

| Momento | Efecto |
|---|---|
| Siempre | Polvo en dos planos que sube. Pulsos de luz que corren por los arcos. Empuje lento de cámara |
| Entrada del objeto | Baja con `power3.out` (0,5 s), se apoya con 5 px de "peso" y después respira (deriva de 2 a 3 px) |
| Contacto | Destello radial, barrido de luz a lo largo del vidrio (0,8 s) y 3 ondas elípticas escalonadas cada 0,16 s |
| Reacción | El campo se deforma hacia el punto de contacto, del centro hacia afuera (retardo = distancia/900). Brillo en la yema que late |
| Consecuencia | Ola de píxeles que se encienden desde el contacto |
| Cambio de tema | Golpe de cámara de 0,23 s (`power4.inOut`) con desenfoque de 9 px de ida y vuelta. El objeto nuevo pasa de 5 px de desenfoque a foco |
| Fuerza | Temblor cada 0,04 s con semilla, que crece con la frase. 100 o más chispas: la mitad salta de la punta y la otra mitad sube del vidrio como alfileres |
| Etiquetas | Primero el punto (back.out), después la línea que se dibuja (dashoffset, 0,28 s), después el texto que entra deslizando. Una sola por vez |
| Subtítulo | Cada palabra entra con desenfoque de 10 px, escala 1,18 y 0,2 s |

## Trampas
- Los arcos se dibujan en dos curvas cúbicas (`M C C`), así la forma quieta y la deformada tienen la misma estructura y GSAP las puede interpolar.
- El resplandor del campo lleva un solo `feMergeNode` de desenfoque (1,6). Con dos, los arcos se funden en sogas gruesas.
- La cámara usa `transform-origin: 0 0` y `cam(s, fx, fy, sx, sy)`, que pone el punto (fx, fy) de la escena en (sx, sy) de la pantalla. Hay que verificar que el borde no quede al descubierto: x ≤ 0, x + 1080·s ≥ 1080, y lo mismo en vertical.
- Si se amplía el render más de 1,9×, se ve blando.
- Los `fromTo` que arrancan después de 0 llevan `immediateRender: false`.

Ejemplo completo: `videos/celular-tactil/prueba-anim/index.html`.
