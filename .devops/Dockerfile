FROM ghcr.io/astral-sh/uv:python3.12-alpine

ENV PYTHONUNBUFFERED=1

RUN apk add --no-cache \
    bash \
    curl \
    gcc \
    musl-dev \
    python3-dev \
    libffi-dev \
    openssl-dev \
    gettext
    

WORKDIR /opt/services/yldam-landing-backend

COPY pyproject.toml ./
COPY uv.lock ./

# Синхронизация зависимостей через uv
RUN uv sync

COPY .devops/*entrypoint.sh .
COPY . .
RUN rm -rf .devops devops

RUN chmod +x /opt/services/yldam-landing-backend/entrypoint.sh

EXPOSE 8000

ENTRYPOINT ["sh", "/opt/services/yldam-landing-backend/entrypoint.sh"]

