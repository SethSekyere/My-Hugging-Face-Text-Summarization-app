---
title: Seth Demo
emoji: 📝
colorFrom: blue
colorTo: indigo
sdk: gradio
sdk_version: "5.49.1"
app_file: app.py
pinned: false
---




[![Sync to Hugging Face hub](https://github.com/SethSekyere/My-Hugging-Face-Text-Summarization-app/actions/workflows/main.yml/badge.svg)](https://github.com/SethSekyere/My-Hugging-Face-Text-Summarization-app/actions/workflows/main.yml)



# Text Summarization App

A web app that turns long text into a short summary, built with Hugging Face Transformers and Gradio.

**Live demo:** [https://huggingface.co/spaces/SethSekyere/Seth-Text-Summarization]

![App screenshot][([https://github.com/SethSekyere/My-Hugging-Face-Text-Summarization-app/issues/1#issue-6993211736]](https://github.com/SethSekyere/My-Hugging-Face-Text-Summarization-app/issues/1)

## How it works
- Uses the pretrained `facebook/bart-large-cnn` model through the Transformers `pipeline` API
- Gradio provides the web interface
- Deployed on Hugging Face Spaces (CPU)

## Run locally
```bash
git clone[ <your-repo-url>](https://github.com/SethSekyere/My-Hugging-Face-Text-Summarization-app)
cd My-Hugging-Face-Text-Summarization-app
python -m venv .venv && source .venv/bin/activate
make install
python app.py
```
The first run downloads the model (about 1.6 GB).

## Development
```bash
make format   # black
make lint     # pylint
make test     # pytest
```

## Limitations
BART-large-CNN handles about 1024 tokens of input, so very long text is truncated. It works best on news-style prose.

## Tech stack
Python, PyTorch, Transformers, Gradio, pytest, GitHub Actions (if you add CI)
