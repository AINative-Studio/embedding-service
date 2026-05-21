# embedding-service

TEI-powered embedding microservice used in production by [AINative Studio](https://ainative.studio). **16ms inference**, OpenAI-compatible `/v1/embeddings` API.

[![Deploy on Railway](https://railway.app/button.svg)](https://railway.app/template/embedding-service)

## Performance

| Metric | sentence-transformers | TEI (this) |
|--------|----------------------|------------|
| Single text | ~4,000ms | **15ms** |
| 10 texts batch | ~4,600ms | **32ms** |
| 5 concurrent | ~18,000ms | **46ms** |
| Docker image | ~2GB | ~500MB |

## Quick Start

```bash
# Local with Docker
docker build --platform linux/amd64 -t embedding-service .
docker run -p 8000:8000 -e MODEL_ID=BAAI/bge-small-en-v1.5 embedding-service

# Test
curl http://localhost:8000/v1/embeddings \
  -H "Content-Type: application/json" \
  -d '{"texts": ["hello world"]}'
```

## API

### `POST /v1/embeddings`
```json
{ "texts": ["text1", "text2"] }
```
Returns:
```json
{ "embeddings": [[0.1, ...], [0.2, ...]], "model": "BAAI/bge-small-en-v1.5" }
```

### `GET /health` — health check
### `GET /v1/models` — list loaded models

## Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| `MODEL_ID` | `BAAI/bge-small-en-v1.5` | HuggingFace model ID |
| `PORT` | `8000` | Proxy port |
| `TEI_PORT` | `8090` | Internal TEI port |

## Architecture

```
Client → Proxy (FastAPI, port 8000) → TEI (Rust, port 8090)
         translates texts→inputs       ONNX + Rust tokenizer
```

## Resources

- [HuggingFace TEI](https://github.com/huggingface/text-embeddings-inference)
- [AINative Studio](https://ainative.studio)
- [ZeroDB](https://ainative.studio/products/zerodb)
