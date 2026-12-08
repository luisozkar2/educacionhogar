<!-- Introducción de una materia de primaria: bienvenida, rutina, anteojos, mapa del año, notas y descargas (como generar.py). -->
<script lang="ts">
	import type { MateriaCompleta } from '#lib/server/consultas.ts';
	import { ANTEOJOS } from '#lib/textos.ts';
	import Descargas from './Descargas.svelte';
	import Html from './Html.svelte';
	import { urlMateria, urlSemana } from '#lib/rutas.ts';

	let { d }: { d: MateriaCompleta } = $props();
	const m = $derived(d.materia);
	const evalDe = (n: number) => d.evaluaciones.find((e) => e.despuesDeSemana === n);
</script>

<section id="intro" class="level2">
	<h2>{m.bienvenida}</h2>
	<Html html={m.introHtml} />
	<section id="cómo-está-organizada-cada-semana" class="level3">
		<h3>Cómo estudiar en casa</h3>
		<Html html={m.rutinaHtml} />
		<p>
			Cada mes hay una <strong>evaluación</strong>. Las de las semanas 12 y 24 son
			<strong>integradoras trimestrales</strong>, y la de la semana 32 es la
			<strong>integradora anual</strong>. Las respuestas están al final, en «Claves de corrección»,
			para el adulto que acompaña.
		</p>
		<p>
			Cada semana tiene su propia página: entrá desde el mapa del año, desde las tarjetas de cada
			unidad o desde el menú.
		</p>
	</section>
	<section id="los-cuatro-anteojos-de-la-cosmovisión-bíblica" class="level3">
		<h3>Los cuatro anteojos de la cosmovisión bíblica</h3>
		<p>
			Jesús es el centro de toda la historia y de toda la creación: «todas las cosas en él
			subsisten» (Colosenses 1:17). Por eso, en cada semana hay un recuadro <strong>
				🕊️ Mirada bíblica
			</strong>, que leemos con cuatro «anteojos»:
		</p>
		<table>
			<thead>
				<tr class="header">
					<th>Anteojo</th><th>Qué pregunta hacemos</th><th>En esta materia</th>
				</tr>
			</thead>
			<tbody>
				{#each ANTEOJOS as [icono, titulo, pregunta], k (k)}
					<tr class={k % 2 ? 'even' : 'odd'}>
						<td>{icono} <strong>{titulo}</strong></td><td>{pregunta}</td><td>
							<Html html={m.anteojos?.[k]} />
						</td>
					</tr>
				{/each}
			</tbody>
		</table>
	</section>
	<section id="mapa-del-año" class="level3">
		<h3>Mapa del año</h3>
		<table>
			<thead>
				<tr class="header"><th>Semana</th><th>Título</th><th>Tema</th><th>Evaluación</th></tr>
			</thead>
			<tbody>
				{#each d.semanas as s, k (s.id)}
					<tr class={k % 2 ? 'even' : 'odd'}>
						<td>
							<a href={urlSemana(urlMateria(d.grado.nivelId, d.grado.id, m.clave), s.n)}>{s.n}</a>
						</td><td>{s.titulo}</td><td>
							{s.tema}
						</td><td>
							{evalDe(s.n)?.titulo ?? ''}
						</td>
					</tr>
				{/each}
			</tbody>
		</table>
	</section>
	<section id="notas-bibliográficas" class="level3">
		<h3>Notas bibliográficas</h3>
		<ul><Html html={m.notasHtml ?? d.grado.notasHtml} /></ul>
	</section>
	<Descargas descargas={d.descargas} texto={m.descargasTexto} formato="primaria" />
</section>
