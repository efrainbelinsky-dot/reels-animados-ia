"""Desarma un reel cuadro por cuadro: escenas, movimiento, subtítulo, guion y hojas de cuadros.

Uso:  python scripts/desarme.py <video.mp4> <carpeta_salida> [--idioma en] [--sin-voz]
Deja en <carpeta_salida>:
  medidas.json      números del reel (ritmo, movimiento, subtítulo, color)
  escenas.tsv       una fila por escena: inicio, fin, duración, asentado, texto dicho
  guion.txt         la transcripción completa
  hook.jpg          los primeros 3 s, un cuadro cada 0,2 s
  hoja-NN.jpg       hojas de cuadros (un cuadro cada ~1,2 s, con la hora y lo que se dice)
Todo se calcula en la compu; nada sale a internet.
"""
import sys, os, json, subprocess, statistics as st
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont

video, out = sys.argv[1], sys.argv[2]
idioma = sys.argv[sys.argv.index('--idioma') + 1] if '--idioma' in sys.argv else 'en'
sin_voz = '--sin-voz' in sys.argv
os.makedirs(out, exist_ok=True)

def ffmpeg_exe():
    aqui = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '.herramientas', 'bin', 'ffmpeg.exe')
    if os.path.exists(aqui): return aqui
    try:
        import imageio_ffmpeg; return imageio_ffmpeg.get_ffmpeg_exe()
    except Exception: return 'ffmpeg'

# ---------- 1. leer todos los cuadros en chico ----------
cap = cv2.VideoCapture(video)
fps = cap.get(cv2.CAP_PROP_FPS) or 30.0
W0, H0 = int(cap.get(3)), int(cap.get(4))
SW, SH = 135, 240
grises, tops, lum, sat, rojo = [], [], [], [], []
while True:
    ok, f = cap.read()
    if not ok: break
    s = cv2.resize(f, (SW, SH), interpolation=cv2.INTER_AREA)
    g = cv2.cvtColor(s, cv2.COLOR_BGR2GRAY)
    hsv = cv2.cvtColor(s, cv2.COLOR_BGR2HSV)
    grises.append(g)
    banda = g[int(SH * 0.12):int(SH * 0.30), :]            # zona del subtítulo
    tops.append((banda > 190).astype(np.uint8))
    lum.append(float(g.mean())); sat.append(float(hsv[..., 1].mean()))
    abajo = hsv[int(SH * 0.62):, :]                           # personaje (remera roja) abajo
    rojo.append(float((((abajo[..., 0] < 8) | (abajo[..., 0] > 172)) & (abajo[..., 1] > 140) & (abajo[..., 2] > 110)).mean()))
cap.release()
N = len(grises); dur = N / fps
dif = np.array([0.0] + [float(cv2.absdiff(grises[i], grises[i - 1]).mean()) for i in range(1, N)])
# movimiento sin contar la banda del subtítulo (para no confundir texto con escena)
y0 = int(SH * 0.30)
difesc = np.array([0.0] + [float(cv2.absdiff(grises[i][y0:], grises[i - 1][y0:]).mean()) for i in range(1, N)])

# ---------- 2. cortes: pico de cambio contra la mediana local ----------
cortes = [0]; ventana = int(fps * 0.5)
for i in range(1, N):
    a, b = max(1, i - ventana), min(N, i + ventana)
    base = np.median(difesc[a:b]) + 1e-6
    if difesc[i] > 9.0 and difesc[i] > 3.2 * base and i - cortes[-1] >= int(fps * 0.25):
        cortes.append(i)
escenas = []
for k, c in enumerate(cortes):
    fin = cortes[k + 1] if k + 1 < len(cortes) else N
    seg = difesc[c + 1:fin]
    asent = next((j for j, v in enumerate(seg) if v < 0.6), len(seg))        # cuadros hasta que se asienta
    vivos = float((seg > 0.25).mean()) if len(seg) else 0.0
    quieto, maxq = 0, 0
    for v in seg:
        quieto = quieto + 1 if v < 0.12 else 0; maxq = max(maxq, quieto)
    escenas.append({'n': k + 1, 'ini': round(c / fps, 2), 'fin': round(fin / fps, 2), 'dur': round((fin - c) / fps, 2),
                    'asentado_s': round(asent / fps, 2), 'vivo': round(vivos, 2), 'quieto_max_s': round(maxq / fps, 2),
                    'luz': round(float(np.mean(lum[c:fin])), 1), 'sat': round(float(np.mean(sat[c:fin])), 1),
                    'mov': round(float(seg.mean()) if len(seg) else 0.0, 2)})

