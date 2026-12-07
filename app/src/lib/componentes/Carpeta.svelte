<!-- 📝 Para escribir en la carpeta (o en el cuaderno, en 2.º). -->
<script lang="ts">
	import Html from './Html.svelte';

	let { n, items, donde }: { n: number; items: string[]; donde: string } = $props();
</script>

<section id="carpeta-s{n}" class="level3">
	<h3>📝 Para escribir en {donde}</h3>
	<ol>
		{#each items as q, i (i)}<li><Html html={q} /></li>{/each}
	</ol>
</section>
