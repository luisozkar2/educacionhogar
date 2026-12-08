/*
 * Comportamiento de las páginas de materia (el mismo de la plantilla original de historia.html),
 * para páginas renderizadas solo en el servidor. Diferencias con el original:
 * - la clase «menu» va en el contenedor .plataforma (no en <body>), porque los estilos están encapsulados;
 * - las miniaturas de video se cargan recién cuando entran en pantalla (data-yt);
 * - el recuadro de foto que no carga se resuelve acá (el HTML sanitizado no lleva onerror).
 */
(function () {
	var raiz = document.querySelector('.plataforma');
	if (!raiz) return;

	// cada semana tiene su página: los enlaces viejos a la página única (materia#s3, materia#p1, materia#teoria-s2)
	// van a la página de la semana donde quedó esa ancla (la tarjeta del índice las lista en data-anclas)
	var ancla = decodeURIComponent(location.hash.slice(1));
	if (ancla && !document.getElementById(ancla)) {
		var tarjetas = document.querySelectorAll('ul.semanas-indice li[data-anclas]');
		for (var t = 0; t < tarjetas.length; t++) {
			if (tarjetas[t].getAttribute('data-anclas').split(' ').indexOf(ancla) < 0) continue;
			var ir = tarjetas[t].querySelector('a');
			location.replace(ir.href + (/^s\d+$/.test(ancla) ? '' : '#' + ancla));
			return;
		}
	}

	// menú en el celular
	var burger = document.getElementById('burger');
	if (burger) burger.addEventListener('click', function () { raiz.classList.toggle('menu'); });
	document.querySelectorAll('#side a').forEach(function (a) {
		a.addEventListener('click', function () { raiz.classList.remove('menu'); });
	});

	// heredar el color de la unidad en las tarjetas (también las que vienen dentro del HTML del contenido)
	document.querySelectorAll('section.level1').forEach(function (u) {
		var c = u.getAttribute('data-color');
		if (c) u.querySelectorAll('section.level2').forEach(function (s) {
			s.style.setProperty('--c', 'var(--' + c + ')');
			s.style.setProperty('--cs', 'var(--' + c + 's)');
		});
	});

	// claves plegables
	var cl = document.querySelector('section.claves');
	if (cl) {
		cl.classList.add('cerrado');
		var b = document.createElement('button');
		b.className = 'toggle-claves';
		b.textContent = '👩‍🏫 Mostrar claves (adulto que acompaña)';
		var h2 = cl.querySelector('h2');
		if (h2) h2.after(b); else cl.prepend(b);
		b.onclick = function () {
			cl.classList.toggle('cerrado');
			b.textContent = cl.classList.contains('cerrado') ? '👩‍🏫 Mostrar claves (adulto que acompaña)' : 'Ocultar claves';
		};
	}

	// progreso y menú activo
	var bar = document.querySelector('#progress div');
	var links = [].slice.call(document.querySelectorAll('#side a[href^="#"]'));
	var secs = links.map(function (a) { return document.getElementById(decodeURIComponent(a.getAttribute('href').slice(1))); }).filter(Boolean);
	function onScroll() {
		var h = document.documentElement;
		if (bar) bar.style.width = (h.scrollTop / (h.scrollHeight - h.clientHeight)) * 100 + '%';
		var cur = secs[0];
		for (var i = 0; i < secs.length; i++) if (secs[i].getBoundingClientRect().top < 120) cur = secs[i];
		links.forEach(function (a) { a.classList.toggle('on', !!cur && a.getAttribute('href') === '#' + cur.id); });
	}
	addEventListener('scroll', onScroll, { passive: true });
	onScroll();

	// descargar toda la bibliografía (de a un archivo, con pausa para que el navegador no las bloquee)
	var bd = document.getElementById('btn-descargas');
	if (bd) {
		var txt = bd.textContent;
		bd.onclick = async function () {
			var as = [].slice.call(document.querySelectorAll('ul.descargas a[download]'));
			bd.disabled = true;
			for (var i = 0; i < as.length; i++) {
				bd.textContent = 'Descargando ' + (i + 1) + ' de ' + as.length + '…';
				as[i].click();
				await new Promise(function (r) { setTimeout(r, 900); });
			}
			bd.textContent = '✅ Listo: revisá tu carpeta de Descargas';
			setTimeout(function () { bd.textContent = txt; bd.disabled = false; }, 5000);
		};
	}

	// miniaturas de video con carga diferida
	var miniaturas = [].slice.call(document.querySelectorAll('.vthumb[data-yt]'));
	function poner(el) { el.style.backgroundImage = 'url(https://img.youtube.com/vi/' + el.getAttribute('data-yt') + '/mqdefault.jpg)'; }
	if ('IntersectionObserver' in window) {
		var io = new IntersectionObserver(function (es) {
			es.forEach(function (e) { if (e.isIntersecting) { poner(e.target); io.unobserve(e.target); } });
		}, { rootMargin: '400px 0px' });
		miniaturas.forEach(function (el) { io.observe(el); });
	} else miniaturas.forEach(poner);
	// al imprimir se ven todas
	addEventListener('beforeprint', function () { miniaturas.forEach(poner); });

	// fotos de Wikimedia Commons que no cargan: queda el epígrafe y el enlace a Google Imágenes
	document.querySelectorAll('.foto-marco img').forEach(function (img) {
		function falla() { img.parentNode.classList.add('sin-foto'); img.remove(); }
		if (img.complete && img.naturalWidth === 0) falla(); else img.addEventListener('error', falla);
	});
})();
