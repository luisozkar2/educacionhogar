<script lang="ts">
	import type { PageProps } from './$types';

	let { data, form }: PageProps = $props();
	const avisoDe = (id: string | null) =>
		form && (('id' in form ? form.id : null) ?? null) === id ? form : null;
</script>

<h1>Tutoras</h1>
<p class="apagado">
	Se ven en <a href="/secundaria/octavo/tutoras">el staff de 8.º</a> y en los botones de WhatsApp de cada
	materia.
</p>

{#if avisoDe(null)?.ok}<div class="aviso">{avisoDe(null)?.ok}</div>{/if}
{#if avisoDe(null)?.error}<div class="aviso error">{avisoDe(null)?.error}</div>{/if}

<form class="tarjeta fila" method="POST" action="?/whatsapp">
	<div>
		<label for="numero">WhatsApp general («¿Necesitás ayuda?»)</label>
		<input
			id="numero"
			name="numero"
			value={data.whatsappGeneral ?? ''}
			placeholder="5491112345678"
		/>
	</div>
	<button type="submit">Guardar</button>
</form>

{#each data.tutoras as tu (tu.id)}
	{@const aviso = avisoDe(tu.id)}
	<form class="tarjeta" method="POST" action="?/guardar" enctype="multipart/form-data">
		{#if aviso?.ok}<div class="aviso">{aviso.ok}</div>{/if}
		{#if aviso?.error}<div class="aviso error">{aviso.error}</div>{/if}
		<input type="hidden" name="id" value={tu.id} />
		<div style="display:flex;gap:16px;align-items:flex-start;flex-wrap:wrap">
			{#if tu.foto}<img
					src="/archivos/{tu.foto}"
					alt=""
					style="width:110px;border-radius:12px"
				/>{/if}
			<div class="fila" style="flex:1">
				<div>
					<label for="n-{tu.id}">Nombre</label><input
						id="n-{tu.id}"
						name="nombre"
						value={tu.nombre}
					/>
				</div>
				<div>
					<label for="c-{tu.id}">Nombre corto</label><input
						id="c-{tu.id}"
						name="nombreCorto"
						value={tu.nombreCorto}
						size="10"
					/>
				</div>
				<div>
					<label for="r-{tu.id}">Rol</label><input
						id="r-{tu.id}"
						name="rol"
						value={tu.rol}
						size="40"
					/>
				</div>
				<div>
					<label for="t-{tu.id}">Teléfono</label><input
						id="t-{tu.id}"
						name="telefono"
						value={tu.telefono ?? ''}
						size="15"
					/>
				</div>
				<div>
					<label for="k-{tu.id}">Color</label><input
						id="k-{tu.id}"
						name="color"
						value={tu.color ?? ''}
						size="9"
					/>
				</div>
				<div>
					<label for="s-{tu.id}">Color suave</label><input
						id="s-{tu.id}"
						name="colorSuave"
						value={tu.colorSuave ?? ''}
						size="9"
					/>
				</div>
				<div>
					<label for="f-{tu.id}">Foto nueva</label><input
						id="f-{tu.id}"
						name="foto"
						type="file"
						accept="image/jpeg,image/png,image/webp"
					/>
				</div>
				<button type="submit">Guardar</button>
			</div>
		</div>
	</form>
{/each}
