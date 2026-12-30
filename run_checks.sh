#!/bin/bash

echo "Starting harness verification..."

echo "Running Python tests..."

if python3 -m unittest discover -s tests; then
    echo "SUCCESS: All tests passed."
else
    echo "FAILURE: Tests failed."
    exit 1
fi

echo "Harness verification complete."
