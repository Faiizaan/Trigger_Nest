FROM python:3.11-slim

WORKDIR /workspace

RUN pip install --no-cache-dir trigger-nest 2>/dev/null || true

CMD ["bash", "-c", "echo 'Lab container ready. Mount victim-repo at /workspace and run: tn-scan scan /workspace' && sleep infinity"]
