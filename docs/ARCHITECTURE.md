# E-Commerce Bot Architecture

## System Architecture Diagram

```
┌─────────────────────────────────────────────────────────────┐
│                        CLIENT LAYER                          │
│  (Telegram Bot / Web App / Mobile App / External API)       │
└────────────────────────┬────────────────────────────────────┘
                         │
                         │ HTTP Requests
                         │
┌────────────────────────▼────────────────────────────────────┐
│                    FLASK APPLICATION                         │
│                      (run.py)                                │
│                                                              │
│  ┌──────────────────────────────────────────────────────┐  │
│  │           Application Factory                         │  │
│  │            (app/__init__.py)                          │  │
│  └──────────────────────────────────────────────────────┘  │
│                         │                                    │
│          ┌──────────────┼──────────────┐                    │
│          │              │               │                    │
│  ┌───────▼────┐  ┌─────▼─────┐  ┌─────▼──────┐            │
│  │   Config    │  │  Models    │  │   Routes   │            │
│  │  (settings) │  │ (Product)  │  │(Blueprints)│            │
│  │             │  │ (Client)   │  │            │            │
│  └─────────────┘  └────────────┘  └────────────┘            │
│                                                              │
│  ┌──────────────────────────────────────────────────────┐  │
│  │                    BLUEPRINTS                         │  │
│  │  ┌─────────────┐  ┌────────────┐  ┌──────────────┐  │  │
│  │  │Main Routes  │  │Product     │  │Client        │  │  │
│  │  │             │  │Routes      │  │Routes        │  │  │
│  │  │/            │  │/api/       │  │/api/clients  │  │  │
│  │  │/health      │  │products    │  │              │  │  │
│  │  └─────────────┘  └────────────┘  └──────────────┘  │  │
│  └──────────────────────────────────────────────────────┘  │
│                                                              │
└────────────────────────┬────────────────────────────────────┘
                         │
                         │ SQLAlchemy ORM
                         │
┌────────────────────────▼────────────────────────────────────┐
│                   DATABASE LAYER                             │
│                   SQLite (ecommerce.db)                      │
│                                                              │
│  ┌─────────────────┐          ┌─────────────────┐          │
│  │  Product Table  │          │  Client Table   │          │
│  ├─────────────────┤          ├─────────────────┤          │
│  │ id              │          │ id              │          │
│  │ name            │          │ telegram_id     │          │
│  │ description     │          │ username        │          │
│  │ price           │          │ first_name      │          │
│  │ stock           │          │ last_name       │          │
│  │ category        │          │ phone           │          │
│  │ image_url       │          │ email           │          │
│  │ created_at      │          │ address         │          │
│  │ updated_at      │          │ created_at      │          │
│  └─────────────────┘          │ last_active     │          │
│                                └─────────────────┘          │
└─────────────────────────────────────────────────────────────┘
```

## Request Flow

```
1. Client Request
   │
   ├──▶ run.py (Entry Point)
   │
   ├──▶ app/__init__.py (Application Factory)
   │
   ├──▶ Blueprint Router
   │    │
   │    ├─▶ main_routes.py (/ or /health)
   │    ├─▶ product_routes.py (/api/products/*)
   │    └─▶ client_routes.py (/api/clients/*)
   │
   ├──▶ Route Handler Function
   │    │
   │    ├─▶ Request Validation
   │    └─▶ Business Logic
   │
   ├──▶ Model Layer (app/models/models.py)
   │    │
   │    ├─▶ SQLAlchemy ORM
   │    └─▶ Database Operations
   │
   ├──▶ Database (SQLite)
   │
   └──▶ JSON Response back to Client
```

## Component Interactions

### Configuration Flow
```
Environment Variables (.env)
         │
         ▼
app/config/settings.py
         │
         ├─▶ DevelopmentConfig
         ├─▶ ProductionConfig
         └─▶ TestingConfig
         │
         ▼
app/__init__.py (loads config)
         │
         ▼
Flask Application Instance
```

### Route Registration Flow
```
app/__init__.py
    │
    ├─▶ Import main_bp from app/routes/main_routes.py
    ├─▶ Import product_bp from app/routes/product_routes.py
    ├─▶ Import client_bp from app/routes/client_routes.py
    │
    ├─▶ app.register_blueprint(main_bp)
    ├─▶ app.register_blueprint(product_bp, url_prefix='/api')
    └─▶ app.register_blueprint(client_bp, url_prefix='/api')
```

### Database Initialization Flow
```
run.py
  │
  ├─▶ create_app()
  │     │
  │     ├─▶ Initialize Flask app
  │     ├─▶ Load configuration
  │     ├─▶ db.init_app(app)
  │     │
  │     └─▶ with app.app_context():
  │           db.create_all()
  │
  └─▶ app.run()
```

## Deployment Architecture

### Development
```
Developer
   │
   └─▶ python run.py
       │
       └─▶ Flask Development Server
           │
           └─▶ http://localhost:5000
```

### Production (Heroku/Railway/Render)
```
Git Push
   │
   ├─▶ Platform Detects Procfile
   │
   ├─▶ Installs requirements.txt
   │
   ├─▶ Runs: gunicorn run:app
   │
   └─▶ HTTPS Traffic
       │
       └─▶ Gunicorn WSGI Server
           │
           └─▶ Flask Application
               │
               └─▶ SQLite Database
```

## Security Layers

```
┌─────────────────────────────────┐
│  Environment Variables (.env)    │ ◀─ Secret Keys
└─────────────────────────────────┘
           │
┌─────────────────────────────────┐
│  Configuration (settings.py)     │ ◀─ Secure Defaults
└─────────────────────────────────┘
           │
┌─────────────────────────────────┐
│  Flask Application               │ ◀─ CORS, CSRF Protection
└─────────────────────────────────┘
           │
┌─────────────────────────────────┐
│  Database (SQLAlchemy)           │ ◀─ SQL Injection Protection
└─────────────────────────────────┘
```

## Scalability Considerations

### Current Architecture (Single Server)
```
[Client] → [Flask App] → [SQLite DB]
```

### Future Scaling (Production)
```
              ┌─[Load Balancer]─┐
              │                  │
         ┌────▼────┐      ┌────▼────┐
         │Flask App│      │Flask App│
         │Instance1│      │Instance2│
         └────┬────┘      └────┬────┘
              │                │
              └────────┬───────┘
                       │
                  ┌────▼────┐
                  │PostgreSQL│
                  │ Database │
                  └─────────┘
```

---

## Key Design Principles

1. **Separation of Concerns**: Each module has one responsibility
2. **Modularity**: Easy to add/remove features
3. **Scalability**: Can grow from single server to distributed
4. **Maintainability**: Clear structure, easy to understand
5. **Testability**: Each component can be tested independently
