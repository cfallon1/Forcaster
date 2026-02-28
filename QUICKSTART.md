# Quick Start Guide

## Get Started in 5 Minutes

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Generate Data
```bash
python scripts/ingest_data.py
```

### 3. Train Models
```bash
python scripts/train_models.py
```

### 4. Run Tests
```bash
# Windows
run_tests.bat

# Linux/Mac
./run_tests.sh
```

### 5. Start API
```bash
python src/api/app.py
```

### 6. Test API
```bash
# Health check
curl http://localhost:5000/health

# Get prediction for USA
curl http://localhost:5000/api/predict/USA

# Get all predictions
curl http://localhost:5000/api/predict/all
```

## Docker Quick Start

```bash
# Build and run
docker-compose up

# Test
docker run country-forecast-ml pytest tests/ -v
```

## What You Get

✅ Multiple ML models (Random Forest, XGBoost, Baseline)  
✅ REST API for predictions  
✅ Unit tests with 80%+ coverage  
✅ Performance monitoring  
✅ EDA with visualizations  
✅ Docker containerization  
✅ Model comparison plots  
✅ Automated data ingestion  

## Next Steps

- Read [README.md](README.md) for full documentation
- Check [docs/API.md](docs/API.md) for API endpoints
- See [docs/MODELS.md](docs/MODELS.md) for model details
- Review [docs/TESTING.md](docs/TESTING.md) for test info

## Common Commands

```bash
# Run specific tests
pytest tests/test_api/ -v

# See test coverage
pytest --cov=src --cov-report=html

# View EDA notebook
jupyter notebook notebooks/eda.ipynb

# Check model performance
curl http://localhost:5000/api/models/performance

# Retrain models
python scripts/train_models.py --test-size 0.3
```

## Troubleshooting

**Tests failing?**
- Make sure all dependencies are installed: `pip install -r requirements.txt`

**API not starting?**
- Check if port 5000 is available
- Try a different port in `src/api/app.py`

**Models not found?**
- Run data ingestion and training first
- Check `data/` and `models/` directories exist

**Import errors?**
- Set PYTHONPATH: `export PYTHONPATH=$PWD` (Linux/Mac)
- Or: `set PYTHONPATH=%CD%` (Windows)
