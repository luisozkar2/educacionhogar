<script lang="ts">
	import { enlaceWhatsapp } from '#lib/contacto.ts';
	import IconoWhatsapp from '#lib/componentes/IconoWhatsapp.svelte';
	import Ingreso from '#lib/componentes/Ingreso.svelte';
	import type { PageProps } from './$types';

	let { data, form }: PageProps = $props();
	const val = (k: string): string =>
		(form as { valores?: Record<string, string> } | null)?.valores?.[k] ?? '';
	const error = $derived((form as { mensaje?: string } | null)?.mensaje ?? '');
</script>

<svelte:head><title>Pedir una cuenta · Educación Libre</title></svelte:head>

<Ingreso
	titulo="✍️ Pedir una cuenta"
	sub="Completá tus datos. Revisamos cada pedido y te avisamos{data.mails
		? ' por mail'
		: ''} cuando tu cuenta esté lista."
	ayuda={false}
>
	{#if form && 'existente' in form}
		<p class="hecho">
			Ya hay una cuenta (o un pedido) con ese email. Si es tuyo, probá ingresar; si no te acordás la
			contraseña o tu pedido todavía no fue aprobado, escribinos por WhatsApp.
		</p>
		<p class="otra-accion"><a href="/ingresar">Ir a «Ingresar»</a></p>
		<p class="otra-accion">
			<a
				class="wa"
				target="_blank"
				rel="noopener"
				href={enlaceWhatsapp(
					'Hola, quise pedir una cuenta en Educación Libre pero mi email ya está registrado.'
				)}
			>
				<IconoWhatsapp />Escribir por WhatsApp
			</a>
		</p>
	{:else if form && 'enviada' in form}
		<p class="hecho">
			¡Gracias! Recibimos tu pedido. Cuando lo aprobemos {data.mails
				? 'te llega un mail y'
				: 'te avisamos y'} vas a poder entrar con tu email y la contraseña que elegiste.
		</p>
		<p class="otra-accion"><a href="/ingresar">← Volver a «Ingresar»</a></p>
	{:else}
		<form method="POST" autocomplete="on">
			<label for="nombre">Nombre</label>
			<input id="nombre" name="nombre" autocomplete="given-name" value={val('nombre')} required />
			<label for="apellido">Apellido</label>
			<input
				id="apellido"
				name="apellido"
				autocomplete="family-name"
				value={val('apellido')}
				required
			/>
			<label for="celular">Celular <small>(con código de área, sin 0 ni 15)</small></label>
			<input
				id="celular"
				name="celular"
				type="tel"
				inputmode="tel"
				autocomplete="tel"
				placeholder="11 5864-1170"
				value={val('celular')}
				required
			/>
			<label for="email">Email</label>
			<input
				id="email"
				name="email"
				type="email"
				autocomplete="email"
				autocapitalize="none"
				spellcheck="false"
				value={val('email')}
				required
			/>
			<label for="password">Contraseña <small>(al menos 8 caracteres)</small></label>
			<div class="campo">
				<input
					type="password"
					id="password"
					name="password"
					autocomplete="new-password"
					minlength="8"
					required
				/>
				<button type="button" class="ver" data-para="password" aria-label="Mostrar la contraseña">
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
			<label for="mensaje">
				Contanos de tus hijos <small>(opcional: nombres y grados)</small>
			</label>
			<textarea id="mensaje" name="mensaje" rows="3" maxlength="500">{val('mensaje')}</textarea>

			<!-- trampa para robots: oculto para las personas -->
			<div class="trampa" aria-hidden="true">
				<label for="sitio_web">No completar</label>
				<input id="sitio_web" name="sitio_web" tabindex="-1" autocomplete="off" />
			</div>

			<label class="recordar">
				<input type="checkbox" name="acepta" required />
				<span>
					Acepto que Educación Libre guarde estos datos para gestionar mi cuenta y contactarme. No
					los compartimos con nadie.
				</span>
			</label>
			<button type="submit" class="ingresar">Pedir la cuenta</button>
			<div class="error" class:on={error} role="alert">{error}</div>
		</form>
		<p class="otra-accion"><a href="/ingresar">¿Ya tenés cuenta? Ingresá</a></p>
	{/if}
</Ingreso>

<style>
	.hecho {
		background: #ebfbee;
		color: #2b8a3e;
		border-radius: 10px;
		padding: 12px 14px;
		font-weight: 700;
	}
	small {
		font-weight: 400;
		color: #6b7185;
	}
	textarea {
		width: 100%;
		box-sizing: border-box;
		font: inherit;
		padding: 10px 12px;
		border: 1px solid #d8dbe6;
		border-radius: 10px;
		resize: vertical;
	}
	.trampa {
		position: absolute;
		left: -10000px;
		width: 1px;
		height: 1px;
		overflow: hidden;
	}
	.recordar span {
		line-height: 1.35;
	}
</style>
