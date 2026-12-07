import { defineConfig } from 'drizzle-kit';

// Solo genera las migraciones SQL en ./drizzle; se aplican con wrangler
// (`npm run db:migrate:local` o `wrangler d1 migrations apply DB --remote`).
export default defineConfig({
	schema: './src/lib/server/db/schema.ts',
	out: './drizzle',
	dialect: 'sqlite',
	verbose: true,
	strict: true
});
