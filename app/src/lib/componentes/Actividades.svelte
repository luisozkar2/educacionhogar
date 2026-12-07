<!-- ✏️ Actividades (primaria). -->
<script lang="ts">
	import Html from './Html.svelte';

	let { n, items }: { n: number; items: string[] } = $props();
</script>

<section id="actividades-s{n}" class="level3">
	<h3>✏️ Actividades</h3>
	<ul>
		{#each items as a, i (i)}<li><Html html={a} /></li>{/each}
	</ul>
</section>
