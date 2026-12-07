<!--
	Portada del sitio (planificaciones/index.html). Los textos institucionales son fijos; los niveles,
	grados y la cantidad de materias salen de D1. El despliegue de Primaria/Secundaria está en /js/portada.js.
-->
<script lang="ts">
	import '#lib/estilos/portada.css';
	import type { Grado, Nivel } from '#lib/server/consultas.ts';
	import TarjetaGrado from './TarjetaGrado.svelte';
	import UsuarioConectado from './UsuarioConectado.svelte';

	let {
		niveles,
		totalMaterias,
		admin = false,
		conectado = null
	}: {
		niveles: (Nivel & { grados: Grado[] })[];
		totalMaterias: number;
		admin?: boolean;
		conectado?: { nombre: string; corto: string; panel?: number | null } | null;
	} = $props();

	const VIDEO = '/archivos/recursos/video/Como_usar_la_plataforma.mp4';
</script>

<svelte:head>
	<script src="/js/portada.js" defer></script>
	<!-- Contador de visitas (GoatCounter, sin cookies). Panel privado: https://educacionhogar.goatcounter.com -->
	<script
		data-goatcounter="https://educacionhogar.goatcounter.com/count"
		async
		src="https://gc.zgo.at/count.js"
	></script>
</svelte:head>

