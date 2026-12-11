FROM alpine:3.21

LABEL org.opencontainers.image.title="report-generator" \
      org.opencontainers.image.description="Synthetic demonstration container for report-generator; not intended for clinical or production use."

WORKDIR /demo
COPY VERSION ./VERSION
COPY README.md ./README.md
