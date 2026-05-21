# TEI-powered embedding microservice
# Uses HuggingFace Text Embeddings Inference for 16ms inference
# Compatible with AINative Studio production deployment on Railway

FROM ghcr.io/huggingface/text-embeddings-inference:cpu-1.9 AS tei

# Install Python + proxy deps in final stage
RUN apt-get update && apt-get install -y python3 python3-pip && \
    pip3 install --break-system-packages fastapi uvicorn httpx && \
    apt-get clean && rm -rf /var/lib/apt/lists/*

ENV MODEL_ID=BAAI/bge-small-en-v1.5
ENV PORT=8000
ENV TEI_PORT=8090

COPY proxy.py /app/proxy.py
COPY start.sh /app/start.sh
RUN chmod +x /app/start.sh

EXPOSE 8000
ENTRYPOINT []
CMD ["/app/start.sh"]
