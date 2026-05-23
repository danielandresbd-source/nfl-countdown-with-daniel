import os
from dotenv import load_dotenv
load_dotenv()

class Config:
    SECRET_KEY       = os.environ.get("SECRET_KEY", "nfl-daniel-secret-2025")
    DATABASE_URI     = os.environ.get("DATABASE_URI", "database/nfl_countdown.db")
    NFL_API_KEY      = os.environ.get("NFL_API_KEY", "")
    NFL_API_BASE_URL = os.environ.get("NFL_API_BASE_URL", "https://api.sportradar.us/nfl/official/trial/v7/en")
    NFL_API_TIMEOUT  = 10
    NFL_API_MAX_RETRIES = 3
    SESSION_COOKIE_HTTPONLY = True
    PERMANENT_SESSION_LIFETIME = 3600

class DevelopmentConfig(Config):
    DEBUG    = True
    TESTING  = False
    USE_MOCK = not bool(os.environ.get("NFL_API_KEY"))

class ProductionConfig(Config):
    DEBUG    = False
    TESTING  = False
    USE_MOCK = False

class TestingConfig(Config):
    TESTING      = True
    DATABASE_URI = ":memory:"
    USE_MOCK     = True

config_map = {
    "development": DevelopmentConfig,
    "production":  ProductionConfig,
    "testing":     TestingConfig,
    "default":     DevelopmentConfig,
}
