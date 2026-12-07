<!-- Staff de tutoras (secundaria/octavo/tutoras.html): fotos, nombres, roles y el WhatsApp general. -->
<script lang="ts">
	import '#lib/estilos/tutoras.css';
	import type { Tutora } from '#lib/server/consultas.ts';
	import IconoWhatsapp from './IconoWhatsapp.svelte';

	let {
		tutoras,
		whatsapp,
		volver
	}: { tutoras: Tutora[]; whatsapp: string | null; volver: string } = $props();
</script>

<div class="ptutoras">
	<header class="hero">
		<div class="deco">👩‍🏫📚💛</div>
		<div class="wrap">
			<a class="marca" href="/"><img src="/logo-blanco.svg" alt="" />Educación Libre</a><br />
			<a class="volver" href={volver}>← Volver al inicio</a><br />
			<span class="chip">Planificación 8vo año</span>
			<h1>Nuestro staff de tutoras</h1>
			<p>
				Ellas acompañan a los chicos en cada materia. Si tenés una duda, escribinos y te ponemos en
				contacto con la tutora que corresponde.
			</p>
		</div>
	</header>

	<main class="wrap">
		<ul class="staff" id="staff">
			{#each tutoras as t (t.id)}
				<li class="tutora" style="--c:{t.color};--cs:{t.colorSuave}">
					<img src="/archivos/{t.foto}" alt="Foto de {t.nombre}" loading="lazy" />
					<div class="txt">
						<h2>{t.nombre}</h2>
						<span class="rol">{t.rol}</span>
					</div>
				</li>
			{/each}
		</ul>

		{#if whatsapp}
			<section class="contacto">
				<h2>¿Necesitás ayuda?</h2>
				<p>
					Escribinos por WhatsApp contando la materia y el tema, y te contactamos con una tutora.
				</p>
				<a
					class="wa"
					id="wa"
					target="_blank"
					rel="noopener"
					href="https://wa.me/{whatsapp}?text={encodeURIComponent(
						'Hola, quiero contactarme con una tutora.'
					)}"
				>
					<IconoWhatsapp />Escribir por WhatsApp
				</a>
			</section>
		{/if}
	</main>
	<footer>
		<a href={volver}>← Volver al inicio</a> · Planificación 8vo año ·
		<a href="/salir" data-sveltekit-reload>🔒 Cerrar sesión</a>
	</footer>
</div>
