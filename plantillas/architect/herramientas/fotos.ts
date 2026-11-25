// SPDX-License-Identifier: MIT
/**
 * fotos.ts — cuadros sueltos de una EDL en una hoja de contacto, con un solo bundle y un solo Chrome (iterar sin render).
 * La usa la skill revision-por-bloques del kit (hojas de cuadros sin render completo).
 *
 *   npx tsx herramientas/fotos.ts <edicion.json> <salida.jpg> [--escala 0.5] [--ancho 360] [--cols 6] t1 t2 t3@x:y:w:h …
 *
 * - `t` en segundos del video. `t@x:y:w:h` = recorte en coordenadas de la base 1080×1920 (al 100 % con --escala 0.75).
 * - --escala: escala del render sobre el lienzo 1440×2560 (0.75 = 1080×1920). --ancho: ancho de cada celda en la hoja.
 * - --gl (por defecto angle): pinta bien las capas 3D que cruzan el borde del cuadro y suele ser más rápido.
 * - Cada celda lleva el tiempo en amarillo. Cuadros sueltos además en <salida sin .jpg>/ si se pasa --guardar.
 */
import {spawnSync} from 'node:child_process';
import {existsSync, mkdtempSync, mkdirSync, readFileSync, readdirSync, rmSync, copyFileSync} from 'node:fs';
import {tmpdir} from 'node:os';
import {join, resolve} from 'node:path';
import {parseArgs} from 'node:util';

const RAIZ = resolve(import.meta.dirname, '..');
// Fuente para el rótulo de tiempo de cada celda (la primera que exista en este sistema).
const FUENTES = process.platform === 'win32'
	? ['C:/Windows/Fonts/arialbd.ttf', 'C:/Windows/Fonts/segoeuib.ttf']
	: process.platform === 'darwin'
		? ['/System/Library/Fonts/Supplemental/Arial Bold.ttf', '/Library/Fonts/Arial Bold.ttf']
		: ['/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', '/usr/share/fonts/TTF/DejaVuSans-Bold.ttf'];
const FUENTE = FUENTES.find((f) => existsSync(f));
// En el filtro drawtext de ffmpeg, «:» separa opciones: se escapa (C\:/Windows/…).
const fuenteDrawtext = FUENTE ? `fontfile='${FUENTE.replace(/:/g, '\\:')}':` : '';

async function main() {
	const {values, positionals} = parseArgs({
		allowPositionals: true,
		options: {escala: {type: 'string', default: '0.5'}, ancho: {type: 'string', default: '360'}, cols: {type: 'string', default: '6'}, guardar: {type: 'boolean', default: false}, gl: {type: 'string', default: 'angle'}},
	});
	const [edlRuta, salida, ...ts] = positionals;
	if (!edlRuta || !salida || ts.length === 0) {
		console.error('uso: npx tsx herramientas/fotos.ts <edicion.json> <salida.jpg> [--escala 0.5] [--ancho 360] [--cols 6] t1 t2@x:y:w:h …');
		process.exit(2);
	}
	const escala = Number(values.escala);
	const ancho = Number(values.ancho);
	const cols = Number(values.cols);
	const edl = JSON.parse(readFileSync(edlRuta, 'utf8'));
	const {bundle} = await import('@remotion/bundler');
	const {openBrowser, selectComposition, renderStill} = await import('@remotion/renderer');
	const serveUrl = await bundle({entryPoint: join(RAIZ, 'src', 'index.ts'), rootDir: RAIZ, publicDir: join(RAIZ, 'public'), symlinkPublicDir: true, enableCaching: true, onProgress: () => {}});
	const chromiumOptions = values.gl ? {gl: values.gl as 'angle'} : {};
	const navegador = await openBrowser('chrome', {logLevel: 'error', chromiumOptions});
	const comun = {serveUrl, inputProps: edl, puppeteerInstance: navegador, logLevel: 'error' as const, chromiumOptions};
	const composition = await selectComposition({...comun, id: 'Reel'});
	const tmp = mkdtempSync(join(tmpdir(), 'fotos-'));
	const f = 1440 * escala / 1080; // px del render por px de la base
	for (const [k, a] of ts.entries()) {
		const [tt, rec] = a.split('@');
		const t = Number(tt);
		const frame = Math.min(composition.durationInFrames - 1, Math.round(t * 30));
		const png = join(tmp, `r${k}.png`);
		await renderStill({...comun, composition, frame, output: png, scale: escala, imageFormat: 'png'});
		let vf = '';
		if (rec) {
			const [x, y, w, h] = rec.split(':').map(Number);
			vf += `crop=${Math.round(w * f)}:${Math.round(h * f)}:${Math.round(x * f)}:${Math.round(y * f)},`;
		}
		const altoCelda = Math.round((ancho * 1920) / 1080 / 2) * 2;
		vf += `scale=${ancho}:-2,pad=${ancho}:max(ih\\,${altoCelda}):0:0:black,crop=${ancho}:${altoCelda}:0:0,drawtext=${fuenteDrawtext}text='${(frame / 30).toFixed(3)}':x=6:y=6:fontsize=${Math.max(16, Math.round(ancho / 14))}:fontcolor=yellow:box=1:boxcolor=black@0.7`;
		spawnSync('ffmpeg', ['-y', '-v', 'error', '-i', png, '-vf', vf, join(tmp, `c${String(k).padStart(3, '0')}.png`)], {stdio: 'inherit'});
		process.stdout.write('.');
	}
	await navegador.close({silent: true});
	const n = ts.length;
	const filas = Math.ceil(n / cols);
	const r = spawnSync('ffmpeg', ['-y', '-v', 'error', '-i', join(tmp, 'c%03d.png'), '-vf', `tile=${Math.min(cols, n)}x${filas}:padding=4`, '-frames:v', '1', '-q:v', '3', salida], {stdio: 'inherit'});
	if (values.guardar) {
		const dir = salida.replace(/\.jpg$/, '');
		mkdirSync(dir, {recursive: true});
		for (const x of readdirSync(tmp)) if (x.startsWith('c')) copyFileSync(join(tmp, x), join(dir, x));
	}
	rmSync(tmp, {recursive: true, force: true});
	console.log(`\n${salida} (${n} cuadros)`);
	process.exit(r.status ?? 0);
}
main();
