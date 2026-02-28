#!/bin/bash

# Test runner script - runs all unit tests with coverage

echo "=========================================="
echo "Country Forecast ML - Test Suite"
echo "=========================================="
echo ""

# Check if pytest is installed
if ! command -v pytest &> /dev/null; then
    echo "Error: pytest is not installed"
    echo "Please run: pip install -r requirements.txt"
    exit 1
fi

echo "Running unit tests with coverage..."
echo ""

# Run pytest with coverage
pytest tests/ \
    -v \
    --cov=src \
    --cov-report=html \
    --cov-report=term \
    --cov-report=xml \
    --cov-fail-under=80

TEST_RESULT=$?

echo ""
echo "=========================================="

if [ $TEST_RESULT -eq 0 ]; then
    echo "✓ All tests passed!"
    echo "Coverage report generated in htmlcov/index.html"
else
    echo "✗ Some tests failed"
    exit 1
fi

echo "=========================================="

exit $TEST_RESULT
