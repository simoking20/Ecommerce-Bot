# Quick Reference Guide

## 🚀 Common Commands

### Start the Server
```bash
python run.py
```

### Run Tests
```bash
python tests/test_api.py
```

### Install Dependencies
```bash
pip install -r requirements.txt
```

## 📍 API Endpoints

### Health Check
```
GET http://localhost:5000/health
```

### Products
```
GET    http://localhost:5000/api/products          # List all
GET    http://localhost:5000/api/products/1        # Get one
POST   http://localhost:5000/api/products          # Create
PUT    http://localhost:5000/api/products/1        # Update
DELETE http://localhost:5000/api/products/1        # Delete
```

### Clients
```
GET    http://localhost:5000/api/clients           # List all
GET    http://localhost:5000/api/clients/1         # Get one
GET    http://localhost:5000/api/clients/telegram/123456  # By Telegram ID
POST   http://localhost:5000/api/clients           # Create
PUT    http://localhost:5000/api/clients/1         # Update
DELETE http://localhost:5000/api/clients/1         # Delete
```

## 📂 File Structure Quick Reference

```
app/
├── __init__.py              # Creates the Flask app
├── config/settings.py       # All configurations
├── models/models.py         # Product & Client models
└── routes/
    ├── main_routes.py       # /, /health
    ├── product_routes.py    # /api/products/*
    └── client_routes.py     # /api/clients/*
```

## 🔧 Adding New Features

### Add a New Model
1. Edit `app/models/models.py`
2. Add your model class
3. Restart server (database auto-updates)

### Add a New Route
1. Create file in `app/routes/` (e.g., `order_routes.py`)
2. Create blueprint and routes
3. Register in `app/__init__.py`

### Example: Adding Order Routes
```python
# app/routes/order_routes.py
from flask import Blueprint

order_bp = Blueprint('orders', __name__)

@order_bp.route('/orders', methods=['GET'])
def get_orders():
    return jsonify([])
```

```python
# app/__init__.py (add this line)
from app.routes.order_routes import order_bp
app.register_blueprint(order_bp, url_prefix='/api')
```

## 🐛 Troubleshooting

### Port Already in Use
```bash
# Kill the old process or change port
PORT=8000 python run.py
```

### Module Not Found Error
```bash
# Activate virtual environment
.\venv\Scripts\activate
pip install -r requirements.txt
```

### Database Locked
```bash
# Stop all running instances
# Delete ecommerce.db
# Restart: python run.py
```

## 📦 Deployment

### Heroku
```bash
git push heroku main
heroku logs --tail
```

### Local Production Mode
```bash
FLASK_ENV=production gunicorn run:app
```

## 💡 Tips

- Use `git status` before committing
- Keep `.env` out of git (it's in `.gitignore`)
- Test locally before deploying
- Check logs when debugging
