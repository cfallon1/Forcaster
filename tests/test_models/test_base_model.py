"""
Unit tests for base model
"""
import pytest
import numpy as np
from src.models.base_model import BaseModel


class DummyModel(BaseModel):
    """Dummy model for testing BaseModel"""
    
    def __init__(self):
        super().__init__("Dummy")
        self.trained_data = None
    
    def train(self, X_train, y_train):
        self.trained_data = (X_train, y_train)
        self.is_trained = True
    
    def predict(self, X):
        if not self.is_trained:
            raise ValueError("Model not trained")
        return np.ones(X.shape[0])


class TestBaseModel:
    """Test suite for BaseModel"""
    
    def test_model_initialization(self):
        """Test model initialization"""
        model = DummyModel()
        assert model.name == "Dummy"
        assert not model.is_trained
        assert model.metrics == {}
    
    def test_model_training(self):
        """Test model training"""
        model = DummyModel()
        X_train = np.array([[1, 2], [3, 4]])
        y_train = np.array([1, 2])
        
        model.train(X_train, y_train)
        
        assert model.is_trained
        assert model.trained_data is not None
    
    def test_prediction_without_training(self):
        """Test that prediction fails without training"""
        model = DummyModel()
        X_test = np.array([[1, 2]])
        
        with pytest.raises(ValueError, match="not trained"):
            model.predict(X_test)
    
    def test_prediction_after_training(self):
        """Test prediction after training"""
        model = DummyModel()
        X_train = np.array([[1, 2], [3, 4]])
        y_train = np.array([1, 2])
        X_test = np.array([[5, 6], [7, 8]])
        
        model.train(X_train, y_train)
        predictions = model.predict(X_test)
        
        assert predictions.shape == (2,)
        assert np.all(predictions == 1)
    
    def test_evaluation(self):
        """Test model evaluation"""
        model = DummyModel()
        X_train = np.array([[1, 2], [3, 4]])
        y_train = np.array([1, 2])
        X_test = np.array([[5, 6], [7, 8]])
        y_test = np.array([1, 1])
        
        model.train(X_train, y_train)
        metrics = model.evaluate(X_test, y_test)
        
        assert 'rmse' in metrics
        assert 'mae' in metrics
        assert 'r2' in metrics
        assert 'inference_time' in metrics
        assert metrics['mae'] == 0.0  # Perfect predictions
    
    def test_evaluation_without_training(self):
        """Test that evaluation fails without training"""
        model = DummyModel()
        X_test = np.array([[1, 2]])
        y_test = np.array([1])
        
        with pytest.raises(ValueError, match="must be trained"):
            model.evaluate(X_test, y_test)
    
    def test_get_metrics(self):
        """Test getting metrics"""
        model = DummyModel()
        X_train = np.array([[1, 2], [3, 4]])
        y_train = np.array([1, 2])
        X_test = np.array([[5, 6]])
        y_test = np.array([1])
        
        model.train(X_train, y_train)
        model.evaluate(X_test, y_test)
        
        metrics = model.get_metrics()
        assert isinstance(metrics, dict)
        assert len(metrics) > 0
    
    def test_get_info(self):
        """Test getting model info"""
        model = DummyModel()
        info = model.get_info()
        
        assert info['name'] == "Dummy"
        assert info['is_trained'] == False
        assert 'metrics' in info
