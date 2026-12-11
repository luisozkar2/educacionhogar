import { env } from 'cloudflare:workers';
import { fail } from '@sveltejs/kit';
import { eq } from 'drizzle-orm';
import { listarTutoras } from '#lib/server/consultas.ts';
import { db } from '#lib/server/db/index.ts';
import { olvidarContenido } from '#lib/server/memoria.ts';
import * as t from '#lib/server/db/schema.ts';
import { campo } from '#lib/server/formularios.ts';
import { soloAdmin } from '#lib/server/admin/guardia.ts';
import type { Actions, PageServerLoad } from './$types';

export const load: PageServerLoad = async () => listarTutoras(db());

const TIPOS_FOTO: Record<string, string> = {
	'image/jpeg': 'jpg',
	'image/png': 'png',
	'image/webp': 'webp'
};
const MAX_FOTO = 3 * 1024 * 1024;
const soloDigitos = (s: string) => s.replace(/\D/g, '');

export const actions: Actions = soloAdmin({
	guardar: async ({ request }) => {
		const f = await request.formData();
		const id = campo(f, 'id');
		const [actual] = await db().select().from(t.tutora).where(eq(t.tutora.id, id));
		if (!actual) return fail(404, { error: 'No existe esa tutora.' });

		const datos = {
			nombre: campo(f, 'nombre').trim(),
			nombreCorto: campo(f, 'nombreCorto').trim(),
			rol: campo(f, 'rol').trim(),
			telefono: soloDigitos(campo(f, 'telefono')) || null,
			color: campo(f, 'color').trim() || null,
			colorSuave: campo(f, 'colorSuave').trim() || null,
			foto: actual.foto
		};
		if (!datos.nombre || !datos.nombreCorto || !datos.rol)
			return fail(400, { id, error: 'Nombre, nombre corto y rol son obligatorios.' });
		if (datos.telefono && !/^54\d{10,11}$/.test(datos.telefono))
			return fail(400, {
				id,
				error: 'El teléfono va con código de país y área: 54 9 11 1234 5678.'
			});

		const foto = f.get('foto');
		if (foto instanceof File && foto.size) {
			const ext = TIPOS_FOTO[foto.type];
			if (!ext) return fail(400, { id, error: 'La foto tiene que ser JPG, PNG o WebP.' });
			if (foto.size > MAX_FOTO) return fail(400, { id, error: 'La foto pesa más de 3 MB.' });
			// nombre nuevo en cada cambio: el navegador no muestra la foto vieja guardada en caché
			const clave = `recursos/tutoras/web/${id}-${Date.now()}.${ext}`;
			await env.ARCHIVOS.put(clave, await foto.arrayBuffer(), {
				httpMetadata: { contentType: foto.type }
			});
			datos.foto = clave;
		}
		await db().update(t.tutora).set(datos).where(eq(t.tutora.id, id));
		olvidarContenido(db()); // los demás isolates lo ven en a lo sumo 5 minutos
		return { id, ok: `Guardado: ${datos.nombre}.` };
	},

	whatsapp: async ({ request }) => {
		const numero = soloDigitos(campo(await request.formData(), 'numero'));
		if (!/^54\d{10,11}$/.test(numero))
			return fail(400, { error: 'El número va con código de país y área: 54 9 11 1234 5678.' });
		await db()
			.insert(t.ajuste)
			.values({ clave: 'whatsapp_tutoras', valor: numero })
			.onConflictDoUpdate({ target: t.ajuste.clave, set: { valor: numero } });
		olvidarContenido(db());
		return { ok: 'Número general guardado.' };
	}
});
