#!/usr/bin/env bash
# Ferma e rimuove il container. I file del corso restano sul computer.
set -e
cd "$(dirname "$0")"
docker compose down
