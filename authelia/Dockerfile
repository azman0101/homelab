# CVE-2026-136270. Keep package management out of the minimal runtime.
FROM ubuntu:26.04@sha256:a8417def3fc37c2d8cf513fe69ef871d415a45a27847779fae461c5047710edd AS patched
ADD --checksum=sha256:7da449937f888e93ff88cdd94a0025b6093a635fe0ff3627a16cf76c1e907754 https://security.ubuntu.com/ubuntu/pool/main/g/glibc/libc6_2.43-2ubuntu2.9_amd64.deb /libc6.deb
RUN --network=none set -eu; \
    test "$(dpkg-deb -f /libc6.deb Architecture)" = amd64; \
    dpkg --compare-versions "$(dpkg-deb -f /libc6.deb Version)" ge '2.43-2ubuntu2.8'; \
    dpkg-deb -x /libc6.deb /extracted; \
    mkdir /runtime; \
    cp -a /extracted/usr/lib/x86_64-linux-gnu/*.so* /runtime/; \
    test -x /runtime/ld-linux-x86-64.so.2; \
    test -x /runtime/libc.so.6

FROM authelia/authelia:4.39.28@sha256:bd97cff4fcbf715b5ff1f9ae286afbe6033afce385302520b0368122d43a6f54

LABEL org.opencontainers.image.description="Authelia - open-source authentication and authorization server"

# Fail on a changed upstream base. Replace the loader and libraries together.
RUN --network=none --mount=type=bind,from=patched,source=/runtime,target=/patched \
    set -eu; \
    cd /usr/lib/x86_64-linux-gnu; \
    ./libc.so.6 | grep -F 'Ubuntu GLIBC 2.43-2ubuntu2.4)'; \
    for file in /patched/*; do test -f "${file##*/}"; done
COPY --from=patched /runtime/ /usr/lib/x86_64-linux-gnu/
RUN --network=none set -eu; \
    /usr/lib/x86_64-linux-gnu/libc.so.6 | grep -F 'Ubuntu GLIBC 2.43-2ubuntu2.9)'; \
    /app/authelia --version
