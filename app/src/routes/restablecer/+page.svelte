<script lang="ts">
	import Ingreso from '#lib/componentes/Ingreso.svelte';
	import type { PageProps } from './$types';

	let { data, form }: PageProps = $props();
</script>

<svelte:head><title>Nueva contraseña · Educación Libre</title></svelte:head>

<Ingreso
	titulo="🔑 Nueva contraseña"
	sub="Elegí una contraseña de al menos 8 caracteres."
	ayuda={false}
>
	{#if form?.listo}
		<p>Listo, ya podés ingresar con la contraseña nueva.</p>
		<p style="text-align:center"><a href="/ingresar">Ingresar →</a></p>
	{:else if data.vencido || !data.token}
		<p>El enlace venció o ya se usó.</p>
		<p style="text-align:center"><a href="/olvide">Pedir un enlace nuevo →</a></p>
	{:else}
		<form method="POST">
			<input type="hidden" name="token" value={data.token} />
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
			<button type="submit" class="ingresar">Guardar</button>
			<div class="error" class:on={form?.mensaje} role="alert">{form?.mensaje ?? ''}</div>
		</form>
	{/if}
</Ingreso>
