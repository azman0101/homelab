# Stage 1: Builder
FROM caddy:2.11.9-builder@sha256:cda07fe9d82728c7ac44d844306d435e98131423dc7b114f05a8a8ecfff94707 AS builder

WORKDIR /src
ENV GOTOOLCHAIN=local
COPY go.mod go.sum main.go ./
RUN test "$(go list -m -mod=readonly -f '{{.Version}}' github.com/caddyserver/caddy/v2)" = "$CADDY_VERSION" \
    && CGO_ENABLED=0 go build -mod=readonly -trimpath -o /usr/bin/caddy . \
    && setcap cap_net_bind_service=+ep /usr/bin/caddy

# Stage 2: Final
FROM caddy:2.11.9@sha256:4851e54a46b206517c574821bb5cc67f170d2156041e9fbc4c9193b45e84a75b

LABEL org.opencontainers.image.description="Caddy web server with CrowdSec bouncer"

COPY --from=builder /usr/bin/caddy /usr/bin/caddy
