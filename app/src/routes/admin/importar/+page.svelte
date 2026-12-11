<script lang="ts">
	import { formatoCelular } from '#lib/personas.ts';
	import type { PageProps } from './$types';

	let { form }: PageProps = $props();
	const analisis = $derived(form && 'analisis' in form ? form.analisis : null);
	const texto = $derived(form && 'texto' in form ? (form.texto ?? '') : '');
</script>

<h1>Importar familias</h1>
<p class="apagado">
	Desde acá se crean hasta 2 cuentas por vez (una familia y un hijo): es el límite del plan gratuito
	de Cloudflare. Para una lista grande, el mismo CSV se importa desde la PC con
	<code>npm run importar:familias</code> (ver MIGRACION.md).
</p>

{#if form && 'error' in form && form.error}<div class="aviso error">{form.error}</div>{/if}

{#if form && 'grabado' in form && form.grabado}
	<div class="aviso">
		Listo: se crearon {form.grabado.length} cuentas.
		<strong>Descargá las contraseñas ahora</strong>: no se vuelven a mostrar.<br />
		<a
			class="boton"
			href="data:text/csv;charset=utf-8,{encodeURIComponent('﻿' + form.csv)}"
			download="claves.csv"
		>
			📥 Descargar claves.csv
		</a>
	</div>
	<table>
		<thead><tr><th>Nombre</th><th>Email</th><th>Rol</th><th>Contraseña</th></tr></thead>
		<tbody>
			{#each form.grabado as c (c.email)}
				<tr>
					<td>{c.nombre}</td><td>{c.email}</td><td>{c.rol}</td><td>
						<span class="clave">{c.clave}</span>
					</td>
				</tr>
			{/each}
		</tbody>
	</table>
{:else}
	<div class="tarjeta">
		<p>
			Un archivo CSV (se puede guardar así desde Excel o Google Sheets) con una fila por alumno. La
			primera fila es el encabezado:
		</p>
		<pre>familia_email,familia_nombre,familia_apellido,familia_celular,alumno_nombre,alumno_apellido,alumno_email,grado,ciclo
lopez@ejemplo.com,Laura,López,11 5864-1170,Ana,López,,quinto,2027
lopez@ejemplo.com,Laura,López,11 5864-1170,Beto,López,beto.lopez@ejemplo.com,octavo,2027</pre>
		<ul>
			<li>
				Los hermanos repiten la familia. Si la familia ya tiene cuenta, se le suman los hijos.
			</li>
			<li>
				Obligatorias: <code>familia_email</code>, <code>familia_nombre</code>,
				<code>alumno_nombre</code> y <code>grado</code>. Las demás se pueden dejar vacías u omitir.
			</li>
			<li>
				<code>alumno_email</code>: si falta, se genera uno interno (el alumno ingresa con ese).
				<code>familia_celular</code>: con código de área, sin 0 ni 15.
			</li>
			<li>
				<code>grado</code>: <code>quinto</code>, <code>5.º grado</code> o <code>5</code>.
				<code>ciclo</code>: el año; si falta, el actual.
			</li>
			<li>
				Primero se ve una vista previa con los errores; no se graba nada hasta confirmar. Se graba
				todo junto o nada.
			</li>
		</ul>
		<form method="POST" action="?/previa" enctype="multipart/form-data">
			<label for="archivo">Archivo</label>
			<input id="archivo" name="archivo" type="file" accept=".csv,text/csv" />
			<label for="texto">… o pegá el contenido</label>
			<textarea id="texto" name="texto">{texto}</textarea>
			<p><button type="submit">Ver la vista previa</button></p>
		</form>
	</div>

	{#if analisis}
		<h2>Vista previa</h2>
		{#each analisis.errores as e (e)}<div class="aviso error">{e}</div>{/each}
		{#if analisis.filas.length}
			<p>
				{analisis.filas.length} alumnos · {analisis.familiasNuevas} familias nuevas ·
				{analisis.filas.filter((f) => f.errores.length).length} filas con errores
			</p>
			<table>
				<thead>
					<tr>
						<th>Línea</th><th>Familia</th><th>Alumno</th><th>Grado</th><th>Ciclo</th><th>
							Errores
						</th>
					</tr>
				</thead>
				<tbody>
					{#each analisis.filas as f (f.linea)}
						<tr>
							<td>{f.linea}</td>
							<td>
								{f.familiaNombre}
								{f.familiaApellido}<br /><small>
									{f.familiaEmail}{f.familiaExistente ? ' (ya existe)' : ''}
									{#if f.familiaCelular}· {formatoCelular(f.familiaCelular)}{/if}
								</small>
							</td>
							<td>
								{f.alumnoNombre}
								{f.alumnoApellido}<br /><small>{f.alumnoEmail || '(email interno)'}</small>
							</td>
							<td>{f.gradoId}</td>
							<td>{f.ciclo}</td>
							<td style="color:#c92a2a">{f.errores.join(' ')}</td>
						</tr>
					{/each}
				</tbody>
			</table>
		{/if}
		{#if analisis.valido && !(form && 'error' in form && form.error)}
			<form method="POST" action="?/grabar" style="margin-top:14px">
				<input type="hidden" name="texto" value={texto} />
				<button type="submit">Crear las cuentas</button>
			</form>
		{/if}
	{/if}
{/if}
