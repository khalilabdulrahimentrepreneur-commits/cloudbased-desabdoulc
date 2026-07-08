import pytest
import json
from main import app


@pytest.fixture
def client():
    """Create a test client"""
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client


class TestHealthCheck:
    """Test health check endpoint"""
    
    def test_health_check(self, client):
        """Test GET /health returns 200"""
        response = client.get('/health')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['status'] == 'ok'
        assert data['service'] == 'weather-dashboard'


class TestWeatherAPI:
    """Test weather API endpoints"""
    
    def test_weather_missing_city(self, client):
        """Test GET /api/weather without city parameter"""
        response = client.get('/api/weather')
        assert response.status_code == 400
        data = json.loads(response.data)
        assert 'error' in data
    
    def test_weather_invalid_endpoint(self, client):
        """Test invalid endpoint"""
        response = client.get('/api/invalid')
        assert response.status_code == 404


class TestForecastAPI:
    """Test forecast API endpoints"""
    
    def test_forecast_missing_city(self, client):
        """Test GET /api/forecast without city parameter"""
        response = client.get('/api/forecast')
        assert response.status_code == 400
        data = json.loads(response.data)
        assert 'error' in data


class TestCacheAPI:
    """Test cache management endpoints"""
    
    def test_clear_cache(self, client):
        """Test POST /api/cache/clear"""
        response = client.post('/api/cache/clear')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert 'status' in data
