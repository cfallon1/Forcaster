# Country Forecast ML - Setup Guide

## Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- Docker (optional, for containerized deployment)
- Git

## Installation

### Option 1: Local Setup

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd country-forecast-ml
   ```

2. **Create virtual environment**
   ```bash
   # Linux/Mac
   python3 -m venv venv
   source venv/bin/activate
   
   # Windows
   python -m venv venv
   venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run data ingestion**
   ```bash
   python scripts/ingest_data.py --samples 1000
   ```

5. **Train models**
   ```bash
   python scripts/train_models.py
   ```

6. **Start API server**
   ```bash
   python src/api/app.py
   ```

7. **Access API**
   - API: http://localhost:5000
   - Health check: http://localhost:5000/health

### Option 2: Docker Setup

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd country-forecast-ml
   ```

2. **Build Docker image**
   ```bash
   docker build -t country-forecast-ml .
   ```

3. **Run container**
   ```bash
   docker run -p 5000:5000 country-forecast-ml
   ```

   Or using docker-compose:
   ```bash
   docker-compose up -d
   ```

4. **Access API**
   - API: http://localhost:5000
   - Health check: http://localhost:5000/health

## Running Tests

### Local Testing
```bash
# Linux/Mac
./run_tests.sh

# Windows
run_tests.bat

# Or directly with pytest
pytest tests/ -v --cov=src
```

### Docker Testing
```bash
docker run country-forecast-ml pytest tests/ -v
```

## Project Structure

```
country-forecast-ml/
├── src/                    # Source code
│   ├── api/               # Flask API
│   ├── models/            # ML models
│   ├── monitoring/        # Performance monitoring
│   └── utils/             # Utility functions
├── tests/                 # Unit tests
│   ├── test_api/
│   ├── test_models/
│   ├── test_monitoring/
│   └── test_utils/
├── scripts/               # Automation scripts
│   ├── ingest_data.py    # Data ingestion
│   └── train_models.py   # Model training
├── notebooks/             # Jupyter notebooks
│   └── eda.ipynb         # Exploratory analysis
├── data/                  # Data directory
├── models/                # Saved models
├── logs/                  # Application logs
├── outputs/               # Visualizations
├── docs/                  # Documentation
├── Dockerfile            # Docker configuration
├── docker-compose.yml    # Docker Compose
├── requirements.txt      # Python dependencies
└── README.md             # Main documentation
```

## Configuration

### Environment Variables
Create a `.env` file (optional):
```bash
LOG_LEVEL=INFO
API_PORT=5000
MODEL_PATH=models/best_model.pkl
```

### Logging
Logs are saved to `logs/app.log` in JSON format.

Adjust log level in `src/utils/logging_config.py` or via environment variable.

## Development Workflow

1. **Make changes to code**

2. **Run tests**
   ```bash
   ./run_tests.sh
   ```

3. **Run data pipeline**
   ```bash
   python scripts/ingest_data.py
   python scripts/train_models.py
   ```

4. **Start API**
   ```bash
   python src/api/app.py
   ```

5. **Test endpoints**
   ```bash
   curl http://localhost:5000/health
   curl http://localhost:5000/api/predict/USA
   ```

## Jupyter Notebook

### Running EDA Notebook
```bash
# Install Jupyter
pip install jupyter

# Start Jupyter
jupyter notebook

# Open notebooks/eda.ipynb
```

## Troubleshooting

### Import Errors
Make sure you're in the project root and PYTHONPATH is set:
```bash
export PYTHONPATH=$PWD  # Linux/Mac
set PYTHONPATH=%CD%     # Windows
```

### Model Not Found
Train models first:
```bash
python scripts/ingest_data.py
python scripts/train_models.py
```

### Port Already in Use
Change the port in `src/api/app.py`:
```python
app.run(host='0.0.0.0', port=5001)  # Use different port
```

### Docker Build Fails
Clear Docker cache:
```bash
docker build --no-cache -t country-forecast-ml .
```

## Production Deployment

### Using Docker
```bash
# Build production image
docker build -t country-forecast-ml:prod .

# Run with environment variables
docker run -d \
  -p 5000:5000 \
  -e LOG_LEVEL=WARNING \
  --name ml-api \
  country-forecast-ml:prod
```

### Using Gunicorn
```bash
# Install gunicorn (already in requirements.txt)
pip install gunicorn

# Run with gunicorn
cd src/api
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

### Health Monitoring
Set up monitoring for `/health` endpoint:
```bash
curl http://localhost:5000/health
```

## Next Steps

1. Read [API Documentation](docs/API.md)
2. Review [Model Documentation](docs/MODELS.md)
3. Check [Testing Documentation](docs/TESTING.md)
4. See [CONTRIBUTING.md](CONTRIBUTING.md) for contribution guidelines

## Support

For issues and questions:
- Open an issue on GitHub
- Check existing issues for solutions
- Read documentation in `docs/` directory
