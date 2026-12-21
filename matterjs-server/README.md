# Matter.js Server

This linux/amd64 image runs the [Open Home Foundation Matter.js Server](https://github.com/matter-js/matterjs-server) alongside Home Assistant Container. The upstream team provides the [standalone container](https://github.com/matter-js/matterjs-server/blob/v1.6.2/docs/docker.md) without official Home Assistant support.

## Before deployment

- Wait for the PR embargo and review the structure tests, isolated smoke test and Trivy output. The shared scanner reports findings without failing the build. After publication, verify the homelab signature and provenance and deploy the exact published digest.
- Use host networking on the same host as Home Assistant. The WebSocket API grants control of the fabric. Keep the loopback binding and use `ws://127.0.0.1:5580/ws`. Do not publish the port or proxy it. Other processes sharing the host network can also connect.
- Use a dedicated persistent directory at `/data`, owned by UID and GID 1000 with mode 0700. Encrypt backups of this directory. Keep an offline copy before upgrades. Restore the matching data and image together if rollback is needed.
- Keep the non-root user. Start without privileged mode, a Docker socket, host D-Bus or a Bluetooth adapter. Use a phone for commissioning. Check ping and health after deployment.
- Select the LAN interface with `PRIMARY_INTERFACE` when needed. Check [IPv6 and multicast requirements](https://github.com/matter-js/matterjs-server/blob/v1.6.2/docs/os_requirements.md), including the route to the Thread mesh via the border router. A healthy WebSocket alone cannot establish Thread connectivity.

## Updating

The parent is pinned by version and OCI index digest. Match the amd64 manifest and build provenance against the upstream release each time. The homelab signature covers the downstream build only.

The image removes npm and npx because the entrypoint calls Node directly. Three temporary Debian security packages address CVE-2026-124851 and CVE-2026-150246. Check SHA-256 against signed Debian trixie-security package metadata. The offline install skips newer installed versions. Remove the fixes stage when upstream carries the fixes. A retired URL or changed digest must stop the build until reviewed.

The smoke test checks identity, package versions, storage access, HTTP health and the TCP listener on an internal Docker network with disposable storage. Hardware commissioning and persistence across restarts require a separate deployment test.
