<script lang="ts">
	import Ingreso from '#lib/componentes/Ingreso.svelte';
	import type { PageProps } from './$types';

	let { data, form }: PageProps = $props();
</script>

<svelte:head><title>Mi cuenta · Educación Libre</title></svelte:head>

<Ingreso titulo="👤 Mi cuenta" sub="{data.usuario?.name} · {data.usuario?.email}" ayuda={false}>
	{#if form?.listo}
		<p>Listo, cambiaste la contraseña. Las otras sesiones abiertas se cerraron.</p>
	{/if}
	<form method="POST">
		<label for="actual">Contraseña actual</label>
		<input type="password" id="actual" name="actual" autocomplete="current-password" required />
		<label for="nueva">Contraseña nueva</label>
		<div class="campo">
			<input
				type="password"
				id="nueva"
				name="nueva"
				autocomplete="new-password"
				minlength="8"
				required
			/>
			<button type="button" class="ver" data-para="nueva" aria-label="Mostrar la contraseña">
				👁️
			</button>
		</div>
		<label for="repetida">Repetila</label>
		<input
			type="password"
			id="repetida"
			name="repetida"
			autocomplete="new-password"
			minlength="8"
			required
		/>
		<button type="submit" class="ingresar">Cambiar la contraseña</button>
		<div class="error" class:on={form?.mensaje} role="alert">{form?.mensaje ?? ''}</div>
	</form>
	<p class="otra-accion">
		<a href="/">← Volver al inicio</a> · <a href="/salir">🔒 Cerrar sesión</a>
	</p>
</Ingreso>
