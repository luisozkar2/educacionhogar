<!-- 💡 Para recordar (primaria). -->
<script lang="ts">
	import Html from './Html.svelte';

	let { items }: { items: string[] } = $props();
</script>

<div class="recordar">
	<p>💡 Para recordar</p>
	<ul>
		{#each items as r, i (i)}<li><Html html={r} /></li>{/each}
	</ul>
</div>
