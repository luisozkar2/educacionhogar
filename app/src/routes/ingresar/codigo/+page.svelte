<script lang="ts">
	import { page } from '$app/state';
	import Ingreso from '#lib/componentes/Ingreso.svelte';
	import type { PageProps } from './$types';

	let { data, form }: PageProps = $props();
	const volver = $derived(page.url.searchParams.get('volver') ?? '/');
	const conVolver = (extra: string) =>
		`/ingresar/codigo?${extra}volver=${encodeURIComponent(volver)}`;
</script>

<svelte:head><title>Código de verificación · Educación Libre</title></svelte:head>

{#if data.respaldo}
	<Ingreso
		titulo="🛟 Código de respaldo"
		sub="Escribí uno de los códigos de respaldo que guardaste al activar la verificación. Cada uno sirve una sola vez."
	>
		<form method="POST" autocomplete="off">
			<input type="hidden" name="tipo" value="respaldo" />
			<label for="codigo">Código de respaldo</label>
			<input
				type="text"
				id="codigo"
				name="codigo"
				autocapitalize="none"
				spellcheck="false"
				autocomplete="off"
				required
			/>
			<label class="recordar">
				<input type="checkbox" name="confiar" checked /> Confiar en este dispositivo ({data.dias} días
				sin pedir el código)
			</label>
			<button type="submit" class="ingresar">Entrar</button>
			<div class="error" class:on={form?.mensaje} role="alert">{form?.mensaje ?? ''}</div>
		</form>
		<p class="otra-accion">
			<a href={conVolver('')}>← Usar la app de autenticación</a><br />
			<a href="/ingresar">Volver a empezar</a>
		</p>
	</Ingreso>
{:else}
	<Ingreso
		titulo="🔐 Verificación en dos pasos"
		sub="Abrí tu app de autenticación (Google Authenticator, Microsoft Authenticator, Authy…) y escribí el código de 6 números de «Educación Libre»."
	>
		<form method="POST" autocomplete="off">
			<input type="hidden" name="tipo" value="app" />
			<label for="codigo">Código</label>
			<input
				type="text"
				id="codigo"
				name="codigo"
				inputmode="numeric"
				pattern="[0-9 ]*"
				maxlength="7"
				autocomplete="one-time-code"
				placeholder="123456"
				required
			/>
			<label class="recordar">
				<input type="checkbox" name="confiar" checked /> Confiar en este dispositivo ({data.dias} días
				sin pedir el código)
			</label>
			<button type="submit" class="ingresar">Entrar</button>
			<div class="error" class:on={form?.mensaje} role="alert">{form?.mensaje ?? ''}</div>
		</form>
		<p class="otra-accion">
			<a href={conVolver('respaldo=1&')}>¿No tenés el celular? Usá un código de respaldo</a><br />
			<a href="/ingresar">Volver a empezar</a>
		</p>
	</Ingreso>
{/if}
