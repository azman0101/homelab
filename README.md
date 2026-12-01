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
| [![published](./.github/badges/mosquitto.svg)](https://github.com/azman0101/homelab/actions/workflows/mosquitto.yml) | [mosquitto](./mosquitto) | Eclipse Mosquitto MQTT broker | v2.1.4-alpine | — | `ghcr.io/azman0101/mosquitto:v2.1.4-alpine@sha256:b359a6c1e942c5c5df68adc90c8b918343bd5a36bf0d3ce996f152374cf8e885` |
| [![published](./.github/badges/frigate.svg)](https://github.com/azman0101/homelab/actions/workflows/frigate.yml) | [frigate](./frigate) | Frigate NVR - Network Video Recorder with local AI object detection | v0.18.3 | — | `ghcr.io/azman0101/frigate:v0.18.3@sha256:c2c72d313e6fee52888eb5d03dffbebc665ca3c0f7f2ff805f7fc39bda807ed3` |
| [![published](./.github/badges/caddy.svg)](https://github.com/azman0101/homelab/actions/workflows/caddy.yml) | [caddy](./caddy) | Caddy web server with CrowdSec bouncer | v2.11.9 | — | `ghcr.io/azman0101/caddy:v2.11.9@sha256:5ddd26d16adb1574e4a68fc87cce97958c763e131f5b4996043b112be0134882` |
| [![published](./.github/badges/crowdsec.svg)](https://github.com/azman0101/homelab/actions/workflows/crowdsec.yml) | [crowdsec](./crowdsec) | CrowdSec - collaborative security engine | v1.8.2 | — | `ghcr.io/azman0101/crowdsec:v1.8.2@sha256:c36483600c73e3bff4b39f08adcd5394e6334258466823e4ee6ba88b1275d13b` |
| [![published](./.github/badges/authelia.svg)](https://github.com/azman0101/homelab/actions/workflows/authelia.yml) | [authelia](./authelia) | Authelia - open-source authentication and authorization server | v4.39.28 | — | `ghcr.io/azman0101/authelia:v4.39.28@sha256:6789d867bd9a05f111020f25231449c62638d8b303fdd0bddee2813547c64a2b` |
| [![published](./.github/badges/redis.svg)](https://github.com/azman0101/homelab/actions/workflows/redis.yml) | [redis](./redis) | Redis in-memory data store | v8.10.3-alpine | — | `ghcr.io/azman0101/redis:v8.10.3-alpine@sha256:c0fc7e4c54396991215a8b190f79b6a2638a2bfedf939cd2599bb41e684119ad` |
| [![published](./.github/badges/postfix-relay.svg)](https://github.com/azman0101/homelab/actions/workflows/postfix-relay.yml) | [postfix-relay](./postfix-relay) | Postfix relay - lightweight mail relay | v1.2.17 | — | `ghcr.io/azman0101/postfix-relay:v1.2.17@sha256:2da983261cdc24ec7cce8cf6fc4c4e585d6060900a4b8fccac5d6d4dc29b6a97` |
| [![published](./.github/badges/pihole.svg)](https://github.com/azman0101/homelab/actions/workflows/pihole.yml) | [pihole](./pihole) | Pi-hole - network-wide ad blocking | v2026.11.0 | — | `ghcr.io/azman0101/pihole:v2026.11.0@sha256:5e88d3171127e6ba8584ea08a2aa607c580820d3bf1ef7ac1496a0ada666fa86` |
| [![published](./.github/badges/uptime-kuma.svg)](https://github.com/azman0101/homelab/actions/workflows/uptime-kuma.yml) | [uptime-kuma](./uptime-kuma) | Uptime Kuma - Self-hosted monitoring tool | v2.5.9 | — | `ghcr.io/azman0101/uptime-kuma:v2.5.9@sha256:0134bdca530faae40d1dde3d5793af6ac20a0a720f2af2cea5875d649f5d0629` |
| [![published](./.github/badges/influxdb.svg)](https://github.com/azman0101/homelab/actions/workflows/influxdb.yml) | [influxdb](./influxdb) | InfluxDB - Open-source time-series database | v2.9.1-alpine | v2.10.1-alpine | `ghcr.io/azman0101/influxdb:v2.9.1-alpine@sha256:2064a7a82121e8df83bd10e5af0471f1e8dff0c11204e495e670704a3e9490a0` |
| [![published](./.github/badges/portainer-ce.svg)](https://github.com/azman0101/homelab/actions/workflows/portainer-ce.yml) | [portainer-ce](./portainer-ce) | Portainer Community Edition | v2.45.3 | v2.45.4 | `ghcr.io/azman0101/portainer-ce:v2.45.3@sha256:db8ece47961d098ab5e04cd2fdccb5c9f0598b9db86079a1f3638b665a85da44` |
| [![published](./.github/badges/changedetection.svg)](https://github.com/azman0101/homelab/actions/workflows/changedetection.yml) | [changedetection](./changedetection) | Website change detection | v0.70.3 | — | `ghcr.io/azman0101/changedetection:v0.70.3@sha256:5d4c4538f153fdb5e67b5599b714822bf1d07988c85cecb62c08df65a1189a5c` |

- **Built & Published badge**: latest workflow run across all branches and tags, including manual publications. Generated from the GitHub Actions API when a publication workflow starts or completes, with an hourly refresh. Green means success; red means failure; yellow means queued or running. Click a badge to open its workflow history.
- **Published**: tag currently pushed to GHCR. **Pending**: version declared in the Dockerfile but not built yet (`—` when up to date).
- **Pull reference**: copy-paste address (`tag` + `digest`) of the published image. These columns are maintained by the workflows, don't edit them by hand.

## Quick verify any image

```bash
cosign verify ghcr.io/<owner>/<image>:latest \
  --certificate-identity-regexp="https://github.com/<owner>/homelab" \
  --certificate-oidc-issuer="https://token.actions.githubusercontent.com"
```
