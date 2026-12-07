<!-- Página de error (404, 403, 500), con el estilo de planificaciones/404.html. -->
<script lang="ts">
	import { page } from '$app/state';

	const titulo = $derived(
		page.status === 404
			? 'Página no encontrada'
			: page.status === 403
				? 'Sin acceso'
				: 'Algo salió mal'
	);
</script>

<svelte:head><title>{titulo} · Educación Libre</title></svelte:head>

<div class="error">
	<main>
		<img class="logo" src="/logo-blanco.svg" alt="Educación Libre" />
		<h1>{titulo}</h1>
		<p>{page.error?.message ?? 'Puede que la dirección haya cambiado.'}</p>
		<a href="/">Ir a la portada</a>
	</main>
</div>

<style>
	:global(body:has(.error)) {
		margin: 0;
	}
	.error {
		min-height: 100vh;
		display: flex;
		align-items: center;
		justify-content: center;
		background: #1d2233;
		color: #d6dcf0;
		font:
			18px/1.6 Nunito,
			system-ui,
			sans-serif;
		text-align: center;
		padding: 24px;
		box-sizing: border-box;
	}
	.logo {
		display: block;
		width: 88px;
		height: 88px;
		margin: 0 auto 12px;
	}
	h1 {
		font-family: Fredoka, sans-serif;
		color: #fff;
		font-size: 40px;
		margin: 0 0 8px;
	}
	a {
		display: inline-block;
		margin-top: 18px;
		background: #f2b632;
		color: #1d2233;
		font-weight: 700;
		text-decoration: none;
		border-radius: 99px;
		padding: 10px 22px;
	}
</style>
