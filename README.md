# AI Discharge Summary Generator

## Overview
This project generates structured discharge summaries from patient clinical notes.

## Features
- PDF/text processing
- AI-generated discharge summaries
- Safety checks
- Hallucination prevention
- Streamlit UI
- Modular architecture

## Files
- app.py → Streamlit UI
- pdf_reader.py → patient note extraction
- summarizer.py → summary generation
- validator.py → safety validation
- conflict_checker.py → conflict detection
- agent.py → orchestration logic

## Run Locally

Install dependencies:

pip install -r requirements.txt

Run app:

streamlit run app.py

## Notes
OpenAI API quota limitations required fallback deterministic summarization during testing.
Architecture supports direct GPT integration.