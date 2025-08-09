#!/bin/bash

set -e

# Wait for database to be ready
echo "Waiting for PostgreSQL..."
while ! nc -z $DB_HOST $DB_PORT; do
  sleep 0.1
done
echo "PostgreSQL started"

# Run database migrations
echo "Running database migrations..."
python manage.py makemigrations --noinput
python manage.py migrate --noinput

# Create superuser if it doesn't exist
echo "Creating superuser..."
python manage.py shell <<EOF
from django.contrib.auth import get_user_model
User = get_user_model()
if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser('admin', 'admin@example.com', 'admin123')
    print('Superuser created: admin/admin123')
else:
    print('Superuser already exists')
EOF

# Collect static files
echo "Collecting static files..."
python manage.py collectstatic --noinput

# Load sample data if needed
echo "Loading sample data..."
python manage.py shell <<EOF
from profiles.models import Person
if not Person.objects.exists():
    exec(open('load_sample_data.py').read())
    print('Sample data loaded')
else:
    print('Data already exists, skipping sample data')
EOF

echo "Starting Django application..."
exec "$@"
