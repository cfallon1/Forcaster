"""
Unit tests for Random Forest model
"""
import pytest
import numpy as np
from src.models.random_forest_model import RandomForestModel


class TestRandomForestModel:
    """Test suite for RandomForestModel"""
    
    @pytest.fixture
    def sample_data(self):
        """Generate sample training data"""
        np.random.seed(42)
        X = np.random.randn(100, 5)
        y = X[:, 0] * 2 + X[:, 1] * 3 + np.random.randn(100) * 0.1
        return X, y
    
    def test_model_initialization(self):
        """Test model initialization"""
        model = RandomForestModel(n_estimators=50, max_depth=5)
        
        assert model.name == "RandomForest"
        assert not model.is_trained
        assert model.hyperparameters['n_estimators'] == 50
        assert model.hyperparameters['max_depth'] == 5
    
    def test_model_training(self, sample_data):
        """Test model training"""
        X, y = sample_data
        model = RandomForestModel()
        
        model.train(X, y)
        
        assert model.is_trained
        assert model.training_time > 0
    
    def test_prediction(self, sample_data):
        """Test model prediction"""
        X, y = sample_data
        model = RandomForestModel(n_estimators=10)
        
        model.train(X[:80], y[:80])
        predictions = model.predict(X[80:])
        
        assert predictions.shape == (20,)
        assert np.all(np.isfinite(predictions))
    
    def test_prediction_without_training(self):
        """Test that prediction fails without training"""
        model = RandomForestModel()
        X = np.random.randn(10, 5)
        
        with pytest.raises(ValueError, match="must be trained"):
            model.predict(X)
    
    def test_evaluation(self, sample_data):
        """Test model evaluation"""
        X, y = sample_data
        model = RandomForestModel(n_estimators=10)
        
        model.train(X[:80], y[:80])
        metrics = model.evaluate(X[80:], y[80:])
        
        assert 'rmse' in metrics
        assert 'mae' in metrics
        assert 'r2' in metrics
        assert metrics['r2'] > 0.5  # Should have decent fit
    
    def test_feature_importance(self, sample_data):
        """Test feature importance"""
        X, y = sample_data
        model = RandomForestModel(n_estimators=10)
        
        model.train(X, y)
        importance = model.get_feature_importance()
        
        assert importance.shape == (5,)
        assert np.all(importance >= 0)
        assert np.isclose(np.sum(importance), 1.0)
    
    def test_feature_importance_without_training(self):
        """Test that feature importance fails without training"""
        model = RandomForestModel()
        
        with pytest.raises(ValueError, match="must be trained"):
            model.get_feature_importance()
