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
| [![published](./.github/badges/home-assistant.svg)](https://github.com/azman0101/homelab/actions/workflows/home-assistant.yml) | [home-assistant](./home-assistant) | Home Assistant - Open source home automation | v2026.12.2 | — | `ghcr.io/azman0101/home-assistant:v2026.12.2@sha256:8ce9162e8383ddcc2ce1b143c98bbcd7cf931d0f6ae243f1112fb297603069df` |
| [![published](./.github/badges/mosquitto.svg)](https://github.com/azman0101/homelab/actions/workflows/mosquitto.yml) | [mosquitto](./mosquitto) | Eclipse Mosquitto MQTT broker | v2.1.4-alpine | — | `ghcr.io/azman0101/mosquitto:v2.1.4-alpine@sha256:eea012680a3a999df5753835eab63de05a7762d5443ec4831151d3077811be39` |
| [![published](./.github/badges/frigate.svg)](https://github.com/azman0101/homelab/actions/workflows/frigate.yml) | [frigate](./frigate) | Frigate NVR - Network Video Recorder with local AI object detection | v0.18.4 | — | `ghcr.io/azman0101/frigate:v0.18.4@sha256:29f3cf578cfc61cdada28a8505be93c0329b552393be004ec06645982c491aa4` |
| [![published](./.github/badges/caddy.svg)](https://github.com/azman0101/homelab/actions/workflows/caddy.yml) | [caddy](./caddy) | Caddy web server with CrowdSec bouncer | v2.11.9 | — | `ghcr.io/azman0101/caddy:v2.11.9@sha256:24ac936f6f0cf3cb6587d6570455ff0b0d85cecafee5e263481c846ed11df3d2` |
| [![published](./.github/badges/crowdsec.svg)](https://github.com/azman0101/homelab/actions/workflows/crowdsec.yml) | [crowdsec](./crowdsec) | CrowdSec - collaborative security engine | v1.8.3 | — | `ghcr.io/azman0101/crowdsec:v1.8.3@sha256:23a9d8821dd33599c757446efc9175d16aa96bc9c77e7bae619c5f3d6eae47e8` |
| [![published](./.github/badges/authelia.svg)](https://github.com/azman0101/homelab/actions/workflows/authelia.yml) | [authelia](./authelia) | Authelia - open-source authentication and authorization server | v4.39.28 | — | `ghcr.io/azman0101/authelia:v4.39.28@sha256:cdf31b1757d195779bfd31b34ac0a4fd2230bcf6ede63cd0a1bcad6aec9ae278` |
| [![published](./.github/badges/redis.svg)](https://github.com/azman0101/homelab/actions/workflows/redis.yml) | [redis](./redis) | Redis in-memory data store | v8.12.2-alpine | — | `ghcr.io/azman0101/redis:v8.12.2-alpine@sha256:8295ea35578b44f5fa6dfb4b8b9dff43375416caab3a26d9490fe2b6bc79c9ba` |
| [![published](./.github/badges/postfix-relay.svg)](https://github.com/azman0101/homelab/actions/workflows/postfix-relay.yml) | [postfix-relay](./postfix-relay) | Postfix relay - lightweight mail relay | v1.2.17 | — | `ghcr.io/azman0101/postfix-relay:v1.2.17@sha256:ba1edc044d9aa3c49bd5b05b74a44069bbef418c085768dd48d67b9fec3c96c8` |
| [![published](./.github/badges/pihole.svg)](https://github.com/azman0101/homelab/actions/workflows/pihole.yml) | [pihole](./pihole) | Pi-hole - network-wide ad blocking | v2026.12.0 | — | `ghcr.io/azman0101/pihole:v2026.12.0@sha256:821adcb028086026d65cf4c0358a09266007d4c682723d24a661473301859763` |
| [![published](./.github/badges/uptime-kuma.svg)](https://github.com/azman0101/homelab/actions/workflows/uptime-kuma.yml) | [uptime-kuma](./uptime-kuma) | Uptime Kuma - Self-hosted monitoring tool | v2.5.9 | — | `ghcr.io/azman0101/uptime-kuma:v2.5.9@sha256:3db7b79edab55cc37c08d7af2e33d5aa5754a4bc3010f6e3f2b38ea1f0e231b1` |
| [![published](./.github/badges/influxdb.svg)](https://github.com/azman0101/homelab/actions/workflows/influxdb.yml) | [influxdb](./influxdb) | InfluxDB - Open-source time-series database | v2.10.1-alpine | — | `ghcr.io/azman0101/influxdb:v2.10.1-alpine@sha256:39d079aa7efc0e3000d424c5ae1bd636f4a60b582d7222781cc9782d0c0e6b7b` |
| [![published](./.github/badges/matterjs-server.svg)](https://github.com/azman0101/homelab/actions/workflows/matterjs-server.yml) | [matterjs-server](./matterjs-server) | Matter.js Server for Home Assistant | v1.6.2 | — | `ghcr.io/azman0101/matterjs-server:v1.6.2@sha256:27cb81e42eee02e0a9400f5698d206d429ca5cfcdb5e932889c581b4986cbacb` |
| [![published](./.github/badges/portainer-ce.svg)](https://github.com/azman0101/homelab/actions/workflows/portainer-ce.yml) | [portainer-ce](./portainer-ce) | Portainer Community Edition | v2.45.6 | — | `ghcr.io/azman0101/portainer-ce:v2.45.6@sha256:5cff7bed0a83dcb36f87c3258df974af11b9917bf61f54db3faac7a5da7f6f7a` |
| [![published](./.github/badges/changedetection.svg)](https://github.com/azman0101/homelab/actions/workflows/changedetection.yml) | [changedetection](./changedetection) | Website change detection | v0.70.3 | — | `ghcr.io/azman0101/changedetection:v0.70.3@sha256:9a9d2dac8d4d2aeaeaf95d4337ab456431a167dde8f84c5479eaa7d53cf382b4` |

- **Built & Published badge**: latest workflow run across all branches and tags, including manual publications. Generated from the GitHub Actions API when a publication workflow starts or completes, with an hourly refresh. Green means success; red means failure; yellow means queued or running. Click a badge to open its workflow history.
- **Published**: tag currently pushed to GHCR. **Pending**: version declared in the Dockerfile but not built yet (`—` when up to date).
- **Pull reference**: copy-paste address (`tag` + `digest`) of the published image. These columns are maintained by the workflows, don't edit them by hand.

## Quick verify any image

```bash
cosign verify ghcr.io/<owner>/<image>:latest \
  --certificate-identity-regexp="https://github.com/<owner>/homelab" \
  --certificate-oidc-issuer="https://token.actions.githubusercontent.com"
```
