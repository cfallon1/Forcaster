"""
Unit tests for model comparison
"""
import pytest
import numpy as np
import os
from src.models.model_comparison import ModelComparison
from src.models.baseline_model import BaselineModel
from src.models.random_forest_model import RandomForestModel


class TestModelComparison:
    """Test suite for ModelComparison"""
    
    @pytest.fixture
    def trained_models(self):
        """Create trained models for testing"""
        np.random.seed(42)
        X_train = np.random.randn(100, 5)
        y_train = X_train[:, 0] * 2 + np.random.randn(100) * 0.1
        X_test = np.random.randn(20, 5)
        y_test = X_test[:, 0] * 2 + np.random.randn(20) * 0.1
        
        baseline = BaselineModel()
        rf = RandomForestModel(n_estimators=10)
        
        baseline.train(X_train, y_train)
        baseline.evaluate(X_test, y_test)
        
        rf.train(X_train, y_train)
        rf.evaluate(X_test, y_test)
        
        return [baseline, rf]
    
    def test_initialization(self, trained_models):
        """Test initialization"""
        comparison = ModelComparison(trained_models)
        assert len(comparison.models) == 2
    
    def test_get_comparison_dataframe(self, trained_models):
        """Test getting comparison dataframe"""
        comparison = ModelComparison(trained_models)
        df = comparison.get_comparison_dataframe()
        
        assert df.shape[0] == 2
        assert 'Model' in df.columns
        assert 'RMSE' in df.columns
        assert 'MAE' in df.columns
        assert 'R2' in df.columns
    
    def test_plot_comparison(self, trained_models, tmp_path):
        """Test plotting comparison"""
        comparison = ModelComparison(trained_models)
        output_path = tmp_path / "test_comparison.png"
        
        comparison.plot_comparison(save_path=str(output_path))
        
        assert output_path.exists()
    
    def test_get_best_model_by_rmse(self, trained_models):
        """Test getting best model by RMSE"""
        comparison = ModelComparison(trained_models)
        best_model = comparison.get_best_model(metric='rmse')
        
        assert best_model is not None
        assert best_model.name == "RandomForest"  # Should be better than baseline
    
    def test_get_best_model_by_r2(self, trained_models):
        """Test getting best model by R2"""
        comparison = ModelComparison(trained_models)
        best_model = comparison.get_best_model(metric='r2')
        
        assert best_model is not None
        assert best_model.name == "RandomForest"
    
    def test_get_best_model_invalid_metric(self, trained_models):
        """Test getting best model with invalid metric"""
        comparison = ModelComparison(trained_models)
        
        with pytest.raises(ValueError, match="Invalid metric"):
            comparison.get_best_model(metric='invalid')
