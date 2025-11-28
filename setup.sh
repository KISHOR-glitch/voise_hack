#!/bin/bash

# MediCompare+ Quick Start Script for macOS/Linux

echo ""
echo "========================================"
echo "   MediCompare+ - Quick Start Setup"
echo "========================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python 3 is not installed"
    echo "Please install Python 3.8+ using: brew install python (macOS) or apt-get install python3 (Linux)"
    exit 1
fi

echo "[1/5] Creating virtual environment..."
python3 -m venv venv
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to create virtual environment"
    exit 1
fi

echo "[2/5] Activating virtual environment..."
source venv/bin/activate
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to activate virtual environment"
    exit 1
fi

echo "[3/5] Installing dependencies..."
pip install -r requirements.txt --upgrade
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to install dependencies"
    exit 1
fi

echo "[4/5] Running migrations..."
python manage.py migrate
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to run migrations"
    exit 1
fi

echo "[5/5] Seeding database with fake data..."
python manage.py seed_data
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to seed database"
    exit 1
fi

echo ""
echo "========================================"
echo "   Setup Complete!"
echo "========================================"
echo ""
echo "Application URL: http://localhost:8000"
echo ""
echo "To start the development server:"
echo "   python manage.py runserver"
echo ""
echo "To access admin panel:"
echo "   1. Create superuser: python manage.py createsuperuser"
echo "   2. Visit: http://localhost:8000/admin"
echo ""
