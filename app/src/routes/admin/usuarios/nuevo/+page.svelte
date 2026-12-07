<script lang="ts">
	import type { PageProps } from './$types';

	let { data, form }: PageProps = $props();
	const val = (k: string) => (form && 'valores' in form ? (form.valores?.[k] ?? '') : '');
</script>

<h1>Nueva cuenta</h1>

{#if form && 'creado' in form && form.creado}
	<div class="aviso">
		Listo: creaste la cuenta de <strong>{form.creado.nombre}</strong> ({form.creado.rol}).<br />
		Email: <strong>{form.creado.email}</strong> · Contraseña:
		<span class="clave">{form.creado.clave}</span><br />
		<small>
			Anotala ahora: no se vuelve a mostrar. La persona la puede cambiar desde «Mi cuenta».
		</small><br />
		<a href="/admin/usuarios/{form.creado.id}">Ver la cuenta →</a>
	</div>
{/if}
{#if form && 'error' in form && form.error}<div class="aviso error">{form.error}</div>{/if}

<form method="POST" class="tarjeta">
	<div style="display:flex;gap:16px;flex-wrap:wrap">
		<div>
			<label for="nombre">Nombre</label>
			<input id="nombre" name="nombre" value={val('nombre')} required size="22" />
		</div>
		<div>
			<label for="apellido">Apellido</label>
			<input id="apellido" name="apellido" value={val('apellido')} size="22" />
		</div>
	</div>

	<label for="celular">
		Celular <small>(con código de área, sin 0 ni 15: 11 5864-1170)</small>
	</label>
	<input
		id="celular"
		name="celular"
		type="tel"
		inputmode="tel"
		autocomplete="tel"
		value={val('celular')}
		size="22"
	/>

	<label for="email">
		Email <small>(para un alumno sin correo, dejalo vacío: se genera uno interno)</small>
	</label>
	<input id="email" name="email" type="email" value={val('email')} size="40" />

	<label for="rol">Rol</label>
	<select id="rol" name="rol">
		{#each [['familia', 'Familia'], ['alumno', 'Alumno'], ['docente', 'Docente'], ['admin', 'Administrador']] as [r, t] (r)}
			<option value={r} selected={val('rol') === r}>{t}</option>
		{/each}
	</select>

	<h2>Si es alumno</h2>
	<label for="grado">Grado</label>
	<select id="grado" name="grado">
		<option value="">—</option>
		{#each data.grados as g (g.id)}<option value={g.id} selected={val('grado') === g.id}>
				{g.nombre}
			</option>{/each}
	</select>
	<label for="ciclo">Ciclo lectivo</label>
	<input
		id="ciclo"
		name="ciclo"
		type="number"
		value={val('ciclo') || data.anio}
		min="2020"
		max="2100"
	/>
	<label for="familia">
		Email de la familia <small>(opcional; la cuenta de familia tiene que existir)</small>
	</label>
	<input id="familia" name="familia" type="email" value={val('familia')} size="40" />

	<h2>Materias que puede ver</h2>
	<p class="apagado">
		Si no marcás ninguna, se le marcan todas (salvo a un admin, que ve todo). Después se cambian
		desde su ficha.
	</p>
	{#each data.grados as g (g.id)}
		<p style="margin:6px 0">
			<strong>{g.nombre}:</strong>
			{#each g.materias as m (m.id)}
				<label style="display:inline;font-weight:400;margin-right:12px">
					<input type="checkbox" name="materias" value={m.id} />
					{m.nombre}
				</label>
			{/each}
		</p>
	{/each}

	<p><button type="submit">Crear la cuenta</button></p>
</form>
