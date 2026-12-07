/**
 * Parser de las plataformas de 8.º (planificaciones/secundaria/octavo/<materia>.html) al esquema de la app.
 * La estructura es común a las nueve (marcado estilo Pandoc):
 *
 *   nav#side · header.hero · section#intro.level2 (con section#descargas) ·
 *   section.level1.unidad (h1, blockquote, section.level2#sN, section.level2.prueba#pN…) ·
 *   section#final.level1 (prueba final, semana 32 de Lengua, section.claves#claves)
 *
 * Cada semana: h2, una tabla (el cuadro) y subsecciones level3 (h3 + contenido).
 * Lo que cambia por materia (títulos de las subsecciones, tipo de las pruebas) está en reglas.ts.
 */
import { parseHTML } from 'linkedom';
import { reglaDe, tipoDeSeccion, tipoDeEvaluacion } from './reglas';

type Nodo = Element;

export interface VideoOctavo {
	youtubeId: string | null;
	url: string;
	titulo: string;
	canal: string | null;
}
export interface SeccionOctavo {
	ancla: string | null;
	tipo: ReturnType<typeof tipoDeSeccion>;
	titulo: string;
	html: string;
	videos: VideoOctavo[];
}
export interface SemanaOctavo {
	n: number;
	unidad: string; // ancla de la unidad
	orden: number;
	palabra: string; // 'Semana' o 'Week'
	titulo: string;
	tituloMenu: string | null;
	datos: [string, string][];
	/** Anchos del <colgroup> del cuadro ('50%'…), o null si el cuadro no tiene colgroup. */
	anchos: string[] | null;
	secciones: SeccionOctavo[];
	biblia: {
		ref: string | null;
		titulo: string | null;
		texto: string[];
		pregunta: string | null;
	} | null;
}
export interface UnidadOctavo {
	ancla: string;
	n: number;
	color: string;
	etiqueta: string | null;
	titulo: string;
	corto: string;
	resumenHtml: string;
	versiculoCita: string | null;
	versiculoRef: string | null;
	semanaDesde: number | null;
	semanaHasta: number | null;
}
export interface EvaluacionOctavo {
	ancla: string;
	n: number;
	tipo: string;
	titulo: string;
	tituloMenu: string | null;
	despuesDeSemana: number | null;
	unidad: string;
	html: string;
}
export interface DescargaOctavo {
	ruta: string | null;
	urlExterna: string | null;
	etiqueta: string;
	tituloHtml: string;
	detalle: string | null;
}
export interface MateriaOctavo {
	clave: string;
	palabraSemana: string;
	cuadroAnchos: string[] | null;
	titulo: string; // texto de #mtop sin el ícono
	icono: string;
	nombreLogo: string;
	subtitulo: string | null;
	tituloPagina: string;
	heroH1: string;
	heroP: string;
	chip: string | null;
	deco: string | null;
	stats: { n: string; texto: string }[];
	paleta: [string, string][];
	bienvenida: string;
	bienvenidaMenu: string | null;
	introHtml: string;
	descargasTexto: string | null;
	descargas: DescargaOctavo[];
	unidades: UnidadOctavo[];
	semanas: SemanaOctavo[];
	evaluaciones: EvaluacionOctavo[];
	clavesHtml: string | null;
	notaMenu: [string, string][];
	noMapeado: string[];
}

const texto = (n: Nodo | null | undefined) => (n?.textContent ?? '').replace(/\s+/g, ' ').trim();

