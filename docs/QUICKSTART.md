# Quick Start Guide

## 🚀 Getting Started

### Step 1: Install Dependencies
```bash
# Navigate to the project folder
cd "d:\Developeing side\B_projects\bot sale telegram"

# Create virtual environment
python -m venv venv

# Activate virtual environment
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Step 2: Run the Application
```bash
# The database will be created automatically on first run
python app.py
```

The API will start on `http://localhost:5000`

### Step 3: Test the API (Optional)
```bash
# Install test dependencies
pip install -r requirements-dev.txt

# In a new terminal (keep app.py running)
python test_api.py
```

## 📦 Deployment Commands

### Deploy to Heroku
```bash
# Login to Heroku
heroku login

# Create new app
heroku create your-bot-name

# Set environment variables
heroku config:set SECRET_KEY=your-secret-key-here

# Deploy
git init
git add .
git commit -m "Initial commit"
git push heroku main

# Open app
heroku open
```

### Deploy to Railway
1. Push code to GitHub
2. Go to [Railway.app](https://railway.app)
3. Click "New Project" → "Deploy from GitHub"
4. Select your repository
5. Add environment variable: `SECRET_KEY=your-secret-key`
6. Deploy automatically

### Deploy to Render
1. Push code to GitHub
2. Go to [Render.com](https://render.com)
3. Click "New" → "Web Service"
4. Connect your repository
5. Set environment variables in dashboard
6. Deploy

## 🧪 Quick API Test

Once the app is running, test it with:

```bash
# Windows PowerShell
Invoke-WebRequest -Uri http://localhost:5000/health

# Or open in browser
start http://localhost:5000
```

## 📝 Create Sample Data

```bash
# Add a product
curl -X POST http://localhost:5000/api/products -H "Content-Type: application/json" -d "{\"name\":\"Laptop\",\"price\":999.99,\"stock\":10}"

# Add a client
curl -X POST http://localhost:5000/api/clients -H "Content-Type: application/json" -d "{\"telegram_id\":\"123456\",\"first_name\":\"John\"}"
```

## 🔑 Important Notes

1. **Change SECRET_KEY** before deploying to production
2. **Database** is created automatically on first run
3. **Port** defaults to 5000 (configurable via PORT environment variable)
4. For production, use `gunicorn app:app` instead of `python app.py`
