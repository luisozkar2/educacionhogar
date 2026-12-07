<script lang="ts">
	import type { PageProps } from './$types';

	let { data }: PageProps = $props();
</script>

<h1>Catálogo</h1>
<p class="apagado">
	Solo lectura: el contenido se carga con los importadores (<code>npm run importar:primaria</code>,
	<code>importar:octavo</code>, <code>importar:portada</code>). La edición desde formularios es el
	paso siguiente (ver MIGRACION.md).
</p>

{#each data.grados as g (g.id)}
	<h2>
		<a href="/{g.nivelId}/{g.id}">{g.nombre}</a>
		<small class="apagado">· {g.nivelId} · {g.descargasDelGrado} descargas del grado</small>
	</h2>
	<table>
		<thead>
			<tr>
				<th>Materia</th><th>Unidades</th><th>Semanas</th><th>Evaluaciones</th><th>Videos</th><th>
					Descargas
				</th>
			</tr>
		</thead>
		<tbody>
			{#each g.materias as m (m.id)}
				<tr class:baja={!m.disponible}>
					<td>
						<a href="/{g.nivelId}/{m.id}">{m.nombre}</a>{#if !m.disponible}
							(próximamente){/if}
					</td>
					<td>{m.unidades}</td>
					<td>{m.semanas}</td>
					<td>{m.evaluaciones}</td>
					<td>{m.videos}</td>
					<td>{m.descargas}</td>
				</tr>
			{/each}
		</tbody>
	</table>
{/each}
