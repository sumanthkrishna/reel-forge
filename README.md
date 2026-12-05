# ReelForge — Turn content into knowledge

Local-first educational multimedia toolkit. Capture authorized media, transcribe speech, extract screen text, generate AI insights, search SQLite and export Markdown.

## Quick start
Install Python 3.11, FFmpeg and Tesseract (on PATH).

```sh
pip install -r requirements.txt -r requirements-transcribe.txt -r requirements-ai.txt
streamlit run app.py --server.address 127.0.0.1
```

Open http://localhost:8501. AI is optional and requires OPENAI_API_KEY; charges may apply. Whisper downloads model weights on first use. GitHub export is a separate CLI requiring explicit confirmation and a scoped token.

## Learn incrementally
See [seven-stage tutorial](docs/tutorial/README.md). Each release branch builds on its predecessor.

## Docker
`docker build -t reelforge .` then `docker run --rm -p 127.0.0.1:8501:8501 reelforge`.

## Tests
`python -m unittest discover -s tests`. Live platform downloads and external APIs require manual testing.

## Responsible use
Only process content you have permission to download and reuse. Do not bypass platform restrictions. Local single-user application; do not expose directly to the internet. Data is stored in library/; AI sends selected text externally. No credentials or media belong in Git.
