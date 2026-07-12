# Shared lab image — mounts victim-repo at /workspace
FROM python:3.11-slim

WORKDIR /workspace

RUN apt-get update \
    && apt-get install -y --no-install-recommends curl ca-certificates \
    && rm -rf /var/lib/apt/lists/*

CMD ["bash", "-c", "echo 'TriggerNest lab ready: /workspace mounted read-only' && sleep infinity"]
