#!/bin/sh
set -e
black --check levytayshun tests tools
pylint levytayshun tests tools
pysayme check
pytest -n auto -q -o faulthandler_timeout=900 --cov=levytayshun --cov-report=term-missing --cov-fail-under=85
