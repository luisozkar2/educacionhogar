<!--
	HTML del contenido. Recibe HTML ya sanitizado: preparar() de #lib/html se aplica al generar los seed
	(scripts/lib/sql.ts), así que ni el servidor ni el navegador lo vuelven a limpiar en cada pedido.
-->
<script lang="ts">
	let { html }: { html: string | null | undefined } = $props();
</script>

<!-- eslint-disable-next-line svelte/no-at-html-tags -- único punto de inserción; el HTML ya viene saneado -->
{@html html ?? ''}
