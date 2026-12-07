# Ambiente de pruebas de la app en Docker (no se usa para producción: allá corre en Cloudflare Workers).
#   base: dependencias y código (lo usa el servicio «tests» para check, lint y test)
#   app:  compilada y servida con `wrangler dev --local` (workerd, D1 y R2 locales)
# Ver docker/LEEME.md.

FROM node:26-bookworm-slim AS base
RUN apt-get update \
	&& apt-get install -y --no-install-recommends ca-certificates \
	&& rm -rf /var/lib/apt/lists/*
WORKDIR /app
ENV CI=1 \
	WRANGLER_SEND_METRICS=false \
	NODE_OPTIONS=--disable-warning=DEP0190

COPY package.json package-lock.json ./
RUN npm ci

COPY . .
# Los .sh pueden llegar con CRLF desde Windows; .dev.vars de desarrollo (sin secretos reales).
RUN sed -i 's/\r$//' docker/*.sh scripts/*.sh \
	&& cp .dev.vars.example .dev.vars \
	&& npx svelte-kit sync

FROM base AS app
RUN npm run build
EXPOSE 8787
ENTRYPOINT ["bash", "docker/iniciar.sh"]
