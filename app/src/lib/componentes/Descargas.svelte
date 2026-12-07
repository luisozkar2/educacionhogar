<!--
	📥 Descargar la bibliografía: lista de archivos y botón «Descargar todo» (static/js/plataforma.js).
	Los archivos alojados se bajan por /archivos/… (con sesión); los externos abren el sitio oficial.
-->
<script lang="ts">
	import { MB, nombreDeFormato, tamanioOctavo, tamanioPrimaria } from '#lib/formato.ts';
	import type { Descarga } from '#lib/server/consultas.ts';
	import Html from './Html.svelte';

	let {
		descargas,
		texto,
		formato
	}: { descargas: Descarga[]; texto: string | null; formato: 'primaria' | 'octavo' } = $props();

	const locales = $derived(descargas.filter((d) => d.ruta));
	const total = $derived(locales.reduce((t, d) => t + (d.bytes ?? 0), 0));
	const tam = (b: number | null) =>
		b == null ? '' : formato === 'primaria' ? tamanioPrimaria(b) : tamanioOctavo(b);
</script>

<section id="descargas" class="level3">
	<h3>📥 Descargar la bibliografía</h3>
	<p>
		<Html html={texto} />{#if formato === 'primaria' && locales.length}
			Podés bajarlos de a uno o todos juntos. Si el navegador pregunta si permitís <strong>
				descargar varios archivos
			</strong>, respondé que sí.{/if}
	</p>
	<ul class="descargas">
		{#each descargas as d (d.id)}
			<li>
				{#if d.ruta}
					<a href="/archivos/{d.ruta}" download>
						<b>{d.etiqueta}</b> · <Html html={d.tituloHtml} /><small>
							{d.detalle ? `${d.detalle} · ` : ''}{nombreDeFormato(d.ruta)} · {tam(d.bytes)}
						</small>
					</a>
				{:else}
					<a href={d.urlExterna} target="_blank" rel="noopener">
						<b>{d.etiqueta}</b> · <Html html={d.tituloHtml} /><small>
							{d.detalle ? `${d.detalle} · ` : ''}en el sitio oficial
						</small>
					</a>
				{/if}
			</li>
		{/each}
	</ul>
	{#if locales.length}
		<button type="button" class="btn-descargas" id="btn-descargas">
			📥 Descargar todo ({locales.length} archivos · {MB(total)} MB)
		</button>
	{/if}
</section>
