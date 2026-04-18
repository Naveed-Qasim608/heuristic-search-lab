#!/bin/bash
echo "Running all unit tests..."
cd "$(dirname "$0")/.."
pytest tests/ -v
