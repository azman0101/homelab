# Portainer Community Edition

## Upstream image

```
portainer/portainer-ce:2.45.6@sha256:5f54937b7cd8db38d917f529153ad77bdd79752fc6beef9b34b45c6ef305ab9f
```

Published as `ghcr.io/azman0101/portainer-ce:v2.45.3@sha256:<published-digest>`.
Use the complete reference recorded in the root README after publication.
The image preserves upstream files, entrypoint and defaults. No deployment data
or credentials are included.

## Validation

The pull-request workflow builds this image, runs the smoke check and scans
fixable HIGH/CRITICAL findings with Trivy. Main publication uses the existing
shared build, structure-test, SBOM, provenance and Cosign pipeline.

Back up `portainer_data` with Portainer stopped before upgrading. Database
migrations require the matching pre-upgrade data backup for rollback. Preserve
the existing volume, Docker socket and published ports when recreating the server.
