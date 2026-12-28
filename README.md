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
| [![published](./.github/badges/home-assistant.svg)](https://github.com/azman0101/homelab/actions/workflows/home-assistant.yml) | [home-assistant](./home-assistant) | Home Assistant - Open source home automation | v2026.12.2 | — | `ghcr.io/azman0101/home-assistant:v2026.12.2@sha256:62f4e78ce816294bd8871952f0bb3b4fa143551bcd4d8695d9a9b1b755f0eae9` |
| [![published](./.github/badges/mosquitto.svg)](https://github.com/azman0101/homelab/actions/workflows/mosquitto.yml) | [mosquitto](./mosquitto) | Eclipse Mosquitto MQTT broker | v2.1.4-alpine | — | `ghcr.io/azman0101/mosquitto:v2.1.4-alpine@sha256:32d18cceeee466c16ad12113596a65197ff14378c5d8fcbb33e0140339d4f6eb` |
| [![published](./.github/badges/frigate.svg)](https://github.com/azman0101/homelab/actions/workflows/frigate.yml) | [frigate](./frigate) | Frigate NVR - Network Video Recorder with local AI object detection | v0.18.4 | — | `ghcr.io/azman0101/frigate:v0.18.4@sha256:58fcc291a2fbd664031df970083122e47c37b838d5044874961831c4b0763d75` |
| [![published](./.github/badges/caddy.svg)](https://github.com/azman0101/homelab/actions/workflows/caddy.yml) | [caddy](./caddy) | Caddy web server with CrowdSec bouncer | v2.11.9 | — | `ghcr.io/azman0101/caddy:v2.11.9@sha256:a893fa508cedba9118e995aedde1b9d09c27b6590f366fe48c183db96fa51e95` |
| [![published](./.github/badges/crowdsec.svg)](https://github.com/azman0101/homelab/actions/workflows/crowdsec.yml) | [crowdsec](./crowdsec) | CrowdSec - collaborative security engine | v1.8.2 | — | `ghcr.io/azman0101/crowdsec:v1.8.2@sha256:4b5623f72355dc12f4eaab62f228750510de363f3224eb957197af7e26f73bbd` |
| [![published](./.github/badges/authelia.svg)](https://github.com/azman0101/homelab/actions/workflows/authelia.yml) | [authelia](./authelia) | Authelia - open-source authentication and authorization server | v4.39.28 | — | `ghcr.io/azman0101/authelia:v4.39.28@sha256:9c82ba04a5ac1d6b1580c3d508397899e9b21dcbb7f6016a238e0272b70af0bc` |
| [![published](./.github/badges/redis.svg)](https://github.com/azman0101/homelab/actions/workflows/redis.yml) | [redis](./redis) | Redis in-memory data store | v8.12.2-alpine | — | `ghcr.io/azman0101/redis:v8.12.2-alpine@sha256:8bb2af05682b78c611f365aea152ea2675db70e826e0aa97906cc9e8651784cb` |
| [![published](./.github/badges/postfix-relay.svg)](https://github.com/azman0101/homelab/actions/workflows/postfix-relay.yml) | [postfix-relay](./postfix-relay) | Postfix relay - lightweight mail relay | v1.2.17 | — | `ghcr.io/azman0101/postfix-relay:v1.2.17@sha256:83c177dfc024c2d9be556a0446d35df9d8c754c145cc673fe022916bac73e861` |
| [![published](./.github/badges/pihole.svg)](https://github.com/azman0101/homelab/actions/workflows/pihole.yml) | [pihole](./pihole) | Pi-hole - network-wide ad blocking | v2026.11.0 | — | `ghcr.io/azman0101/pihole:v2026.11.0@sha256:b822f32c5e0a011b5922135478596554cdd983142ef01da2b76aea20f67bb8c6` |
| [![published](./.github/badges/uptime-kuma.svg)](https://github.com/azman0101/homelab/actions/workflows/uptime-kuma.yml) | [uptime-kuma](./uptime-kuma) | Uptime Kuma - Self-hosted monitoring tool | v2.5.9 | — | `ghcr.io/azman0101/uptime-kuma:v2.5.9@sha256:c3e568cc9bff5e895b85e0ab4bbc042bd92e1ee8e272eeac7333e48362b28fb5` |
| [![published](./.github/badges/influxdb.svg)](https://github.com/azman0101/homelab/actions/workflows/influxdb.yml) | [influxdb](./influxdb) | InfluxDB - Open-source time-series database | v2.10.1-alpine | — | `ghcr.io/azman0101/influxdb:v2.10.1-alpine@sha256:1bb562a688e26dcf2e5bdb427d0c29cb56410ea0ef0b6ebd47d51064b5411a20` |
| [![published](./.github/badges/matterjs-server.svg)](https://github.com/azman0101/homelab/actions/workflows/matterjs-server.yml) | [matterjs-server](./matterjs-server) | Matter.js Server for Home Assistant | v1.6.2 | — | `ghcr.io/azman0101/matterjs-server:v1.6.2@sha256:3aa9bc488bccff316fce158066308249a3ebc372d65236cb515c8e71025f2973` |
| [![published](./.github/badges/portainer-ce.svg)](https://github.com/azman0101/homelab/actions/workflows/portainer-ce.yml) | [portainer-ce](./portainer-ce) | Portainer Community Edition | v2.45.4 | — | `ghcr.io/azman0101/portainer-ce:v2.45.4@sha256:74bf8c0c01d54b8adabbb43a3ac5ecd056d957c7ae020bc88bc893ed75725dd8` |
| [![published](./.github/badges/changedetection.svg)](https://github.com/azman0101/homelab/actions/workflows/changedetection.yml) | [changedetection](./changedetection) | Website change detection | v0.70.3 | — | `ghcr.io/azman0101/changedetection:v0.70.3@sha256:0d3fb9b4c18120c925ae69df614d96e239c7d6e65c90e485ba7fc80f89a18be5` |

- **Built & Published badge**: latest workflow run across all branches and tags, including manual publications. Generated from the GitHub Actions API when a publication workflow starts or completes, with an hourly refresh. Green means success; red means failure; yellow means queued or running. Click a badge to open its workflow history.
- **Published**: tag currently pushed to GHCR. **Pending**: version declared in the Dockerfile but not built yet (`—` when up to date).
- **Pull reference**: copy-paste address (`tag` + `digest`) of the published image. These columns are maintained by the workflows, don't edit them by hand.

## Quick verify any image

```bash
cosign verify ghcr.io/<owner>/<image>:latest \
  --certificate-identity-regexp="https://github.com/<owner>/homelab" \
  --certificate-oidc-issuer="https://token.actions.githubusercontent.com"
```
