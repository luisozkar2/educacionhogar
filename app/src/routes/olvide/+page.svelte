<script lang="ts">
	import Ingreso from '#lib/componentes/Ingreso.svelte';
	import type { PageProps } from './$types';

	let { form }: PageProps = $props();
</script>

<svelte:head><title>Olvidé mi contraseña · Educación Libre</title></svelte:head>

<Ingreso
	titulo="🔑 ¿Te olvidaste la contraseña?"
	sub="Te mandamos un enlace por mail para elegir una nueva."
>
	{#if form?.enviado}
		<p>
			Si ese email tiene una cuenta, en unos minutos te llega el enlace (fijate también en «Spam»).
			Vale por una hora.
		</p>
		<p style="text-align:center"><a href="/ingresar">← Volver a ingresar</a></p>
	{:else}
		<form method="POST">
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
			<button type="submit" class="ingresar">Mandarme el enlace</button>
			<div class="error" class:on={form?.mensaje} role="alert">{form?.mensaje ?? ''}</div>
		</form>
		<p class="otra-accion">
			<a href="/ingresar">← Volver a ingresar</a>
		</p>
	{/if}
</Ingreso>
