# E-Commerce Telegram Bot API

A Flask-based REST API for an e-commerce Telegram bot with SQLite database.

## Features

- **Product Management**: CRUD operations for products
- **Client Management**: CRUD operations for clients
- **SQLite Database**: Lightweight database solution
- **REST API**: Clean and documented API endpoints
- **Production Ready**: Configured for deployment on various platforms

## Database Schema

### Product Table
- `id`: Primary key
- `name`: Product name
- `description`: Product description
- `price`: Product price
- `stock`: Available stock quantity
- `category`: Product category
- `image_url`: Product image URL
- `created_at`: Creation timestamp
- `updated_at`: Last update timestamp

### Client Table
- `id`: Primary key
- `telegram_id`: Unique Telegram user ID
- `username`: Telegram username
- `first_name`: Client's first name
- `last_name`: Client's last name
- `phone`: Contact phone number
- `email`: Contact email
- `address`: Delivery address
- `created_at`: Registration timestamp
- `last_active`: Last activity timestamp

## Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd "bot sale telegram"
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   ```

3. **Activate virtual environment**
   - Windows:
     ```bash
     venv\Scripts\activate
     ```
   - Linux/Mac:
     ```bash
     source venv/bin/activate
     ```

4. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

5. **Set up environment variables**
   ```bash
   copy .env.example .env
   ```
   Edit `.env` and set your SECRET_KEY

## Running Locally

1. **Development mode**
   ```bash
   python app.py
   ```
   The API will be available at `http://localhost:5000`

2. **Production mode with Gunicorn**
   ```bash
   gunicorn app:app
   ```

## API Endpoints

### General
- `GET /` - API information
- `GET /health` - Health check

### Products
- `GET /api/products` - Get all products
- `GET /api/products/<id>` - Get specific product
- `POST /api/products` - Create new product
- `PUT /api/products/<id>` - Update product
- `DELETE /api/products/<id>` - Delete product

### Clients
- `GET /api/clients` - Get all clients
- `GET /api/clients/<id>` - Get specific client
- `GET /api/clients/telegram/<telegram_id>` - Get client by Telegram ID
- `POST /api/clients` - Create new client
- `PUT /api/clients/<id>` - Update client
- `DELETE /api/clients/<id>` - Delete client

## Example API Calls

### Create a Product
```bash
curl -X POST http://localhost:5000/api/products \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Laptop",
    "description": "High-performance laptop",
    "price": 999.99,
    "stock": 10,
    "category": "Electronics"
  }'
```

### Create a Client
```bash
curl -X POST http://localhost:5000/api/clients \
  -H "Content-Type: application/json" \
  -d '{
    "telegram_id": "123456789",
    "username": "john_doe",
    "first_name": "John",
    "last_name": "Doe",
    "phone": "+1234567890"
  }'
```

## Deployment

### Heroku
1. Install Heroku CLI
2. Login to Heroku: `heroku login`
3. Create app: `heroku create your-app-name`
4. Set environment variables: `heroku config:set SECRET_KEY=your-secret-key`
5. Deploy: `git push heroku main`

### Railway/Render
1. Connect your repository
2. Set environment variables in the dashboard
3. Deploy automatically from git

### Docker (Optional)
Create a `Dockerfile`:
```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["gunicorn", "app:app", "--bind", "0.0.0.0:5000"]
```

Build and run:
```bash
docker build -t ecommerce-bot .
docker run -p 5000:5000 ecommerce-bot
```

## Project Structure
```
bot sale telegram/
├── app.py              # Main Flask application
├── requirements.txt    # Python dependencies
├── Procfile           # Heroku deployment config
├── .env.example       # Environment variables template
├── .gitignore         # Git ignore rules
├── README.md          # This file
└── ecommerce.db       # SQLite database (created automatically)
```

## Technologies Used
- **Flask**: Web framework
- **SQLAlchemy**: ORM for database operations
- **SQLite**: Database
- **Gunicorn**: Production WSGI server

## License
MIT License
