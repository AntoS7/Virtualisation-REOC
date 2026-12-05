#!/bin/bash
# Build des images depuis la racine du projet (le contexte doit contenir js/ et images/)
cd "$(dirname "$0")"

docker build -f images/server.Dockerfile       -t server:latest .
docker build -f images/gateway_int.Dockerfile  -t gateway_int:latest .
docker build -f images/zone.Dockerfile         -t zone:latest .
