<!--
	Video de YouTube: miniatura y título que abren el video en otra pestaña (como en el sitio original).
	Carga diferida: la miniatura se pone recién cuando el video entra en pantalla (static/js/plataforma.js lee data-yt).
-->
<script lang="ts">
	let {
		youtubeId,
		url,
		titulo,
		canal
	}: { youtubeId: string | null; url: string; titulo: string; canal: string | null } = $props();
</script>

<p>
	<a class="video" href={url} target="_blank" rel="noopener">
		<span class="vthumb" data-yt={youtubeId}><b>▶</b></span><span class="vtxt" data-url={url}>
			<small>{canal}</small>{titulo}
		</span>
	</a>
</p>
