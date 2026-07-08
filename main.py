#!/usr/bin/env python3
"""
Weather Dashboard API
A modern, responsive weather dashboard with real-time data from OpenWeatherMap API
"""

import os
import logging
from datetime import datetime, timedelta
from functools import wraps
from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv
import requests
from typing import Dict, Any, Optional

# Load environment variables
load_dotenv()

# Initialize Flask app
app = Flask(__name__)
CORS(app, resources={r"/*": {"origins": os.getenv('ALLOWED_ORIGINS', 'localhost:3000').split(',')}})

# Configuration
app.config['JSON_SORT_KEYS'] = False
app.config['OPENWEATHER_API_KEY'] = os.getenv('OPENWEATHER_API_KEY')
app.config['OPENWEATHER_BASE_URL'] = os.getenv('OPENWEATHER_BASE_URL', 'https://api.openweathermap.org/data/2.5')

# Setup logging
log_level = os.getenv('LOG_LEVEL', 'info').upper()
logging.basicConfig(
    level=getattr(logging, log_level),
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# In-memory cache with TTL
cache: Dict[str, Dict[str, Any]] = {}
CACHE_ENABLED = os.getenv('CACHE_ENABLED', 'true').lower() == 'true'
CACHE_DURATION = int(os.getenv('CACHE_DURATION', 600))


def get_cache(key: str) -> Optional[Any]:
    """Get value from cache if not expired"""
    if not CACHE_ENABLED or key not in cache:
        return None
    
    cached = cache[key]
    if datetime.now() > cached['expires']:
        del cache[key]
        return None
    
    return cached['data']


def set_cache(key: str, data: Any) -> None:
    """Store value in cache with TTL"""
    if not CACHE_ENABLED:
        return
    
    cache[key] = {
        'data': data,
        'expires': datetime.now() + timedelta(seconds=CACHE_DURATION)
    }


def rate_limit():
    """Simple rate limiting decorator"""
    def decorator(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            # Rate limiting logic would go here
            # For now, just pass through
            return f(*args, **kwargs)
        return decorated_function
    return decorator


@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({
        'status': 'ok',
        'service': 'weather-dashboard',
        'timestamp': datetime.now().isoformat(),
        'version': '1.0.0'
    }), 200


@app.route('/api/weather', methods=['GET'])
@rate_limit()
def get_weather():
    """
    Get weather data for a location
    Query parameters:
    - city: City name (required)
    - units: Temperature units (metric, imperial, standard) - default: metric
    """
    try:
        city = request.args.get('city')
        units = request.args.get('units', 'metric')
        
        if not city:
            return jsonify({'error': 'City parameter is required'}), 400
        
        # Check cache first
        cache_key = f"weather_{city}_{units}"
        cached_data = get_cache(cache_key)
        if cached_data:
            logger.info(f"Cache hit for {city}")
            return jsonify({**cached_data, 'cached': True}), 200
        
        # Fetch from OpenWeatherMap API
        api_key = app.config['OPENWEATHER_API_KEY']
        if not api_key:
            logger.error("OpenWeather API key not configured")
            return jsonify({'error': 'API key not configured'}), 500
        
        url = f"{app.config['OPENWEATHER_BASE_URL']}/weather"
        params = {
            'q': city,
            'units': units,
            'appid': api_key
        }
        
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        
        data = response.json()
        
        # Format response
        weather_data = {
            'city': data.get('name'),
            'country': data.get('sys', {}).get('country'),
            'temperature': data.get('main', {}).get('temp'),
            'feels_like': data.get('main', {}).get('feels_like'),
            'humidity': data.get('main', {}).get('humidity'),
            'pressure': data.get('main', {}).get('pressure'),
            'weather': data.get('weather', [{}])[0].get('main'),
            'description': data.get('weather', [{}])[0].get('description'),
            'wind_speed': data.get('wind', {}).get('speed'),
            'cloudiness': data.get('clouds', {}).get('all'),
            'timestamp': datetime.now().isoformat(),
            'cached': False
        }
        
        # Cache the result
        set_cache(cache_key, weather_data)
        logger.info(f"Weather data fetched for {city}")
        
        return jsonify(weather_data), 200
    
    except requests.exceptions.Timeout:
        logger.error("OpenWeather API request timeout")
        return jsonify({'error': 'API request timeout'}), 504
    except requests.exceptions.HTTPError as e:
        if e.response.status_code == 404:
            logger.warning(f"City not found: {city}")
            return jsonify({'error': 'City not found'}), 404
        logger.error(f"API error: {e}")
        return jsonify({'error': 'API error'}), 500
    except Exception as e:
        logger.error(f"Unexpected error: {e}")
        return jsonify({'error': 'Internal server error'}), 500


@app.route('/api/forecast', methods=['GET'])
@rate_limit()
def get_forecast():
    """
    Get 5-day weather forecast
    Query parameters:
    - city: City name (required)
    - units: Temperature units (metric, imperial, standard) - default: metric
    """
    try:
        city = request.args.get('city')
        units = request.args.get('units', 'metric')
        
        if not city:
            return jsonify({'error': 'City parameter is required'}), 400
        
        # Check cache
        cache_key = f"forecast_{city}_{units}"
        cached_data = get_cache(cache_key)
        if cached_data:
            return jsonify({**cached_data, 'cached': True}), 200
        
        api_key = app.config['OPENWEATHER_API_KEY']
        if not api_key:
            return jsonify({'error': 'API key not configured'}), 500
        
        url = f"{app.config['OPENWEATHER_BASE_URL']}/forecast"
        params = {
            'q': city,
            'units': units,
            'appid': api_key
        }
        
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        
        data = response.json()
        
        # Format forecast
        forecast_data = {
            'city': data.get('city', {}).get('name'),
            'country': data.get('city', {}).get('country'),
            'forecasts': [
                {
                    'date': item.get('dt_txt'),
                    'temperature': item.get('main', {}).get('temp'),
                    'weather': item.get('weather', [{}])[0].get('main'),
                    'description': item.get('weather', [{}])[0].get('description'),
                    'wind_speed': item.get('wind', {}).get('speed'),
                    'humidity': item.get('main', {}).get('humidity')
                }
                for item in data.get('list', [])
            ],
            'timestamp': datetime.now().isoformat(),
            'cached': False
        }
        
        set_cache(cache_key, forecast_data)
        logger.info(f"Forecast data fetched for {city}")
        
        return jsonify(forecast_data), 200
    
    except Exception as e:
        logger.error(f"Error fetching forecast: {e}")
        return jsonify({'error': 'Internal server error'}), 500


@app.route('/api/cache/clear', methods=['POST'])
def clear_cache():
    """Clear cache"""
    global cache
    cache.clear()
    logger.info("Cache cleared")
    return jsonify({'status': 'Cache cleared'}), 200


@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return jsonify({'error': 'Endpoint not found'}), 404


@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    logger.error(f"Internal server error: {error}")
    return jsonify({'error': 'Internal server error'}), 500


if __name__ == '__main__':
    port = int(os.getenv('PORT', 5000))
    debug = os.getenv('NODE_ENV', 'development') == 'development'
    
    logger.info(f"Starting Weather Dashboard on port {port}")
    logger.info(f"Debug mode: {debug}")
    logger.info(f"Cache enabled: {CACHE_ENABLED}")
    
    app.run(
        host='0.0.0.0',
        port=port,
        debug=debug,
        use_reloader=debug
    )
