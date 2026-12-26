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

COPY pyproject.toml uv.lock pixi.toml pixi.lock README.md Dockerfile .dockerignore .tach.toml docker-compose.yml ./
COPY .devcontainer ./.devcontainer
COPY .github ./.github
COPY src ./src
COPY scripts ./scripts
COPY spaces ./spaces
COPY tests ./tests
COPY docs ./docs
COPY config ./config
COPY conductor ./conductor

# Developers use `pixi install --locked` in the devcontainer. The runtime
# omits optional profiling, training telemetry and the Gradio demo.
# Pixi has a Linux x86_64 solve only. The universal uv lock also pins
# CPython 3.12 wheels for Linux ARM64. Keep its interpreter in the copied tree.
ARG TARGETARCH
RUN if [ "$TARGETARCH" = arm64 ]; then \
        export UV_PYTHON_INSTALL_DIR=/opt/pixi/pythons; \
        python -m pip install --no-cache-dir uv==0.14.0 \
        && uv sync --frozen --python 3.12.16 --no-build --no-dev --no-install-project --extra api --extra ml \
        && uv pip install --no-deps "https://github.com/explosion/spacy-models/releases/download/en_core_web_sm-3.8.0/en_core_web_sm-3.8.0-py3-none-any.whl#sha256=1932429db727d4bff3deed6b34cfc05df17794f4a52eeb26cf8928f7c1a0fb85"; \
    else \
        pixi install --frozen -e py312 --skip-with-deps scalene \
            --skip-with-deps wandb --skip-with-deps gradio; \
    fi


FROM python:3.15-slim-bookworm@sha256:d774b04182cb28e408cc2857045ca7de23fcd4e813e901ea7c7038c0f43c8017 AS runtime

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PYTHONPATH=/app/src \
    PATH=/app/.venv/bin:/app/.pixi/envs/py312/bin:/opt/pixi/bin:/usr/local/bin:/usr/local/sbin:/usr/sbin:/usr/bin:/bin

RUN useradd --create-home --uid 10001 --shell /usr/sbin/nologin appuser

WORKDIR /app

COPY --from=builder /opt/pixi /opt/pixi
# Setuptools bundles unversioned Windows entry-point launchers on Linux.
COPY --from=builder --exclude=**/site-packages/setuptools/cli*.exe \
    --exclude=**/site-packages/setuptools/gui*.exe /app /app

RUN chown -R appuser:appuser /app

USER 10001

HEALTHCHECK --interval=30s --timeout=5s --start-period=30s --retries=3 \
    CMD ["python", "-c", "import nlp_policy_nz; print(nlp_policy_nz.__version__)"]

RUN python -c "import sys, spacy, en_core_web_sm, nlp_policy_nz; assert sys.version_info[:2] == (3, 12)"

CMD ["python", "-m", "nlp_policy_nz.cli.main", "--help"]
