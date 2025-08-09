#!/bin/bash

echo "🏠 Starting Joint Homepage..."

# Kill any existing Django servers
pkill -f "manage.py runserver" 2>/dev/null

# Activate virtual environment and start server on port 3000
source .venv/bin/activate

echo "Starting Django server on port 3000..."
uv run manage.py runserver 127.0.0.1:3000 &

# Wait a moment for server to start
sleep 3

# Try to open in browser
echo "Opening browser..."
if command -v open >/dev/null 2>&1; then
    # macOS
    open "http://127.0.0.1:3000"
elif command -v xdg-open >/dev/null 2>&1; then
    # Linux
    xdg-open "http://127.0.0.1:3000"
elif command -v start >/dev/null 2>&1; then
    # Windows
    start "http://127.0.0.1:3000"
else
    echo "Please manually open: http://127.0.0.1:3000"
fi

echo ""
echo "🎉 Homepage is running!"
echo "📍 URL: http://127.0.0.1:3000"
echo "🔧 Admin: http://127.0.0.1:3000/admin (admin/admin123)"
echo ""
echo "Press Ctrl+C to stop the server"

# Wait for the background process
wait
