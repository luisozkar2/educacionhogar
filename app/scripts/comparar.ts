/**
 * Comparación visual: sitio estático (planificaciones/, por file://) contra la app (npm run dev).
 * Por cada página saca capturas en 1280×900 y 390×844 —arriba de todo y, en las materias, en la semana 1—,
 * las une lado a lado (original | nueva) y calcula el % de píxeles distintos.
 *
 * Salida: comparacion/<pagina>_<vista>_<ancho>.png y comparacion/resumen.md (la carpeta no se commitea).
 *
 * Uso (con `npm run dev` corriendo):
 *   npm run comparar                       todas las páginas
 *   npm run comparar -- --solo quinto      solo las que contienen «quinto»
 *   npm run comparar -- --base http://localhost:4173
 * Si la app pide ingresar, usa COMPARAR_EMAIL / COMPARAR_CLAVE (por defecto, el admin de .dev.vars.example).
 *
 * Usa el Edge instalado (playwright-core no descarga navegadores). Para el sitio viejo carga en sessionStorage
 * el HASH de acceso.js, como herramientas/video_tutorial/generador/capturar.mjs.
 */
import { existsSync, mkdirSync, readdirSync, readFileSync, writeFileSync } from 'node:fs';
import { join, relative } from 'node:path';
import { pathToFileURL } from 'node:url';
import { chromium, type Browser, type Page } from 'playwright-core';

const APP = join(import.meta.dirname, '..');
const SITIO = join(APP, '..', 'planificaciones');
const SALIDA = join(APP, 'comparacion');

const arg = (n: string) => {
	const i = process.argv.indexOf(n);
	return i >= 0 ? process.argv[i + 1] : undefined;
};
const BASE = (arg('--base') ?? 'http://localhost:5173').replace(/\/$/, '');
const SOLO = arg('--solo');
const EMAIL = process.env.COMPARAR_EMAIL ?? 'admin@local.test';
const CLAVE = process.env.COMPARAR_CLAVE ?? 'Admin-Local-2026';

const VISTAS = [
	{ ancho: 1280, alto: 900 },
	{ ancho: 390, alto: 844 }
];

interface Pagina {
	nombre: string; // primaria_quinto_lengua
	archivo: string; // ruta absoluta del .html original
	ruta: string; // /primaria/quinto/lengua
	materia: boolean;
	/** Se compara sin sesión (página de ingreso). */
	anonima?: boolean;
}

function paginas(): Pagina[] {
	const res: Pagina[] = [
		{ nombre: 'portada', archivo: join(SITIO, 'index.html'), ruta: '/', materia: false },
		{
			nombre: 'ingresar',
			archivo: join(SITIO, 'login.html'),
			ruta: '/ingresar',
			materia: false,
			anonima: true
		}
	];
	const carpetas = [
		...readdirSync(join(SITIO, 'primaria')).map((g) => join('primaria', g)),
		join('secundaria', 'octavo')
	].filter((c) => existsSync(join(SITIO, c, 'index.html')));
	for (const c of carpetas) {
		for (const f of readdirSync(join(SITIO, c)).filter((f) => f.endsWith('.html'))) {
			const rel = relative(SITIO, join(SITIO, c, f)).replaceAll('\\', '/');
			const ruta = '/' + rel.replace(/\/index\.html$/, '').replace(/\.html$/, '');
			res.push({
				nombre: ruta.slice(1).replaceAll('/', '_'),
				archivo: join(SITIO, c, f),
				ruta,
				materia: f !== 'index.html' && f !== 'tutoras.html'
			});
		}
	}
	return SOLO ? res.filter((p) => p.nombre.includes(SOLO)) : res;
}

async function esperar(page: Page) {
	await page.waitForLoadState('networkidle', { timeout: 20_000 }).catch(() => {});
	await page.evaluate(() => document.fonts.ready);
	await page.waitForTimeout(300);
}

/** Lleva la vista a la semana 1 (primer h2 de una semana). Devuelve false si no la encuentra. */
async function irASemana1(page: Page): Promise<boolean> {
	return page.evaluate(() => {
		const s = document.getElementById('s1');
		if (!s) return false;
		document.documentElement.style.scrollBehavior = 'auto'; // sin animación: la captura sale quieta
		s.scrollIntoView({ block: 'start' });
		return true;
	});
}

/** Espera (hasta 8 s) a que terminen de cargar las imágenes visibles: las de carga diferida arrancan al desplazarse. */
async function esperarImagenes(page: Page) {
	await page
		.waitForFunction(
			() =>
				[...document.images]
					.filter((i) => {
						const r = i.getBoundingClientRect();
						return r.bottom > 0 && r.top < innerHeight && r.width > 0;
					})
					.every((i) => i.complete),
			undefined,
			{ timeout: 8_000 }
		)
		.catch(() => {});
}

async function ingresarSiHaceFalta(page: Page, url: string) {
	if (!new URL(page.url()).pathname.startsWith('/ingresar')) return;
	await page.fill('input[name="email"]', EMAIL);
	await page.fill('input[name="password"]', CLAVE);
	await Promise.all([
		page.waitForURL((u) => !u.pathname.startsWith('/ingresar')),
		page.click('button[type="submit"]')
	]);
	if (page.url() !== url) await page.goto(url);
}

