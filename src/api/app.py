"""
Flask REST API for country forecasting
"""
import logging
import os
import joblib
from flask import Flask, jsonify, request
from flask_cors import CORS
import numpy as np

from src.utils.logging_config import setup_logging
from src.monitoring.performance import performance_monitor, monitor_performance

# Setup logging
setup_logging()
logger = logging.getLogger(__name__)

app = Flask(__name__)
CORS(app)

# Load models (these would be pre-trained)
MODELS_DIR = 'models'
BEST_MODEL = None
MODEL_INFO = {}

# Sample country data
COUNTRIES = {
    'USA': {'code': 'USA', 'gdp_growth': 2.3, 'inflation': 3.1, 'unemployment': 3.8},
    'UK': {'code': 'UK', 'gdp_growth': 1.8, 'inflation': 4.2, 'unemployment': 4.1},
    'Germany': {'code': 'GER', 'gdp_growth': 1.2, 'inflation': 5.8, 'unemployment': 3.1},
    'France': {'code': 'FRA', 'gdp_growth': 1.5, 'inflation': 4.9, 'unemployment': 7.3},
    'Japan': {'code': 'JPN', 'gdp_growth': 0.9, 'inflation': 2.8, 'unemployment': 2.6},
}


def load_best_model():
    """Load the best trained model"""
    global BEST_MODEL, MODEL_INFO
    
    model_path = os.path.join(MODELS_DIR, 'best_model.pkl')
    
    if os.path.exists(model_path):
        try:
            BEST_MODEL = joblib.load(model_path)
            logger.info(f"Loaded model from {model_path}")
            MODEL_INFO = BEST_MODEL.get_info() if hasattr(BEST_MODEL, 'get_info') else {}
        except Exception as e:
            logger.warning(f"Could not load model: {e}")
            BEST_MODEL = None
    else:
        logger.warning(f"Model file not found at {model_path}")


# Load model on startup
load_best_model()


@app.route('/health', methods=['GET'])
@monitor_performance('health')
def health_check():
    """Health check endpoint"""
    logger.info("Health check requested")
    return jsonify({
        'status': 'healthy',
        'model_loaded': BEST_MODEL is not None,
        'models_available': len(COUNTRIES)
    }), 200


@app.route('/api/predict/<country>', methods=['GET'])
@monitor_performance('predict_country')
def predict_country(country: str):
    """Get prediction for a specific country"""
    logger.info(f"Prediction requested for country: {country}")
    
    country_upper = country.upper()
    
    if country_upper not in COUNTRIES:
        logger.warning(f"Country not found: {country}")
        return jsonify({
            'error': f'Country {country} not found',
            'available_countries': list(COUNTRIES.keys())
        }), 404
    
    country_data = COUNTRIES[country_upper]
    
    # Make prediction if model is loaded
    if BEST_MODEL and hasattr(BEST_MODEL, 'predict'):
        try:
            # Create feature vector
            features = np.array([[
                country_data['gdp_growth'],
                country_data['inflation'],
                country_data['unemployment']
            ]])
            
            prediction = BEST_MODEL.predict(features)[0]
            
            logger.info(f"Prediction made for {country}: {prediction}")
            
            return jsonify({
                'country': country_upper,
                'current_data': country_data,
                'prediction': float(prediction),
                'model': MODEL_INFO.get('name', 'Unknown')
            }), 200
        except Exception as e:
            logger.error(f"Prediction error: {str(e)}")
            return jsonify({'error': f'Prediction failed: {str(e)}'}), 500
    else:
        # Return mock prediction if model not loaded
        mock_prediction = country_data['gdp_growth'] * 1.05
        logger.info(f"Mock prediction for {country}: {mock_prediction}")
        
        return jsonify({
            'country': country_upper,
            'current_data': country_data,
            'prediction': mock_prediction,
            'model': 'Mock Model (for demo)',
            'note': 'Using mock predictions - train models with scripts/train_models.py'
        }), 200


@app.route('/api/predict/all', methods=['GET'])
@monitor_performance('predict_all')
def predict_all_countries():
    """Get predictions for all countries"""
    logger.info("Predictions requested for all countries")
    
    predictions = {}
    
    for country_code, country_data in COUNTRIES.items():
        if BEST_MODEL and hasattr(BEST_MODEL, 'predict'):
            try:
                features = np.array([[
                    country_data['gdp_growth'],
                    country_data['inflation'],
                    country_data['unemployment']
                ]])
                
                prediction = BEST_MODEL.predict(features)[0]
                
                predictions[country_code] = {
                    'current_data': country_data,
                    'prediction': float(prediction)
                }
            except Exception as e:
                logger.error(f"Prediction error for {country_code}: {str(e)}")
                predictions[country_code] = {
                    'current_data': country_data,
                    'error': str(e)
                }
        else:
            # Mock prediction
            mock_prediction = country_data['gdp_growth'] * 1.05
            predictions[country_code] = {
                'current_data': country_data,
                'prediction': mock_prediction
            }
    
    return jsonify({
        'predictions': predictions,
        'model': MODEL_INFO.get('name', 'Mock Model'),
        'total_countries': len(predictions)
    }), 200


@app.route('/api/predict', methods=['POST'])
@monitor_performance('predict_batch')
def predict_batch():
    """Batch predictions"""
    logger.info("Batch prediction requested")
    
    try:
        data = request.get_json()
        
        if not data or 'countries' not in data:
            return jsonify({'error': 'Missing countries in request'}), 400
        
        countries = data['countries']
        predictions = {}
        
        for country in countries:
            country_upper = country.upper()
            
            if country_upper in COUNTRIES:
                country_data = COUNTRIES[country_upper]
                
                if BEST_MODEL and hasattr(BEST_MODEL, 'predict'):
                    features = np.array([[
                        country_data['gdp_growth'],
                        country_data['inflation'],
                        country_data['unemployment']
                    ]])
                    prediction = BEST_MODEL.predict(features)[0]
                else:
                    prediction = country_data['gdp_growth'] * 1.05
                
                predictions[country_upper] = {
                    'current_data': country_data,
                    'prediction': float(prediction)
                }
            else:
                predictions[country_upper] = {
                    'error': 'Country not found'
                }
        
        return jsonify({
            'predictions': predictions,
            'model': MODEL_INFO.get('name', 'Mock Model')
        }), 200
        
    except Exception as e:
        logger.error(f"Batch prediction error: {str(e)}")
        return jsonify({'error': str(e)}), 500


@app.route('/api/models/performance', methods=['GET'])
@monitor_performance('performance_metrics')
def get_performance():
    """Get performance metrics"""
    logger.info("Performance metrics requested")
    
    metrics = performance_monitor.get_metrics()
    
    if MODEL_INFO:
        metrics['model_info'] = MODEL_INFO
    
    return jsonify(metrics), 200


@app.route('/api/models/info', methods=['GET'])
def get_model_info():
    """Get model information"""
    logger.info("Model info requested")
    
    return jsonify({
        'model_loaded': BEST_MODEL is not None,
        'model_info': MODEL_INFO,
        'available_countries': list(COUNTRIES.keys())
    }), 200


@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return jsonify({'error': 'Endpoint not found'}), 404


@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    logger.error(f"Internal server error: {str(error)}")
    return jsonify({'error': 'Internal server error'}), 500


if __name__ == '__main__':
    logger.info("Starting Flask API server")
    app.run(host='0.0.0.0', port=5000, debug=False)
