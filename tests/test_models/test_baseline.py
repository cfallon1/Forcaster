"""
Unit tests for Baseline model
"""
import pytest
import numpy as np
from src.models.baseline_model import BaselineModel


class TestBaselineModel:
    """Test suite for BaselineModel"""
    
    def test_model_initialization(self):
        """Test model initialization"""
        model = BaselineModel()
        
        assert model.name == "Baseline"
        assert not model.is_trained
        assert model.mean_value is None
    
    def test_model_training(self):
        """Test model training"""
        model = BaselineModel()
        X_train = np.random.randn(100, 5)
        y_train = np.random.randn(100)
        
        model.train(X_train, y_train)
        
        assert model.is_trained
        assert model.mean_value is not None
        assert np.isclose(model.mean_value, np.mean(y_train))
    
    def test_prediction(self):
        """Test model prediction"""
        model = BaselineModel()
        X_train = np.random.randn(100, 5)
        y_train = np.array([1, 2, 3, 4, 5] * 20)
        
        model.train(X_train, y_train)
        
        X_test = np.random.randn(20, 5)
        predictions = model.predict(X_test)
        
        assert predictions.shape == (20,)
        assert np.all(predictions == model.mean_value)
    
    def test_prediction_without_training(self):
        """Test that prediction fails without training"""
        model = BaselineModel()
        X_test = np.random.randn(10, 5)
        
        with pytest.raises(ValueError, match="must be trained"):
            model.predict(X_test)
    
    def test_evaluation(self):
        """Test model evaluation"""
        model = BaselineModel()
        X_train = np.random.randn(100, 5)
        y_train = np.random.randn(100)
        X_test = np.random.randn(20, 5)
        y_test = np.random.randn(20)
        
        model.train(X_train, y_train)
        metrics = model.evaluate(X_test, y_test)
        
        assert 'rmse' in metrics
        assert 'mae' in metrics
        assert 'r2' in metrics
        assert metrics['r2'] <= 0  # Baseline usually has poor R2
