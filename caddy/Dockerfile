# Stage 1: Builder
FROM caddy:2.11.9-builder@sha256:409a9e515de42fb07fda78ac23b0c37f75d6a039858c399cad3de5c1c97eeeeb AS builder

WORKDIR /src
ENV GOTOOLCHAIN=local
COPY go.mod go.sum main.go ./
RUN test "$(go list -m -mod=readonly -f '{{.Version}}' github.com/caddyserver/caddy/v2)" = "$CADDY_VERSION" \
    && CGO_ENABLED=0 go build -mod=readonly -trimpath -o /usr/bin/caddy . \
    && setcap cap_net_bind_service=+ep /usr/bin/caddy

# Stage 2: Final
FROM caddy:2.11.9@sha256:ba5419d52b77fc3e52d78418342ed27f009d9d36dbae790d12a5dfbbde1b4ab7

LABEL org.opencontainers.image.description="Caddy web server with CrowdSec bouncer"

COPY --from=builder /usr/bin/caddy /usr/bin/caddy