/** Reescribe las rutas relativas del sitio viejo a las de la app. */
export function reescribirEnlace(href: string, materia: string): string {
	if (/^(https?:|mailto:|tel:|#)/.test(href)) return href;
	const [ruta, ancla] = href.split('#') as [string, string | undefined];
	const hash = ancla !== undefined ? `#${ancla}` : '';
	let m: RegExpMatchArray | null;
	if ((m = ruta.match(/^(?:\.\.\/\.\.\/)(bibliografia|recursos)\/(.+)$/)))
		return `/archivos/${m[1]}/${m[2]}${hash}`;
	if (ruta === '../../index.html' || ruta === '../../') return `/${hash}`;
	if (ruta === 'index.html' || ruta === '') return ruta === '' ? hash : `/secundaria/octavo${hash}`;
	if ((m = ruta.match(/^([a-z]+)\.html$/))) return `/secundaria/octavo/${m[1]}${hash}`;
	if (
		(m = ruta.match(
			/^\.\.\/\.\.\/(primaria|secundaria)\/([a-z]+)\/(?:([a-z]+)\.html|index\.html)?$/
		))
	)
		return `/${m[1]}/${m[2]}${m[3] && m[3] !== 'index' ? `/${m[3]}` : ''}${hash}`;
	throw new Error(`${materia}: enlace relativo sin regla: ${href}`);
}

function reescribirTodo(raiz: Nodo, materia: string) {
	for (const a of raiz.querySelectorAll('a[href]'))
		a.setAttribute('href', reescribirEnlace(a.getAttribute('href') ?? '', materia));
	for (const img of raiz.querySelectorAll('img[src]')) {
		const src = img.getAttribute('src') ?? '';
		if (!/^https?:/.test(src)) img.setAttribute('src', reescribirEnlace(src, materia));
	}
}

/** HTML interno sin los nodos indicados. */
function htmlSin(n: Nodo, quitar: (hijo: Nodo) => boolean): string {
	return [...n.childNodes]
		.filter((c) => !(c.nodeType === 1 && quitar(c as Nodo)))
		.map((c) =>
			c.nodeType === 1 ? (c as Nodo).outerHTML : c.nodeType === 3 ? (c.textContent ?? '') : ''
		)
		.join('')
		.trim();
}

export function idYoutube(url: string): string | null {
	const m = url.match(/(?:youtube\.com\/watch\?v=|youtu\.be\/|youtube\.com\/embed\/)([\w-]{11})/);
	return m?.[1] ?? null;
}

function videosDe(n: Nodo): VideoOctavo[] {
	return [...n.querySelectorAll('a.video')].map((a) => {
		const url = a.getAttribute('href') ?? '';
		const vtxt = a.querySelector('.vtxt');
		const canal = texto(vtxt?.querySelector('small')) || null;
		const titulo = texto(vtxt)
			.slice(canal?.length ?? 0)
			.trim();
		return { youtubeId: idYoutube(url), url, titulo, canal };
	});
}

function biblia(n: Nodo, filaRef: string | null): SemanaOctavo['biblia'] {
	const div = n.querySelector('div.biblia');
	if (!div) return null;
	const ps = [...div.querySelectorAll(':scope > p')];
	const primera = ps[0];
	let titulo: string | null = null;
	if (
		primera &&
		primera.children.length === 1 &&
		primera.firstElementChild?.tagName === 'STRONG' &&
		texto(primera) === texto(primera.firstElementChild)
	) {
		titulo = texto(primera);
		ps.shift();
	}
	let pregunta: string | null = null;
	const ultima = ps.at(-1);
	if (ultima && /^Para conversar:?/i.test(texto(ultima))) {
		pregunta = ultima.innerHTML
			.replace(/^\s*<strong>\s*Para conversar:?\s*<\/strong>:?\s*/i, '')
			.trim();
		ps.pop();
	}
	return { ref: filaRef, titulo, texto: ps.map((p) => p.innerHTML.trim()), pregunta };
}

function paleta(html: string): [string, string][] {
	const raiz = html.slice(html.indexOf(':root'), html.indexOf('}', html.indexOf(':root')));
	const out: [string, string][] = [];
	for (let i = 1; i <= 8; i++) {
		const c = raiz.match(new RegExp(`--u${i}:\\s*(#[0-9a-fA-F]{3,8})`));
		const s = raiz.match(new RegExp(`--u${i}s:\\s*(#[0-9a-fA-F]{3,8})`));
		if (c?.[1] && s?.[1]) out.push([c[1], s[1]]);
	}
	return out;
}

function descargas(
	seccion: Nodo,
	materia: string
): { texto: string | null; lista: DescargaOctavo[] } {
	const p = seccion.querySelector(':scope > p');
	const lista = [...seccion.querySelectorAll(':scope > ul.descargas > li > a')].map((a) => {
		const href = a.getAttribute('href') ?? '';
		const b = a.querySelector('b');
		const small = a.querySelector('small');
		const etiqueta = texto(b);
		// título: lo que está entre </b> · y <small>
		const tituloHtml = a.innerHTML
			.replace(b?.outerHTML ?? '', '')
			.replace(small?.outerHTML ?? '', '')
			.replace(/^\s*·\s*/, '')
			.trim();
		// detalle: el <small> sin el formato y el tamaño, que se recalculan («PDF · 90 MB», «· en el sitio oficial»)
		const detalle =
			(small?.innerHTML ?? '')
				.replace(
					/(^|\s*·\s*)(PDF|DOCX?|Documento de Word|Word|JPG|PNG|ZIP)\s*·\s*[\d.,]+\s*[KMG]B\s*$/i,
					''
				)
				.replace(/(^|\s*·\s*)en el sitio oficial\s*$/, '')
				.trim() || null;
		const externo = /^https?:/.test(href);
		const ruta = externo ? null : reescribirEnlace(href, materia).replace(/^\/archivos\//, '');
		return { ruta, urlExterna: externo ? href : null, etiqueta, tituloHtml, detalle };
	});
	if (p) reescribirTodo(p, materia);
	return { texto: p?.innerHTML.trim() ?? null, lista };
}

export function parsearMateria(clave: string, html: string): MateriaOctavo {
	const { document } = parseHTML(html);
	const regla = reglaDe(clave);
	const noMapeado: string[] = [];
	const nav = document.querySelector('nav#side');
	const hero = document.querySelector('header.hero');
	const wrap = document.querySelector('main > .wrap');
	if (!nav || !hero || !wrap)
		throw new Error(`${clave}: falta nav#side, header.hero o main > .wrap`);

	// textos del menú lateral, para comparar con los títulos
	const menu = new Map<string, Nodo>();
	const notaMenu: [string, string][] = [];
	for (const a of nav.querySelectorAll(':scope > a')) {
		const href = a.getAttribute('href') ?? '';
		if (href.startsWith('#')) menu.set(href.slice(1), a);
	}
	const anclasConocidas = /^(top|intro|descargas|u\d+|s\d+|p\d+|pf|final|claves)$/;
	for (const [ancla, a] of menu) if (!anclasConocidas.test(ancla)) notaMenu.push([ancla, texto(a)]);

	const logo = nav.querySelector('.logo');
	const mtop = texto(document.querySelector('#mtop'));
	const icono = texto(logo?.querySelector('span'));

	// intro (sin #descargas, que va a la tabla descarga)
	const intro = wrap.querySelector(':scope > section#intro');
	if (!intro) throw new Error(`${clave}: falta #intro`);
	const secDescargas = intro.querySelector('section#descargas');
	const desc = secDescargas ? descargas(secDescargas, clave) : { texto: null, lista: [] };
	secDescargas?.remove();
	reescribirTodo(intro, clave);
	const h2Intro = intro.querySelector(':scope > h2');
	const bienvenida = texto(h2Intro);
	h2Intro?.remove();

	const unidades: UnidadOctavo[] = [];
	const semanas: SemanaOctavo[] = [];
	const evaluaciones: EvaluacionOctavo[] = [];
	let clavesHtml: string | null = null;

	const hijosWrap = [...wrap.children];
	for (const h of hijosWrap) {
		if (h === intro) continue;
		if (!(h.tagName === 'SECTION' && h.classList.contains('level1'))) {
			noMapeado.push(`main > .wrap > ${h.tagName.toLowerCase()}#${h.id}`);
			continue;
		}
	}

	const secUnidades = hijosWrap.filter(
		(h) => h.tagName === 'SECTION' && h.classList.contains('level1')
	);
	secUnidades.forEach((u, k) => {
		reescribirTodo(u, clave);
		const ancla = u.id;
		const enMenu = menu.get(ancla);
		const etiqueta = texto(enMenu?.querySelector('b')) || null;
		const corto = texto(enMenu)
			.slice(etiqueta?.length ?? 0)
			.trim();
		const quote = u.querySelector(':scope > blockquote');
		const resumenHtml = quote?.innerHTML.trim() ?? '';
		const vers = resumenHtml.match(
			/Versículo de la unidad:<\/strong>\s*[“"]([^”"]+)[”"]\s*\(([^)]+)\)/
		);
		const unidad: UnidadOctavo = {
			ancla,
			n: k + 1,
			color: u.getAttribute('data-color') ?? `u${k + 1}`,
			etiqueta,
			titulo: texto(u.querySelector(':scope > h1')),
			corto: corto || texto(u.querySelector(':scope > h1')),
			resumenHtml,
			versiculoCita: vers?.[1] ?? null,
			versiculoRef: vers?.[2] ?? null,
			semanaDesde: null,
			semanaHasta: null
		};
		unidades.push(unidad);

		let ultimaSemana: number | null = null;
		let orden = 0;
		for (const hijo of u.children) {
			if (hijo.tagName === 'H1' || hijo.tagName === 'BLOCKQUOTE') continue;
			if (hijo.tagName !== 'SECTION') {
				noMapeado.push(`#${ancla} > ${hijo.tagName.toLowerCase()} «${texto(hijo).slice(0, 60)}»`);
				continue;
			}
			if (hijo.classList.contains('claves')) {
				clavesHtml = hijo.innerHTML.trim();
				continue;
			}
			if (hijo.classList.contains('prueba')) {
				const h2 = hijo.querySelector(':scope > h2');
				const titulo = texto(h2);
				h2?.remove();
				evaluaciones.push({
					ancla: hijo.id,
					n: evaluaciones.length + 1,
					tipo: tipoDeEvaluacion(clave, hijo.id, titulo),
					titulo,
					tituloMenu: menu.has(hijo.id) ? texto(menu.get(hijo.id)) : null,
					despuesDeSemana: ultimaSemana,
					unidad: ancla,
					html: hijo.innerHTML.trim()
				});
				continue;
			}
			const m = hijo.id.match(/^s(\d+)$/);
			if (!m) {
				noMapeado.push(`#${ancla} > section#${hijo.id}.${hijo.className}`);
				continue;
			}
			const n = Number(m[1]);
			ultimaSemana = n;
			semanas.push(parsearSemana(clave, n, hijo, ancla, ++orden, menu.get(hijo.id), noMapeado));
			unidad.semanaDesde ??= n;
			unidad.semanaHasta = n;
		}
	});

	const palabras = new Set(semanas.map((s) => s.palabra));
	if (palabras.size > 1)
		noMapeado.push(`semanas tituladas con palabras distintas: ${[...palabras].join(', ')}`);
	const anchos = new Set(semanas.map((s) => JSON.stringify(s.anchos)));
	if (anchos.size > 1)
		noMapeado.push(`cuadros semanales con anchos distintos: ${[...anchos].join(' · ')}`);
	return {
		clave,
		palabraSemana: semanas[0]?.palabra ?? 'Semana',
		cuadroAnchos: semanas[0]?.anchos ?? null,
		titulo: mtop.startsWith(icono) ? mtop.slice(icono.length).trim() : mtop,
		icono,
		nombreLogo: texto(logo?.querySelector('b')),
		subtitulo: texto(logo?.querySelector('small')) || null,
		tituloPagina: texto(document.querySelector('title')),
		heroH1: texto(hero.querySelector('h1')),
		heroP: texto(hero.querySelector('.wrap > p')),
		chip: texto(hero.querySelector('.chip')) || null,
		deco: texto(hero.querySelector('.deco')) || null,
		stats: [...hero.querySelectorAll('.stats > div')].map((d) => {
			const n = texto(d.querySelector('b'));
			return { n, texto: texto(d).slice(n.length).trim() };
		}),
		paleta: paleta(html),
		bienvenida,
		bienvenidaMenu: menu.has('intro') ? texto(menu.get('intro')) : null,
		introHtml: intro.innerHTML.trim(),
		descargasTexto: desc.texto,
		descargas: desc.lista,
		unidades,
		semanas,
		evaluaciones,
		clavesHtml,
		notaMenu,
		noMapeado: [...noMapeado, ...regla.verificar({ semanas, evaluaciones, unidades })]
	};
}

function parsearSemana(
	clave: string,
	n: number,
	sec: Nodo,
	unidad: string,
	orden: number,
	enMenu: Nodo | undefined,
	noMapeado: string[]
): SemanaOctavo {
	const h2 = texto(sec.querySelector(':scope > h2'));
	const pref = h2.match(/^(Semana|Week)\s+(\d+)\s*·\s*/);
	if (!pref || Number(pref[2]) !== n)
		noMapeado.push(`s${n}: el título no empieza con «Semana ${n} ·»: «${h2}»`);
	const palabra = pref?.[1] ?? 'Semana';
	const titulo = pref ? h2.slice(pref[0].length) : h2;
	const datos: [string, string][] = [];
	const secciones: SeccionOctavo[] = [];
	let tablaVista = false;
	let anchos: string[] | null = null;
	let filaBiblia: string | null = null;

	for (const hijo of sec.children) {
		if (hijo.tagName === 'H2') continue;
		if (hijo.tagName === 'TABLE' && !tablaVista) {
			tablaVista = true;
			const cols = [...hijo.querySelectorAll(':scope > colgroup > col')];
			if (cols.length)
				anchos = cols.map(
					(c) => /width:\s*([^;]+)/.exec(c.getAttribute('style') ?? '')?.[1]?.trim() ?? ''
				);
			for (const tr of hijo.querySelectorAll('tbody > tr')) {
				const [a, b, ...resto] = [...tr.children];
				if (!a || !b || resto.length)
					noMapeado.push(`s${n}: fila del cuadro con ${tr.children.length} celdas`);
				const etiqueta = a?.innerHTML.trim() ?? '';
				const valor = b?.innerHTML.trim() ?? '';
				datos.push([etiqueta, valor]);
				if (/Mirada bíblica/i.test(texto(a))) filaBiblia = texto(b);
			}
			if (hijo.querySelector('thead'))
				noMapeado.push(`s${n}: el cuadro tiene encabezado (se oculta, como en el original)`);
			continue;
		}
		if (hijo.tagName === 'SECTION' && hijo.classList.contains('level3')) {
			const h3 = hijo.querySelector(':scope > h3');
			const tituloSec = texto(h3);
			h3?.remove();
			secciones.push({
				ancla: hijo.id || null,
				tipo: tipoDeSeccion(clave, tituloSec),
				titulo: tituloSec,
				html: hijo.innerHTML.trim(),
				videos: videosDe(hijo)
			});
			continue;
		}
		noMapeado.push(`s${n} > ${hijo.tagName.toLowerCase()} «${texto(hijo).slice(0, 60)}»`);
	}

	const tituloMenu = enMenu ? texto(enMenu).replace(/^\d+\s*/, '') : null;
	return {
		n,
		unidad,
		orden,
		palabra,
		titulo,
		tituloMenu: tituloMenu === titulo ? null : tituloMenu,
		datos,
		anchos,
		secciones,
		biblia: biblia(sec, filaBiblia)
	};
}

// util para el reporte y los tests
export { htmlSin };
