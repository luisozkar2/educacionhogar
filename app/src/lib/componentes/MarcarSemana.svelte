<!-- Botón «Marcar la semana como hecha» al final de la página de una semana (grados con seguimiento). -->
<script lang="ts">
	let { semana, hecha }: { semana: string; hecha: boolean } = $props();
</script>

<form id="marcar" class="semana-hecha" method="POST" action="?/hecha" data-semana={semana}>
	<input type="hidden" name="hecha" value={hecha ? '0' : '1'} />
	<button type="submit" aria-pressed={hecha}>
		<span class="caja" aria-hidden="true">{hecha ? '✅' : '⬜'}</span>
		<span class="texto">{hecha ? '¡Semana hecha!' : 'Marcar la semana como hecha'}</span>
	</button>
</form>
