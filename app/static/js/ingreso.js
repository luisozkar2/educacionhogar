/* Ingreso: botón para mostrar u ocultar la contraseña (como login.html). */
(function () {
	document.querySelectorAll('.ver').forEach(function (b) {
		var clave = document.getElementById(b.dataset.para);
		b.addEventListener('click', function () {
			var oculta = clave.type === 'password';
			clave.type = oculta ? 'text' : 'password';
			b.setAttribute('aria-label', oculta ? 'Ocultar la contraseña' : 'Mostrar la contraseña');
		});
	});
	// evita el doble envío
	document.querySelectorAll('form').forEach(function (f) {
		f.addEventListener('submit', function () {
			var btn = f.querySelector('button[type=submit]');
			if (btn) setTimeout(function () { btn.disabled = true; });
		});
	});
})();
