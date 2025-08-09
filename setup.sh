#!/bin/bash

# Joint Homepage Setup Script
# This script sets up the development environment for the homepage project

set -e

echo "🏠 Setting up Joint Homepage..."
echo "================================"

# Check if uv is installed
if ! command -v uv &> /dev/null; then
    echo "❌ uv is not installed. Please install it first:"
    echo "   curl -LsSf https://astral.sh/uv/install.sh | sh"
    exit 1
fi

echo "✅ uv found"

# Create virtual environment
echo "📦 Creating virtual environment..."
uv venv

# Activate virtual environment and install dependencies
echo "📚 Installing dependencies..."
source .venv/bin/activate
uv pip install -e .

# Copy environment file
if [ ! -f .env ]; then
    echo "⚙️ Creating environment file..."
    cp env.example .env
    echo "📝 Please edit .env file with your configuration"
else
    echo "⚙️ Environment file already exists"
fi

# Check if PostgreSQL is running (for local development)
if command -v pg_isready &> /dev/null; then
    if pg_isready -q; then
        echo "✅ PostgreSQL is running"
        
        # Run migrations
        echo "🔄 Running database migrations..."
        python manage.py makemigrations
        python manage.py migrate
        
        # Create superuser
        echo "👤 Creating superuser..."
        echo "from django.contrib.auth import get_user_model; User = get_user_model(); User.objects.create_superuser('admin', 'admin@example.com', 'admin123') if not User.objects.filter(username='admin').exists() else None" | python manage.py shell
        
        # Load sample data
        echo "📊 Loading sample data..."
        python manage.py shell < load_sample_data.py
        
        echo ""
        echo "🎉 Setup complete!"
        echo ""
        echo "📝 Next steps:"
        echo "   1. Edit .env file with your configuration"
        echo "   2. Update load_sample_data.py with your information"
        echo "   3. Run: source .venv/bin/activate && python manage.py runserver"
        echo "   4. Open: http://localhost:8000"
        echo "   5. Admin: http://localhost:8000/admin (admin/admin123)"
        echo ""
        echo "🐳 For Docker deployment:"
        echo "   docker-compose up --build"
        
    else
        echo "⚠️ PostgreSQL is not running. Using Docker for full setup:"
        echo "   docker-compose up --build"
    fi
else
    echo "⚠️ PostgreSQL not found. Using Docker for full setup:"
    echo "   docker-compose up --build"
fi

echo ""
echo "📖 See README.md for detailed instructions"
