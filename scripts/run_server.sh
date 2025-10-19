#!/bin/bash
# Server runner script for card verification project
echo "🚀 Starting Card Verification Server"
echo "=================================="
echo ""
# Apply database migrations
echo "Applying database migrations..."
python manage.py migrate
echo ""
# Start the Django development server
echo "Starting the server at http://localhost:8000"
python -m uvicorn card_verification.asgi:application --host 0.0.0.0 --port 8000
