#!/bin/bash

echo "🚀 Starting LUXE Backend Server..."
echo "=================================="

# Check if requirements are installed
if ! python3 -c "import flask" &> /dev/null; then
    echo "📦 Installing dependencies..."
    pip install -r requirements.txt
fi

# Check if database exists
if [ ! -f "../database/store.db" ]; then
    echo "🗄️  Initializing database..."
    cd ../database && python3 init_db.py && cd ../backend
fi

echo "✅ Backend ready!"
echo "🌐 Server running at http://localhost:5000"
echo "📡 API endpoint: http://localhost:5000/api"
echo ""
echo "Press Ctrl+C to stop the server"
echo ""

python3 app.py
