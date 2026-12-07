<!-- Tarjeta de un grado en la portada. -->
<script lang="ts">
	import type { Grado } from '#lib/server/consultas.ts';
	import Html from './Html.svelte';

	let { grado, nivel }: { grado: Grado; nivel: string } = $props();
</script>

<a
	class="grado"
	href="/{grado.nivelId}/{grado.id}"
	style="--c:{grado.color};--cs:{grado.colorSuave}"
>
	<div class="cab">
		<div class="ico">{grado.icono}</div>
		<div>
			<div class="nivel">{nivel}</div>
			<h3>{grado.nombre}</h3>
			{#if grado.subnivel}<div class="nivel" style="margin-top:2px">{grado.subnivel}</div>{/if}
		</div>
	</div>
	<p class="para"><Html html={grado.portadaHtml} /></p>
	<ul>
		{#each grado.materiasPortada ?? [] as m (m)}<li>{m}</li>{/each}
	</ul>
	<div class="pie">
		<span class="dato">{grado.datoPortada}</span><span class="ir">Entrar →</span>
	</div>
</a>
