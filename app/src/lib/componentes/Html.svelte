<!--
	HTML del contenido. Recibe HTML ya sanitizado en el servidor (preparar() de #lib/html, que aplica
	sanearMateria en +page.server.ts): acá no se vuelve a limpiar para no mandar el sanitizador al navegador.
-->
<script lang="ts">
	let { html }: { html: string | null | undefined } = $props();
</script>

<!-- eslint-disable-next-line svelte/no-at-html-tags -- único punto de inserción; el HTML ya viene saneado -->
{@html html ?? ''}