# ---------- 3. subtítulo: cada vez que cambia el texto de arriba ----------
cambios_sub = []
for i in range(1, N):
    a, b = tops[i - 1], tops[i]
    uni = int((a | b).sum())
    if uni > 25 and int((a ^ b).sum()) / uni > 0.22 and (not cambios_sub or i - cambios_sub[-1] >= 2):
        cambios_sub.append(i)
con_sub = float(np.mean([t.sum() > 25 for t in tops]))
gaps = np.diff(cambios_sub) / fps if len(cambios_sub) > 1 else np.array([0.0])

# ---------- 4. voz: palabras con su tiempo ----------
palabras = []
if not sin_voz:
    wav = os.path.join(out, '_voz.wav')
    subprocess.run([ffmpeg_exe(), '-y', '-loglevel', 'error', '-i', video, '-ac', '1', '-ar', '16000', wav])
    try:
        from faster_whisper import WhisperModel
        m = WhisperModel('small', device='cpu', compute_type='int8')
        segs, _ = m.transcribe(wav, language=idioma, word_timestamps=True)
        palabras = [{'w': w.word.strip(), 's': round(w.start, 2), 'e': round(w.end, 2)} for s in segs for w in s.words]
    except Exception as e:
        print('sin transcripción:', e)
    if os.path.exists(wav): os.remove(wav)
dicho = lambda a, b: ' '.join(p['w'] for p in palabras if a <= p['s'] < b)
for e in escenas: e['dicho'] = dicho(e['ini'], e['fin'])
texto = ' '.join(p['w'] for p in palabras)
ppm = round(len(palabras) / ((palabras[-1]['e'] - palabras[0]['s']) / 60), 0) if len(palabras) > 5 else 0
pausas = [round(palabras[i + 1]['s'] - palabras[i]['e'], 2) for i in range(len(palabras) - 1) if palabras[i + 1]['s'] - palabras[i]['e'] > 0.35]

