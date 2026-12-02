FROM nginx:stable-alpine
RUN apk add --no-cache openssl
COPY certificate.sh /docker-entrypoint.d/40-certificate.sh
RUN chmod +x /docker-entrypoint.d/40-certificate.sh
