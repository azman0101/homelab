#!/usr/bin/env bash
# Run only in PR validation, on an isolated network with disposable fabric data.
set -euo pipefail
image=${1:?expected image reference}
test "$(docker image inspect --format '{{.Config.User}}' "$image")" = 1000:1000
network="matter-test-$$"
docker network create --internal --ipv6 "$network" >/dev/null
cleanup() {
  if [[ -n ${cid:-} ]]; then docker rm -fv "$cid" >/dev/null; fi
  docker network rm "$network" >/dev/null
}
trap cleanup EXIT
cid=$(docker run -d --network "$network" --security-opt no-new-privileges \
  --tmpfs /data:rw,uid=1000,gid=1000,mode=0700 "$image")
docker exec "$cid" sh -ec '
  test "$(id -u)" = 1000
  test -w /data
  if command -v npm || command -v npx; then exit 1; fi
  dpkg --compare-versions "$(dpkg-query -W -f="\${Version}" libzstd1)" ge 1.5.7+dfsg-1+deb13u1
  for pkg in login.defs passwd; do
    dpkg --compare-versions "$(dpkg-query -W -f="\${Version}" "$pkg")" ge 1:4.17.5-0+deb13u1
  done
'
for attempt in {1..60}; do
  if docker exec "$cid" /usr/local/bin/healthcheck.sh >/dev/null 2>&1; then
    # 5580 is 15CC in hexadecimal. Reject every listener except IPv4 loopback.
    docker exec "$cid" awk '$4=="0A" && $2 ~ /:15CC$/ {seen++; if ($2!="0100007F:15CC") bad++} END {exit !(seen==1 && !bad)}' /proc/net/tcp /proc/net/tcp6
    exit 0
  fi
  sleep 2
done
echo 'Matter Server did not become healthy' >&2
exit 1
