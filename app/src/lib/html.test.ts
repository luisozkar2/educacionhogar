import { describe, expect, it } from 'vitest';
import { escapar, limpiar, preparar } from './html';

describe('limpiar (sanitización con lista blanca)', () => {
	it('conserva el formato inline de las planificaciones', () => {
		const h = 'Es el <strong>hemisferio sur</strong> y <em>occidental</em>.';
		expect(limpiar(h)).toBe(h);
	});

	it('quita scripts, estilos y eventos', () => {
		const r = limpiar(
			'<p onclick="x()">hola<script>alert(1)</script><style>p{}</style></p><img src="https://evil.com/x.png" onerror="y()">'
		);
		expect(r).toBe('<p>hola</p>');
	});

	it('acepta imágenes de Commons y les agrega carga diferida, sin onerror', () => {
		const r = limpiar(
			'<img src="https://commons.wikimedia.org/wiki/Special:FilePath/A.jpg?width=900" alt="a" onerror="this.remove()">'
		);
		expect(r).toContain('loading="lazy"');
		expect(r).toContain('commons.wikimedia.org');
		expect(r).not.toContain('onerror');
	});

	it('bloquea javascript: y fuerza noopener en enlaces externos', () => {
		expect(limpiar('<a href="javascript:alert(1)">x</a>')).toBe('<a>x</a>');
		expect(limpiar('<a href="https://youtu.be/x">v</a>')).toBe(
			'<a href="https://youtu.be/x" target="_blank" rel="noopener">v</a>'
		);
	});

	it('conserva enlaces internos a /archivos con #page', () => {
		const h = '<a href="/archivos/bibliografia/comun/VS.pdf#page=20">VS</a>';
		expect(limpiar(h)).toBe(h);
	});

	it('conserva tablas con anchos de columna y listas con type', () => {
		const h =
			'<table><colgroup><col style="width:50%" /></colgroup><tbody><tr class="odd"><td>a</td></tr></tbody></table><ol type="a"><li>x</li></ol>';
		expect(limpiar(h)).toContain('<col style="width:50%" />');
		expect(limpiar(h)).toContain('<ol type="a">');
	});

	it('prepara las miniaturas de video para carga diferida', () => {
		const r = preparar(
			'<p><a class="video" href="https://www.youtube.com/watch?v=w6A5VY_cf7w" target="_blank" rel="noopener"><span class="vthumb" style="background-image:url(https://img.youtube.com/vi/w6A5VY_cf7w/mqdefault.jpg)"><b>▶</b></span><span class="vtxt" data-url="https://www.youtube.com/watch?v=w6A5VY_cf7w"><small>Canal</small>Título</span></a></p>'
		);
		expect(r).toContain('<span class="vthumb" data-yt="w6A5VY_cf7w"><b>▶</b></span>');
		expect(r).not.toContain('style=');
	});

	it('devuelve vacío para null', () => {
		expect(limpiar(null)).toBe('');
	});

	it('escapa texto plano', () => {
		expect(escapar('<a & "b">')).toBe('&lt;a &amp; &quot;b&quot;&gt;');
	});
});
