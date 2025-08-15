#!/bin/bash

# Construction Management System Startup Script

echo "🏗️  Starting Construction Hardware & Material Management System..."
echo "================================================================"

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "❌ Virtual environment not found. Please run setup first."
    echo "   python3 -m venv venv"
    echo "   source venv/bin/activate"
    echo "   pip install -r requirements.txt"
    exit 1
fi

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source venv/bin/activate

# Check if Django is installed
if ! python -c "import django" 2>/dev/null; then
    echo "❌ Django not found. Please install requirements first."
    echo "   pip install -r requirements.txt"
    exit 1
fi

# Check if database exists, if not run migrations
if [ ! -f "db.sqlite3" ]; then
    echo "🗄️  Database not found. Running migrations..."
    python manage.py makemigrations
    python manage.py migrate
    
    # Create superuser if none exists
    if ! python manage.py shell -c "from django.contrib.auth.models import User; print(User.objects.count())" 2>/dev/null | grep -q "[1-9]"; then
        echo "👤 Creating default superuser..."
        python manage.py shell -c "
from django.contrib.auth.models import User
if not User.objects.filter(username='admin').exists():
    u = User.objects.create_user('admin', 'admin@example.com', 'admin123')
    u.is_superuser = True
    u.is_staff = True
    u.save()
    print('Superuser created: admin/admin123')
else:
    print('Superuser already exists')
"
    fi
fi

# Collect static files
echo "📁 Collecting static files..."
python manage.py collectstatic --noinput

echo ""
echo "✅ System ready! Starting development server..."
echo "🌐 Open your browser and go to: http://127.0.0.1:8001/"
echo "🔐 Admin login: admin / admin123"
echo "🔑 Authentication: Login required for creating/editing materials and transactions"
echo "⏹️  Press Ctrl+C to stop the server"
echo ""

# Start the development server on port 8001
python manage.py runserver 8001
