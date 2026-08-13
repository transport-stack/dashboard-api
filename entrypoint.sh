#!/bin/sh

echo "Applying database migrations..."
python manage.py migrate

# Start Gunicorn processes
echo "Starting Gunicorn."
exec gunicorn transops.wsgi:application \
    --bind 0.0.0.0:8000 \
    --workers 2
