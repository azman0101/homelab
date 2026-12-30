# Upstream image pinned to immutable digest for supply chain security
FROM louislam/uptime-kuma:2.5.9@sha256:e88415a90dd2f7efecdbc18de0490aff292764a3ac471531bf1d0481725591bd

LABEL org.opencontainers.image.description="Uptime Kuma - Self-hosted monitoring tool"

# CVE-2026-136270: restrict updates to installed glibc packages from Debian Security.
RUN set -eu; \
    . /etc/os-release; \
    test "$ID:$VERSION_CODENAME" = debian:bookworm; \
    src="$(mktemp --suffix=.list)"; \
    echo 'deb [signed-by=/usr/share/keyrings/debian-archive-keyring.gpg] https://deb.debian.org/debian-security bookworm-security main' > "$src"; \
    apt_security() { apt-get -o Dir::Etc::sourcelist="$src" -o Dir::Etc::sourceparts=- "$@"; }; \
    apt_security -o APT::Update::Error-Mode=any update; \
    DEBIAN_FRONTEND=noninteractive apt_security install -y --no-install-recommends --no-remove --only-upgrade \
        libc6 libc-bin nscd; \
    for pkg in libc6 libc-bin nscd; do \
        dpkg --compare-versions "$(dpkg-query -W -f='${Version}' "$pkg")" ge '2.36-9+deb12u15'; \
    done; \
    apt_security check; \
    rm -f "$src"; \
    rm -rf /var/lib/apt/lists/*
