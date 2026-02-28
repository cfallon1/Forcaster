"""
Unit tests for Flask API
"""
import pytest
import json
from src.api.app import app


@pytest.fixture
def client():
    """Create test client"""
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client


class TestAPI:
    """Test suite for Flask API"""
    
    def test_health_check(self, client):
        """Test health check endpoint"""
        response = client.get('/health')
        data = json.loads(response.data)
        
        assert response.status_code == 200
        assert data['status'] == 'healthy'
        assert 'model_loaded' in data
    
    def test_predict_single_country_usa(self, client):
        """Test prediction for USA"""
        response = client.get('/api/predict/USA')
        data = json.loads(response.data)
        
        assert response.status_code == 200
        assert data['country'] == 'USA'
        assert 'prediction' in data
        assert 'current_data' in data
        assert isinstance(data['prediction'], (int, float))
    
    def test_predict_single_country_uk(self, client):
        """Test prediction for UK"""
        response = client.get('/api/predict/UK')
        data = json.loads(response.data)
        
        assert response.status_code == 200
        assert data['country'] == 'UK'
        assert 'prediction' in data
    
    def test_predict_single_country_case_insensitive(self, client):
        """Test that country names are case-insensitive"""
        response = client.get('/api/predict/usa')
        data = json.loads(response.data)
        
        assert response.status_code == 200
        assert data['country'] == 'USA'
    
    def test_predict_invalid_country(self, client):
        """Test prediction for invalid country"""
        response = client.get('/api/predict/INVALID')
        data = json.loads(response.data)
        
        assert response.status_code == 404
        assert 'error' in data
        assert 'available_countries' in data
    
    def test_predict_all_countries(self, client):
        """Test prediction for all countries"""
        response = client.get('/api/predict/all')
        data = json.loads(response.data)
        
        assert response.status_code == 200
        assert 'predictions' in data
        assert 'total_countries' in data
        assert data['total_countries'] >= 5
        assert 'USA' in data['predictions']
        assert 'UK' in data['predictions']
    
    def test_batch_prediction(self, client):
        """Test batch prediction endpoint"""
        payload = {
            'countries': ['USA', 'UK', 'Germany']
        }
        
        response = client.post(
            '/api/predict',
            data=json.dumps(payload),
            content_type='application/json'
        )
        data = json.loads(response.data)
        
        assert response.status_code == 200
        assert 'predictions' in data
        assert 'USA' in data['predictions']
        assert 'UK' in data['predictions']
        assert 'GERMANY' in data['predictions']
    
    def test_batch_prediction_missing_data(self, client):
        """Test batch prediction with missing data"""
        response = client.post(
            '/api/predict',
            data=json.dumps({}),
            content_type='application/json'
        )
        
        assert response.status_code == 400
    
    def test_batch_prediction_with_invalid_country(self, client):
        """Test batch prediction with invalid country"""
        payload = {
            'countries': ['USA', 'INVALID']
        }
        
        response = client.post(
            '/api/predict',
            data=json.dumps(payload),
            content_type='application/json'
        )
        data = json.loads(response.data)
        
        assert response.status_code == 200
        assert 'USA' in data['predictions']
        assert 'INVALID' in data['predictions']
        assert 'error' in data['predictions']['INVALID']
    
    def test_performance_metrics(self, client):
        """Test performance metrics endpoint"""
        # Make some requests first
        client.get('/api/predict/USA')
        client.get('/api/predict/UK')
        
        response = client.get('/api/models/performance')
        data = json.loads(response.data)
        
        assert response.status_code == 200
        assert 'total_requests' in data
        assert data['total_requests'] >= 2
    
    def test_model_info(self, client):
        """Test model info endpoint"""
        response = client.get('/api/models/info')
        data = json.loads(response.data)
        
        assert response.status_code == 200
        assert 'model_loaded' in data
        assert 'available_countries' in data
        assert len(data['available_countries']) >= 5
    
    def test_404_error(self, client):
        """Test 404 error handling"""
        response = client.get('/nonexistent')
        data = json.loads(response.data)
        
        assert response.status_code == 404
        assert 'error' in data
