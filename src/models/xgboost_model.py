"""
XGBoost model implementation
"""
import logging
import time
import numpy as np
import xgboost as xgb
from .base_model import BaseModel

logger = logging.getLogger(__name__)


class XGBoostModel(BaseModel):
    """XGBoost regression model"""
    
    def __init__(self, n_estimators: int = 100, learning_rate: float = 0.1, 
                 max_depth: int = 6, random_state: int = 42):
        super().__init__("XGBoost")
        self.model = xgb.XGBRegressor(
            n_estimators=n_estimators,
            learning_rate=learning_rate,
            max_depth=max_depth,
            random_state=random_state,
            n_jobs=-1
        )
        self.hyperparameters = {
            'n_estimators': n_estimators,
            'learning_rate': learning_rate,
            'max_depth': max_depth,
            'random_state': random_state
        }
        logger.info(f"Created XGBoost model with params: {self.hyperparameters}")
    
    def train(self, X_train: np.ndarray, y_train: np.ndarray) -> None:
        """Train the XGBoost model"""
        logger.info(f"Training {self.name} model on {X_train.shape[0]} samples")
        start_time = time.time()
        
        self.model.fit(X_train, y_train)
        
        self.training_time = time.time() - start_time
        self.is_trained = True
        
        logger.info(f"{self.name} training completed in {self.training_time:.2f} seconds")
    
    def predict(self, X: np.ndarray) -> np.ndarray:
        """Make predictions"""
        if not self.is_trained:
            raise ValueError(f"{self.name} model must be trained before prediction")
        
        logger.debug(f"Making predictions with {self.name} on {X.shape[0]} samples")
        return self.model.predict(X)
    
    def get_feature_importance(self) -> np.ndarray:
        """Get feature importance scores"""
        if not self.is_trained:
            raise ValueError(f"{self.name} model must be trained before getting feature importance")
        
        return self.model.feature_importances_
