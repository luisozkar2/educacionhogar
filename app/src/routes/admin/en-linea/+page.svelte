<!-- Quién está usando el sitio: actividad de los últimos minutos y de las últimas 24 horas. -->
<script lang="ts">
	import { nombreCompleto } from '#lib/personas.ts';
	import { haceCuanto } from '#lib/tiempo.ts';
	import type { PageProps } from './$types';

	let { data }: PageProps = $props();
	const ahora = $derived(data.cuentas.filter((c) => c.enLinea));
	const antes = $derived(data.cuentas.filter((c) => !c.enLinea));
</script>

<h1>En línea</h1>
<p class="apagado">
	Cuentas que abrieron alguna página en los últimos {data.minutos} minutos y, más abajo, en las últimas
	24 horas. Se actualiza cada vez que recargás esta página (la actividad se anota como mucho cada 2 minutos
	por cuenta). Solo se guarda la última página de cada cuenta, no un historial.
</p>
<p><a class="boton" href="/admin/en-linea">↻ Actualizar</a></p>

{#snippet tabla(lista: typeof data.cuentas, vacio: string)}
	<table>
		<thead>
			<tr><th></th><th>Nombre</th><th>Rol</th><th>Dónde está</th><th>Última actividad</th></tr>
		</thead>
		<tbody>
			{#each lista as c (c.id)}
				<tr>
					<td>{c.enLinea ? '🟢' : '⚪'}</td>
					<td>
						<a href="/admin/usuarios/{c.id}">{nombreCompleto(c)}</a><br /><small class="apagado">
							{c.email}
						</small>
					</td>
					<td><span class="etiqueta">{c.role}</span></td>
					<td>{c.pagina}</td>
					<td>{haceCuanto(c.en, data.ahora)}</td>
				</tr>
			{:else}
				<tr><td colspan="5">{vacio}</td></tr>
			{/each}
		</tbody>
	</table>
{/snippet}

<h2>🟢 Ahora ({ahora.length})</h2>
{@render tabla(ahora, 'No hay nadie conectado en este momento.')}

<h2>Últimas 24 horas ({antes.length})</h2>
{@render tabla(antes, 'Nadie más entró en las últimas 24 horas.')}