<div class="portada">
	<nav class="menu">
		<div class="wrap">
			<a class="marca" href="#top"><img src="/logo-blanco.svg" alt="" />Educación Libre</a>
			<a class="it" href="#nosotros">Nosotros</a>
			<a class="it" href="#niveles">Niveles</a>
			<a class="it" href="#semana">Cómo trabajamos</a>
			<a class="it" href="#acompanamiento">Acompañamiento</a>
			<a class="it" href="#preguntas">Preguntas</a>
			<!-- con sesión, «Entrar» sobra (lleva a Niveles, que ya está en el menú): va el usuario conectado -->
			{#if conectado}<UsuarioConectado {...conectado} variante="menu" />{:else}<a
					class="it entrar"
					href="#niveles"
				>
					Entrar
				</a>{/if}
		</div>
	</nav>

	<header class="hero" id="top">
		<img class="deco" src="/logo-blanco.svg" alt="" />
		<div class="deco-emo">🏡📚✏️</div>
		<div class="wrap">
			<span class="chip">Planificaciones · Con los anteojos de la Biblia</span>
			<h1><img src="/logo-blanco.svg" alt="" />Educación Libre</h1>
			<p class="bajada">Aprender en casa, semana por semana: padres e hijos que aprenden juntos.</p>
			<p>
				Planificaciones completas para acompañar a tus hijos: lecturas, actividades, videos,
				evaluaciones y bibliografía para descargar, todo ordenado en un solo lugar.
			</p>
			<div class="botones">
				<a class="btn oro" href="#niveles">Elegí el grado →</a>
				<a class="btn claro" href="#semana">¿Cómo trabajamos?</a>
				<a class="btn claro" href="#como-usar">▶ Mirá cómo se usa (3 min)</a>
			</div>
		</div>
	</header>

	<main class="wrap">
		<div class="numeros">
			<div><b>{niveles.length}</b><span>niveles</span></div>
			<div><b>{totalMaterias}</b><span>materias</span></div>
			<div><b>32</b><span>semanas por año</span></div>
			<div><b>100%</b><span>para descargar</span></div>
		</div>

		<section class="bloque" id="nosotros">
			<div class="titulo">
				<span class="eti">Nosotros</span>
				<h2>Una ayuda para la familia que educa</h2>
				<p>
					No buscamos copiar la escuela dentro de la casa, sino aprovechar la cercanía de la familia
					para aprender con libertad, orden y afecto.
				</p>
			</div>
			<div class="grilla g3">
				<div class="tarjeta" style="--c:#2f6fd6">
					<div class="ico">🎯</div>
					<h3>Misión</h3>
					<p>
						Darles a las familias recursos claros y organizados para que puedan educar en casa con
						confianza.
					</p>
				</div>
				<div class="tarjeta" style="--c:#2e9b4e">
					<div class="ico">🌱</div>
					<h3>Visión</h3>
					<p>
						Hogares donde padres e hijos conviven aprendiendo, y donde cada chico descubre y
						desarrolla sus dones.
					</p>
				</div>
				<div class="tarjeta" style="--c:#e0782f">
					<div class="ico">🧭</div>
					<h3>Nuestro modo de trabajo</h3>
					<p>
						Seguimos el diseño curricular oficial y lo miramos desde una cosmovisión bíblica. Vos
						elegís el ritmo; nosotros te damos el mapa.
					</p>
				</div>
			</div>
		</section>

		<section class="bloque" id="niveles">
			<div class="titulo">
				<span class="eti">Plan de estudio</span>
				<h2>Elegí el grado</h2>
				<p>
					Tocá <strong>Primaria</strong> o <strong>Secundaria</strong> para ver los grados y sus materias.
					Cada materia tiene la planificación completa del año y la bibliografía lista para descargar.
				</p>
			</div>
			<div class="grilla g2 etapas">
				{#each niveles as n (n.id)}
					<button
						type="button"
						class="etapa-btn"
						data-panel="panel-{n.id}"
						aria-expanded="false"
						aria-controls="panel-{n.id}"
						style="--c:{n.color};--cs:{n.colorSuave}"
					>
						<span class="ico">{n.icono}</span>
						<span class="txt"><b>{n.nombre}</b><small>{n.resumen}</small></span>
						<span class="flecha">▾</span>
					</button>
				{/each}
			</div>
			{#each niveles as n (n.id)}
				<div class="panel-etapa" id="panel-{n.id}" hidden>
					<h3 class="etapa" style="--c:{n.color}">
						<span>{n.icono}</span>
						{n.nombre} <small>{n.subtituloPanel}</small>
					</h3>
					<div class="grilla g2 grados">
						{#each n.grados as g (g.id)}<TarjetaGrado grado={g} nivel={n.nombre} />{/each}
					</div>
				</div>
			{/each}
		</section>

		<section class="bloque" id="semana">
			<div class="titulo">
				<span class="eti">Cómo trabajamos</span>
				<h2>Así es una semana</h2>
				<p>
					Todas las materias siguen el mismo recorrido, así los chicos saben qué viene y la familia
					sabe qué revisar.
				</p>
			</div>
			<div class="pasos">
				<div class="paso">
					<span class="ico">📖</span>
					<div>
						<b>Para leer</b><span>
							El tema de la semana, con imágenes y las páginas exactas del libro.
						</span>
					</div>
				</div>
				<div class="paso">
					<span class="ico">✏️</span>
					<div>
						<b>Actividades</b><span>
							Consignas para trabajar en la carpeta y fijar lo aprendido.
						</span>
					</div>
				</div>
				<div class="paso">
					<span class="ico">🎬</span>
					<div>
						<b>Videos</b><span>
							Videos elegidos para cada tema, con una alternativa por si uno no anda.
						</span>
					</div>
				</div>
				<div class="paso">
					<span class="ico">🕊️</span>
					<div>
						<b>Mirada bíblica</b><span>
							Un texto breve y una pregunta para conversar en familia.
						</span>
					</div>
				</div>
				<div class="paso">
					<span class="ico">📝</span>
					<div>
						<b>Evaluaciones</b><span>
							Pruebas periódicas y una integradora, con claves de corrección para el adulto.
						</span>
					</div>
				</div>
				<div class="paso">
					<span class="ico">📥</span>
					<div>
						<b>Bibliografía</b><span>Libros y fichas en PDF para descargar o imprimir.</span>
					</div>
				</div>
			</div>
			<div class="tutorial" id="como-usar">
				<h3>🎬 Cómo usar la plataforma</h3>
				<p>
					En 3 minutos: cómo elegir el grado, qué hay en cada materia, cómo descargar los libros y
					cómo se recorre cada semana.
				</p>
				<video controls preload="metadata" poster="/archivos/recursos/video/portada_video.jpg">
					<source src={VIDEO} type="video/mp4" />
					Tu navegador no puede reproducir el video. <a href={VIDEO}>Descargalo acá</a>.
				</video>
				<a class="bajar" href="{VIDEO}?descargar=1" download>📥 Descargar el video (10 MB)</a>
			</div>
		</section>

		<section class="bloque">
			<div class="biblia">
				<h2>Todo, mirado con los anteojos de la Biblia</h2>
				<p>
					Cada materia se recorre con cuatro preguntas que ayudan a los chicos a pensar el mundo
					desde la fe:
				</p>
				<div class="anteojos">
					<div><b>Creación</b><span>¿Qué hizo Dios bueno en este tema?</span></div>
					<div><b>Caída</b><span>¿Qué se rompió por el pecado?</span></div>
					<div><b>Redención</b><span>¿Cómo lo restaura Cristo?</span></div>
					<div><b>Propósito</b><span>¿Para qué me sirve aprenderlo?</span></div>
				</div>
				<p class="cita">
					«Instruye al niño en su camino, y aun cuando fuere viejo no se apartará de él.» —
					Proverbios 22:6 (RVR1960)
				</p>
			</div>
		</section>

		<section class="bloque" id="acompanamiento">
			<div class="titulo">
				<span class="eti">Acompañamiento</span>
				<h2>No estás solo en esto</h2>
				<p>
					Pensamos la plataforma para que la familia tenga a mano todo lo que necesita para
					acompañar.
				</p>
			</div>
			<div class="acomp">
				<div class="oscura">
					<h3>👩‍🏫 Staff de tutoras (8.º grado)</h3>
					<p>
						Cada materia de secundaria tiene una tutora que responde dudas por WhatsApp, directo
						desde la tarjeta de la materia.
					</p>
					<a class="btn oro" href="/secundaria/octavo/tutoras">Conocé al staff →</a>
				</div>
				<ul class="lista">
					<li><b>🎬 Video tutorial.</b> En 4 minutos te mostramos cómo navegar la plataforma.</li>
					<li>
						<b>🔑 Claves de corrección.</b> Al final de cada materia, para el adulto que acompaña.
					</li>
					<li><b>🖨️ Lista para imprimir.</b> Cada semana sale en su propia hoja A4.</li>
					<li><b>📱 Funciona en el celular.</b> El menú de semanas se abre con el botón ☰.</li>
				</ul>
			</div>
		</section>

		<section class="bloque faq" id="preguntas">
			<div class="titulo">
				<span class="eti">Preguntas frecuentes</span>
				<h2>Lo que más nos preguntan</h2>
			</div>
			<details>
				<summary>¿Por dónde empiezo?</summary>
				<p>
					Elegí el grado, después la materia, y arrancá por la bienvenida: ahí está el mapa del año
					y la bibliografía. Desde ahí, seguí el menú semana por semana.
				</p>
			</details>
			<details>
				<summary>¿Cuánto tiempo lleva cada semana?</summary>
				<p>
					Depende de la materia y de cada chico. Cada semana está pensada para trabajarse en pocos
					encuentros, y la familia puede ajustar el ritmo.
				</p>
			</details>
			<details>
				<summary>¿Necesito comprar libros?</summary>
				<p>
					No. La bibliografía de cada materia está en PDF para descargar al principio de cada
					plataforma. Algunos libros se recomiendan como lectura extra, sin PDF.
				</p>
			</details>
			<details>
				<summary>¿Dónde están las respuestas de las actividades y las pruebas?</summary>
				<p>
					Al final de cada materia, en las claves de corrección. Están plegadas detrás de un botón
					para que las use el adulto.
				</p>
			</details>
			<details>
				<summary>¿A quién le pregunto si me trabo?</summary>
				<p>
					En 8.º, a la tutora de la materia, con el botón de WhatsApp de su tarjeta. Para dudas
					sobre el uso de la plataforma, mirá el video tutorial.
				</p>
			</details>
		</section>

		<div class="cierre">
			<div>
				<h2>¿Listos para empezar?</h2>
				<p>Elegí el grado y entrá a la primera semana.</p>
			</div>
			<a class="btn oro" href="#niveles">Elegí el grado →</a>
		</div>
	</main>
	<footer>
		<p style="margin:0 0 6px">Educación Libre · www.educacionhogar.com.ar</p>
		<a href="/cuenta">👤 Mi cuenta</a> ·
		{#if admin}<a href="/admin">⚙️ Administración</a> ·{/if}
		<a href="/salir" data-sveltekit-reload>🔒 Cerrar sesión</a>
	</footer>
</div>
