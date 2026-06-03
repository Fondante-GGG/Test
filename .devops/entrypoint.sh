#!/bin/sh

export PYTHONPATH=/opt/services/yldam-landing-backend:$PYTHONPATH

cd /opt/services/yldam-landing-backend/

echo "Make migrations"
uv run manage.py makemigrations

echo "Migrate"
uv run manage.py migrate

echo "Collect static"
uv run manage.py collectstatic --no-input

echo "Run server"
uv run gunicorn core.wsgi:application --bind 0.0.0.0:8000 --workers 4 --threads 2 --reload --log-level info
