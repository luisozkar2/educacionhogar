<script lang="ts">
	import Ingreso from '#lib/componentes/Ingreso.svelte';
	import type { PageProps } from './$types';

	let { form }: PageProps = $props();
</script>

<svelte:head><title>Ingresar · Educación Libre</title></svelte:head>

<Ingreso titulo="🔒 Ingresar" sub="Escribí el email y la contraseña que te dieron.">
	<form method="POST" autocomplete="on">
		<label for="email">Email</label>
		<input
			type="text"
			inputmode="email"
			id="email"
			name="email"
			autocomplete="username"
			autocapitalize="none"
			spellcheck="false"
			value={form?.email ?? ''}
			required
		/>
		<label for="clave">Contraseña</label>
		<div class="campo">
			<input type="password" id="clave" name="password" autocomplete="current-password" required />
			<button type="button" class="ver" data-para="clave" aria-label="Mostrar la contraseña">
				👁️
			</button>
		</div>
		<label class="recordar">
			<input type="checkbox" name="recordar" /> Recordarme en este dispositivo (30 días)
		</label>
		<button type="submit" class="ingresar">Ingresar</button>
		<div class="error" class:on={form?.mensaje} role="alert">{form?.mensaje ?? ''}</div>
	</form>
	<p class="otra-accion">
		<a href="/olvide">¿Te olvidaste la contraseña?</a><br />
		¿No tenés cuenta? <a href="/registrarse">Pedila acá</a>
	</p>
</Ingreso>
