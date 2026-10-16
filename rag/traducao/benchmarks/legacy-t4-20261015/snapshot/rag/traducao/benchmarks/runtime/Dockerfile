# syntax=docker/dockerfile:1
FROM python@sha256:05cda9777409a9c3ffddd94a4c476b79f0769a0b4857f0c7ed9226b6800b0d6f
ARG CANDIDATE=python
COPY dependencies/ /locks/
RUN --mount=type=secret,id=proxy_ca,required=true \
    python -m venv /opt/experiment && \
    if [ "$CANDIDATE" != python ]; then \
      PIP_CERT=/run/secrets/proxy_ca /opt/experiment/bin/pip install \
        --disable-pip-version-check --no-cache-dir --only-binary=:all: \
        --require-hashes -r "/locks/$CANDIDATE.lock"; \
    fi
COPY seed/ /seed/
COPY scripts/ /app/
RUN chmod -R a+rX /seed /app /locks
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 LANGSMITH_TRACING=false LANGCHAIN_TRACING_V2=false
WORKDIR /work
USER 65534:65534
ENTRYPOINT ["/opt/experiment/bin/python", "/app/translation_worker.py"]
