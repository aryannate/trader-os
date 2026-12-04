FROM node:22-alpine AS build
WORKDIR /src
COPY package.json package-lock.json ./
# Optional build secret "extra_ca": see backend/Dockerfile.
RUN --mount=type=secret,id=extra_ca,required=false \
    if [ -s /run/secrets/extra_ca ]; then export NODE_EXTRA_CA_CERTS=/run/secrets/extra_ca; fi \
    && npm ci
COPY . .
RUN npm run build

# Caddy serves the static build and proxies /api and /ws to the API container.
# HTTPS on the Tailscale hostname is added in Phase 9 (Deployment plan).
FROM caddy:2-alpine
COPY Caddyfile /etc/caddy/Caddyfile
COPY --from=build /src/dist /srv
EXPOSE 8080
