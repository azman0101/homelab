# Homelab Images

Signed, SBOM-attested, and Trivy-scanned container images for homelab use.

Every image in this repository is:
- 🔒 Built from **digest-pinned** upstream images
- 📋 Equipped with a **SBOM** (CycloneDX + SPDX)
- 🔏 **Signed** with Sigstore/Cosign (keyless, GitHub OIDC)
- 🛡️ **SLSA provenance** verified on every build
- 🔬 **Trivy-scanned** — results visible in the GitHub Security tab

## Images

Les PR modifiant la supply chain sont placées en **Draft sous embargo de 4 jours**,
sans build ni scan de leur contenu avant la levée.
Voir la [politique d'embargo](./docs/embargo.md).

| Built & Published | Image | Description | Published | Pending | Pull reference (`tag@digest`) |
|---|---|---|---|---|---|
| [![published](./.github/badges/home-assistant.svg)](https://github.com/azman0101/homelab/actions/workflows/home-assistant.yml) | [home-assistant](./home-assistant) | Home Assistant - Open source home automation | v2026.11.3 | — | `ghcr.io/azman0101/home-assistant:v2026.11.3@sha256:1372808c01e8f369108cdd80f0f846620876603b2a44517dea2d5556fbc34d5e` |
| [![published](./.github/badges/mosquitto.svg)](https://github.com/azman0101/homelab/actions/workflows/mosquitto.yml) | [mosquitto](./mosquitto) | Eclipse Mosquitto MQTT broker | v2.1.4-alpine | — | `ghcr.io/azman0101/mosquitto:v2.1.4-alpine@sha256:e1895f1dfa8c4680afb018bdf95a5fc86da12b5ecfb3e84d4cb7d9b25d086f28` |
| [![published](./.github/badges/frigate.svg)](https://github.com/azman0101/homelab/actions/workflows/frigate.yml) | [frigate](./frigate) | Frigate NVR - Network Video Recorder with local AI object detection | v0.18.3 | — | `ghcr.io/azman0101/frigate:v0.18.3@sha256:c2c72d313e6fee52888eb5d03dffbebc665ca3c0f7f2ff805f7fc39bda807ed3` |
| [![published](./.github/badges/caddy.svg)](https://github.com/azman0101/homelab/actions/workflows/caddy.yml) | [caddy](./caddy) | Caddy web server with CrowdSec bouncer | v2.11.9 | — | `ghcr.io/azman0101/caddy:v2.11.9@sha256:07cfec3a06ee41e682d5fbc91f0947b7b1289c10b35777626972902b419bf742` |
| [![published](./.github/badges/crowdsec.svg)](https://github.com/azman0101/homelab/actions/workflows/crowdsec.yml) | [crowdsec](./crowdsec) | CrowdSec - collaborative security engine | v1.8.2 | — | `ghcr.io/azman0101/crowdsec:v1.8.2@sha256:94bd2d9c0cbb85655ff1d891857bf776cf968cfa11ac169c7f4f4759ed3917f7` |
| [![published](./.github/badges/authelia.svg)](https://github.com/azman0101/homelab/actions/workflows/authelia.yml) | [authelia](./authelia) | Authelia - open-source authentication and authorization server | v4.39.28 | — | `ghcr.io/azman0101/authelia:v4.39.28@sha256:4fdd1711a0123096172404782ff2f39ed466991841f7362ff5120dc2a06283bf` |
| [![published](./.github/badges/redis.svg)](https://github.com/azman0101/homelab/actions/workflows/redis.yml) | [redis](./redis) | Redis in-memory data store | v8.12.0-alpine | — | `ghcr.io/azman0101/redis:v8.12.0-alpine@sha256:479c3c036aefde68ca3858c93cc26e3ecb8d9df5b8168242fc3d0a61081afc85` |
| [![published](./.github/badges/postfix-relay.svg)](https://github.com/azman0101/homelab/actions/workflows/postfix-relay.yml) | [postfix-relay](./postfix-relay) | Postfix relay - lightweight mail relay | v1.2.17 | — | `ghcr.io/azman0101/postfix-relay:v1.2.17@sha256:619a9271c2d6b859c304ca205e22441cf6ec2d39efffb5710fdaa7413c76c9ef` |
| [![published](./.github/badges/pihole.svg)](https://github.com/azman0101/homelab/actions/workflows/pihole.yml) | [pihole](./pihole) | Pi-hole - network-wide ad blocking | v2026.11.0 | — | `ghcr.io/azman0101/pihole:v2026.11.0@sha256:8526dcd70f0a08d86be8ed7414fece6ab286d5ee0a458ae5adacdc05dff1a748` |
| [![published](./.github/badges/uptime-kuma.svg)](https://github.com/azman0101/homelab/actions/workflows/uptime-kuma.yml) | [uptime-kuma](./uptime-kuma) | Uptime Kuma - Self-hosted monitoring tool | v2.5.9 | — | `ghcr.io/azman0101/uptime-kuma:v2.5.9@sha256:0134bdca530faae40d1dde3d5793af6ac20a0a720f2af2cea5875d649f5d0629` |
| [![published](./.github/badges/influxdb.svg)](https://github.com/azman0101/homelab/actions/workflows/influxdb.yml) | [influxdb](./influxdb) | InfluxDB - Open-source time-series database | v2.10.1-alpine | — | `ghcr.io/azman0101/influxdb:v2.10.1-alpine@sha256:8286f3116302e47bc5c0cf9687aee495ac768c99266d0f6887b937e42709d1d3` |
| [![published](./.github/badges/portainer-ce.svg)](https://github.com/azman0101/homelab/actions/workflows/portainer-ce.yml) | [portainer-ce](./portainer-ce) | Portainer Community Edition | v2.45.4 | — | `ghcr.io/azman0101/portainer-ce:v2.45.4@sha256:b4e7feabc4da486c093b388021b1a3044687bf01ca854c8f73dbcf3c2a00a1ec` |
| [![published](./.github/badges/changedetection.svg)](https://github.com/azman0101/homelab/actions/workflows/changedetection.yml) | [changedetection](./changedetection) | Website change detection | v0.70.3 | — | `ghcr.io/azman0101/changedetection:v0.70.3@sha256:334327045b434bf9869e794abc386355b7352d3afe46a180bbaaa21fe5bc9ab1` |

- **Built & Published badge**: latest workflow run across all branches and tags, including manual publications. Generated from the GitHub Actions API when a publication workflow starts or completes, with an hourly refresh. Green means success; red means failure; yellow means queued or running. Click a badge to open its workflow history.
- **Published**: tag currently pushed to GHCR. **Pending**: version declared in the Dockerfile but not built yet (`—` when up to date).
- **Pull reference**: copy-paste address (`tag` + `digest`) of the published image. These columns are maintained by the workflows, don't edit them by hand.

## Quick verify any image

```bash
cosign verify ghcr.io/<owner>/<image>:latest \
  --certificate-identity-regexp="https://github.com/<owner>/homelab" \
  --certificate-oidc-issuer="https://token.actions.githubusercontent.com"
```
