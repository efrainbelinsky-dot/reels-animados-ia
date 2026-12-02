import sys, json, re, unicodedata, difflib
from faster_whisper import WhisperModel
wav, guion, out = sys.argv[1], sys.argv[2], sys.argv[3]
texto = open(guion, encoding='utf-8').read()
m = WhisperModel('small', device='cpu', compute_type='int8')
segs, _ = m.transcribe(wav, language='es', word_timestamps=True, condition_on_previous_text=False, vad_filter=False)
asr = [{'w': w.word.strip(), 's': round(w.start, 3), 'e': round(w.end, 3)} for s in segs for w in s.words]
norm = lambda x: re.sub(r'[^a-z0-9ñ]', '', unicodedata.normalize('NFD', x.lower()).encode('ascii', 'ignore').decode() if x else '')
toks = texto.split()
a = [norm(x['w']) for x in asr]; b = [norm(t) for t in toks]
sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
res = [None] * len(toks)
for op, i1, i2, j1, j2 in sm.get_opcodes():
    if op == 'equal' or (op == 'replace' and i2 - i1 == j2 - j1):
        for k in range(j2 - j1): res[j1 + k] = asr[i1 + k]
    elif op == 'replace':
        s0, e0 = asr[i1]['s'], asr[i2 - 1]['e']; n = j2 - j1
        for k in range(n): res[j1 + k] = {'s': round(s0 + (e0 - s0) * k / n, 3), 'e': round(s0 + (e0 - s0) * (k + 1) / n, 3)}
# completar huecos por interpolación
for j in range(len(res)):
    if res[j] is None:
        prev = next((res[k] for k in range(j - 1, -1, -1) if res[k]), {'e': 0})
        nxt = next((res[k] for k in range(j + 1, len(res)) if res[k]), {'s': prev['e'] + 0.3})
        res[j] = {'s': prev['e'], 'e': max(prev['e'] + 0.05, nxt['s'])}
pal = [{'i': j, 'w': toks[j], 's': res[j]['s'], 'e': res[j]['e']} for j in range(len(toks))]
coinc = sum(1 for op, i1, i2, j1, j2 in sm.get_opcodes() if op == 'equal' for _ in range(j2 - j1))
json.dump(pal, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print('guion', len(toks), 'asr', len(asr), 'coinciden', coinc, f'({coinc/len(toks):.0%})', 'fin', pal[-1]['e'])
print('ASR:', ' '.join(x['w'] for x in asr))
