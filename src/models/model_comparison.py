"""
Model comparison and visualization utilities
"""
import logging
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
from typing import List, Dict
from .base_model import BaseModel

logger = logging.getLogger(__name__)

sns.set_style("whitegrid")


class ModelComparison:
    """Compare multiple models and visualize results"""
    
    def __init__(self, models: List[BaseModel]):
        self.models = models
        logger.info(f"Initialized ModelComparison with {len(models)} models")
    
    def get_comparison_dataframe(self) -> pd.DataFrame:
        """Get comparison metrics as a DataFrame"""
        data = []
        for model in self.models:
            info = model.get_info()
            row = {
                'Model': info['name'],
                'RMSE': info['metrics'].get('rmse', None),
                'MAE': info['metrics'].get('mae', None),
                'R2': info['metrics'].get('r2', None),
                'Training Time (s)': info.get('training_time', None)
            }
            data.append(row)
        
        df = pd.DataFrame(data)
        logger.info("Generated comparison dataframe")
        return df
    
    def plot_comparison(self, save_path: str = 'outputs/model_comparison.png') -> None:
        """Plot model comparison visualizations"""
        logger.info("Generating model comparison plots")
        
        df = self.get_comparison_dataframe()
        
        fig, axes = plt.subplots(2, 2, figsize=(14, 10))
        fig.suptitle('Model Performance Comparison', fontsize=16, fontweight='bold')
        
        # RMSE comparison
        axes[0, 0].bar(df['Model'], df['RMSE'], color='steelblue', alpha=0.7)
        axes[0, 0].set_title('Root Mean Squared Error (Lower is Better)', fontweight='bold')
        axes[0, 0].set_ylabel('RMSE')
        axes[0, 0].tick_params(axis='x', rotation=45)
        
        # MAE comparison
        axes[0, 1].bar(df['Model'], df['MAE'], color='coral', alpha=0.7)
        axes[0, 1].set_title('Mean Absolute Error (Lower is Better)', fontweight='bold')
        axes[0, 1].set_ylabel('MAE')
        axes[0, 1].tick_params(axis='x', rotation=45)
        
        # R2 comparison
        axes[1, 0].bar(df['Model'], df['R2'], color='seagreen', alpha=0.7)
        axes[1, 0].set_title('R² Score (Higher is Better)', fontweight='bold')
        axes[1, 0].set_ylabel('R²')
        axes[1, 0].axhline(y=0, color='red', linestyle='--', linewidth=1)
        axes[1, 0].tick_params(axis='x', rotation=45)
        
        # Training time comparison
        axes[1, 1].bar(df['Model'], df['Training Time (s)'], color='mediumpurple', alpha=0.7)
        axes[1, 1].set_title('Training Time (Lower is Better)', fontweight='bold')
        axes[1, 1].set_ylabel('Seconds')
        axes[1, 1].tick_params(axis='x', rotation=45)
        
        plt.tight_layout()
        
        # Ensure output directory exists
        import os
        os.makedirs(os.path.dirname(save_path), exist_ok=True)
        
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        logger.info(f"Saved model comparison plot to {save_path}")
        
        plt.close()
    
    def get_best_model(self, metric: str = 'rmse') -> BaseModel:
        """Get the best performing model based on a metric"""
        if metric not in ['rmse', 'mae', 'r2']:
            raise ValueError(f"Invalid metric: {metric}")
        
        best_model = None
        best_value = float('inf') if metric in ['rmse', 'mae'] else float('-inf')
        
        for model in self.models:
            if not model.is_trained:
                continue
            
            value = model.metrics.get(metric)
            if value is None:
                continue
            
            if metric in ['rmse', 'mae']:
                if value < best_value:
                    best_value = value
                    best_model = model
            else:  # r2
                if value > best_value:
                    best_value = value
                    best_model = model
        
        logger.info(f"Best model by {metric}: {best_model.name if best_model else 'None'}")
        return best_model
