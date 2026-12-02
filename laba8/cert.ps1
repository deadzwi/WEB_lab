$ErrorActionPreference = 'Stop'
New-Item -ItemType Directory -Force nginx/certs | Out-Null
openssl req -x509 -newkey rsa:2048 -nodes -days 30 -keyout nginx/certs/server.key -out nginx/certs/server.crt -subj "/CN=localhost" -addext "subjectAltName=DNS:localhost,IP:127.0.0.1"
if ($LASTEXITCODE -ne 0) { throw 'OpenSSL failed' }
