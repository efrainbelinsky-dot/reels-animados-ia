#!/usr/bin/env node
// Corre las herramientas de motion-educator (skill .claude/skills/motion-educator) desde estudio-3d/,
// con el ffmpeg y el ffprobe de .herramientas/bin en el PATH. Uso: node scripts/me.mjs tools/render.mjs films/NOMBRE --stills 1,2
import { spawnSync } from "node:child_process";
import { join, dirname, delimiter } from "node:path";
import { existsSync } from "node:fs";
import { fileURLToPath } from "node:url";
const raiz = join(dirname(fileURLToPath(import.meta.url)), "..");
// Carga .env (clave de ElevenLabs, SETUP.md paso 6): nada mas en el pack lo leia.
const dotenv = join(raiz, ".env");
if (existsSync(dotenv)) process.loadEnvFile(dotenv);
const env = { ...process.env, PATH: join(raiz, ".herramientas", "bin") + delimiter + process.env.PATH };
const [herr, ...resto] = process.argv.slice(2);
const r = spawnSync(process.execPath, [join("kit", herr), ...resto], { cwd: join(raiz, "estudio-3d"), env, stdio: "inherit" });
process.exit(r.status ?? 1);
