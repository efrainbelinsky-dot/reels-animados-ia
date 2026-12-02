---
name: plano-de-escenas
description: Arma el plano del reel: qué escena va en cada momento, con cada acento visual atado a una palabra de la voz.
---

# plano-de-escenas

- Salida: `plano.json`. Cada escena: `{id, desde_palabra, hasta_palabra, receta, que_se_ve, acentos:[{palabra, que_pasa}]}`.
- **Nunca se escriben segundos a mano:** todo sale de `palabras.json`.
- **Cuadro 0:** el objeto reconocible ya en movimiento (o las dos cosas enfrentadas). Nunca un logo, un título, una cara quieta ni un corte que no se entiende.
- **Antes de los 2,5 s, la paradoja ocurre en imagen,** atada a su palabra clave.
- **Primeros 3 s:** una sola acción física continua y como mucho una etiqueta de una palabra por segundo, sin leyendas. Ninguna etiqueta técnica antes de la pregunta.
- **Plano ancla:** un plano al que se vuelve 3 o más veces. Un medidor o diagrama que se repite.
- **Cambio de luz o de fondo por capítulo,** cada 12 a 20 s. Nunca 15 s seguidos con la misma paleta.
- **Un color, un significado,** fijo todo el reel. La caja de la palabra clave, del color de su objeto.
- **Indicador de avance** cuando hay pasos o capítulos ("1/3", barra de capítulos).
- **Sistemas:** el mapa completo en el segundo 1 y el mismo mapa como resumen.
- **Personaje opcional:** no explica el éxito. Si va, abajo y sin tapar el diagrama.
- Ritmo: una idea nueva cada 1 a 2,5 s (unos 28 cambios por minuto). Nada quieto más de 1,4 s, ninguna escena de más de 8 s y 90 % o más de cuadros con movimiento.
- De 3 a 5 objetos principales por reel, con muchos planos de cada uno (despiece, resaltar una pieza, cámara). No un objeto nuevo por escena.
- No repetir la misma receta 3 escenas seguidas ni en más de un tercio del reel.
- Lo que entra más tarde (un dedo, una mano, una herramienta) está **oculto con `opacity: 0` desde el cuadro 0** hasta su entrada; si no, aparece quieto en su posición de partida (lección del piloto).
- **Al empezar cada escena se ocultan todas las manos y herramientas** que no son de esa escena (`sinManos(t)`); si no, quedan quietas en pantalla después de salir (lección del reel completo).
- Las manos y herramientas entran desde abajo o desde los costados, nunca por encima de la banda del subtítulo.
- El primer cuadro ya tiene la escena en acción. Nada de título ni logo al empezar.
