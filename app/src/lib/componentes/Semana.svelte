<!--
	Una semana. Primaria: cuadro (tema, libro, mirada bíblica, evaluación) y secciones tipadas, como semana() de generar.py.
	8.º: el cuadro y las subsecciones tal como están en el original (semana_dato y semana_seccion).
-->
<script lang="ts">
	import { textoLibros } from '#lib/libros.ts';
	import type { Evaluacion, SemanaCompleta } from '#lib/server/consultas.ts';
	import Actividades from './Actividades.svelte';
	import Carpeta from './Carpeta.svelte';
	import Html from './Html.svelte';
	import MiradaBiblica from './MiradaBiblica.svelte';
	import ParaLeer from './ParaLeer.svelte';
	import Video from './Video.svelte';

	let {
		s,
		formato,
		palabra,
		anchos,
		donde,
		evaluacion,
		estilo,
		hecha = null
	}: {
		s: SemanaCompleta;
		formato: 'primaria' | 'octavo';
		palabra: string;
		anchos: string[] | null;
		donde: string;
		evaluacion: Evaluacion | undefined;
		estilo: string;
		/** null: el grado no tiene seguimiento de semanas */
		hecha?: boolean | null;
	} = $props();
</script>

<section id="s{s.n}" class="level2" class:hecha style={estilo}>
	<h2>
		{palabra}
		{s.n} · {s.titulo}{#if hecha !== null}<span class="marca-hecha" title="Semana hecha">
				✅
			</span>{/if}
	</h2>
	{#if formato === 'primaria'}
		<table>
			<tbody>
				<tr class="odd"><td><strong>Tema</strong></td><td>{s.tema}</td></tr>
				<tr class="even"><td><strong>En el libro</strong></td><td>{textoLibros(s.libros)}</td></tr>
				<tr class="odd"><td><strong>Mirada bíblica</strong></td><td>{s.bibliaRef}</td></tr>
				{#if evaluacion}
					<tr class="even">
						<td><strong>Evaluación</strong></td><td>Al terminar la semana: {evaluacion.titulo}</td>
					</tr>
				{/if}
			</tbody>
		</table>
		<ParaLeer
			n={s.n}
			imagen={s.imagen}
			leer={s.leer ?? []}
			recordar={s.recordar}
			libros={s.libros}
		/>
		<Actividades n={s.n} items={s.actividades ?? []} />
		<Carpeta n={s.n} items={s.carpeta ?? []} {donde} />
		{#if s.videos.length}
			<section id="videos-s{s.n}" class="level3">
				<h3>{s.videos.length > 1 ? '🎬 Videos' : '🎬 Video'}</h3>
				{#each s.videos as v, i (i)}<Video {...v} />{/each}
				<p><em>Conviene que un adulto mire el video antes.</em></p>
			</section>
		{/if}
		{#if s.audios.length}
			<section id="audios-s{s.n}" class="level3">
				<h3>🎧 Para escuchar</h3>
				<ul class="descargas">
					{#each s.audios as a, i (i)}
						<li>
							<a href={a.url} target="_blank" rel="noopener">
								<b>Audio</b> · {a.titulo}<small>{a.detalle}</small>
							</a>
						</li>
					{/each}
				</ul>
			</section>
		{/if}
		<MiradaBiblica
			n={s.n}
			titulo={s.bibliaTitulo}
			texto={s.bibliaTexto ?? []}
			pregunta={s.bibliaPregunta}
		/>
	{:else}
		<table>
			{#if anchos}<colgroup>
					{#each anchos as a, i (i)}<col style="width: {a}" />{/each}
				</colgroup>{/if}
			<tbody>
				{#each s.datos as d, i (i)}
					<tr class={i % 2 ? 'even' : 'odd'}>
						<td><Html html={d.etiquetaHtml} /></td><td><Html html={d.valorHtml} /></td>
					</tr>
				{/each}
			</tbody>
		</table>
		{#each s.secciones as x (x.id)}
			<section id={x.ancla} class="level3">
				<h3>{x.titulo}</h3>
				<Html html={x.html} />
			</section>
		{/each}
	{/if}
	{#if hecha !== null}
		<form class="semana-hecha" method="POST" action="?/hecha">
			<input type="hidden" name="semana" value={s.id} />
			<input type="hidden" name="hecha" value={hecha ? '0' : '1'} />
			<button type="submit" aria-pressed={hecha}>
				<span class="caja" aria-hidden="true">{hecha ? '✅' : '⬜'}</span>
				<span class="texto">{hecha ? '¡Semana hecha!' : 'Marcar la semana como hecha'}</span>
			</button>
		</form>
	{/if}
</section>
