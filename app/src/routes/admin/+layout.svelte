<script lang="ts">
	import { page } from '$app/state';
	import type { LayoutProps } from './$types';

	let { data, children }: LayoutProps = $props();

	const SECCIONES = [
		['/admin/solicitudes', 'Solicitudes'],
		['/admin', 'Usuarios'],
		['/admin/en-linea', 'En línea'],
		['/admin/usuarios/nuevo', 'Nueva cuenta'],
		['/admin/importar', 'Importar familias'],
		['/admin/catalogo', 'Catálogo'],
		['/admin/tutoras', 'Tutoras'],
		['/admin/auditoria', 'Auditoría']
	];
	const actual = $derived(page.url.pathname);
</script>

<svelte:head><title>Administración · Educación Libre</title></svelte:head>

<div class="admin">
	<header>
		<a class="marca" href="/"><img src="/logo-blanco.svg" alt="" />Educación Libre</a>
		<nav>
			{#each SECCIONES as [href, texto] (href)}
				<a
					{href}
					class:activo={href === '/admin'
						? actual === '/admin' ||
							(actual.startsWith('/admin/usuarios/') && actual !== '/admin/usuarios/nuevo')
						: actual.startsWith(href)}
				>
					{texto}{#if href === '/admin/solicitudes' && data.pendientes}
						<span class="cuenta">
							{data.pendientes}
						</span>{/if}{#if href === '/admin/en-linea' && data.enLinea}
						<span class="cuenta en-linea" title="Conectados en los últimos 5 minutos">
							{data.enLinea}
						</span>{/if}
				</a>
			{/each}
		</nav>
		<span class="quien">{data.conectado?.nombre} · <a href="/salir">Salir</a></span>
	</header>
	<main>{@render children()}</main>
</div>

<style>
	:global(body:has(.admin)) {
		margin: 0;
		background: #f6f3ee;
		color: #1f2330;
		font:
			16px/1.5 Nunito,
			system-ui,
			sans-serif;
	}
	.admin :global(*) {
		box-sizing: border-box;
	}
	header {
		display: flex;
		flex-wrap: wrap;
		align-items: center;
		gap: 8px 22px;
		padding: 10px 24px;
		background: #1d2233;
		color: #d6dcf0;
	}
	.marca {
		display: flex;
		align-items: center;
		gap: 8px;
		color: #fff;
		font:
			700 18px Fredoka,
			sans-serif;
		text-decoration: none;
	}
	.marca img {
		width: 28px;
	}
	nav {
		display: flex;
		flex-wrap: wrap;
		gap: 4px;
		flex: 1;
	}
	nav a {
		color: #d6dcf0;
		text-decoration: none;
		font-weight: 700;
		padding: 6px 12px;
		border-radius: 99px;
	}
	nav a.activo,
	nav a:hover {
		background: #f2b632;
		color: #1d2233;
	}
	.quien a {
		color: #f2b632;
	}
	.cuenta {
		display: inline-block;
		min-width: 20px;
		margin-left: 4px;
		padding: 1px 6px;
		border-radius: 99px;
		background: #e03131;
		color: #fff;
		font-size: 12px;
		text-align: center;
	}
	.cuenta.en-linea {
		background: #2f9e44;
	}
	main :global(.etiqueta.pendiente) {
		background: #fff3bf;
		color: #8a6100;
	}
	main {
		max-width: 1150px;
		margin: 0 auto;
		padding: 24px;
	}
	main :global(h1) {
		font:
			700 28px Fredoka,
			sans-serif;
		margin: 0 0 14px;
	}
	main :global(h2) {
		font:
			700 20px Fredoka,
			sans-serif;
		margin: 26px 0 10px;
	}
	main :global(.tarjeta) {
		background: #fff;
		border: 1px solid #e6e1d8;
		border-radius: 14px;
		padding: 16px 18px;
		margin: 0 0 16px;
	}
	main :global(table) {
		width: 100%;
		border-collapse: collapse;
		background: #fff;
		border: 1px solid #e6e1d8;
		border-radius: 10px;
		font-size: 15px;
	}
	main :global(th),
	main :global(td) {
		text-align: left;
		padding: 7px 10px;
		border-bottom: 1px solid #eee8de;
		vertical-align: top;
	}
	main :global(th) {
		background: #f1ede5;
	}
	main :global(tr.baja td),
	main :global(.apagado) {
		color: #9a958c;
	}
	main :global(form.fila) {
		display: flex;
		flex-wrap: wrap;
		gap: 8px;
		align-items: end;
		margin: 0 0 14px;
	}
	main :global(label) {
		display: block;
		font-weight: 700;
		font-size: 14px;
		margin: 8px 0 3px;
	}
	main :global(input:not([type='checkbox'])),
	main :global(select),
	main :global(textarea) {
		font: inherit;
		padding: 7px 10px;
		border: 1px solid #d8d2c6;
		border-radius: 8px;
		background: #fff;
	}
	main :global(textarea) {
		width: 100%;
		min-height: 160px;
		font-family: ui-monospace, monospace;
		font-size: 14px;
	}
	main :global(button),
	main :global(.boton) {
		font:
			700 15px Nunito,
			sans-serif;
		padding: 8px 16px;
		border-radius: 99px;
		border: 0;
		background: #2f6fd6;
		color: #fff;
		cursor: pointer;
		text-decoration: none;
		display: inline-block;
	}
	main :global(button.secundario) {
		background: #e6e1d8;
		color: #1f2330;
	}
	main :global(button.peligro) {
		background: #c92a2a;
	}
	main :global(.aviso) {
		padding: 10px 14px;
		border-radius: 10px;
		margin: 0 0 14px;
		background: #e7f5ec;
		border: 1px solid #b7e1c5;
	}
	main :global(.aviso.error) {
		background: #fdecec;
		border-color: #f3b9b9;
	}
	main :global(.clave) {
		font:
			700 18px ui-monospace,
			monospace;
		background: #fff8e1;
		padding: 2px 8px;
		border-radius: 6px;
	}
	main :global(.etiqueta) {
		display: inline-block;
		font-size: 13px;
		font-weight: 700;
		padding: 1px 8px;
		border-radius: 99px;
		background: #e7effd;
		color: #2f6fd6;
	}
	main :global(.etiqueta.baja) {
		background: #fdecec;
		color: #c92a2a;
	}
</style>
