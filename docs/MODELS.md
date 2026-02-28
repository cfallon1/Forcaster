# Model Documentation

## Overview
This project uses multiple machine learning models to forecast economic indicators for different countries.

## Models

### 1. Baseline Model
**Type:** Simple Mean Predictor

**Description:** 
Predicts the mean value of the training target for all inputs. Used as a baseline to compare against more sophisticated models.

**Use Case:** 
Performance comparison baseline

**Metrics:**
- Fast training and inference
- Typically poor performance (low R², high RMSE)
- Interpretable

---

### 2. Random Forest Model
**Type:** Ensemble - Decision Trees

**Description:**
Uses an ensemble of decision trees with bagging to make predictions. Each tree votes on the final prediction.

**Hyperparameters:**
- `n_estimators`: 100 (number of trees)
- `max_depth`: 10 (maximum tree depth)
- `random_state`: 42 (for reproducibility)

**Advantages:**
- Handles non-linear relationships
- Robust to outliers
- Provides feature importance
- Low risk of overfitting

**Metrics:**
- Training time: ~2-5 seconds
- Typical R²: 0.85-0.90
- RMSE: 0.2-0.3

---

### 3. XGBoost Model
**Type:** Gradient Boosting

**Description:**
Advanced gradient boosting algorithm that builds trees sequentially, with each tree correcting errors from previous trees.

**Hyperparameters:**
- `n_estimators`: 100
- `learning_rate`: 0.1
- `max_depth`: 6
- `random_state`: 42

**Advantages:**
- State-of-the-art performance
- Handles missing values
- Built-in regularization
- Fast training with parallel processing

**Metrics:**
- Training time: ~3-7 seconds
- Typical R²: 0.88-0.92
- RMSE: 0.18-0.25

---

## Model Comparison

Models are compared on the following metrics:

1. **RMSE (Root Mean Squared Error)**: Lower is better
2. **MAE (Mean Absolute Error)**: Lower is better
3. **R² Score**: Higher is better (1.0 is perfect)
4. **Training Time**: Lower is better

### Typical Results
```
Model         RMSE    MAE     R²      Training Time
Baseline      0.854   0.683   0.032   0.0002s
RandomForest  0.245   0.189   0.876   3.24s
XGBoost       0.218   0.172   0.903   4.87s
```

**Winner:** XGBoost (best R² and lowest errors)

---

## Model Selection

The best model is automatically selected based on R² score and saved as `models/best_model.pkl`.

The API loads this best model for predictions.

---

## Features Used

All models use the following input features:

1. **gdp_growth**: Current GDP growth rate (%)
2. **inflation**: Current inflation rate (%)
3. **unemployment**: Current unemployment rate (%)
4. **interest_rate**: Current interest rate (%)
5. **trade_balance**: Trade balance (billions)

**Target:** `future_gdp_growth` - Predicted future GDP growth rate

---

## Model Evaluation

### Training Process
1. Data split: 80% training, 20% testing
2. All models trained on same data for fair comparison
3. Evaluation on holdout test set
4. Metrics computed and visualized

### Isolation from Production
- Models are trained on separate test environment
- Test data is isolated from production logs
- Read/write operations use separate directories
- No production data contamination

---

## Performance Monitoring

The API tracks:
- Prediction latency
- Request success/failure rates
- Endpoint-specific metrics
- Model inference time

Access via: `GET /api/models/performance`

---

## Model Versioning

Models are saved with timestamps and can be versioned:
- `models/baseline_model.pkl`
- `models/randomforest_model.pkl`
- `models/xgboost_model.pkl`
- `models/best_model.pkl` (symlink to best performer)

---

## Retraining

To retrain models:

```bash
# 1. Ingest new data
python scripts/ingest_data.py --samples 2000

# 2. Train models
python scripts/train_models.py

# 3. Restart API to load new models
docker-compose restart
```

---

## Feature Importance

Both Random Forest and XGBoost provide feature importance scores:

```python
model.get_feature_importance()
```

Typical importance ranking:
1. gdp_growth (35-40%)
2. inflation (20-25%)
3. unemployment (15-20%)
4. interest_rate (10-15%)
5. trade_balance (5-10%)

---

## Future Improvements

1. **Hyperparameter Tuning**: Grid search or Bayesian optimization
2. **More Models**: Neural networks, LSTM for time series
3. **Feature Engineering**: Lag features, moving averages
4. **Ensemble Methods**: Stacking multiple models
5. **Online Learning**: Update models incrementally
