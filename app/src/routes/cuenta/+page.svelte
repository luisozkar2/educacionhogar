<script lang="ts">
	import Ingreso from '#lib/componentes/Ingreso.svelte';
	import type { PageProps } from './$types';

	let { data, form }: PageProps = $props();
	const d = $derived(data.datos);
	// si el formulario de datos volvió con error, se muestra lo que escribió la persona
	const val = (k: 'nombre' | 'apellido' | 'celular'): string =>
		(form as { valores?: Record<string, string> } | null)?.valores?.[k] ?? d[k];
	// resultado de las acciones de verificación en dos pasos
	const f = $derived(
		form as {
			dpListo?: string;
			dpError?: string | null;
			dpUri?: string;
			dpQr?: string;
			dpSecreto?: string;
			dpCodigos?: string[];
			dpCodigosNuevos?: string[];
		} | null
	);
</script>

<svelte:head><title>Mi cuenta · Educación Libre</title></svelte:head>

<Ingreso titulo="👤 Mi cuenta" sub={d.sinEmail ? 'Cuenta de alumno' : d.email} ayuda={false}>
	<h3 class="seccion">Mis datos</h3>
	{#if form && 'datosListo' in form}<p class="hecho">Listo, guardamos tus datos.</p>{/if}
	<form method="POST" action="?/datos">
		<label for="nombre">Nombre</label>
		<input id="nombre" name="nombre" value={val('nombre')} autocomplete="given-name" required />
		<label for="apellido">Apellido</label>
		<input id="apellido" name="apellido" value={val('apellido')} autocomplete="family-name" />
		<label for="celular">Celular <small>(con código de área, sin 0 ni 15)</small></label>
		<input
			id="celular"
			name="celular"
			type="tel"
			inputmode="tel"
			autocomplete="tel"
			placeholder="11 5864-1170"
			value={val('celular')}
		/>
		<label for="email">Email <small>(para cambiarlo, escribinos)</small></label>
		<input id="email" value={d.email} disabled />
		<button type="submit" class="ingresar">Guardar mis datos</button>
		<div class="error" class:on={form && 'datosError' in form} role="alert">
			{form && 'datosError' in form ? form.datosError : ''}
		</div>
	</form>

	<h3 class="seccion">Cambiar la contraseña</h3>
	{#if form && 'listo' in form}
		<p class="hecho">Listo, cambiaste la contraseña. Las otras sesiones abiertas se cerraron.</p>
	{/if}
	<form method="POST" action="?/clave">
		<label for="actual">Contraseña actual</label>
		<input type="password" id="actual" name="actual" autocomplete="current-password" required />
		<label for="nueva">Contraseña nueva</label>
		<div class="campo">
			<input
				type="password"
				id="nueva"
				name="nueva"
				autocomplete="new-password"
				minlength="8"
				required
			/>
			<button type="button" class="ver" data-para="nueva" aria-label="Mostrar la contraseña">
				👁️
			</button>
		</div>
		<label for="repetida">Repetila</label>
		<input
			type="password"
			id="repetida"
			name="repetida"
			autocomplete="new-password"
			minlength="8"
			required
		/>
		<button type="submit" class="ingresar">Cambiar la contraseña</button>
		<div class="error" class:on={form && 'mensaje' in form} role="alert">
			{form && 'mensaje' in form ? form.mensaje : ''}
		</div>
	</form>
	{#if data.dosPasos.mostrar}
		<h3 class="seccion" id="dos-pasos">🔐 Verificación en dos pasos</h3>
		{#if f?.dpListo}<p class="hecho">{f.dpListo}</p>{/if}
		{#if f?.dpUri}
			<!-- paso 2: escanear el QR, guardar los códigos y confirmar con el primer código -->
			<ol class="pasos">
				<li>
					En el celular, abrí tu app de autenticación (Google Authenticator, Microsoft
					Authenticator, Authy…), tocá «+» y escaneá este código:
					<img class="qr" src={f.dpQr} alt="Código QR para la app de autenticación" />
					<small>¿No podés escanearlo? Cargá a mano esta clave: <code>{f.dpSecreto}</code></small>
				</li>
				<li>
					Guardá estos <b>códigos de respaldo</b> en un lugar seguro (anotados en papel, por
					ejemplo). Si perdés el celular, cada uno te deja entrar una vez:
					<ul class="codigos">
						{#each f.dpCodigos ?? [] as c (c)}<li><code>{c}</code></li>{/each}
					</ul>
				</li>
				<li>
					<form method="POST" action="?/dosPasosConfirmar" autocomplete="off">
						<input type="hidden" name="uri" value={f.dpUri} />
						<input type="hidden" name="codigos" value={(f.dpCodigos ?? []).join(',')} />
						<label for="dp-codigo">Escribí el código de 6 números que muestra la app</label>
						<input
							type="text"
							id="dp-codigo"
							name="codigo"
							inputmode="numeric"
							maxlength="7"
							autocomplete="one-time-code"
							placeholder="123456"
							required
						/>
						<button type="submit" class="ingresar">Activar</button>
					</form>
				</li>
			</ol>
		{:else if f?.dpCodigosNuevos}
			<p>
				Tus códigos de respaldo nuevos (los anteriores ya no sirven). Guardalos en un lugar seguro:
			</p>
			<ul class="codigos">
				{#each f.dpCodigosNuevos as c (c)}<li><code>{c}</code></li>{/each}
			</ul>
		{:else if data.dosPasos.activa}
			<p>
				✅ Activada. Cada vez que ingresás te pedimos, además de la contraseña, el código de tu app
				de autenticación.
			</p>
			<form method="POST" action="?/dosPasosRespaldo">
				<label for="dp-clave-r">Contraseña</label>
				<input
					type="password"
					id="dp-clave-r"
					name="password"
					autocomplete="current-password"
					required
				/>
				<button type="submit" class="ingresar secundario">
					Generar códigos de respaldo nuevos
				</button>
			</form>
			<details class="desactivar">
				<summary>Desactivarla</summary>
				{#if data.dosPasos.obligatoria}
					<p class="aviso-dp">
						Sos administrador: sin la verificación en dos pasos no vas a poder entrar al panel hasta
						volver a activarla.
					</p>
				{/if}
				<form method="POST" action="?/dosPasosDesactivar">
					<label for="dp-clave-d">Contraseña</label>
					<input
						type="password"
						id="dp-clave-d"
						name="password"
						autocomplete="current-password"
						required
					/>
					<button type="submit" class="ingresar peligro">Desactivar</button>
				</form>
			</details>
		{:else}
			{#if data.dosPasos.obligatoria}
				<p class="aviso-dp" class:pedida={data.dosPasos.pedida}>
					Como administrador, para usar el panel necesitás activarla: así, aunque alguien averigüe
					tu contraseña, no puede entrar sin tu celular.
				</p>
			{/if}
			<p>
				Vas a necesitar una app de autenticación en el celular (Google Authenticator, Microsoft
				Authenticator, Authy… son gratis).
			</p>
			<form method="POST" action="?/dosPasosIniciar">
				<label for="dp-clave">Tu contraseña</label>
				<input
					type="password"
					id="dp-clave"
					name="password"
					autocomplete="current-password"
					required
				/>
				<button type="submit" class="ingresar">Empezar la activación</button>
			</form>
		{/if}
		<div class="error" class:on={f?.dpError} role="alert">{f?.dpError ?? ''}</div>
	{/if}

	<p class="otra-accion">
		<a href="/">← Volver al inicio</a> · <a href="/salir">🔒 Cerrar sesión</a>
	</p>
</Ingreso>

<style>
	.seccion {
		margin: 22px 0 4px;
		font-size: 17px;
		color: #303750;
	}
	.seccion:first-child {
		margin-top: 4px;
	}
	.hecho {
		background: #ebfbee;
		color: #2b8a3e;
		border-radius: 10px;
		padding: 8px 12px;
		font-weight: 700;
	}
	small {
		font-weight: 400;
		color: #6b7185;
	}
	.pasos {
		padding-left: 20px;
	}
	.pasos > li {
		margin: 10px 0;
	}
	.qr {
		display: block;
		width: 200px;
		height: 200px;
		margin: 10px auto;
		image-rendering: pixelated;
	}
	.codigos {
		display: grid;
		grid-template-columns: 1fr 1fr;
		gap: 4px 12px;
		padding: 10px 14px;
		list-style: none;
		background: #f3f4f8;
		border-radius: 10px;
		font-size: 15px;
	}
	code {
		font-size: 14px;
		word-break: break-all;
	}
	.aviso-dp {
		background: #fff3bf;
		color: #6b4f00;
		border-radius: 10px;
		padding: 8px 12px;
	}
	.aviso-dp.pedida {
		font-weight: 700;
	}
	.desactivar {
		margin-top: 14px;
	}
	.desactivar summary {
		cursor: pointer;
		color: #6b7185;
	}
	:global(.ingreso) button.secundario {
		background: #e9ecf5;
		color: #303750;
	}
	:global(.ingreso) button.peligro {
		background: #c92a2a;
	}
	input:disabled {
		background: #f3f4f8;
		color: #6b7185;
	}
</style>
