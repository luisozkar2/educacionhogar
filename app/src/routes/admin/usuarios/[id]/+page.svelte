<script lang="ts">
	import { EN_LINEA_MS } from '#lib/actividad.ts';
	import { enlaceWhatsApp, formatoCelular, nombreCompleto } from '#lib/personas.ts';
	import { fechaHora, haceCuanto } from '#lib/tiempo.ts';
	import type { PageProps } from './$types';

	let { data, form }: PageProps = $props();
	const u = $derived(data.usuario);
	const nombreGrado = (id: string) => data.catalogo.find((g) => g.id === id)?.nombre ?? id;
</script>

<p><a href="/admin">← Usuarios</a></p>
<h1>
	{nombreCompleto(u)} <span class="etiqueta">{u.role}</span>{#if u.twoFactorEnabled}<span
			class="etiqueta"
			title="Verificación en dos pasos activada"
		>
			🔐
		</span>{/if}{#if u.banned}
		<span class="etiqueta baja">deshabilitada</span>{/if}{#if u.estado === 'pendiente'}
		<span class="etiqueta pendiente">pendiente</span>{/if}
</h1>
<p class="apagado">
	{u.email}{#if data.sinEmail}
		(email interno: esta cuenta no recibe mails){/if}
	{#if u.celular}
		· <a href={enlaceWhatsApp(u.celular)} target="_blank" rel="noopener">
			📱 {formatoCelular(u.celular)}
		</a>
	{/if}
	· creada el {u.createdAt.toLocaleDateString('es-AR')}
	{#if u.banned && u.banReason}
		· motivo: {u.banReason}{/if}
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
{#if u.estado === 'pendiente'}
	<div class="tarjeta pendiente">
		<h2 style="margin-top:0">Solicitud pendiente</h2>
		<p>Esta persona pidió una cuenta y todavía no puede ingresar.</p>
		{#if u.mensajeRegistro}<blockquote class="mensaje">{u.mensajeRegistro}</blockquote>{/if}
		<div class="acciones">
			<form class="fila" method="POST" action="?/aprobar">
				<div>
					<label for="rol-aprobar">Rol</label>
					<select id="rol-aprobar" name="rol">
						<option value="familia">Familia</option>
						<option value="alumno">Alumno</option>
						<option value="docente">Docente</option>
						<option value="admin">Administrador</option>
					</select>
				</div>
				<button type="submit">✅ Aprobar</button>
			</form>
			<form class="fila" method="POST" action="?/rechazar">
				<button class="peligro" type="submit">Rechazar y borrar</button>
			</form>
		</div>
	</div>
{:else if u.mensajeRegistro}
	<p class="apagado">Mensaje al pedir la cuenta: «{u.mensajeRegistro}»</p>
{/if}
{#if form && 'error' in form && form.error}<div class="aviso error">{form.error}</div>{/if}

<div class="tarjeta">
	<h2 style="margin-top:0">Datos</h2>
	<form class="fila" method="POST" action="?/datos">
		<div>
			<label for="nombre">Nombre</label>
			<input id="nombre" name="nombre" value={u.name} required size="18" />
		</div>
		<div>
			<label for="apellido">Apellido</label>
			<input id="apellido" name="apellido" value={u.apellido ?? ''} size="18" />
		</div>
		<div>
			<label for="celular">Celular</label>
			<input
				id="celular"
				name="celular"
				type="tel"
				value={formatoCelular(u.celular)}
				placeholder="11 5864-1170"
				size="16"
			/>
		</div>
		<div>
			<label for="email">Email</label>
			<input id="email" name="email" type="email" value={u.email} required size="30" />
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
		<p class="apagado">
			Es un dato de la cuenta: lo que puede ver depende de las materias marcadas.
		</p>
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
			<p class="apagado">No tiene grado cargado.</p>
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
						{nombreCompleto(p)}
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
					<a href="/admin/usuarios/{h.id}">{nombreCompleto(h)}</a>
					<span class="apagado">{h.email}</span>
				</span>
				<button class="secundario" type="submit">Desvincular</button>
			</form>
		{:else}
			<p class="apagado">No tiene hijos vinculados.</p>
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

{#if u.role === 'docente' || u.role === 'familia' || u.role === 'alumno'}
	<form class="tarjeta" method="POST" action="?/materias">
		<h2 style="margin-top:0">Materias que puede ver</h2>
		{#if data.materias.length === 0}
			<p class="aviso error">
				No tiene ninguna materia marcada: no puede ver ninguna planificación.
			</p>
		{:else}
			<p class="apagado">
				Al aprobar o habilitar la cuenta se marcan todas. Destildá las que no correspondan y guardá.
			</p>
		{/if}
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
		<div class="fila">
			<button type="submit">Guardar materias</button>
			<button class="secundario" type="submit" formaction="?/todasMaterias">Marcar todas</button>
		</div>
	</form>
{/if}

<div class="tarjeta">
	<h2 style="margin-top:0">Contraseña</h2>
	<form class="fila" method="POST" action="?/claveNueva">
		<button type="submit">Generar una contraseña nueva</button>
		<span class="apagado">Se muestra una vez para entregarla; cierra las sesiones abiertas.</span>
	</form>
	{#if !data.sinEmail && data.mails}
		<form class="fila" method="POST" action="?/claveMail">
			<button class="secundario" type="submit">Mandarle un enlace por mail</button>
			<span class="apagado">Para que elija una contraseña nueva (vale una hora).</span>
		</form>
	{/if}
</div>

<div class="tarjeta">
	<h2 style="margin-top:0">Actividad y sesiones</h2>
	<p style="margin:0 0 8px">
		{#if data.actividad && data.actividad.en.getTime() > data.ahora - EN_LINEA_MS}
			🟢 <b>En línea</b> · {data.actividad.pagina}
		{:else if data.actividad}
			Última vez: <b>{haceCuanto(data.actividad.en, data.ahora)}</b> ({fechaHora(
				data.actividad.en
			)}) ·
			{data.actividad.pagina}
		{:else}
			<span class="apagado">Todavía no tiene actividad registrada.</span>
		{/if}
	</p>
	{#if data.sesiones.length}
		<table>
			<thead><tr><th>Dispositivo</th><th>Ingresó</th><th>Vence</th><th>IP</th></tr></thead>
			<tbody>
				{#each data.sesiones as s, i (i)}
					<tr>
						<td>{s.dispositivo}</td>
						<td>{fechaHora(s.creada)}</td>
						<td>{fechaHora(s.vence)}</td>
						<td>{s.ip ?? ''}</td>
					</tr>
				{/each}
			</tbody>
		</table>
		{#if u.id !== data.yo}
			<form class="fila" method="POST" action="?/cerrarSesiones" style="margin-top:10px">
				<button class="peligro" type="submit">Cerrar todas sus sesiones</button>
				<span class="apagado">
					Por ejemplo, si entró en una compu ajena. Tiene que volver a ingresar.
				</span>
			</form>
		{/if}
	{:else}
		<p class="apagado" style="margin:0">No tiene sesiones abiertas.</p>
	{/if}
</div>

<div class="tarjeta">
	<h2 style="margin-top:0">Verificación en dos pasos</h2>
	{#if u.twoFactorEnabled}
		<form class="fila" method="POST" action="?/dosPasos">
			<span>✅ Activada.</span>
			{#if u.id !== data.yo}
				<button class="peligro" type="submit">Quitarla</button>
				<span class="apagado">
					Solo si perdió el celular y los códigos de respaldo. Cierra sus sesiones.
				</span>
			{/if}
		</form>
	{:else}
		<p style="margin:0">
			No activada.{#if u.role === 'admin'}
				<b>Como es admin, no puede usar el panel hasta activarla en «Mi cuenta».</b>{/if}
		</p>
	{/if}
</div>

<div class="tarjeta">
	<h2 style="margin-top:0">Habilitación</h2>
	{#if u.banned}
		<form class="fila" method="POST" action="?/alta">
			<button type="submit">Habilitar</button>
			<span class="apagado">La cuenta está deshabilitada: no puede ingresar.</span>
		</form>
	{:else}
		<form class="fila" method="POST" action="?/baja">
			<div>
				<label for="motivo">Motivo (opcional)</label><input id="motivo" name="motivo" size="40" />
			</div>
			<button class="peligro" type="submit">Deshabilitar</button>
			<span class="apagado">No puede ingresar y se cierran sus sesiones. Se puede deshacer.</span>
		</form>
	{/if}
</div>

<style>
	.pendiente {
		border-left: 6px solid #f2b632;
	}
	.mensaje {
		margin: 0 0 10px;
		padding: 8px 12px;
		border-left: 4px solid #f2b632;
		background: #fffaf0;
		white-space: pre-wrap;
	}
	.acciones {
		display: flex;
		flex-wrap: wrap;
		align-items: end;
		gap: 16px;
	}
	.acciones :global(form.fila) {
		margin: 0;
	}
</style>
