<!-- Página de un grado de primaria: tarjetas de las materias (como pagina_grado() de generar.py). -->
<script lang="ts">
	import '#lib/estilos/grado-primaria.css';
	import '#lib/estilos/seguimiento.css';
	import type { PageProps } from './$types';

	let { data }: PageProps = $props();
	const g = $derived(data.grado);
</script>

<svelte:head><title>{g.nombre} · Planificación anual</title></svelte:head>

<div class="pgrado">
	<header class="hero">
		<div class="deco">{g.deco}</div>
		<div class="wrap">
			<a class="marca" href="/"><img src="/logo-blanco.svg" alt="" />Educación Libre</a><br />
			<a class="volver" href="/">← Elegir otro grado</a><br />
			<span class="chip">{g.chip}</span>
			<h1>{g.nombre}</h1>
			<p>
				Elegí la materia. Cada una tiene 32 semanas con lecturas, actividades, videos, evaluaciones
				y la mirada bíblica.
			</p>
			{#if g.fuentes}<p class="fuentes">📚 {g.fuentes}</p>{/if}
		</div>
	</header>
	<main class="wrap">
		<div class="materias">
			{#each data.materias as m (m.id)}
				{#if m.disponible}
					<a
						class="materia"
						href="/primaria/{g.id}/{m.clave}"
						style="--c:{m.color};--cs:{m.colorSuave}"
					>
						<div class="ico">{m.icono}</div>
						<h2>{m.nombre}</h2>
						<p class="desc">{m.descripcion}</p>
						{#if data.avance?.[m.id]}
							{@const av = data.avance[m.id]}
							<p class="avance" title="Semanas marcadas como hechas">
								<span class="barra">
									<span style="width:{(100 * av.hechas) / av.total}%"></span>
								</span>
								✅ {av.hechas} de {av.total} semanas
							</p>
						{/if}
						<span class="ir">¡Entrar! →</span>
					</a>
				{:else}
					<div class="materia pronto" style="--c:{m.color};--cs:{m.colorSuave}">
						<div class="ico">{m.icono}</div>
						<h2>{m.nombre}</h2>
						<p class="desc">{m.descripcion}</p>
						<span class="ir">Próximamente</span>
					</div>
				{/if}
			{/each}
		</div>
		<div class="nota">
			🕊️ <strong>Para las familias:</strong> cada materia tiene un menú con todas las semanas (en el celular
			se abre con el botón ☰). Al principio están la rutina sugerida y los libros para descargar; al
			final, las claves de corrección de las evaluaciones.
		</div>
	</main>
	<footer>
		<a href="/">← Elegir otro grado</a> ·
		<a href="/salir" data-sveltekit-reload>🔒 Cerrar sesión</a>
	</footer>
</div>
