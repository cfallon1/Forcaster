"""
Baseline model implementation (simple mean predictor)
"""
import logging
import time
import numpy as np
from .base_model import BaseModel

logger = logging.getLogger(__name__)


class BaselineModel(BaseModel):
    """Baseline model that predicts the mean of training data"""
    
    def __init__(self):
        super().__init__("Baseline")
        self.mean_value = None
        logger.info("Created Baseline (mean) model")
    
    def train(self, X_train: np.ndarray, y_train: np.ndarray) -> None:
        """Train the baseline model (compute mean)"""
        logger.info(f"Training {self.name} model on {X_train.shape[0]} samples")
        start_time = time.time()
        
        self.mean_value = np.mean(y_train)
        
        self.training_time = time.time() - start_time
        self.is_trained = True
        
        logger.info(f"{self.name} training completed in {self.training_time:.4f} seconds")
        logger.info(f"Mean value: {self.mean_value:.4f}")
    
    def predict(self, X: np.ndarray) -> np.ndarray:
        """Make predictions (return mean for all samples)"""
        if not self.is_trained:
            raise ValueError(f"{self.name} model must be trained before prediction")
        
        logger.debug(f"Making predictions with {self.name} on {X.shape[0]} samples")
        return np.full(X.shape[0], self.mean_value)
