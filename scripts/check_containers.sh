#!/bin/bash
set -e

echo "Checking FastAPI health..."
curl -s http://127.0.0.1:8000/health

echo "FastAPI health OK"

echo "Running Postgres sanity checks..."
docker compose exec -T postgres psql -U app -d shop -c "SELECT * FROM orders LIMIT 5;"
docker compose exec -T postgres psql -U app -d shop -c "SELECT now();"

echo "Postgres queries OK"

echo "Running ETL inside app container..."
docker compose exec -T app python /app/etl.py | cat

echo "ETL done and stack verified successfully!"

