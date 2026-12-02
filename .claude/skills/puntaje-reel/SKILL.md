---
name: puntaje-reel
description: Puntúa un reel sobre 100 antes de publicarlo, con las reglas que separaron a los reels de millones de vistas de los de miles (medidas en 99 reels). Usar después del plano de escenas y otra vez sobre el render final.
---

# puntaje-reel

Se puntúa con el guion, `plano.json`, `palabras.json`, las medidas de `scripts/desarme.py` sobre el render y la hoja de cuadros.
Cada punto dice cómo se mide. **Por debajo de 75 no se publica:** se arregla lo que más resta y se vuelve a puntuar.

| # | Regla | Puntos | Cómo se mide |
|---|---|---|---|
| 1 | Tema: objeto en la mano + duda vivida, creencia que cuesta plata, comparación, o chico contra gigante | 12 | Guion |
| 2 | Cuadro 0: objeto reconocible ya en movimiento, sin logo, título ni cara quieta | 8 | hook.jpg, cuadro 0 |
| 3 | La paradoja ocurre en imagen antes de los 2,5 s, atada a su palabra | 10 | hook.jpg + palabras.json |
| 4 | Primeros 3 s: una acción continua, como mucho 1 etiqueta de una palabra por segundo, sin etiquetas técnicas antes de la pregunta | 6 | hook.jpg |
| 5 | Pregunta antes de los 6 s y respuesta en una frase antes de los 12 s, en ese orden | 6 | palabras.json |
| 6 | Una sola idea y un solo ejemplo de punta a punta | 8 | Guion |
| 7 | Bucle abierto antes de los 15 s y cerrado al final con un número | 4 | Guion |
| 8 | "Pero" entre el 50 y el 60 % del reel | 3 | Guion |
| 9 | 4 o más situaciones "por eso te pasa…" | 4 | Guion |
| 10 | Ritmo: 28 cortes por minuto o más (objeto), escena máxima de 8 s, cuadros vivos al 90 % o más, quieto máximo de 1,4 s | 10 | medidas.json |
| 11 | Un cambio de luz o de fondo cada 12 a 20 s, un color con significado fijo y un plano ancla que vuelve | 6 | Hoja de cuadros |
| 12 | Como mucho 7 palabras de voz por imagen | 4 | escenas.tsv |
| 13 | Duración según el tipo (objeto 78–90 s, datos hasta 115 s, venta 17–20 s) | 5 | medidas.json |
| 14 | Voz a 170–190 palabras por minuto en español, arranca en 0,0 s, sin silencios largos | 4 | medidas.json |
| 15 | Cierre: remate que reencuadra + acción + destinatario concreto o palabra con entregable con nombre | 6 | Guion + últimos cuadros |
| 16 | Honestidad: aclaraciones en letra chica donde se ilustra, sin cifras ni usuarios inventados | 4 | Hoja de cuadros |

**Total: 100.** Entregar el puntaje con la tabla, los puntos que faltan y el arreglo de cada uno, con su número de cuadro.
La fuente de las reglas es `bovedas/proyecto-motion/wiki/contenido/biblia-motion.md`.
