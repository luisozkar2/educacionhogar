<!-- Marco de las páginas de cuenta (ingresar, olvidé mi contraseña, restablecer, cuenta), como login.html. -->
<script lang="ts">
	import '#lib/estilos/ingreso.css';
	import type { Snippet } from 'svelte';
	import { enlaceWhatsapp } from '#lib/contacto.ts';
	import IconoWhatsapp from './IconoWhatsapp.svelte';

	let {
		titulo,
		sub,
		ayuda = true,
		children
	}: { titulo: string; sub: string; ayuda?: boolean; children: Snippet } = $props();

	const WHATSAPP = enlaceWhatsapp(
		'Hola, necesito el usuario para entrar a la plataforma Educación Libre.'
	);
</script>

<svelte:head><script src="/js/ingreso.js" defer></script></svelte:head>

<div class="ingreso">
	<header class="hero">
		<img class="logo" src="/logo-blanco.svg" alt="" />
		<span class="chip">Primaria y secundaria · 2.º, 4.º a 8.º grado</span>
		<h1>Educación Libre</h1>
		<p>Planificaciones anuales para las familias que educan en casa</p>
	</header>

	<main class="caja">
		<h2>{titulo}</h2>
		<p class="sub">{sub}</p>
		{@render children()}
		{#if ayuda}
			<div class="ayuda">
				Si no tenés el usuario, pedínoslo:<br />
				<a class="wa" target="_blank" rel="noopener" href={WHATSAPP}>
					<IconoWhatsapp />Escribir por WhatsApp
				</a>
			</div>
		{/if}
	</main>
	<footer>Educación Libre · www.educacionhogar.com.ar</footer>
</div>

<style>
	/* enlaces «¿Te olvidaste la contraseña?», «Volver a ingresar»… (no existían en login.html) */
	.ingreso :global(.otra-accion) {
		margin: 14px 0 0;
		text-align: center;
		font-size: 15px;
	}
	.ingreso :global(.otra-accion a),
	.ingreso :global(.caja p a) {
		color: #2f6fd6;
		font-weight: 700;
		text-decoration: none;
	}
</style>
