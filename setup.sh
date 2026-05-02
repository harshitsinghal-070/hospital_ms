#!/bin/bash
# MediCore HMS — Quick Setup Script for macOS
set -e

echo ""
echo "🏥  MediCore Hospital Management System"
echo "========================================"

# 1. Create virtual environment
echo ""
echo "▶ Creating virtual environment..."
python3 -m venv venv
source venv/bin/activate

# 2. Install dependencies
echo "▶ Installing Django..."
pip install -q -r requirements.txt

# 3. Run migrations
echo "▶ Running database migrations..."
python manage.py makemigrations
python manage.py migrate

# 4. Seed sample data
echo "▶ Seeding sample data..."
python manage.py seed_data

echo ""
echo "✅ Setup complete!"
echo ""
echo "   Run the server:  source venv/bin/activate && python manage.py runserver"
echo "   Open browser:    http://127.0.0.1:8000"
echo "   Login:           admin / admin123"
echo ""
