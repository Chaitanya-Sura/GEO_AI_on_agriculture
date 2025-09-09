import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class Config:
    # Satellite Imagery API Keys
    SENTINEL_HUB_CLIENT_ID = os.getenv('SENTINEL_HUB_CLIENT_ID', '')
    SENTINEL_HUB_CLIENT_SECRET = os.getenv('SENTINEL_HUB_CLIENT_SECRET', '')
    
    # Weather API
    OPENWEATHER_API_KEY = os.getenv('OPENWEATHER_API_KEY', '')
    
    # Soil Data API
    SOILGRIDS_API_KEY = os.getenv('SOILGRIDS_API_KEY', '')
    
    # Application Configuration
    DEBUG = os.getenv('DEBUG', 'True').lower() == 'true'
    LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')
    MAX_AREA_SIZE = int(os.getenv('MAX_AREA_SIZE', 10000))
    
    # Default coordinates (example: India)
    DEFAULT_LAT = 20.5937
    DEFAULT_LON = 78.9629
    
    # Satellite imagery settings
    SATELLITE_RESOLUTION = 10  # meters
    IMAGE_SIZE = 512
    
    # Soil analysis parameters
    SOIL_DEPTH_LAYERS = [0, 5, 15, 30, 60, 100]  # cm
    MINERAL_THRESHOLDS = {
        'nitrogen': {'low': 0.1, 'medium': 0.2, 'high': 0.3},
        'phosphorus': {'low': 5, 'medium': 15, 'high': 25},
        'potassium': {'low': 50, 'medium': 150, 'high': 250},
        'calcium': {'low': 200, 'medium': 500, 'high': 1000},
        'magnesium': {'low': 20, 'medium': 50, 'high': 100}
    }
    
    # Water deficiency thresholds
    WATER_THRESHOLDS = {
        'soil_moisture': {'low': 0.1, 'medium': 0.3, 'high': 0.5},
        'precipitation': {'low': 500, 'medium': 1000, 'high': 1500}  # mm/year
    } 