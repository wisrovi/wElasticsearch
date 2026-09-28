#!/bin/bash
set -e

echo "=== Running coverage analysis for wElasticsearch ==="
PYTHONPATH=src pytest --cov=wElasticsearch --cov-report=term-missing test/unit/test_forensic.py
