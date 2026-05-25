"""
Configuration settings for the AI Cooking Assistant backend
"""

import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    """Base configuration"""
    
    # Flask settings
    DEBUG = False
    TESTING = False
    JSON_SORT_KEYS = False
    
    # API settings
    API_VERSION = "v1"
    API_TITLE = "AI Cooking Assistant API"
    API_DESCRIPTION = "Backend API for the AI Cooking Assistant"
    
    # CORS settings
    CORS_ORIGINS = ["*"]  # In production, specify allowed domains
    
    # Pagination
    RECIPES_PER_PAGE = 10
    MAX_RECIPES_RETURN = 50
    
    # Recipe matching
    MIN_MATCHING_PERCENTAGE = 50.0
    DEFAULT_MAX_TIME_MINUTES = None  # No limit by default
    QUICK_RECIPE_MAX_MINUTES = 10
    
    # Response format
    RESPONSE_FORMAT = "json"


class DevelopmentConfig(Config):
    """Development configuration"""
    
    DEBUG = True
    TESTING = False


class ProductionConfig(Config):
    """Production configuration"""
    
    DEBUG = False
    TESTING = False
    CORS_ORIGINS = os.getenv("CORS_ORIGINS", "localhost:3000").split(",")


class TestingConfig(Config):
    """Testing configuration"""
    
    DEBUG = True
    TESTING = True


def get_config():
    """Get configuration based on environment"""
    env = os.getenv("FLASK_ENV", "development")
    
    if env == "production":
        return ProductionConfig()
    elif env == "testing":
        return TestingConfig()
    else:
        return DevelopmentConfig()
