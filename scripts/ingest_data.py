"""
Data ingestion script
Fetches and processes country economic data
"""
import pandas as pd
import numpy as np
import logging
import argparse
import os
from datetime import datetime, timedelta

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def generate_synthetic_data(num_samples: int = 1000) -> pd.DataFrame:
    """
    Generate synthetic country economic data for demonstration
    In production, this would fetch from real APIs/databases
    """
    logger.info(f"Generating {num_samples} synthetic data samples")
    
    np.random.seed(42)
    
    countries = ['USA', 'UK', 'Germany', 'France', 'Japan', 'Canada', 'Italy', 'Spain']
    
    data = []
    base_date = datetime(2020, 1, 1)
    
    for i in range(num_samples):
        country = np.random.choice(countries)
        date = base_date + timedelta(days=i % 365)
        
        # Generate correlated economic indicators
        gdp_growth = np.random.normal(2.0, 1.5)
        inflation = np.random.normal(3.5, 1.2)
        unemployment = np.random.normal(5.0, 2.0)
        interest_rate = np.random.normal(2.5, 1.0)
        trade_balance = np.random.normal(0, 50)
        
        # Target: future GDP growth (simplified)
        future_gdp = gdp_growth * 1.1 + inflation * 0.05 - unemployment * 0.1 + np.random.normal(0, 0.5)
        
        data.append({
            'date': date,
            'country': country,
            'gdp_growth': gdp_growth,
            'inflation': inflation,
            'unemployment': unemployment,
            'interest_rate': interest_rate,
            'trade_balance': trade_balance,
            'future_gdp_growth': future_gdp
        })
    
    df = pd.DataFrame(data)
    logger.info(f"Generated dataframe with shape {df.shape}")
    
    return df


def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """Clean and preprocess the data"""
    logger.info("Cleaning data")
    
    # Remove duplicates
    initial_rows = len(df)
    df = df.drop_duplicates()
    logger.info(f"Removed {initial_rows - len(df)} duplicate rows")
    
    # Handle missing values (if any)
    missing = df.isnull().sum().sum()
    if missing > 0:
        logger.info(f"Handling {missing} missing values")
        df = df.fillna(df.mean(numeric_only=True))
    
    # Remove outliers (values beyond 3 standard deviations)
    numeric_cols = df.select_dtypes(include=[np.number]).columns
    for col in numeric_cols:
        mean = df[col].mean()
        std = df[col].std()
        df = df[(df[col] >= mean - 3*std) & (df[col] <= mean + 3*std)]
    
    logger.info(f"Cleaned dataframe shape: {df.shape}")
    
    return df


def save_data(df: pd.DataFrame, output_dir: str = 'data') -> None:
    """Save processed data"""
    os.makedirs(output_dir, exist_ok=True)
    
    output_path = os.path.join(output_dir, 'processed_data.csv')
    df.to_csv(output_path, index=False)
    
    logger.info(f"Data saved to {output_path}")
    
    # Save summary statistics
    summary_path = os.path.join(output_dir, 'data_summary.txt')
    with open(summary_path, 'w') as f:
        f.write("Data Summary\n")
        f.write("=" * 50 + "\n\n")
        f.write(f"Total rows: {len(df)}\n")
        f.write(f"Date range: {df['date'].min()} to {df['date'].max()}\n")
        f.write(f"Countries: {df['country'].nunique()}\n")
        f.write(f"\nCountry distribution:\n{df['country'].value_counts()}\n")
        f.write(f"\nDescriptive statistics:\n{df.describe()}\n")
    
    logger.info(f"Summary saved to {summary_path}")


def main():
    """Main ingestion pipeline"""
    parser = argparse.ArgumentParser(description='Ingest economic data')
    parser.add_argument('--samples', type=int, default=1000,
                       help='Number of samples to generate')
    parser.add_argument('--source', type=str, default='synthetic',
                       choices=['synthetic', 'external'],
                       help='Data source')
    parser.add_argument('--output', type=str, default='data',
                       help='Output directory')
    
    args = parser.parse_args()
    
    logger.info("Starting data ingestion pipeline")
    logger.info(f"Source: {args.source}, Samples: {args.samples}")
    
    # Generate or fetch data
    if args.source == 'synthetic':
        df = generate_synthetic_data(args.samples)
    else:
        # In production, fetch from external API
        logger.info("External source selected - using synthetic data as fallback")
        df = generate_synthetic_data(args.samples)
    
    # Clean data
    df = clean_data(df)
    
    # Save data
    save_data(df, args.output)
    
    logger.info("Data ingestion completed successfully")


if __name__ == '__main__':
    main()
