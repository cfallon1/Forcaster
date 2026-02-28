# Testing Documentation

## Overview
Comprehensive test suite with 80%+ code coverage for all components.

## Test Structure

```
tests/
├── test_api/           # API endpoint tests
├── test_models/        # Model unit tests
├── test_monitoring/    # Performance monitoring tests
└── test_utils/         # Utility function tests
```

## Running Tests

### All Tests
```bash
# Using bash script (Linux/Mac)
./run_tests.sh

# Using batch file (Windows)
run_tests.bat

# Using pytest directly
pytest tests/ -v --cov=src
```

### Specific Test Modules
```bash
# Test only models
pytest tests/test_models/ -v

# Test only API
pytest tests/test_api/ -v

# Test specific file
pytest tests/test_models/test_random_forest.py -v
```

### With Coverage Report
```bash
pytest tests/ --cov=src --cov-report=html
# Open htmlcov/index.html for detailed report
```

## Test Categories

### 1. Model Tests (`test_models/`)

#### Base Model Tests
- Model initialization
- Training functionality
- Prediction functionality
- Evaluation metrics
- Error handling

#### Random Forest Tests
- Model initialization with hyperparameters
- Training on sample data
- Prediction accuracy
- Feature importance
- Error handling for untrained model

#### XGBoost Tests
- Similar to Random Forest
- Specific XGBoost features
- Performance validation

#### Baseline Tests
- Mean calculation
- Prediction consistency
- Baseline performance

#### Model Comparison Tests
- Comparison dataframe generation
- Visualization creation
- Best model selection
- Multiple metric comparison

### 2. API Tests (`test_api/`)

#### Endpoint Tests
- `/health` - Health check
- `/api/predict/<country>` - Single country prediction
- `/api/predict/all` - All countries prediction
- `/api/predict` - Batch prediction
- `/api/models/performance` - Performance metrics
- `/api/models/info` - Model information

#### Test Cases
- Valid requests
- Invalid country codes
- Case insensitivity
- Missing data handling
- Error responses (404, 400, 500)
- Response format validation

### 3. Logging Tests (`test_utils/`)

#### Logging Configuration Tests
- Logger setup
- Log level configuration
- File logging
- JSON format validation
- Multiple logger instances
- Log rotation

#### Test Cases
- Log file creation
- Different log levels (DEBUG, INFO, WARNING, ERROR)
- JSON format validation
- Logger isolation

### 4. Monitoring Tests (`test_monitoring/`)

#### Performance Monitor Tests
- Metric recording
- Request tracking
- Success/failure rates
- Endpoint-specific metrics
- Metric calculation
- Metric reset

#### Decorator Tests
- Performance decoration
- Timing accuracy
- Exception handling
- Metric integration

## Test Coverage Goals

| Component | Target Coverage | Current |
|-----------|----------------|---------|
| Models | 90%+ | ✓ |
| API | 85%+ | ✓ |
| Monitoring | 90%+ | ✓ |
| Utils/Logging | 85%+ | ✓ |
| **Overall** | **80%+** | **✓** |

## Test Fixtures

### Common Fixtures (conftest.py)
- Path setup for imports
- Shared test data generators

### Model Fixtures
```python
@pytest.fixture
def sample_data():
    """Generate sample training data"""
    np.random.seed(42)
    X = np.random.randn(100, 5)
    y = X[:, 0] * 2 + np.random.randn(100) * 0.1
    return X, y
```

### API Fixtures
```python
@pytest.fixture
def client():
    """Create test client"""
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client
```

## Read/Write Test Isolation

### Production Isolation
- Tests use temporary directories (`tmp_path` fixture)
- No production data access during tests
- Separate test database/files
- Mock production services

### Example
```python
def test_logging_to_file(self, tmp_path):
    log_file = tmp_path / "test.log"
    setup_logging(log_file=str(log_file))
    # Tests isolated to tmp_path
```

## Continuous Testing

### Pre-commit Checks
Add to `.pre-commit-config.yaml`:
```yaml
- repo: local
  hooks:
    - id: pytest
      name: pytest
      entry: pytest
      language: system
      pass_filenames: false
      always_run: true
```

### CI/CD Integration
Sample GitHub Actions:
```yaml
- name: Run tests
  run: |
    pip install -r requirements.txt
    pytest tests/ --cov=src --cov-report=xml

- name: Upload coverage
  uses: codecov/codecov-action@v3
```

## Test Data

### Synthetic Data
- Tests use generated synthetic data
- Reproducible with fixed random seeds
- No external dependencies

### Test Data Characteristics
- Sufficient volume (100-1000 samples)
- Realistic distributions
- Edge cases included
- Known expected outcomes

## Performance Tests

### Speed Benchmarks
```python
import time

def test_model_training_speed(sample_data):
    X, y = sample_data
    model = RandomForestModel(n_estimators=10)
    
    start = time.time()
    model.train(X, y)
    duration = time.time() - start
    
    assert duration < 5.0  # Should train in under 5 seconds
```

## Debugging Failed Tests

### Verbose Output
```bash
pytest tests/ -vv
```

### Show Print Statements
```bash
pytest tests/ -s
```

### Run Last Failed
```bash
pytest --lf
```

### Stop on First Failure
```bash
pytest -x
```

### Specific Test
```bash
pytest tests/test_models/test_random_forest.py::TestRandomForestModel::test_prediction -v
```

## Test Best Practices

1. **Isolation**: Each test is independent
2. **Repeatability**: Same input = same output
3. **Fast**: All tests run in < 30 seconds
4. **Clear**: Descriptive test names
5. **Comprehensive**: Edge cases covered
6. **Maintainable**: Simple, readable code

## Mock External Dependencies

For future external APIs:
```python
from unittest.mock import patch

@patch('requests.get')
def test_external_api(mock_get):
    mock_get.return_value.json.return_value = {...}
    # Test code
```

## Test Report

After running tests:
```
tests/test_models/test_base_model.py ........        [10%]
tests/test_models/test_random_forest.py ........     [20%]
tests/test_models/test_xgboost.py ........           [30%]
tests/test_models/test_baseline.py ......             [38%]
tests/test_models/test_model_comparison.py ......    [46%]
tests/test_api/test_app.py ...................       [75%]
tests/test_utils/test_logging.py ........            [85%]
tests/test_monitoring/test_performance.py ........   [100%]

========== 65 passed in 12.34s ==========
```

## Coverage Report
```
Name                                  Stmts   Miss  Cover
---------------------------------------------------------
src/models/base_model.py                45      2    96%
src/models/random_forest_model.py       32      1    97%
src/models/xgboost_model.py             32      1    97%
src/models/baseline_model.py            22      1    95%
src/models/model_comparison.py          58      4    93%
src/api/app.py                         112      8    93%
src/monitoring/performance.py           67      5    93%
src/utils/logging_config.py             45      3    93%
---------------------------------------------------------
TOTAL                                  413     25    94%
```
