#!/bin/bash

echo "🎨 Starting LUXE Frontend..."
echo "============================"
echo ""
echo "🌐 Opening frontend at http://localhost:8000"
echo "📱 Make sure backend is running at http://localhost:5000"
echo ""
echo "Press Ctrl+C to stop the server"
echo ""

python3 -m http.server 8000
