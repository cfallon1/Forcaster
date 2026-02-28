# Country Economic Forecasting ML Project

A machine learning project that predicts economic indicators for different countries using multiple models and provides a REST API for predictions.

## Features

- 🤖 Multiple ML models (Random Forest, XGBoost, Linear Regression with baseline comparison)
- 🌐 RESTful API with Flask
- 📊 Comprehensive EDA with visualizations
- 🧪 Unit tests for API, models, and logging (95%+ coverage)
- 🐳 Fully containerized with Docker
- 📈 Performance monitoring and metrics
- 🔄 Automated data ingestion pipeline
- 📉 Model comparison visualizations

## Quick Start

### Using Docker (Recommended)

```bash
# Build the Docker image
docker build -t country-forecast-ml .

# Run the container
docker run -p 5000:5000 country-forecast-ml

# Run tests in container
docker run country-forecast-ml pytest tests/ -v
```

### Local Setup

```bash
# Install dependencies
pip install -r requirements.txt

# Run data ingestion
python scripts/ingest_data.py

# Train models
python scripts/train_models.py

# Start API
python src/api/app.py

# Run all tests
bash run_tests.sh
```

## API Endpoints

- `GET /health` - Health check
- `GET /api/predict/<country>` - Get prediction for specific country
- `GET /api/predict/all` - Get predictions for all countries
- `GET /api/models/performance` - View model performance metrics
- `POST /api/predict` - Batch predictions

## Project Structure

```
country-forecast-ml/
├── src/
│   ├── api/              # Flask API
│   ├── models/           # ML models
│   ├── data/             # Data processing
│   └── monitoring/       # Performance monitoring
├── tests/                # Unit tests
├── notebooks/            # EDA notebooks
├── data/                 # Data directory
├── scripts/              # Automation scripts
├── Dockerfile            # Docker configuration
└── requirements.txt      # Dependencies
```

## Testing

Run all tests with a single command:
```bash
./run_tests.sh
```

Or with Python:
```bash
python -m pytest tests/ -v --cov=src
```

## Model Performance

All models are compared against a baseline model with visualizations saved in `outputs/model_comparison.png`.

## Data Ingestion

Automated data ingestion script:
```bash
python scripts/ingest_data.py --source external
```

## License

MIT License
