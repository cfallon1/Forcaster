"""
Training script - trains multiple models and compares them
"""
import pandas as pd
import numpy as np
import logging
import argparse
import os
import joblib
from sklearn.model_selection import train_test_split

import sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.models import BaselineModel, RandomForestModel, XGBoostModel, ModelComparison
from src.utils.logging_config import setup_logging

setup_logging(log_level='INFO')
logger = logging.getLogger(__name__)


def load_data(data_path: str = 'data/processed_data.csv') -> pd.DataFrame:
    """Load processed data"""
    logger.info(f"Loading data from {data_path}")
    
    if not os.path.exists(data_path):
        logger.error(f"Data file not found: {data_path}")
        logger.info("Please run: python scripts/ingest_data.py")
        raise FileNotFoundError(f"Data file not found: {data_path}")
    
    df = pd.read_csv(data_path)
    logger.info(f"Loaded {len(df)} samples")
    
    return df


def prepare_features(df: pd.DataFrame):
    """Prepare features and target"""
    logger.info("Preparing features")
    
    feature_cols = ['gdp_growth', 'inflation', 'unemployment', 'interest_rate', 'trade_balance']
    target_col = 'future_gdp_growth'
    
    X = df[feature_cols].values
    y = df[target_col].values
    
    logger.info(f"Features shape: {X.shape}, Target shape: {y.shape}")
    
    return X, y, feature_cols


def train_models(X_train, y_train, X_test, y_test):
    """Train and evaluate multiple models"""
    logger.info("Training models...")
    
    # Initialize models
    models = [
        BaselineModel(),
        RandomForestModel(n_estimators=100, max_depth=10),
        XGBoostModel(n_estimators=100, learning_rate=0.1)
    ]
    
    # Train and evaluate each model
    for model in models:
        logger.info(f"\nTraining {model.name}...")
        model.train(X_train, y_train)
        
        logger.info(f"Evaluating {model.name}...")
        metrics = model.evaluate(X_test, y_test)
        
        logger.info(f"{model.name} Results:")
        logger.info(f"  RMSE: {metrics['rmse']:.4f}")
        logger.info(f"  MAE: {metrics['mae']:.4f}")
        logger.info(f"  R2: {metrics['r2']:.4f}")
        logger.info(f"  Training time: {model.training_time:.4f}s")
    
    return models


def save_models(models, output_dir: str = 'models'):
    """Save trained models"""
    os.makedirs(output_dir, exist_ok=True)
    
    # Save all models
    for model in models:
        model_path = os.path.join(output_dir, f'{model.name.lower()}_model.pkl')
        joblib.dump(model, model_path)
        logger.info(f"Saved {model.name} to {model_path}")
    
    # Save best model (by R2 score)
    comparison = ModelComparison(models)
    best_model = comparison.get_best_model(metric='r2')
    
    if best_model:
        best_path = os.path.join(output_dir, 'best_model.pkl')
        joblib.dump(best_model, best_path)
        logger.info(f"Saved best model ({best_model.name}) to {best_path}")
    
    return best_model


def main():
    """Main training pipeline"""
    parser = argparse.ArgumentParser(description='Train ML models')
    parser.add_argument('--data', type=str, default='data/processed_data.csv',
                       help='Path to processed data')
    parser.add_argument('--output', type=str, default='models',
                       help='Output directory for models')
    parser.add_argument('--test-size', type=float, default=0.2,
                       help='Test set size')
    
    args = parser.parse_args()
    
    logger.info("=" * 60)
    logger.info("Starting model training pipeline")
    logger.info("=" * 60)
    
    # Load data
    df = load_data(args.data)
    
    # Prepare features
    X, y, feature_cols = prepare_features(df)
    
    # Split data
    logger.info(f"Splitting data (test_size={args.test_size})")
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=args.test_size, random_state=42
    )
    logger.info(f"Train size: {X_train.shape[0]}, Test size: {X_test.shape[0]}")
    
    # Train models
    models = train_models(X_train, y_train, X_test, y_test)
    
    # Compare models
    logger.info("\n" + "=" * 60)
    logger.info("Model Comparison")
    logger.info("=" * 60)
    
    comparison = ModelComparison(models)
    df_comparison = comparison.get_comparison_dataframe()
    print("\n" + df_comparison.to_string(index=False))
    
    # Save comparison plot
    comparison.plot_comparison()
    logger.info("\nModel comparison plot saved to: outputs/model_comparison.png")
    
    # Save models
    best_model = save_models(models, args.output)
    
    logger.info("\n" + "=" * 60)
    logger.info(f"Training completed! Best model: {best_model.name}")
    logger.info("=" * 60)


if __name__ == '__main__':
    main()
