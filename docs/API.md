# API Documentation

## Overview
REST API for country economic forecasting using machine learning models.

## Base URL
```
http://localhost:5000
```

## Authentication
Currently no authentication required (for demo purposes).

## Endpoints

### Health Check
**GET** `/health`

Check API health status.

**Response:**
```json
{
  "status": "healthy",
  "model_loaded": true,
  "models_available": 5
}
```

---

### Predict Single Country
**GET** `/api/predict/<country>`

Get economic forecast for a specific country.

**Parameters:**
- `country` (path): Country code (e.g., USA, UK, Germany)

**Example Request:**
```bash
curl http://localhost:5000/api/predict/USA
```

**Response:**
```json
{
  "country": "USA",
  "current_data": {
    "code": "USA",
    "gdp_growth": 2.3,
    "inflation": 3.1,
    "unemployment": 3.8
  },
  "prediction": 2.45,
  "model": "RandomForest"
}
```

---

### Predict All Countries
**GET** `/api/predict/all`

Get forecasts for all available countries.

**Example Request:**
```bash
curl http://localhost:5000/api/predict/all
```

**Response:**
```json
{
  "predictions": {
    "USA": {
      "current_data": {...},
      "prediction": 2.45
    },
    "UK": {
      "current_data": {...},
      "prediction": 1.89
    },
    ...
  },
  "model": "RandomForest",
  "total_countries": 5
}
```

---

### Batch Predictions
**POST** `/api/predict`

Get predictions for multiple specific countries.

**Request Body:**
```json
{
  "countries": ["USA", "UK", "Germany"]
}
```

**Example Request:**
```bash
curl -X POST http://localhost:5000/api/predict \
  -H "Content-Type: application/json" \
  -d '{"countries": ["USA", "UK"]}'
```

**Response:**
```json
{
  "predictions": {
    "USA": {...},
    "UK": {...}
  },
  "model": "RandomForest"
}
```

---

### Performance Metrics
**GET** `/api/models/performance`

Get API and model performance metrics.

**Example Request:**
```bash
curl http://localhost:5000/api/models/performance
```

**Response:**
```json
{
  "total_requests": 150,
  "successful_requests": 148,
  "failed_requests": 2,
  "avg_prediction_time": 0.0234,
  "endpoint_metrics": {
    "predict_country": {
      "count": 100,
      "avg_time": 0.021,
      "success_rate": 0.99
    }
  },
  "model_info": {
    "name": "RandomForest",
    "is_trained": true,
    "metrics": {
      "rmse": 0.234,
      "mae": 0.189,
      "r2": 0.876
    }
  }
}
```

---

### Model Information
**GET** `/api/models/info`

Get information about loaded models.

**Example Request:**
```bash
curl http://localhost:5000/api/models/info
```

**Response:**
```json
{
  "model_loaded": true,
  "model_info": {
    "name": "RandomForest",
    "is_trained": true
  },
  "available_countries": ["USA", "UK", "Germany", "France", "Japan"]
}
```

---

## Error Responses

### 404 - Country Not Found
```json
{
  "error": "Country INVALID not found",
  "available_countries": ["USA", "UK", "Germany", "France", "Japan"]
}
```

### 400 - Bad Request
```json
{
  "error": "Missing countries in request"
}
```

### 500 - Internal Server Error
```json
{
  "error": "Prediction failed: <error message>"
}
```

---

## Available Countries
- USA
- UK
- Germany
- France
- Japan
- Canada
- Italy
- Spain

## Rate Limiting
Currently no rate limiting (for demo purposes).

## Notes
- All country codes are case-insensitive
- Predictions are returned as floating-point numbers
- Performance metrics are tracked for all endpoints
