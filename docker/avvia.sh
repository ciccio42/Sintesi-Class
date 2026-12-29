#!/usr/bin/env bash
# Apre un terminale nell'ambiente del corso.
# Il primo avvio crea l'immagine; i successivi si collegano allo stesso container.
set -e
cd "$(dirname "$0")"

export CORSO_UID="$(id -u)" CORSO_GID="$(id -g)"
if [ "$CORSO_UID" = 0 ]; then
  echo "Avvia lo script con il tuo utente, senza sudo." >&2
  exit 1
fi

# Linux: permette al container di aprire finestre (su WSL non serve)
if command -v xhost >/dev/null; then
  xhost +local: >/dev/null 2>&1 || true
fi

docker compose up -d
exec docker compose exec corso bash
