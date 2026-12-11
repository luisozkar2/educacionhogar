/** WhatsApp de la página de ingreso (el mismo de login.html). */
export const WHATSAPP = '5491158641170';

export const enlaceWhatsapp = (texto: string) =>
	`https://wa.me/${WHATSAPP}?text=${encodeURIComponent(texto)}`;
