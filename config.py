"""
SmartDoc AI Pro - Configuration File
Professional Document Analysis & AI Assistant Platform
"""

import os
from datetime import datetime

# Application Configuration
APP_CONFIG = {
    'name': 'SmartDoc AI Pro',
    'version': '1.0.0',
    'description': 'Advanced Document Analysis & AI Assistant Platform',
    'author': 'AI Development Team',
    'created': '2024-01-15'
}

# UI Configuration
UI_CONFIG = {
    'theme_color': '#667eea',
    'secondary_color': '#764ba2',
    'background_color': '#f8f9fa',
    'text_color': '#333333',
    'max_file_size': 200,  # MB
    'supported_formats': ['txt', 'pdf', 'docx', 'csv', 'json']
}

# Analysis Configuration
ANALYSIS_CONFIG = {
    'max_text_length': 50000,
    'min_text_length': 10,
    'default_language': 'english',
    'sentiment_threshold': 0.5,
    'readability_levels': ['Poor', 'Fair', 'Good', 'Excellent']
}

# AI Assistant Configuration
AI_CONFIG = {
    'max_response_length': 1000,
    'response_delay': 1.0,  # seconds
    'context_memory': 10,  # number of previous messages
    'default_personality': 'professional'
}

# Database Configuration (for future use)
DB_CONFIG = {
    'type': 'sqlite',
    'name': 'smartdoc_ai.db',
    'backup_interval': 24  # hours
}

# Security Configuration
SECURITY_CONFIG = {
    'session_timeout': 3600,  # seconds
    'max_login_attempts': 5,
    'password_min_length': 8
}

# Export Configuration
EXPORT_CONFIG = {
    'formats': ['csv', 'json', 'pdf', 'txt'],
    'max_export_size': 100,  # MB
    'compression': True
}

def get_app_info():
    """Return application information"""
    return {
        'name': APP_CONFIG['name'],
        'version': APP_CONFIG['version'],
        'uptime': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    }