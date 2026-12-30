# Upstream image pinned to immutable digest for supply chain security
FROM mwader/postfix-relay:1.2.17@sha256:3ff7e7cb535f17570faabd9df3036ea65e69e3507c491e4ff8938189225a3382

LABEL org.opencontainers.image.description="Postfix relay - lightweight mail relay"

# CVE-2026-136270: restrict updates to installed glibc packages from Debian Security.
RUN set -eu; \
    . /etc/os-release; \
    test "$ID:$VERSION_CODENAME" = debian:trixie; \
    src="$(mktemp --suffix=.list)"; \
    echo 'deb [signed-by=/usr/share/keyrings/debian-archive-keyring.gpg] https://deb.debian.org/debian-security trixie-security main' > "$src"; \
    apt_security() { apt-get -o Dir::Etc::sourcelist="$src" -o Dir::Etc::sourceparts=- "$@"; }; \
    apt_security -o APT::Update::Error-Mode=any update; \
    DEBIAN_FRONTEND=noninteractive apt_security install -y --no-install-recommends --no-remove --only-upgrade \
        libc6 libc-bin; \
    for pkg in libc6 libc-bin; do \
        dpkg --compare-versions "$(dpkg-query -W -f='${Version}' "$pkg")" ge '2.41-12+deb13u6'; \
    done; \
    apt_security check; \
    rm -f "$src"; \
    rm -rf /var/lib/apt/lists/*
