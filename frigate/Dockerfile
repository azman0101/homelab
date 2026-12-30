# Upstream image pinned to immutable digest for supply chain security
FROM ghcr.io/blakeblackshear/frigate:0.18.4@sha256:8fb6d291e58e6ace8bf597a88090b54a4227f01f52573f3c7aec421e3de9821b

LABEL org.opencontainers.image.description="Frigate NVR - Network Video Recorder with local AI object detection"

# Frigate 0.18.4 ships Trixie glibc but Bookworm APT sources.
# Limit this temporary CVE-2026-136270 fix to signed Trixie security updates.
RUN set -eu; \
    . /etc/os-release; \
    test "$ID:$VERSION_CODENAME" = debian:trixie; \
    src="$(mktemp --suffix=.list)"; \
    echo 'deb [signed-by=/usr/share/keyrings/debian-archive-keyring.gpg] https://deb.debian.org/debian-security trixie-security main' > "$src"; \
    apt_security() { apt-get -o Dir::Etc::sourcelist="$src" -o Dir::Etc::sourceparts=- "$@"; }; \
    apt_security -o APT::Update::Error-Mode=any update; \
    DEBIAN_FRONTEND=noninteractive apt_security install -y --no-install-recommends --no-remove --only-upgrade \
        libc6 libc-bin libc-l10n locales; \
    for pkg in libc6 libc-bin libc-l10n locales; do \
        dpkg --compare-versions "$(dpkg-query -W -f='${Version}' "$pkg")" ge '2.41-12+deb13u6'; \
    done; \
    apt_security check; \
    rm -f "$src"; \
    rm -rf /var/lib/apt/lists/*
