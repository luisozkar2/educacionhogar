<script lang="ts">
	import { enlaceWhatsApp, formatoCelular, nombreCompleto } from '#lib/personas.ts';
	import type { PageProps } from './$types';

	let { data, form }: PageProps = $props();
	const ROLES = [
		['familia', 'Familia'],
		['alumno', 'Alumno'],
		['docente', 'Docente'],
		['admin', 'Administrador']
	];
</script>

<h1>Solicitudes de cuenta</h1>
<p class="apagado">
	Personas que pidieron una cuenta en <a href="/registrarse">/registrarse</a>. No pueden entrar
	hasta que las apruebes. Después de aprobar, desde la ficha podés vincular hijos, grados o
	materias.
</p>

{#if form && 'ok' in form && form.ok}
	<div class="aviso">
		{form.ok}
		{#if 'id' in form && form.id}<a href="/admin/usuarios/{form.id}">Ver la ficha →</a>{/if}
	</div>
{/if}
{#if form && 'error' in form && form.error}<div class="aviso error">{form.error}</div>{/if}

{#each data.solicitudes as s (s.id)}
	<div class="tarjeta">
		<h2 style="margin:0 0 4px">
			{nombreCompleto(s)} <span class="etiqueta pendiente">pendiente</span>
		</h2>
		<p class="apagado" style="margin:0 0 8px">
			{s.email}
			{#if s.celular}
				· <a href={enlaceWhatsApp(s.celular)} target="_blank" rel="noopener">
					📱 {formatoCelular(s.celular)}
				</a>
			{/if}
			· pedida el {s.createdAt.toLocaleString('es-AR', {
				dateStyle: 'short',
				timeStyle: 'short',
				timeZone: 'America/Argentina/Buenos_Aires'
			})}
		</p>
		{#if s.mensajeRegistro}<blockquote class="mensaje">{s.mensajeRegistro}</blockquote>{/if}
		<div class="acciones">
			<form class="fila" method="POST" action="?/aprobar">
				<input type="hidden" name="id" value={s.id} />
				<div>
					<label for="rol-{s.id}">Rol</label>
					<select id="rol-{s.id}" name="rol">
						{#each ROLES as [r, t] (r)}<option value={r}>{t}</option>{/each}
					</select>
				</div>
				<button type="submit">✅ Aprobar</button>
			</form>
			<form class="fila" method="POST" action="?/rechazar">
				<input type="hidden" name="id" value={s.id} />
				<button class="peligro" type="submit">Rechazar</button>
			</form>
			<a href="/admin/usuarios/{s.id}">Editar los datos</a>
		</div>
	</div>
{:else}
	<div class="tarjeta">No hay solicitudes pendientes. 🎉</div>
{/each}

<style>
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
