#!/bin/bash
# Test runner script for card verification project

echo "🧪 Running Card Verification Test Suite"
echo "========================================"
echo ""

# Check if pytest is installed
if ! command -v pytest &> /dev/null; then
    echo "❌ pytest not found. Installing test dependencies..."
    pip install -r requirements-test.txt
    echo ""
fi

# Parse command line arguments
case "$1" in
    "unit")
        echo "Running unit tests only..."
        pytest -m unit -v
        ;;
    "api")
        echo "Running API tests only..."
        pytest -m api -v
        ;;
    "integration")
        echo "Running integration tests only..."
        pytest -m integration -v
        ;;
    "coverage")
        echo "Running tests with coverage report..."
        pytest --cov=card --cov-report=html --cov-report=term-missing
        echo ""
        echo "📊 Coverage report generated in htmlcov/index.html"
        ;;
    "quick")
        echo "Running quick test suite..."
        pytest -x -v
        ;;
    "failed")
        echo "Re-running failed tests..."
        pytest --lf -v
        ;;
    *)
        echo "Running all tests..."
        pytest -v
        ;;
esac

echo ""
echo "✅ Test run complete!"
