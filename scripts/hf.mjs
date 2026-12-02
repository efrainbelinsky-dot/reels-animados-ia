// Corre HyperFrames con ffmpeg/ffprobe locales y la telemetría apagada.
// Uso: node scripts/hf.mjs <comando de hyperframes> [opciones]
import { spawnSync } from 'node:child_process';
import { existsSync } from 'node:fs';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';

const raiz = join(dirname(fileURLToPath(import.meta.url)), '..');
// Carga .env (clave de ElevenLabs, SETUP.md paso 6): nada mas en el pack lo leia.
const dotenv = join(raiz, '.env');
if (existsSync(dotenv)) process.loadEnvFile(dotenv);
const ext = process.platform === 'win32' ? '.exe' : '';
const bin = join(raiz, '.herramientas', 'bin');
const env = { ...process.env, HYPERFRAMES_NO_TELEMETRY: '1', DO_NOT_TRACK: '1' };
for (const [nombre, claves] of [['ffmpeg', ['HYPERFRAMES_FFMPEG_PATH', 'FFMPEG_PATH']], ['ffprobe', ['HYPERFRAMES_FFPROBE_PATH', 'FFPROBE_PATH']]]) {
  const ruta = join(bin, nombre + ext);
  if (existsSync(ruta)) for (const c of claves) env[c] ??= ruta;
}
const cli = join(raiz, 'node_modules', 'hyperframes', 'bin', 'hyperframes.mjs');
const r = spawnSync(process.execPath, [cli, ...process.argv.slice(2)], { stdio: 'inherit', env, cwd: raiz });
process.exit(r.status ?? 1);
