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

# Use the same verified Pixi release for every build.
RUN set -eu; \
    arch="$(uname -m)"; \
    case "$arch" in \
        x86_64) digest=8b101f60fcd7a3792e5788f92477f9e5d77ab7aa57f30ab25e244fbf7bac6aa7 ;; \
        aarch64) digest=d30d089b12d00802d01cb5c87a5a74b2259feee045b4fef75956249910c08f34 ;; \
        *) exit 1 ;; \
    esac; \
    curl -fsSL "https://github.com/prefix-dev/pixi/releases/download/v0.87.0/pixi-${arch}-unknown-linux-musl.tar.gz" -o /tmp/pixi.tar.gz; \
    echo "$digest  /tmp/pixi.tar.gz" > /tmp/pixi.sha256; \
    sha256sum -c /tmp/pixi.sha256; \
    mkdir -p /opt/pixi/bin; \
    tar -xzf /tmp/pixi.tar.gz -C /opt/pixi/bin pixi; \
    rm /tmp/pixi.tar.gz /tmp/pixi.sha256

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

# Pixi resolves Linux x86-64. Use the universal uv lock on Linux ARM64.
ARG TARGETARCH
RUN set -eu; \
    case "$TARGETARCH" in \
        arm64) \
            export UV_PYTHON_INSTALL_DIR=/opt/pixi/pythons; \
            echo "uv==0.14.0 --hash=sha256:48006965143d897c13ea391911db5611305bddbfb87cd3703ee5ffe72515a471" > /tmp/uv.txt; \
            python -m pip install --no-cache-dir --only-binary=:all: --no-deps --require-hashes -r /tmp/uv.txt; \
            uv sync --locked --managed-python --python 3.12.16 --no-build \
                --no-dev --no-install-project --group container-build --extra api --extra ml; \
            uv pip install --python /app/.venv/bin/python --no-build --no-deps "https://github.com/explosion/spacy-models/releases/download/en_core_web_sm-3.8.0/en_core_web_sm-3.8.0-py3-none-any.whl#sha256=1932429db727d4bff3deed6b34cfc05df17794f4a52eeb26cf8928f7c1a0fb85"; \
            rm /tmp/uv.txt ;; \
        amd64) \
            pixi install --locked -e py312 --skip-with-deps scalene \
                --skip wandb --skip gradio ;; \
        *) exit 1 ;; \
    esac

# The selected environment has the locked build backend but may not have pip.
# Use the pinned image's pip to install into that interpreter without a download.
ENV PATH=/app/.venv/bin:/app/.pixi/envs/py312/bin:/opt/pixi/bin:$PATH
RUN --network=none /usr/local/bin/python -m pip --python "$(command -v python)" install --no-index --no-deps --no-build-isolation --no-cache-dir .

FROM python:3.15-slim-bookworm@sha256:d774b04182cb28e408cc2857045ca7de23fcd4e813e901ea7c7038c0f43c8017 AS runtime

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PATH=/app/.venv/bin:/app/.pixi/envs/py312/bin:/opt/pixi/bin:/usr/local/bin:/usr/local/sbin:/usr/sbin:/usr/bin:/bin

RUN useradd --create-home --uid 10001 --shell /usr/sbin/nologin appuser

WORKDIR /app

COPY --from=builder /opt/pixi /opt/pixi
# Setuptools bundles unversioned Windows entry-point launchers on Linux.
COPY --from=builder --exclude=**/site-packages/setuptools/cli*.exe \
    --exclude=**/site-packages/setuptools/gui*.exe /app /app

RUN chown -R appuser:appuser /app

USER 10001

RUN --network=none python -I -c "import sys, spacy, en_core_web_sm, narwhals, nlp_policy_nz; assert sys.version_info[:2] == (3, 12)" \
    && nlp-policy-nz --help >/dev/null

HEALTHCHECK --interval=30s --timeout=5s --start-period=30s --retries=3 \
    CMD ["python", "-c", "import nlp_policy_nz; print(nlp_policy_nz.__version__)"]

CMD ["nlp-policy-nz", "--help"]
