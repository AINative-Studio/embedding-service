#!/bin/bash
set -e

MODEL_ID="${MODEL_ID:-BAAI/bge-small-en-v1.5}"
TEI_PORT="${TEI_PORT:-8090}"
PORT="${PORT:-8000}"

echo "Starting TEI (${MODEL_ID}) on port ${TEI_PORT}..."
text-embeddings-router \
  --model-id "${MODEL_ID}" \
  --port "${TEI_PORT}" \
  --hostname 0.0.0.0 &

echo "Waiting for TEI to be ready..."
for i in $(seq 1 30); do
  if curl -sf "http://localhost:${TEI_PORT}/health" > /dev/null 2>&1; then
    echo "TEI ready after ${i}s"
    break
  fi
  sleep 1
done

echo "Starting proxy on port ${PORT}..."
exec uvicorn proxy:app --host 0.0.0.0 --port "${PORT}"
