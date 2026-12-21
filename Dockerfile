# syntax=docker/dockerfile:1.29

FROM python:3.15-slim-bookworm@sha256:d774b04182cb28e408cc2857045ca7de23fcd4e813e901ea7c7038c0f43c8017 AS builder

ENV DEBIAN_FRONTEND=noninteractive \
    PIP_DISABLE_PIP_VERSION_CHECK=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIXI_HOME=/opt/pixi \
    PIXI_CACHE_DIR=/opt/pixi-cache \
    PATH=/opt/pixi/bin:/root/.local/bin:$PATH

RUN apt-get update \
    && apt-get install -y --no-install-recommends build-essential ca-certificates curl git \
    && rm -rf /var/lib/apt/lists/*

RUN curl -fsSL https://pixi.sh/install.sh -o /tmp/pixi-install.sh \
    && sh /tmp/pixi-install.sh -b /opt/pixi/bin \
    && rm /tmp/pixi-install.sh

WORKDIR /app

COPY pyproject.toml pixi.toml pixi.lock README.md Dockerfile .dockerignore .tach.toml docker-compose.yml ./
COPY .devcontainer ./.devcontainer
COPY .github ./.github
COPY src ./src
COPY scripts ./scripts
COPY spaces ./spaces
COPY tests ./tests
COPY docs ./docs
COPY config ./config
COPY conductor ./conductor

# Release images should use `pixi install --locked`; this branch uses the
# committed lock snapshot with Pixi's frozen, no-update install mode.
RUN pixi install --frozen -e py312 --skip-with-deps scalene


FROM python:3.15-slim-bookworm@sha256:d774b04182cb28e408cc2857045ca7de23fcd4e813e901ea7c7038c0f43c8017 AS runtime

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PATH=/opt/pixi/bin:/app/.pixi/envs/default/bin:/usr/local/bin:/usr/local/sbin:/usr/sbin:/usr/bin:/bin

RUN useradd --create-home --uid 10001 --shell /usr/sbin/nologin appuser

WORKDIR /app

COPY --from=builder /opt/pixi /opt/pixi
COPY --from=builder /app /app

RUN chown -R appuser:appuser /app

USER 10001

HEALTHCHECK --interval=30s --timeout=5s --start-period=30s --retries=3 \
    CMD ["python", "-c", "import nlp_policy_nz; print(nlp_policy_nz.__version__)"]

CMD ["nlp-policy-nz", "--help"]
