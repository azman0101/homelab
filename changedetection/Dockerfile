# Upstream release pinned to its immutable manifest digest.
FROM ghcr.io/dgtlmoon/changedetection.io:0.70.3@sha256:47b1e9cc3eff820e6022b655e3fcc948625f60c1770ae8b9c30aa3bf104dc255

LABEL org.opencontainers.image.description="Website change detection"

# CVE-2026-136270: restrict updates to installed glibc packages from Debian Security.
RUN set -eu; \
    . /etc/os-release; \
    test "$ID:$VERSION_CODENAME" = debian:bookworm; \
    src="$(mktemp --suffix=.list)"; \
    echo 'deb [signed-by=/usr/share/keyrings/debian-archive-keyring.gpg] https://deb.debian.org/debian-security bookworm-security main' > "$src"; \
    apt_security() { apt-get -o Dir::Etc::sourcelist="$src" -o Dir::Etc::sourceparts=- "$@"; }; \
    apt_security -o APT::Update::Error-Mode=any update; \
    DEBIAN_FRONTEND=noninteractive apt_security install -y --no-install-recommends --no-remove --only-upgrade \
        libc6 libc-bin libc-l10n locales; \
    for pkg in libc6 libc-bin libc-l10n locales; do \
        dpkg --compare-versions "$(dpkg-query -W -f='${Version}' "$pkg")" ge '2.36-9+deb12u15'; \
    done; \
    apt_security check; \
    rm -f "$src"; \
    rm -rf /var/lib/apt/lists/*
