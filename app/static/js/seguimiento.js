// Seguimiento de semanas hechas: marca o desmarca sin recargar la página.
// Sin este archivo el formulario igual funciona (graba y vuelve a la misma semana).
(function () {
	'use strict';

	function pintar(form, hecha) {
		var semana = form.getAttribute('data-semana');
		var seccion = document.querySelector('.pagina-semana section.level2');
		var boton = form.querySelector('button');
		form.querySelector('input[name="hecha"]').value = hecha ? '0' : '1';
		boton.setAttribute('aria-pressed', hecha ? 'true' : 'false');
		boton.querySelector('.caja').textContent = hecha ? '✅' : '⬜';
		boton.querySelector('.texto').textContent = hecha
			? '¡Semana hecha!'
			: 'Marcar la semana como hecha';
		if (seccion) seccion.classList.toggle('hecha', hecha);
		var link = document.querySelector('#side a.nav-s[data-semana="' + semana + '"]');
		if (link) link.classList.toggle('hecha', hecha);
		var cuenta = document.querySelector('#side .avance b');
		if (cuenta) cuenta.textContent = String(document.querySelectorAll('#side a.nav-s.hecha').length);
	}

	document.addEventListener('submit', function (ev) {
		var form = ev.target;
		if (!(form instanceof HTMLFormElement) || !form.classList.contains('semana-hecha')) return;
		ev.preventDefault();
		var boton = form.querySelector('button');
		var hecha = form.querySelector('input[name="hecha"]').value === '1';
		boton.disabled = true;
		fetch(form.action, {
			method: 'POST',
			body: new FormData(form),
			headers: { accept: 'application/json' },
			credentials: 'same-origin'
		})
			.then(function (r) {
				return r.ok ? r.json() : { type: 'error' };
			})
			.then(function (res) {
				// La acción responde con una redirección a la semana cuando grabó bien.
				if (res.type === 'redirect' || res.type === 'success') pintar(form, hecha);
				else alert('No se pudo guardar. Probá de nuevo en un rato.');
			})
			.catch(function () {
				alert('No se pudo guardar. Revisá la conexión y probá de nuevo.');
			})
			.then(function () {
				boton.disabled = false;
			});
	});
})();
