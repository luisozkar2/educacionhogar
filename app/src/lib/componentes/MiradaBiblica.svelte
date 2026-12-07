<!-- 🕊️ Mirada bíblica (primaria): título, texto y «Para conversar». -->
<script lang="ts">
	import Html from './Html.svelte';

	let {
		n,
		titulo,
		texto,
		pregunta
	}: { n: number; titulo: string | null; texto: string[]; pregunta: string | null } = $props();
</script>

<section id="mirada-biblica-s{n}" class="level3">
	<h3>🕊️ Mirada bíblica</h3>
	<div class="biblia">
		<p><strong>{titulo}</strong></p>
		{#each texto as p, i (i)}<p><Html html={p} /></p>{/each}
		<p><strong>Para conversar:</strong> <Html html={pregunta} /></p>
	</div>
</section>