/** Une dos PNG lado a lado y devuelve [png unido, % de píxeles distintos]. */
async function unir(page: Page, a: Buffer, b: Buffer, titulo: string): Promise<[Buffer, number]> {
	const src = (x: Buffer) => 'data:image/png;base64,' + x.toString('base64');
	await page.setViewportSize({ width: 800, height: 600 });
	await page.setContent(
		`<body style="margin:0;font:14px system-ui;background:#ddd">
		<div style="padding:6px 10px;background:#1d2233;color:#fff">${titulo}</div>
		<div style="display:flex;gap:12px;padding:12px;align-items:flex-start">
		<figure style="margin:0"><figcaption>Original</figcaption><img id="a" src="${src(a)}"></figure>
		<figure style="margin:0"><figcaption>Nueva</figcaption><img id="b" src="${src(b)}"></figure></div></body>`
	);
	const dif = await page.evaluate(async () => {
		const imgs = [...document.querySelectorAll('img')];
		await Promise.all(imgs.map((i) => i.decode()));
		const datos = imgs.map((i) => {
			const c = document.createElement('canvas');
			c.width = i.naturalWidth;
			c.height = i.naturalHeight;
			const ctx = c.getContext('2d')!;
			ctx.drawImage(i, 0, 0);
			return ctx.getImageData(0, 0, c.width, c.height).data;
		});
		let distintos = 0;
		const n = Math.min(datos[0].length, datos[1].length) / 4;
		for (let p = 0; p < n * 4; p += 4) {
			const d =
				Math.abs(datos[0][p] - datos[1][p]) +
				Math.abs(datos[0][p + 1] - datos[1][p + 1]) +
				Math.abs(datos[0][p + 2] - datos[1][p + 2]);
			if (d > 30) distintos++;
		}
		return (100 * distintos) / n;
	});
	return [await page.screenshot({ fullPage: true }), dif];
}

async function main() {
	mkdirSync(SALIDA, { recursive: true });
	const hash = /var HASH = "([0-9a-f]+)"/.exec(readFileSync(join(SITIO, 'acceso.js'), 'utf8'))?.[1];
	if (!hash) throw new Error('No encontré el HASH en planificaciones/acceso.js');

	const browser: Browser = await chromium.launch({ channel: 'msedge' });
	const viejo = await browser.newContext();
	await viejo.addInitScript(
		`try{sessionStorage.setItem('acceso8vo', JSON.stringify({h:'${hash}'}))}catch(e){}`
	);
	const nuevo = await browser.newContext();
	const pvSesion = await viejo.newPage();
	const pnSesion = await nuevo.newPage();
	const pvAnonima = await (await browser.newContext()).newPage();
	const pnAnonima = await (await browser.newContext()).newPage();
	const lienzo = await (await browser.newContext()).newPage();

	const filas: string[] = [];
	for (const p of paginas()) {
		const [pv, pn] = p.anonima ? [pvAnonima, pnAnonima] : [pvSesion, pnSesion];
		for (const v of VISTAS) {
			await pv.setViewportSize({ width: v.ancho, height: v.alto });
			await pn.setViewportSize({ width: v.ancho, height: v.alto });
			await pv.goto(pathToFileURL(p.archivo).href);
			const url = BASE + p.ruta;
			const r = await pn.goto(url);
			if (!p.anonima) await ingresarSiHaceFalta(pn, url);
			await Promise.all([esperar(pv), esperar(pn)]);
			const tomas: [string, () => Promise<boolean>][] = [['inicio', () => Promise.resolve(true)]];
			if (p.materia)
				tomas.push(['semana1', async () => (await irASemana1(pv)) && (await irASemana1(pn))]);
			for (const [vista, preparar] of tomas) {
				if (!(await preparar())) continue;
				await Promise.all([esperarImagenes(pv), esperarImagenes(pn)]);
				await Promise.all([pv.waitForTimeout(300), pn.waitForTimeout(300)]);
				const [a, b] = await Promise.all([pv.screenshot(), pn.screenshot()]);
				const nombre = `${p.nombre}_${vista}_${v.ancho}`;
				const [png, dif] = await unir(lienzo, a, b, `${p.ruta} · ${vista} · ${v.ancho}×${v.alto}`);
				writeFileSync(join(SALIDA, nombre + '.png'), png);
				filas.push(
					`| ${p.ruta} | ${vista} | ${v.ancho} | ${r?.status() ?? '—'} | ${dif.toFixed(2)} % | [ver](${nombre}.png) |`
				);
				console.log(`${nombre}: ${dif.toFixed(2)} %`);
			}
		}
	}
	await browser.close();
	writeFileSync(
		join(SALIDA, 'resumen.md'),
		[
			'# Comparación visual: sitio estático vs. app',
			'',
			`Generado por \`npm run comparar\` contra ${BASE}. % = píxeles que cambian (umbral de color 30).`,
			'',
			'| Página | Vista | Ancho | HTTP | Distinto | Captura |',
			'|---|---|---|---|---|---|',
			...filas,
			''
		].join('\n')
	);
	console.log(`\n${filas.length} capturas → ${relative(APP, SALIDA)}/resumen.md`);
}

await main();
