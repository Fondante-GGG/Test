#!/bin/sh

set -e

export PYTHONPATH=/opt/services/yldam-landing-backend:$PYTHONPATH

cd /opt/services/yldam-landing-backend/src

echo "Starting Celery worker..."
uv run celery -A core worker --loglevel=info