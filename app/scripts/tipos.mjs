// Genera (o verifica con --check) worker-configuration.d.ts.
// Borra antes la salida del build: si existe, `wrangler types` agrega el tipo del módulo compilado
// y el resultado cambia según se haya compilado o no (y svelte-check revisa el worker compilado).
import { execFileSync } from 'node:child_process';
import { rmSync } from 'node:fs';

rmSync('.svelte-kit/cloudflare', { recursive: true, force: true });
execFileSync('npx', ['wrangler', 'types', ...process.argv.slice(2)], {
	stdio: 'inherit',
	shell: true
});
