"""
Client API routes
"""
from flask import Blueprint, request, jsonify
from app import db
from app.models.models import Client
from datetime import datetime

client_bp = Blueprint('clients', __name__)

@client_bp.route('/clients', methods=['GET'])
def get_clients():
    """Get all clients"""
    clients = Client.query.all()
    return jsonify([client.to_dict() for client in clients])

@client_bp.route('/clients/<int:client_id>', methods=['GET'])
def get_client(client_id):
    """Get specific client by ID"""
    client = Client.query.get_or_404(client_id)
    return jsonify(client.to_dict())

@client_bp.route('/clients/telegram/<telegram_id>', methods=['GET'])
def get_client_by_telegram(telegram_id):
    """Get client by Telegram ID"""
    client = Client.query.filter_by(telegram_id=telegram_id).first_or_404()
    return jsonify(client.to_dict())

@client_bp.route('/clients', methods=['POST'])
def create_client():
    """Create a new client"""
    data = request.get_json()
    
    # Check if client already exists
    existing_client = Client.query.filter_by(telegram_id=data.get('telegram_id')).first()
    if existing_client:
        return jsonify({'error': 'Client with this Telegram ID already exists'}), 400
    
    client = Client(
        telegram_id=data.get('telegram_id'),
        username=data.get('username'),
        first_name=data.get('first_name'),
        last_name=data.get('last_name'),
        phone=data.get('phone'),
        email=data.get('email'),
        address=data.get('address')
    )
    
    db.session.add(client)
    db.session.commit()
    
    return jsonify(client.to_dict()), 201

@client_bp.route('/clients/<int:client_id>', methods=['PUT'])
def update_client(client_id):
    """Update an existing client"""
    client = Client.query.get_or_404(client_id)
    data = request.get_json()
    
    client.username = data.get('username', client.username)
    client.first_name = data.get('first_name', client.first_name)
    client.last_name = data.get('last_name', client.last_name)
    client.phone = data.get('phone', client.phone)
    client.email = data.get('email', client.email)
    client.address = data.get('address', client.address)
    client.last_active = datetime.utcnow()
    
    db.session.commit()
    
    return jsonify(client.to_dict())

@client_bp.route('/clients/<int:client_id>', methods=['DELETE'])
def delete_client(client_id):
    """Delete a client"""
    client = Client.query.get_or_404(client_id)
    db.session.delete(client)
    db.session.commit()
    
    return jsonify({'message': 'Client deleted successfully'}), 200
