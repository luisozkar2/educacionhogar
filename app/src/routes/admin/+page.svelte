<script lang="ts">
	import { EN_LINEA_MS } from '#lib/actividad.ts';
	import { enlaceWhatsApp, formatoCelular } from '#lib/personas.ts';
	import { haceCuanto } from '#lib/tiempo.ts';
	import type { PageProps } from './$types';

	let { data }: PageProps = $props();
	const ROLES = ['admin', 'docente', 'familia', 'alumno'];
</script>

<h1>Usuarios</h1>

<form class="fila" method="GET">
	<div>
		<label for="q">Buscar</label>
		<input
			id="q"
			name="q"
			value={data.filtro.texto}
			placeholder="nombre, apellido, email o celular"
		/>
	</div>
	<div>
		<label for="rol">Rol</label>
		<select id="rol" name="rol">
			<option value="">Todos</option>
			{#each ROLES as r (r)}<option value={r} selected={data.filtro.rol === r}>{r}</option>{/each}
		</select>
	</div>
	<div>
		<label for="estado">Estado</label>
		<select id="estado" name="estado">
			<option value="activos" selected={data.filtro.estado === 'activos'}>Activos</option>
			<option value="pendientes" selected={data.filtro.estado === 'pendientes'}>Pendientes</option>
			<option value="baja" selected={data.filtro.estado === 'baja'}>Deshabilitados</option>
			<option value="todos" selected={data.filtro.estado === 'todos'}>Todos</option>
		</select>
	</div>
	<button type="submit">Filtrar</button>
	<a class="boton" href="/admin/usuarios/nuevo">+ Nueva cuenta</a>
</form>

<p class="apagado">
	{data.usuarios.length}
	{data.usuarios.length === 1 ? 'cuenta' : 'cuentas'}{data.usuarios.length === 500
		? ' (se muestran las primeras 500)'
		: ''}
</p>

<table>
	<thead>
		<tr>
			<th>Apellido</th><th>Nombre</th><th>Email</th><th>Celular</th><th>Rol</th><th>
				Vínculos
			</th><th>Última vez</th><th></th>
		</tr>
	</thead>
	<tbody>
		{#each data.usuarios as u (u.id)}
			<tr class:baja={u.banned}>
				<td>{u.apellido ?? ''}</td>
				<td>{u.name}</td>
				<td>{u.email}</td>
				<td>
					{#if u.celular}<a href={enlaceWhatsApp(u.celular)} target="_blank" rel="noopener">
							{formatoCelular(u.celular)}
						</a>{/if}
				</td>
				<td>
					<span class="etiqueta">{u.role}</span>{#if u.banned}
						<span class="etiqueta baja">deshabilitada</span>{/if}{#if u.estado === 'pendiente'}
						<span class="etiqueta pendiente">pendiente</span>{/if}
				</td>
				<td>{u.vinculos.join(' · ')}</td>
				<td class="ultima">
					{#if u.ultimaActividad && u.ultimaActividad.getTime() > data.ahora - EN_LINEA_MS}🟢 en
						línea
					{:else if u.ultimaActividad}{haceCuanto(u.ultimaActividad, data.ahora)}
					{:else}<span class="apagado">—</span>{/if}
				</td>
				<td><a href="/admin/usuarios/{u.id}">Editar</a></td>
			</tr>
		{:else}
			<tr><td colspan="8">No hay cuentas con ese filtro.</td></tr>
		{/each}
	</tbody>
</table>
