<script lang="ts">
	import Ingreso from '#lib/componentes/Ingreso.svelte';
	import type { PageProps } from './$types';

	let { data, form }: PageProps = $props();
</script>

<svelte:head><title>Olvidé mi contraseña · Educación Libre</title></svelte:head>

<Ingreso
	titulo="🔑 ¿Te olvidaste la contraseña?"
	sub={data.mails
		? 'Te mandamos un enlace por mail para elegir una nueva.'
		: 'No pasa nada: se resuelve rápido.'}
>
	{#if !data.mails}
		<p>
			Escribile a quien te dio la cuenta (o a tu tutora por WhatsApp) y pedile una
			<b>contraseña nueva</b>. Con esa entrás y, si querés, la cambiás desde «Mi cuenta».
		</p>
		<p style="text-align:center"><a href="/ingresar">← Volver a ingresar</a></p>
	{:else if form?.enviado}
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
