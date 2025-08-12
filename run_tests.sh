#!/bin/bash

# Run the test suite for Signal Untangling Algorithm
echo "Running Signal Untangling Algorithm Tests..."
echo "=========================================="

# Create results directory if it doesn't exist
mkdir -p results

# Run the main test suite
python3 test_runner.py

# Check if test completed successfully
if [ $? -eq 0 ]; then
    echo ""
    echo "Tests completed successfully!"
    echo "Check results/large_test_results.txt for large test outputs"
else
    echo "Tests failed. Please check for errors."
fi