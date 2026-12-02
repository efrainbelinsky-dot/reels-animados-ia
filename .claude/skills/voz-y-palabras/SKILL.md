---
name: voz-y-palabras
description: Genera la voz en español con ElevenLabs y saca el tiempo de cada palabra, con una segunda transcripción para confirmar.
---

# voz-y-palabras

- Voz: ElevenLabs con la clave del usuario (`ELEVENLABS_API_KEY` en `.env`). Pedir los tiempos por carácter del endpoint con timestamps.
- La voz arranca en el segundo 0. Objetivo: 170–190 palabras por minuto. Sin música de fondo.
- Sin clave de ElevenLabs: voz gratis local con Kokoro (`node scripts/hf.mjs tts locucion.txt -v ef_dora -l es`). Salió a ~200 ppm (62,6 s para 210 palabras) y el chequeo de habla coincidió en un 99 % (2026-11-18). Sirve para borradores; para el reel final, ElevenLabs.
- **No pasarle el guion como pista a whisper** (`initial_prompt`): con un guion largo se saltea frases. En el reel v3 reconoció solo 159 de 244 palabras con la pista y 247 sin ella. Usar `condition_on_previous_text=False` y `vad_filter=False`. El script listo es `scripts/palabras.py <voz.wav> <locucion.txt> <palabras.json>`, que además alinea con el guion.
- Antes de la voz se saca `locucion.txt` del guion sin marcas (`*`, `[#…]`).
- Al final se normaliza el audio a −14 LUFS con `loudnorm` (Kokoro sale bajo, unos −24 dB).
- Salida: `voz.mp3` y `palabras.json` con `[{"w": "palabra", "s": inicio, "e": fin}]`.
- Chequeo de habla: transcribir otra vez en español (whisper con `--language es`; nunca el modelo `.en`, que traduce) y comparar palabra por palabra con el guion.
- Si una palabra no coincide, se corrige el guion o la pronunciación antes de seguir.
