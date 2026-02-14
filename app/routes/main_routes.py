"""
Main routes for API information and health checks
"""
from flask import Blueprint, jsonify
from datetime import datetime

main_bp = Blueprint('main', __name__)

@main_bp.route('/')
def index():
    """API information endpoint"""
    return jsonify({
        'message': 'E-Commerce Bot API',
        'version': '1.0.0',
        'endpoints': {
            'products': '/api/products',
            'clients': '/api/clients',
            'health': '/health'
        }
    })

@main_bp.route('/health')
def health():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'timestamp': datetime.utcnow().isoformat()
    })
