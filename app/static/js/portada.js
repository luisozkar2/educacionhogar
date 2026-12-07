/* Portada: Primaria y Secundaria se despliegan al tocarlas (también con #primaria o #secundaria en la URL). */
(function () {
	var btns = document.querySelectorAll('.etapa-btn');
	function abrir(id, scroll) {
		btns.forEach(function (b) {
			var p = document.getElementById(b.dataset.panel),
				on = b.dataset.panel === id && p.hidden;
			p.hidden = !on;
			b.setAttribute('aria-expanded', on);
			if (on && scroll) p.scrollIntoView({ behavior: 'smooth', block: 'start' });
		});
	}
	btns.forEach(function (b) {
		b.addEventListener('click', function () {
			abrir(b.dataset.panel, true);
		});
	});
	var h = location.hash.replace('#', '');
	if (h === 'primaria' || h === 'secundaria') abrir('panel-' + h, true);
})();