# ---------- 5. medidas ----------
durs = [e['dur'] for e in escenas]
blancas = sum(e['dur'] for e in escenas if e['luz'] > 140) / dur
personaje = float(np.mean([r > 0.02 for r in rojo]))
med = {
    'video': os.path.basename(video), 'duracion_s': round(dur, 1), 'fps': round(fps, 2), 'tamano': f'{W0}x{H0}',
    'escenas': len(escenas), 'cortes_por_min': round(len(escenas) / dur * 60, 1),
    'escena_mediana_s': round(st.median(durs), 2), 'escena_p25_s': round(float(np.percentile(durs, 25)), 2), 'escena_p75_s': round(float(np.percentile(durs, 75)), 2),
    'escena_max_s': max(durs), 'asentado_mediana_s': round(st.median([e['asentado_s'] for e in escenas]), 2),
    'cuadros_vivos_pct': round(float((difesc > 0.25).mean()) * 100, 1), 'quieto_max_s': max(e['quieto_max_s'] for e in escenas),
    'movimiento_medio': round(float(difesc.mean()), 2), 'movimiento_primeros_3s': round(float(difesc[:int(fps * 3)].mean()), 2),
    'subtitulo_presente_pct': round(con_sub * 100, 1), 'subtitulo_cambios_por_min': round(len(cambios_sub) / dur * 60, 1),
    'subtitulo_mediana_entre_cambios_s': round(float(np.median(gaps)), 2),
    'palabras': len(palabras), 'palabras_por_min': ppm, 'voz_arranca_s': palabras[0]['s'] if palabras else None,
    'pausas_mas_035s': len(pausas), 'palabras_por_escena_mediana': round(st.median([len(e['dicho'].split()) for e in escenas]), 1) if palabras else None,
    'luz_media': round(float(np.mean(lum)), 1), 'saturacion_media': round(float(np.mean(sat)), 1),
    'fondo_claro_pct': round(blancas * 100, 1), 'personaje_rojo_pct': round(personaje * 100, 1),
    'primer_cambio_s': escenas[1]['ini'] if len(escenas) > 1 else None,
    'escenas_primeros_10s': sum(1 for e in escenas if e['ini'] < 10),
}
json.dump(med, open(os.path.join(out, 'medidas.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump(palabras, open(os.path.join(out, 'palabras.json'), 'w', encoding='utf-8'), ensure_ascii=False)
open(os.path.join(out, 'guion.txt'), 'w', encoding='utf-8').write(texto + '\n')
with open(os.path.join(out, 'escenas.tsv'), 'w', encoding='utf-8') as f:
    f.write('n\tini\tfin\tdur\tasentado_s\tvivo\tquieto_max_s\tluz\tsat\tmov\tdicho\n')
    for e in escenas: f.write('\t'.join(str(e[k]) for k in ['n', 'ini', 'fin', 'dur', 'asentado_s', 'vivo', 'quieto_max_s', 'luz', 'sat', 'mov', 'dicho']) + '\n')

# ---------- 6. hojas de cuadros ----------
try: fz = ImageFont.truetype('arial.ttf', 15); fb = ImageFont.truetype('arialbd.ttf', 16)
except Exception: fz = fb = ImageFont.load_default()
def cuadro(t, w, h):
    c = cv2.VideoCapture(video); c.set(cv2.CAP_PROP_POS_MSEC, max(0, t) * 1000); ok, f = c.read(); c.release()
    if not ok: return Image.new('RGB', (w, h), 'black')
    return Image.fromarray(cv2.cvtColor(cv2.resize(f, (w, h), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2RGB))
def envolver(d, txt, ancho, fuente, lineas):
    res, cur = [], ''
    for p in txt.split():
        if d.textlength((cur + ' ' + p).strip(), font=fuente) <= ancho: cur = (cur + ' ' + p).strip()
        else: res.append(cur); cur = p
    res.append(cur); return res[:lineas]

# hook: primeros 3 s, cada 0,2 s
TW, TH = 216, 384
hook = Image.new('RGB', (TW * 8, (TH + 22) * 2), (20, 20, 20)); d = ImageDraw.Draw(hook)
for k in range(16):
    t = k * 0.2; x, y = (k % 8) * TW, (k // 8) * (TH + 22)
    hook.paste(cuadro(t, TW, TH), (x, y + 22)); d.text((x + 4, y + 3), f'{t:.1f}s', fill=(255, 210, 90), font=fb)
hook.save(os.path.join(out, 'hook.jpg'), quality=82)

# tomas: inicio de cada escena + un cuadro cada 1,2 s dentro de las largas
tomas = []
for e in escenas:
    t = e['ini'] + min(0.2, e['dur'] / 2); primera = True
    while t < e['fin'] - 0.05:
        tomas.append((t, e, primera)); primera = False; t += 1.2
COLS, FILAS, TXT = 6, 3, 74
PW, PH = 240, 427
for h in range(0, len(tomas), COLS * FILAS):
    lote = tomas[h:h + COLS * FILAS]
    hoja = Image.new('RGB', (PW * COLS, (PH + TXT) * FILAS), (20, 20, 20)); d = ImageDraw.Draw(hoja)
    for k, (t, e, primera) in enumerate(lote):
        x, y = (k % COLS) * PW, (k // COLS) * (PH + TXT)
        hoja.paste(cuadro(t, PW - 2, PH), (x + 1, y))
        if primera: d.rectangle([x + 1, y, x + PW - 2, y + PH - 1], outline=(255, 190, 60), width=3)
        d.rectangle([x + 1, y, x + 118, y + 21], fill=(0, 0, 0))
        d.text((x + 4, y + 2), f"E{e['n']} {t:.1f}s" + (f" ({e['dur']}s)" if primera else ''), fill=(255, 210, 90) if primera else (190, 190, 190), font=fb)
        ini = t if not primera else e['ini']
        for j, l in enumerate(envolver(d, dicho(ini, min(e['fin'], t + 1.2)), PW - 10, fz, 4)):
            d.text((x + 5, y + PH + 3 + j * 17), l, fill=(235, 235, 235), font=fz)
    hoja.save(os.path.join(out, f'hoja-{h // (COLS * FILAS) + 1:02d}.jpg'), quality=80)
print(json.dumps({k: med[k] for k in ['video', 'duracion_s', 'escenas', 'cortes_por_min', 'escena_mediana_s', 'palabras_por_min', 'cuadros_vivos_pct', 'subtitulo_cambios_por_min', 'personaje_rojo_pct', 'fondo_claro_pct']}, ensure_ascii=False))
