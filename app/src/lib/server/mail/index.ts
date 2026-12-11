/**
 * Envío de mails. La app solo conoce la interfaz `Mailer`; el adaptador se elige con la variable MAILER:
 * - "consola" (desarrollo): imprime el mail en la terminal de `wrangler dev` / `vite dev`.
 * - "resend": usa la API HTTP de Resend (necesita el secret RESEND_API_KEY).
 */
export interface Mail {
	para: string;
	asunto: string;
	texto: string;
	html?: string;
}

export interface Mailer {
	enviar(mail: Mail): Promise<void>;
}

export class MailerConsola implements Mailer {
	constructor(private readonly log: (linea: string) => void = console.log) {}

	enviar(mail: Mail): Promise<void> {
		this.log(
			[
				'',
				'──── ✉️  Mail (adaptador de consola) ────',
				`Para: ${mail.para}`,
				`Asunto: ${mail.asunto}`,
				'',
				mail.texto,
				'────────────────────────────────────────'
			].join('\n')
		);
		return Promise.resolve();
	}
}

export class MailerResend implements Mailer {
	constructor(
		private readonly apiKey: string,
		private readonly remitente: string,
		private readonly fetcher: typeof fetch = fetch
	) {}

	async enviar(mail: Mail): Promise<void> {
		const r = await this.fetcher('https://api.resend.com/emails', {
			method: 'POST',
			headers: { Authorization: `Bearer ${this.apiKey}`, 'Content-Type': 'application/json' },
			body: JSON.stringify({
				from: this.remitente,
				to: [mail.para],
				subject: mail.asunto,
				text: mail.texto,
				html: mail.html
			})
		});
		if (!r.ok) throw new Error(`Resend respondió ${r.status}: ${await r.text()}`);
	}
}

export interface EnvMail {
	MAILER?: string;
	MAIL_REMITENTE?: string;
	RESEND_API_KEY?: string;
}

/**
 * Si los mails salen de verdad (Resend). Con «consola» (desarrollo, y producción hasta configurar Resend) solo se
 * escriben en el log: las páginas no dicen «te mandamos un mail» y el admin avisa a mano.
 */
export function mailsActivos(env: EnvMail): boolean {
	return env.MAILER === 'resend';
}

export function crearMailer(env: EnvMail): Mailer {
	if (env.MAILER === 'resend') {
		if (!env.RESEND_API_KEY) throw new Error('MAILER=resend pero falta el secret RESEND_API_KEY');
		return new MailerResend(
			env.RESEND_API_KEY,
			env.MAIL_REMITENTE ?? 'no-responder@educacionhogar.com.ar'
		);
	}
	return new MailerConsola();
}
