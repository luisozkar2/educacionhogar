import { describe, expect, it, vi } from 'vitest';
import { crearMailer, MailerConsola, MailerResend } from './index';

describe('mailer', () => {
	it('por defecto usa la consola', () => {
		expect(crearMailer({})).toBeInstanceOf(MailerConsola);
	});

	it('la consola imprime destinatario y asunto', async () => {
		const lineas: string[] = [];
		await new MailerConsola((l) => lineas.push(l)).enviar({
			para: 'a@b.c',
			asunto: 'Hola',
			texto: 'x'
		});
		expect(lineas.join('')).toContain('Para: a@b.c');
		expect(lineas.join('')).toContain('Asunto: Hola');
	});

	it('resend exige la clave', () => {
		expect(() => crearMailer({ MAILER: 'resend' })).toThrow(/RESEND_API_KEY/);
	});

	it('resend llama a la API con el remitente', async () => {
		const f = vi.fn<typeof fetch>(() => Promise.resolve(new Response('{}', { status: 200 })));
		await new MailerResend('k', 'yo@x.com', f).enviar({
			para: 'a@b.c',
			asunto: 'A',
			texto: 't'
		});
		expect(f).toHaveBeenCalledOnce();
		const cuerpo = f.mock.calls[0]?.[1]?.body;
		expect(typeof cuerpo).toBe('string');
		expect(JSON.parse(cuerpo as string)).toMatchObject({ from: 'yo@x.com', to: ['a@b.c'] });
	});
});
