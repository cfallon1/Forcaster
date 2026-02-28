"""
Base model interface for all ML models
"""
from abc import ABC, abstractmethod
import logging
import time
from typing import Dict, Any, Tuple
import numpy as np
from sklearn.metrics import mean_squared_error, r2_score, mean_absolute_error

logger = logging.getLogger(__name__)


class BaseModel(ABC):
    """Abstract base class for all models"""
    
    def __init__(self, name: str):
        self.name = name
        self.model = None
        self.is_trained = False
        self.metrics = {}
        self.training_time = 0
        logger.info(f"Initialized {self.name} model")
    
    @abstractmethod
    def train(self, X_train: np.ndarray, y_train: np.ndarray) -> None:
        """Train the model"""
        pass
    
    @abstractmethod
    def predict(self, X: np.ndarray) -> np.ndarray:
        """Make predictions"""
        pass
    
    def evaluate(self, X_test: np.ndarray, y_test: np.ndarray) -> Dict[str, float]:
        """Evaluate model performance"""
        logger.info(f"Evaluating {self.name} model")
        
        if not self.is_trained:
            raise ValueError(f"{self.name} model must be trained before evaluation")
        
        start_time = time.time()
        predictions = self.predict(X_test)
        inference_time = time.time() - start_time
        
        self.metrics = {
            'rmse': np.sqrt(mean_squared_error(y_test, predictions)),
            'mae': mean_absolute_error(y_test, predictions),
            'r2': r2_score(y_test, predictions),
            'inference_time': inference_time
        }
        
        logger.info(f"{self.name} metrics: {self.metrics}")
        return self.metrics
    
    def get_metrics(self) -> Dict[str, float]:
        """Get model metrics"""
        return self.metrics
    
    def get_info(self) -> Dict[str, Any]:
        """Get model information"""
        return {
            'name': self.name,
            'is_trained': self.is_trained,
            'training_time': self.training_time,
            'metrics': self.metrics
        }
