# Project Structure

This document explains the reorganized project structure.

## Directory Layout

```
bot sale telegram/
│
├── app/                          # Main application package
│   ├── __init__.py              # Application factory (creates Flask app)
│   │
│   ├── config/                  # Configuration management
│   │   ├── __init__.py
│   │   └── settings.py          # Dev/Prod/Test configs
│   │
│   ├── models/                  # Database models
│   │   ├── __init__.py
│   │   └── models.py            # Product & Client models
│   │
│   └── routes/                  # API endpoints (Blueprints)
│       ├── __init__.py
│       ├── main_routes.py       # /, /health
│       ├── product_routes.py    # /api/products/*
│       └── client_routes.py     # /api/clients/*
│
├── tests/                       # Test suite
│   ├── __init__.py
│   └── test_api.py             # API integration tests
│
├── docs/                        # Documentation
│   ├── README.md               # Full documentation
│   └── QUICKSTART.md           # Quick start guide
│
├── venv/                        # Virtual environment (not in git)
│
├── run.py                       # Application entry point
├── requirements.txt             # Production dependencies
├── requirements-dev.txt         # Development dependencies
├── Procfile                     # Heroku deployment config
├── runtime.txt                  # Python version specification
├── .env.example                 # Environment variables template
├── .gitignore                   # Git ignore rules
└── ecommerce.db                 # SQLite database (auto-generated)
```

## Key Improvements

### 1. **Modular Design**
- Code split into logical modules
- Each component has a single responsibility
- Easy to maintain and extend

### 2. **Application Factory Pattern**
- Better testability
- Multiple app instances possible
- Environment-specific configurations

### 3. **Blueprint-Based Routing**
- Organized API endpoints
- Easier to add new features
- Better code organization

### 4. **Separation of Concerns**
- Models: Database logic
- Routes: API endpoints
- Config: Settings management

### 5. **Professional Structure**
- Follows Flask best practices
- Scalable architecture
- Production-ready organization

## How to Run

The new entry point is `run.py`:

```bash
python run.py
```

This automatically:
1. Creates the Flask app using the factory
2. Loads appropriate configuration
3. Initializes the database
4. Registers all blueprints
5. Starts the development server
