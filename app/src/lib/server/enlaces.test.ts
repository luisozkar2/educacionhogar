import { describe, expect, it } from 'vitest';
import type { MateriaCompleta } from './consultas';
import { anclasPorSemana, reescribirEnlaces } from './enlaces';

// Solo lo que usan las funciones: semanas con sus secciones y evaluaciones con su semana.
const d = {
	semanas: [1, 2, 3].map((n) => ({
		n,
		secciones: [{ ancla: `teoria-s${n}` }, { ancla: null }]
	})),
	evaluaciones: [
		{ ancla: 'p1', despuesDeSemana: 2 },
		{ ancla: 'pf', despuesDeSemana: null }
	]
} as unknown as MateriaCompleta;

const base = '/secundaria/octavo/musica';
const html = (ancla: string) => `<a href="#${ancla}">x</a>`;

describe('enlaces internos con una página por semana', () => {
	it('ubica cada ancla en su semana', () => {
		const a = anclasPorSemana(d);
		expect(a.get('s3')).toBe(3);
		expect(a.get('teoria-s2')).toBe(2);
		expect(a.get('p1')).toBe(2);
		expect(a.has('pf')).toBe(false);
	});

	it('desde el índice: las semanas van a su página y el resto queda', () => {
		const r = reescribirEnlaces(d, base, null);
		expect(r(html('s3'))).toBe(`<a href="${base}/semana-3">x</a>`);
		expect(r(html('teoria-s2'))).toBe(`<a href="${base}/semana-2#teoria-s2">x</a>`);
		expect(r(html('p1'))).toBe(`<a href="${base}/semana-2#p1">x</a>`);
		expect(r(html('pf'))).toBe(html('pf'));
		expect(r(html('claves'))).toBe(html('claves'));
	});

	it('desde una semana: la misma semana queda, las otras y el índice cambian de página', () => {
		const r = reescribirEnlaces(d, base, 2);
		expect(r(html('teoria-s2'))).toBe(html('teoria-s2'));
		expect(r(html('p1'))).toBe(html('p1'));
		expect(r(html('teoria-s3'))).toBe(`<a href="${base}/semana-3#teoria-s3">x</a>`);
		expect(r(html('s1'))).toBe(`<a href="${base}/semana-1">x</a>`);
		expect(r(html('pf'))).toBe(`<a href="${base}#pf">x</a>`);
	});

	it('no toca enlaces externos ni de otras páginas', () => {
		const r = reescribirEnlaces(d, base, 2);
		const otros = '<a href="https://ejemplo.org/#s3">a</a><a href="/archivos/x.pdf#page=4">b</a>';
		expect(r(otros)).toBe(otros);
	});
});
