FROM python:3.11-slim
RUN apt-get update && apt-get install -y --no-install-recommends ffmpeg tesseract-ocr && rm -rf /var/lib/apt/lists/*
WORKDIR /app
COPY . .
RUN pip install --no-cache-dir -r requirements.txt -r requirements-transcribe.txt -r requirements-ai.txt
RUN useradd -m app && mkdir -p /app/library && chown -R app:app /app
USER app
EXPOSE 8501
CMD ["streamlit","run","app.py","--server.address=0.0.0.0"]
