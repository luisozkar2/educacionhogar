<!-- Inicio de un grado de secundaria (hoy, 8.º): tarjetas de materias con los botones de WhatsApp de sus tutoras. -->
<script lang="ts">
	import '#lib/estilos/grado-octavo.css';
	import '#lib/estilos/seguimiento.css';
	import IconoWhatsapp from '#lib/componentes/IconoWhatsapp.svelte';
	import type { PageProps } from './$types';

	let { data }: PageProps = $props();
	const g = $derived(data.grado);
	const mensaje = (materia: string) =>
		`Hola, necesito ayuda para la materia: ${materia}, me podes ayudar?`;
</script>

<svelte:head><title>Planificación 8vo año · Inicio</title></svelte:head>

<div class="pgrado8">
	<header class="hero">
		<div class="deco">{g.deco}</div>
		<div class="wrap">
			<a class="marca" href="/"><img src="/logo-blanco.svg" alt="" />Educación Libre</a><br />
			<a href="/" style="color:#d6dcf0;text-decoration:none;font-weight:800;font-size:15px">
				← Elegir otro grado
			</a><br />
			<span class="chip" style="margin-top:16px">{g.chip}</span>
			<h1>Planificación 8vo año</h1>
			<h2 class="bajada">Elegí tu materia</h2>
			<p>
				Todas las planificaciones del cuatrimestre en un solo lugar: lecturas, actividades, videos,
				pruebas y bibliografía para descargar, semana por semana.
			</p>
			<a class="ver-video" href="/#como-usar">▶ ¿Primera vez? Mirá cómo se usa (3 min)</a>
		</div>
	</header>

	<main class="wrap">
		<div class="materias" id="materias">
			{#each data.materias as m (m.id)}
				<div class="materia" class:pronto={!m.disponible} style="--c:{m.color};--cs:{m.colorSuave}">
					<div class="ico">{m.icono}</div>
					<h2>{m.nombre}</h2>
					<div class="sub">{m.subtituloTarjeta ?? m.subtitulo}</div>
					<p class="desc">{m.descripcion}</p>
					{#if m.statsTarjeta?.length}
						<div class="stats">
							{#each m.statsTarjeta as st, i (i)}<span><b>{st.n}</b>{st.texto}</span>{/each}
						</div>
					{/if}
					{#if data.avance?.[m.id]}
						{@const av = data.avance[m.id]}
						<p class="avance" title="Semanas marcadas como hechas">
							<span class="barra">
								<span style="width:{(100 * av.hechas) / av.total}%"></span>
							</span>
							✅ {av.hechas} de {av.total} semanas
						</p>
					{/if}
					<div class="acciones">
						{#if m.disponible}
							<a class="ir" href="/secundaria/{g.id}/{m.clave}">Entrar →</a>
							{#each m.tutoras.filter((t) => t.telefono) as t (t.id)}
								<a
									class="wa"
									href="https://wa.me/{t.telefono}?text={encodeURIComponent(
										mensaje(m.nombreMensaje ?? m.nombre)
									)}"
									target="_blank"
									rel="noopener"
									title="Escribirle a {t.nombreCorto} por WhatsApp ({m.nombreMensaje ?? m.nombre})"
								>
									<IconoWhatsapp />{t.nombreCorto}
								</a>
							{/each}
						{:else}
							<span class="ir">Próximamente</span>
						{/if}
					</div>
				</div>
			{/each}
		</div>

		<div class="biblia">
			<p>
				<strong>Para las familias:</strong> cada materia tiene un menú a la izquierda con todas las semanas
				(en el celular se abre con el botón ☰). Al principio de cada plataforma está la bibliografía
				para descargar, y al final, las claves de corrección para el adulto que acompaña.
			</p>
		</div>

		<a class="staff-link" href="/secundaria/{g.id}/tutoras">
			<span class="ico">👩‍🏫</span>
			<span class="t">
				<b>Conocé a nuestro staff de tutoras</b>Las profes que acompañan a los chicos en cada
				materia
			</span>
			<span class="flecha">→</span>
		</a>
	</main>
	<footer>
		<a href="/">← Elegir otro grado</a> · Planificaciones 8.º · Ciencias Sociales con los anteojos
		de la Biblia ·
		<a href="/salir" data-sveltekit-reload>🔒 Cerrar sesión</a>
	</footer>
</div>
