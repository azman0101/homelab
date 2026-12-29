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
| [![published](./.github/badges/home-assistant.svg)](https://github.com/azman0101/homelab/actions/workflows/home-assistant.yml) | [home-assistant](./home-assistant) | Home Assistant - Open source home automation | v2026.12.2 | v2026.12.4 | `ghcr.io/azman0101/home-assistant:v2026.12.2@sha256:03e82112d9a1c0bd84309e897084aa0e38a19380c20b4b6faf1ad3256abbe321` |
| [![published](./.github/badges/mosquitto.svg)](https://github.com/azman0101/homelab/actions/workflows/mosquitto.yml) | [mosquitto](./mosquitto) | Eclipse Mosquitto MQTT broker | v2.1.4-alpine | — | `ghcr.io/azman0101/mosquitto:v2.1.4-alpine@sha256:a3c276a0f14d3540734dea132446a4669ea9c3930b917daf1a480516c1397034` |
| [![published](./.github/badges/frigate.svg)](https://github.com/azman0101/homelab/actions/workflows/frigate.yml) | [frigate](./frigate) | Frigate NVR - Network Video Recorder with local AI object detection | v0.18.4 | — | `ghcr.io/azman0101/frigate:v0.18.4@sha256:73712e50e99c758c0b3afeb9c91c2c9ebdc90e933e53f80f86a508e2ed8731a8` |
| [![published](./.github/badges/caddy.svg)](https://github.com/azman0101/homelab/actions/workflows/caddy.yml) | [caddy](./caddy) | Caddy web server with CrowdSec bouncer | v2.11.9 | — | `ghcr.io/azman0101/caddy:v2.11.9@sha256:c29481aaca3d3af54702594c4570e4fd1035168ee9999723e821a305797ef5c4` |
| [![published](./.github/badges/crowdsec.svg)](https://github.com/azman0101/homelab/actions/workflows/crowdsec.yml) | [crowdsec](./crowdsec) | CrowdSec - collaborative security engine | v1.8.3 | — | `ghcr.io/azman0101/crowdsec:v1.8.3@sha256:371526a13b22450c87edb03d153758a304309326b885add92fcd8e499ae16fc5` |
| [![published](./.github/badges/authelia.svg)](https://github.com/azman0101/homelab/actions/workflows/authelia.yml) | [authelia](./authelia) | Authelia - open-source authentication and authorization server | v4.39.28 | — | `ghcr.io/azman0101/authelia:v4.39.28@sha256:cb66658451c7f3d930a279addd65039ef100e7b04fb53684d0ab195f223dee3b` |
| [![published](./.github/badges/redis.svg)](https://github.com/azman0101/homelab/actions/workflows/redis.yml) | [redis](./redis) | Redis in-memory data store | v8.12.2-alpine | — | `ghcr.io/azman0101/redis:v8.12.2-alpine@sha256:eda1fa7379e2508c800e38526bce9d6c0ce851750c003a6436e71a1cf46a6b66` |
| [![published](./.github/badges/postfix-relay.svg)](https://github.com/azman0101/homelab/actions/workflows/postfix-relay.yml) | [postfix-relay](./postfix-relay) | Postfix relay - lightweight mail relay | v1.2.17 | — | `ghcr.io/azman0101/postfix-relay:v1.2.17@sha256:1c94222cc00d57f06cf7a54d28bd69d9ac415d28c5e5ceffe9a563db69b959a2` |
| [![published](./.github/badges/pihole.svg)](https://github.com/azman0101/homelab/actions/workflows/pihole.yml) | [pihole](./pihole) | Pi-hole - network-wide ad blocking | v2026.12.0 | — | `ghcr.io/azman0101/pihole:v2026.12.0@sha256:8ad4c300e28703f4e425af3d20dbf2b053882b4cd8e65399c296a9247bab803a` |
| [![published](./.github/badges/uptime-kuma.svg)](https://github.com/azman0101/homelab/actions/workflows/uptime-kuma.yml) | [uptime-kuma](./uptime-kuma) | Uptime Kuma - Self-hosted monitoring tool | v2.5.9 | — | `ghcr.io/azman0101/uptime-kuma:v2.5.9@sha256:65ed91c4622cc1a6ef18515f60499eb915f1c4ab607e71a054ffb9a291d0bcc6` |
| [![published](./.github/badges/influxdb.svg)](https://github.com/azman0101/homelab/actions/workflows/influxdb.yml) | [influxdb](./influxdb) | InfluxDB - Open-source time-series database | v2.10.3-alpine | — | `ghcr.io/azman0101/influxdb:v2.10.3-alpine@sha256:713b291fd27a5a5f3a46df5ad61c6137f0ab93dea18a4a2625b0c9743f575b3d` |
| [![published](./.github/badges/matterjs-server.svg)](https://github.com/azman0101/homelab/actions/workflows/matterjs-server.yml) | [matterjs-server](./matterjs-server) | Matter.js Server for Home Assistant | v1.6.2 | — | `ghcr.io/azman0101/matterjs-server:v1.6.2@sha256:1ccc82c0682d01cb32db23b4caf3e9821d79dff27a62556995dd0a62ab4a1a6f` |
| [![published](./.github/badges/portainer-ce.svg)](https://github.com/azman0101/homelab/actions/workflows/portainer-ce.yml) | [portainer-ce](./portainer-ce) | Portainer Community Edition | v2.45.6 | — | `ghcr.io/azman0101/portainer-ce:v2.45.6@sha256:b5b80089ae70126b79a70b814be012ff1494f139eb3b74f028ae043ef06672a2` |
| [![published](./.github/badges/changedetection.svg)](https://github.com/azman0101/homelab/actions/workflows/changedetection.yml) | [changedetection](./changedetection) | Website change detection | v0.70.3 | — | `ghcr.io/azman0101/changedetection:v0.70.3@sha256:804ee9858aad58c7f2c23cc2494afa42adc638bd32cc5958c24e063448827255` |

- **Built & Published badge**: latest workflow run across all branches and tags, including manual publications. Generated from the GitHub Actions API when a publication workflow starts or completes, with an hourly refresh. Green means success; red means failure; yellow means queued or running. Click a badge to open its workflow history.
- **Published**: tag currently pushed to GHCR. **Pending**: version declared in the Dockerfile but not built yet (`—` when up to date).
- **Pull reference**: copy-paste address (`tag` + `digest`) of the published image. These columns are maintained by the workflows, don't edit them by hand.

## Quick verify any image

```bash
cosign verify ghcr.io/<owner>/<image>:latest \
  --certificate-identity-regexp="https://github.com/<owner>/homelab" \
  --certificate-oidc-issuer="https://token.actions.githubusercontent.com"
```
