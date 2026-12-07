<script lang="ts">
	import type { PageProps } from './$types';

	let { data }: PageProps = $props();
	const fecha = (d: Date) =>
		d.toLocaleString('es-AR', {
			dateStyle: 'short',
			timeStyle: 'medium',
			timeZone: 'America/Argentina/Buenos_Aires'
		});
	const detalle = (d: string | null) =>
		d
			? Object.entries(JSON.parse(d) as Record<string, string>)
					.filter(([k]) => k !== 'id')
					.map(([k, v]) => `${k}: ${v}`)
					.join(' · ')
			: '';
	const ok = (s: number) => s < 400;
</script>

<h1>Auditoría</h1>
<p class="apagado">
	Lo que se hizo en el panel, lo más nuevo primero (últimas 300 acciones). Nunca se guardan
	contraseñas. Si ves algo que no hiciste vos ni otro admin, cambiá tu contraseña y revisá las
	cuentas con rol de administrador.
</p>

<div class="tarjeta" style="overflow-x:auto">
	<table>
		<thead>
			<tr><th>Fecha</th><th>Quién</th><th>Acción</th><th>Cuenta</th><th>Datos</th><th></th></tr>
		</thead>
		<tbody>
			{#each data.eventos as e (e.id)}
				<tr class:error={!ok(e.resultado)}>
					<td style="white-space:nowrap">{fecha(e.fecha)}</td>
					<td>{e.actorEmail ?? '—'}</td>
					<td>{e.accion}</td>
					<td>
						{#if e.objetivo}<a href="/admin/usuarios/{e.objetivo}">ver</a>{/if}
					</td>
					<td class="apagado">{detalle(e.detalle)}</td>
					<td title="Respuesta {e.resultado}">{ok(e.resultado) ? '✓' : '✗'}</td>
				</tr>
			{:else}
				<tr><td colspan="6">Todavía no hay acciones registradas.</td></tr>
			{/each}
		</tbody>
	</table>
</div>

<style>
	tr.error td {
		color: #a3262e;
	}
</style>
