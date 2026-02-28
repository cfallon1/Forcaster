# Contributing to Country Forecast ML

Thank you for your interest in contributing! This document provides guidelines for contributing to this project.

## How to Contribute

### Reporting Bugs
- Check if the bug has already been reported in Issues
- Include detailed steps to reproduce
- Specify your environment (OS, Python version, etc.)
- Include error messages and logs

### Suggesting Features
- Check if the feature has been suggested
- Clearly describe the feature and use case
- Explain why it would be useful

### Pull Requests

1. **Fork the repository**
2. **Create a branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```

3. **Make your changes**
   - Follow the code style (PEP 8 for Python)
   - Add tests for new features
   - Update documentation as needed

4. **Run tests**
   ```bash
   ./run_tests.sh
   ```

5. **Commit your changes**
   ```bash
   git commit -m "Add feature: description"
   ```

6. **Push and create PR**
   ```bash
   git push origin feature/your-feature-name
   ```

## Development Setup

### Local Environment
```bash
# Clone repository
git clone https://github.com/yourusername/country-forecast-ml.git
cd country-forecast-ml

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run tests
./run_tests.sh
```

### Docker Environment
```bash
# Build image
docker build -t country-forecast-ml .

# Run tests
docker run country-forecast-ml pytest tests/ -v
```

## Code Style

### Python
- Follow PEP 8
- Use type hints where appropriate
- Document functions with docstrings
- Keep functions focused and small

### Example
```python
def train_model(X: np.ndarray, y: np.ndarray) -> BaseModel:
    """
    Train a machine learning model.
    
    Args:
        X: Feature matrix
        y: Target vector
        
    Returns:
        Trained model instance
    """
    model = RandomForestModel()
    model.train(X, y)
    return model
```

## Testing Requirements

- All new features must have tests
- Maintain 80%+ code coverage
- Tests must pass before PR merge
- Include integration tests for API changes

## Documentation

- Update README.md for major changes
- Add docstrings to all functions
- Update API.md for API changes
- Update MODELS.md for new models

## Review Process

1. Automated tests run on PR
2. Code review by maintainers
3. Feedback and requested changes
4. Approval and merge

## Questions?

Open an issue or reach out to the maintainers!
