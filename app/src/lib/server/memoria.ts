/**
 * Caché en memoria del isolate para el contenido (catálogo, grados, materias): solo cambia al volver a
 * cargar el seed o al editar las tutoras desde el panel. En el plan gratuito de Workers cada consulta a D1
 * gasta CPU (armarla con Drizzle y leer la respuesta), y una página de materia hacía 12: con el caché, una
 * página ya vista en ese isolate no consulta el contenido.
 *
 * Cada isolate tiene el suyo: un cambio se ve en todos a más tardar en VIGENCIA_MS. El panel de tutoras
 * vacía el del isolate que atiende el cambio (`olvidarContenido`).
 */
export const VIGENCIA_MS = 5 * 60_000;
const MAXIMO = 300; // entradas por base (una materia entera ronda los 200 KB)

type Entrada = { hasta: number; valor: Promise<unknown> };
const porBase = new WeakMap<object, Map<string, Entrada>>();

export function enMemoria<T>(
	base: object,
	clave: string,
	cargar: () => Promise<T>,
	ahora = Date.now()
): Promise<T> {
	let mapa = porBase.get(base);
	if (!mapa) porBase.set(base, (mapa = new Map<string, Entrada>()));
	const e = mapa.get(clave);
	if (e && e.hasta > ahora) return e.valor as Promise<T>;
	if (mapa.size >= MAXIMO) mapa.clear();
	const valor = cargar();
	mapa.set(clave, { hasta: ahora + VIGENCIA_MS, valor });
	// si falla, que el próximo pedido vuelva a intentar
	valor.catch(() => mapa.get(clave)?.valor === valor && mapa.delete(clave));
	return valor;
}

/** Vacía el caché de esa base en este isolate (después de editar contenido desde el panel). */
export function olvidarContenido(base: object) {
	porBase.get(base)?.clear();
}
