#!/bin/bash
set -euo pipefail
export PATH="/opt/homebrew/bin:/usr/local/bin:/Applications/Docker.app/Contents/Resources/bin:$PATH"
NAME=ruview-mac-demo
IMAGE=ruvnet/wifi-densepose:latest
PORT="${RUVIEW_PORT:-3000}"
TOKEN_FILE="$HOME/.ruview-api-token"
if ! command -v docker >/dev/null; then
  if ! command -v brew >/dev/null; then
    /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
  fi
  brew install --cask docker
fi
if ! docker info >/dev/null 2>&1; then
  open -a Docker
  for i in $(seq 1 90); do
    docker info >/dev/null 2>&1 && break
    sleep 2
  done
fi
docker info >/dev/null 2>&1 || { echo "Finish Docker Desktop setup and rerun."; exit 1; }
umask 077
[ -s "$TOKEN_FILE" ] || openssl rand -hex 32 > "$TOKEN_FILE"
export RUVIEW_API_TOKEN="$(cat "$TOKEN_FILE")"
if docker container inspect "$NAME" >/dev/null 2>&1; then
  docker start "$NAME"
else
  docker pull "$IMAGE"
  docker run -d --name "$NAME" -p "127.0.0.1:$PORT:3000" -p 127.0.0.1:3001:3001 -e RUVIEW_API_TOKEN -e CSI_SOURCE=simulated "$IMAGE"
fi
for i in $(seq 1 60); do
  if curl -fsS "http://localhost:$PORT/health" >/dev/null 2>&1; then
    echo "SIMULATED data only; not live WiFi sensing."
    open "http://localhost:$PORT/ui/index.html"
    echo "Observatory: http://localhost:$PORT/ui/observatory.html"
    echo "Stop: docker stop $NAME"
    exit 0
  fi
  sleep 2
done
docker logs --tail 80 "$NAME"
exit 1
