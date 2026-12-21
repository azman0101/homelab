# Temporary Debian 13 security fixes for linux/amd64. Remove once upstream catches up.
FROM scratch AS fixes
ADD --checksum=sha256:23a6f8a774d5dceda5f759b4ecdcdd652dfbefbf8271912e6a7ab0ee3250dc75 https://security.debian.org/debian-security/pool/updates/main/libz/libzstd/libzstd1_1.5.7+dfsg-1+deb13u1_amd64.deb /fixes/libzstd1.deb
ADD --checksum=sha256:3fb067d6e9491eb88024ed12f2356394c1ae60e6da50291830ec9bccb28bd798 https://security.debian.org/debian-security/pool/updates/main/s/shadow/login.defs_4.17.5-0+deb13u1_all.deb /fixes/login.defs.deb
ADD --checksum=sha256:35deae8ce611c865bc9fc88120d9e4eaa93e001324a1db8403adfec280ce693b https://security.debian.org/debian-security/pool/updates/main/s/shadow/passwd_4.17.5-0+deb13u1_amd64.deb /fixes/passwd.deb

FROM ghcr.io/matter-js/matterjs-server:1.6.2@sha256:586a52ccca1f6818f852751c0df6668a5111fc25384bb24478a27b566b994dbb

# The upstream entrypoint runs node directly. Keep package managers out of its path.
USER 0
RUN --network=none --mount=type=bind,from=fixes,source=/fixes,target=/fixes \
    set -eu; \
    . /etc/os-release; \
    test "$ID:$VERSION_ID" = "debian:13"; \
    test "$(dpkg --print-architecture)" = amd64; \
    for name in libzstd1 login.defs passwd; do \
        pkg="/fixes/$name.deb"; \
        installed="$(dpkg-query -W -f='${Version}' "$name")"; \
        fixed="$(dpkg-deb -f "$pkg" Version)"; \
        if dpkg --compare-versions "$installed" lt "$fixed"; then \
            DEBIAN_FRONTEND=noninteractive dpkg --force-confold -i "$pkg"; \
        fi; \
    done; \
    test -z "$(dpkg --audit)"; \
    rm -rf /usr/local/lib/node_modules/npm /usr/local/bin/npm /usr/local/bin/npx

USER 1000:1000
ENV LISTEN_ADDRESS=127.0.0.1
LABEL org.opencontainers.image.description="Matter.js Server for a co-located Home Assistant instance"
