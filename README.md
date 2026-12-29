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
| [![published](./.github/badges/home-assistant.svg)](https://github.com/azman0101/homelab/actions/workflows/home-assistant.yml) | [home-assistant](./home-assistant) | Home Assistant - Open source home automation | v2026.12.2 | — | `ghcr.io/azman0101/home-assistant:v2026.12.2@sha256:bec84b1e6b5ce16aa850b336580eab2c8eef5fa9a81a6d0c49586bdfe872858c` |
| [![published](./.github/badges/mosquitto.svg)](https://github.com/azman0101/homelab/actions/workflows/mosquitto.yml) | [mosquitto](./mosquitto) | Eclipse Mosquitto MQTT broker | v2.1.4-alpine | — | `ghcr.io/azman0101/mosquitto:v2.1.4-alpine@sha256:dc44d0dab8d6c36acfd4c80c7019b2e4c50e38307bf931015f57bc3e85e44cb3` |
| [![published](./.github/badges/frigate.svg)](https://github.com/azman0101/homelab/actions/workflows/frigate.yml) | [frigate](./frigate) | Frigate NVR - Network Video Recorder with local AI object detection | v0.18.4 | — | `ghcr.io/azman0101/frigate:v0.18.4@sha256:58fcc291a2fbd664031df970083122e47c37b838d5044874961831c4b0763d75` |
| [![published](./.github/badges/caddy.svg)](https://github.com/azman0101/homelab/actions/workflows/caddy.yml) | [caddy](./caddy) | Caddy web server with CrowdSec bouncer | v2.11.9 | — | `ghcr.io/azman0101/caddy:v2.11.9@sha256:a893fa508cedba9118e995aedde1b9d09c27b6590f366fe48c183db96fa51e95` |
| [![published](./.github/badges/crowdsec.svg)](https://github.com/azman0101/homelab/actions/workflows/crowdsec.yml) | [crowdsec](./crowdsec) | CrowdSec - collaborative security engine | v1.8.2 | — | `ghcr.io/azman0101/crowdsec:v1.8.2@sha256:4b5623f72355dc12f4eaab62f228750510de363f3224eb957197af7e26f73bbd` |
| [![published](./.github/badges/authelia.svg)](https://github.com/azman0101/homelab/actions/workflows/authelia.yml) | [authelia](./authelia) | Authelia - open-source authentication and authorization server | v4.39.28 | — | `ghcr.io/azman0101/authelia:v4.39.28@sha256:9c82ba04a5ac1d6b1580c3d508397899e9b21dcbb7f6016a238e0272b70af0bc` |
| [![published](./.github/badges/redis.svg)](https://github.com/azman0101/homelab/actions/workflows/redis.yml) | [redis](./redis) | Redis in-memory data store | v8.12.2-alpine | — | `ghcr.io/azman0101/redis:v8.12.2-alpine@sha256:a9d7202623b9d06e7f420fa676309d0baebb3fdd35a9ef73290c4c458e41dd0f` |
| [![published](./.github/badges/postfix-relay.svg)](https://github.com/azman0101/homelab/actions/workflows/postfix-relay.yml) | [postfix-relay](./postfix-relay) | Postfix relay - lightweight mail relay | v1.2.17 | — | `ghcr.io/azman0101/postfix-relay:v1.2.17@sha256:8027daef6a470649cac67afba63b354cb0005da8e391b2315ac54ee81d18f872` |
| [![published](./.github/badges/pihole.svg)](https://github.com/azman0101/homelab/actions/workflows/pihole.yml) | [pihole](./pihole) | Pi-hole - network-wide ad blocking | v2026.11.0 | v2026.12.0 | `ghcr.io/azman0101/pihole:v2026.11.0@sha256:6328c7864ad63d75bb3e67b5ba3de6e389dfd709beccaa676a300aa4da2e7059` |
| [![published](./.github/badges/uptime-kuma.svg)](https://github.com/azman0101/homelab/actions/workflows/uptime-kuma.yml) | [uptime-kuma](./uptime-kuma) | Uptime Kuma - Self-hosted monitoring tool | v2.5.9 | — | `ghcr.io/azman0101/uptime-kuma:v2.5.9@sha256:c98169cee398419099d7f2338615bd98799fd54b6b225fc724f6affbcc74921a` |
| [![published](./.github/badges/influxdb.svg)](https://github.com/azman0101/homelab/actions/workflows/influxdb.yml) | [influxdb](./influxdb) | InfluxDB - Open-source time-series database | v2.10.1-alpine | — | `ghcr.io/azman0101/influxdb:v2.10.1-alpine@sha256:35924ad5f2866ebe48c03a482cba495dde730cfead5d9ea0d2ee92d62db49628` |
| [![published](./.github/badges/matterjs-server.svg)](https://github.com/azman0101/homelab/actions/workflows/matterjs-server.yml) | [matterjs-server](./matterjs-server) | Matter.js Server for Home Assistant | v1.6.2 | — | `ghcr.io/azman0101/matterjs-server:v1.6.2@sha256:1f41c3de0cec9a0894e3df4259d00aaaa087fab156151a047988b62ace035fed` |
| [![published](./.github/badges/portainer-ce.svg)](https://github.com/azman0101/homelab/actions/workflows/portainer-ce.yml) | [portainer-ce](./portainer-ce) | Portainer Community Edition | v2.45.4 | v2.45.6 | `ghcr.io/azman0101/portainer-ce:v2.45.4@sha256:4031b15c6a1e89c006b07c15dcf92b8c932dd8280749569d8cee6b227dbfb01d` |
| [![published](./.github/badges/changedetection.svg)](https://github.com/azman0101/homelab/actions/workflows/changedetection.yml) | [changedetection](./changedetection) | Website change detection | v0.70.3 | — | `ghcr.io/azman0101/changedetection:v0.70.3@sha256:a32f6d16840b3eb06d14168bd5b84cb7aeb0e24c6d3734cc0b9bfdf833b1ccb6` |

- **Built & Published badge**: latest workflow run across all branches and tags, including manual publications. Generated from the GitHub Actions API when a publication workflow starts or completes, with an hourly refresh. Green means success; red means failure; yellow means queued or running. Click a badge to open its workflow history.
- **Published**: tag currently pushed to GHCR. **Pending**: version declared in the Dockerfile but not built yet (`—` when up to date).
- **Pull reference**: copy-paste address (`tag` + `digest`) of the published image. These columns are maintained by the workflows, don't edit them by hand.

## Quick verify any image

```bash
cosign verify ghcr.io/<owner>/<image>:latest \
  --certificate-identity-regexp="https://github.com/<owner>/homelab" \
  --certificate-oidc-issuer="https://token.actions.githubusercontent.com"
```
