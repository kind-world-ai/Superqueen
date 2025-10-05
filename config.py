"""
SuperQueen AI - Configuration
Centralized configuration management
"""
import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    """Application configuration"""

    # Claude API
    ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")

    # Messaging
    TWILIO_ACCOUNT_SID = os.getenv("TWILIO_ACCOUNT_SID")
    TWILIO_AUTH_TOKEN = os.getenv("TWILIO_AUTH_TOKEN")
    TWILIO_PHONE_NUMBER = os.getenv("TWILIO_PHONE_NUMBER")
    TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")

    # Location Services
    MAPBOX_ACCESS_TOKEN = os.getenv("MAPBOX_ACCESS_TOKEN")

    # Safety Services
    RAPIDSOS_API_KEY = os.getenv("RAPIDSOS_API_KEY")

    # Ride Services
    UBER_CLIENT_ID = os.getenv("UBER_CLIENT_ID")
    UBER_CLIENT_SECRET = os.getenv("UBER_CLIENT_SECRET")

    # Grocery Services
    INSTACART_API_KEY = os.getenv("INSTACART_API_KEY")

    # Commerce
    VIGLINK_API_KEY = os.getenv("VIGLINK_API_KEY")
    STRIPE_SECRET_KEY = os.getenv("STRIPE_SECRET_KEY")
    STRIPE_PUBLISHABLE_KEY = os.getenv("STRIPE_PUBLISHABLE_KEY")

    # Database
    REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379")

    # Server
    PORT = int(os.getenv("PORT", 8000))
    WEBHOOK_URL = os.getenv("WEBHOOK_URL", "http://localhost:8000")

    # Emergency Keywords
    EMERGENCY_KEYWORDS = [
        "sos", "emergency", "help me", "unsafe", "danger",
        "call 911", "need help", "in trouble", "911"
    ]

    # Place Labels
    PLACE_LABELS = ["home", "daycare", "work", "gym", "grocery", "fitness"]
