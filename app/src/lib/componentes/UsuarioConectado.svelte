<!--
	Quién está conectado, arriba a la derecha en todas las páginas con sesión: nombre completo (en el celular,
	solo el nombre de pila), enlace a «Mi cuenta» y «Salir». En las páginas de materia del celular se ubica
	dentro de la barra oscura de arriba (#mtop). En la portada va dentro de su menú (variante «menu»).
	Para un administrador suma «Panel» (con las solicitudes de cuenta pendientes, si hay).
-->
<script lang="ts">
	let {
		nombre,
		corto,
		variante = 'flotante',
		panel = null
	}: {
		nombre: string;
		corto: string;
		variante?: 'flotante' | 'menu';
		/** Solo para administradores: cuántas solicitudes de cuenta esperan aprobación. */
		panel?: number | null;
	} = $props();
</script>

<div class="usuario-conectado" class:en-menu={variante === 'menu'} class:con-panel={panel !== null}>
	<a class="quien" href="/cuenta" title="Mi cuenta · {nombre}">
		<span class="ico" aria-hidden="true">👤</span>
		<span class="largo">{nombre}</span><span class="corto">{corto}</span>
	</a>
	{#if panel !== null}
		<a
			class="panel"
			href={panel ? '/admin/solicitudes' : '/admin'}
			title={panel
				? `Panel de administración · ${panel} solicitudes pendientes`
				: 'Panel de administración'}
		>
			<span aria-hidden="true">⚙️</span><span class="txt">Panel</span>{#if panel}<span
					class="cuenta"
				>
					{panel}
				</span>{/if}
		</a>
	{/if}
	<a class="salir" href="/salir" title="Cerrar sesión">Salir</a>
</div>

<style>
	.usuario-conectado {
		position: absolute;
		top: 14px;
		right: 16px;
		z-index: 45;
		display: flex;
		align-items: center;
		gap: 2px;
		max-width: calc(100vw - 32px);
		padding: 4px;
		border-radius: 999px;
		background: rgba(255, 255, 255, 0.94);
		box-shadow: 0 2px 10px rgba(29, 34, 51, 0.18);
		font:
			600 14px/1.2 Nunito,
			system-ui,
			sans-serif;
	}
	a {
		color: #303750;
		text-decoration: none;
		border-radius: 999px;
		padding: 6px 12px;
		white-space: nowrap;
	}
	a:hover,
	a:focus-visible {
		background: #eef1fb;
	}
	.quien {
		display: flex;
		align-items: center;
		gap: 6px;
		min-width: 0;
		overflow: hidden;
		text-overflow: ellipsis;
	}
	.largo {
		overflow: hidden;
		text-overflow: ellipsis;
	}
	.corto {
		display: none;
	}
	.panel {
		flex: none;
		display: flex;
		align-items: center;
		gap: 4px;
		border-left: 1px solid #e1e4ee;
		border-radius: 0;
	}
	.cuenta {
		min-width: 18px;
		padding: 1px 5px;
		border-radius: 99px;
		background: #e03131;
		color: #fff;
		font-size: 11px;
		text-align: center;
	}
	.salir {
		color: #6b7185;
		font-weight: 500;
		border-left: 1px solid #e1e4ee;
		border-radius: 0 999px 999px 0;
	}
	/* en la compu chica y en el menú de la portada (que va justo), «Panel» queda solo con el ícono */
	@media (max-width: 1100px) {
		.panel .txt {
			display: none;
		}
	}
	.en-menu .panel .txt {
		display: none;
	}
	@media (max-width: 600px) {
		.largo {
			display: none;
		}
		.corto {
			display: inline;
		}
	}
	/* Páginas de materia en el celular: dentro de la barra fija de arriba, siempre visible. */
	@media (max-width: 980px) {
		:global(body:has(.plataforma)) .usuario-conectado {
			position: fixed;
			top: 12px;
			right: 10px;
		}
	}
	/* Dentro del menú de la portada, al final: en la compu ocupa su lugar como un botón más. */
	.usuario-conectado.en-menu {
		position: static;
		/* se achica (cortando el nombre con «…») para usar solo el espacio libre del menú */
		flex: 0 1 auto;
		min-width: 0;
		margin-left: 6px;
		background: #fff;
		box-shadow: none;
	}
	.usuario-conectado.en-menu .salir {
		flex: none;
	}
	.usuario-conectado.en-menu .largo,
	.usuario-conectado.en-menu .corto {
		min-width: 0;
		max-width: 190px;
		white-space: nowrap;
		overflow: hidden;
		text-overflow: ellipsis;
	}
	.usuario-conectado.en-menu .largo {
		display: inline-block;
	}
	/* Entre 981 y 1100 px el menú completo no entra: solo el nombre de pila. */
	@media (max-width: 1100px) {
		.usuario-conectado.en-menu .largo {
			display: none;
		}
		.usuario-conectado.en-menu .corto {
			display: inline-block;
			max-width: 80px;
		}
	}
	/* Celular: más compacto, para no tapar la marca «Educación Libre» del menú. */
	@media (max-width: 600px) {
		.usuario-conectado.en-menu .ico {
			display: none;
		}
		.usuario-conectado.en-menu a {
			padding: 6px 9px;
		}
		.usuario-conectado.en-menu .corto {
			max-width: 70px;
		}
	}
	@media (max-width: 980px) {
		/* En pantallas chicas el menú se desplaza de costado: el usuario queda pegado a la derecha y los
		   botones pasan por debajo. Una franja oscura a la izquierda los funde y otra tapa el margen
		   derecho del menú (16 px), por donde se vería pasar el texto. */
		.usuario-conectado.en-menu {
			position: sticky;
			right: 0;
			flex: none;
			box-shadow:
				-30px 0 18px 8px rgb(29, 34, 51),
				20px 0 0 4px rgb(29, 34, 51);
		}
	}
	/* Celular de un admin: con «Panel» no entra el nombre; queda el ícono 👤 (lleva a «Mi cuenta»). */
	@media (max-width: 600px) {
		.con-panel .corto,
		.usuario-conectado.en-menu.con-panel .corto {
			display: none;
		}
		.usuario-conectado.en-menu.con-panel .ico {
			display: inline;
		}
	}
	@media print {
		.usuario-conectado {
			display: none;
		}
	}
</style>
