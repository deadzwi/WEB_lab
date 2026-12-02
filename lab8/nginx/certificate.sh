#!/bin/sh
set -eu
cd /etc/nginx/certs
if [ ! -s server.key ] || [ ! -s server.crt ]; then
    openssl req -x509 -newkey rsa:2048 -nodes -days 365 -keyout server.key -out server.crt -subj /CN=localhost -addext subjectAltName=DNS:localhost,IP:127.0.0.1
fi
