#!/usr/bin/env bash
set -e

EVENTS="${1:-100}"

python3 main.py --events "$EVENTS"
