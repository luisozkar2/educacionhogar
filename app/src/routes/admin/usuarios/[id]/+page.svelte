<script lang="ts">
	import type { PageProps } from './$types';

	let { data, form }: PageProps = $props();
	const u = $derived(data.usuario);
	const nombreGrado = (id: string) => data.catalogo.find((g) => g.id === id)?.nombre ?? id;
</script>

<p><a href="/admin">← Usuarios</a></p>
<h1>
	{u.name} <span class="etiqueta">{u.role}</span>{#if u.banned}
		<span class="etiqueta baja">baja</span>{/if}
</h1>
<p class="apagado">
	{u.email}{#if data.sinEmail}
		(email interno: esta cuenta no recibe mails){/if} · creada el {u.createdAt.toLocaleDateString(
		'es-AR'
	)}
	{#if u.banned && u.banReason}
		· motivo de la baja: {u.banReason}{/if}
</p>

{#if form && 'clave' in form && form.clave}
	<div class="aviso">
		Contraseña nueva: <span class="clave">{form.clave}</span><br />
		<small>
			Anotala ahora: no se vuelve a mostrar. Se cerraron las sesiones abiertas de la cuenta.
		</small>
	</div>
{/if}
{#if form && 'ok' in form && form.ok}<div class="aviso">{form.ok}</div>{/if}
{#if form && 'error' in form && form.error}<div class="aviso error">{form.error}</div>{/if}

<div class="tarjeta">
	<h2 style="margin-top:0">Datos</h2>
	<form class="fila" method="POST" action="?/nombre">
		<div>
			<label for="nombre">Nombre</label><input id="nombre" name="nombre" value={u.name} size="40" />
		</div>
		<button type="submit">Guardar</button>
	</form>
	<form class="fila" method="POST" action="?/rol">
		<div>
			<label for="rol">Rol</label>
			<select id="rol" name="rol">
				{#each ['admin', 'docente', 'familia', 'alumno'] as r (r)}
					<option value={r} selected={u.role === r}>{r}</option>
				{/each}
			</select>
		</div>
		<button type="submit">Cambiar el rol</button>
	</form>
</div>

{#if u.role === 'alumno'}
	<div class="tarjeta">
		<h2 style="margin-top:0">Grado por ciclo lectivo</h2>
		<p class="apagado">Para el acceso cuenta el ciclo más reciente.</p>
		{#if data.gradosAlumno.length}
			<table>
				<thead><tr><th>Ciclo</th><th>Grado</th><th></th></tr></thead>
				<tbody>
					{#each data.gradosAlumno as g (g.cicloLectivo)}
						<tr>
							<td>{g.cicloLectivo}</td>
							<td>{nombreGrado(g.gradoId)}</td>
							<td>
								<form method="POST" action="?/quitarGrado">
									<input type="hidden" name="ciclo" value={g.cicloLectivo} />
									<button class="secundario" type="submit">Quitar</button>
								</form>
							</td>
						</tr>
					{/each}
				</tbody>
			</table>
		{:else}
			<p class="aviso error">No tiene grado: no puede ver ninguna planificación.</p>
		{/if}
		<form class="fila" method="POST" action="?/grado" style="margin-top:12px">
			<div>
				<label for="grado">Grado</label>
				<select id="grado" name="grado">
					{#each data.catalogo as g (g.id)}<option value={g.id}>{g.nombre}</option>{/each}
				</select>
			</div>
			<div>
				<label for="ciclo">Ciclo</label><input
					id="ciclo"
					name="ciclo"
					type="number"
					value={data.anio}
				/>
			</div>
			<button type="submit">Guardar grado</button>
		</form>
		{#if data.padres.length}
			<p>
				Familia: {#each data.padres as p, i (p.id)}{i ? ', ' : ''}<a href="/admin/usuarios/{p.id}">
						{p.name}
					</a>{/each}
			</p>
		{/if}
	</div>
{/if}

{#if u.role === 'familia'}
	<div class="tarjeta">
		<h2 style="margin-top:0">Hijos</h2>
		{#each data.hijos as h (h.id)}
			<form class="fila" method="POST" action="?/quitarHijo">
				<input type="hidden" name="alumno" value={h.id} />
				<span>
					<a href="/admin/usuarios/{h.id}">{h.name}</a> <span class="apagado">{h.email}</span>
				</span>
				<button class="secundario" type="submit">Desvincular</button>
			</form>
		{:else}
			<p class="aviso error">No tiene hijos vinculados: no puede ver ninguna planificación.</p>
		{/each}
		<form class="fila" method="POST" action="?/hijo">
			<div>
				<label for="hijo">Email de la cuenta del alumno</label>
				<input id="hijo" name="email" type="email" size="40" />
			</div>
			<button type="submit">Vincular</button>
			<a href="/admin/usuarios/nuevo">o crear la cuenta del alumno</a>
		</form>
	</div>
{/if}

{#if u.role === 'docente'}
	<form class="tarjeta" method="POST" action="?/materias">
		<h2 style="margin-top:0">Materias</h2>
		{#each data.catalogo as g (g.id)}
			<p style="margin:6px 0">
				<strong>{g.nombre}:</strong>
				{#each g.materias as m (m.id)}
					<label style="display:inline;font-weight:400;margin-right:12px">
						<input
							type="checkbox"
							name="materias"
							value={m.id}
							checked={data.materias.includes(m.id)}
						/>
						{m.nombre}
					</label>
				{/each}
			</p>
		{/each}
		<button type="submit">Guardar materias</button>
	</form>
{/if}

<div class="tarjeta">
	<h2 style="margin-top:0">Contraseña</h2>
	<form class="fila" method="POST" action="?/claveNueva">
		<button type="submit">Generar una contraseña nueva</button>
		<span class="apagado">Se muestra una vez para entregarla; cierra las sesiones abiertas.</span>
	</form>
	{#if !data.sinEmail}
		<form class="fila" method="POST" action="?/claveMail">
			<button class="secundario" type="submit">Mandarle un enlace por mail</button>
			<span class="apagado">Para que elija una contraseña nueva (vale una hora).</span>
		</form>
	{/if}
</div>

<div class="tarjeta">
	<h2 style="margin-top:0">Baja</h2>
	{#if u.banned}
		<form class="fila" method="POST" action="?/alta">
			<button type="submit">Dar de alta otra vez</button>
		</form>
	{:else}
		<form class="fila" method="POST" action="?/baja">
			<div>
				<label for="motivo">Motivo (opcional)</label><input id="motivo" name="motivo" size="40" />
			</div>
			<button class="peligro" type="submit">Dar de baja</button>
			<span class="apagado">No puede ingresar y se cierran sus sesiones. Se puede deshacer.</span>
		</form>
	{/if}
</div>
