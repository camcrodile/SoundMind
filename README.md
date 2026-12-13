# SoundMind — Human-first songwriting assistant

A Streamlit prototype that uses an AI assistant to support the musician's own creative process. It does **not** generate, complete, or rewrite lyrics, melodies, chord progressions, or finished songs.

## Requirements
- Python 3.10+
- OpenAI API key with API access and billing configured
- Internet connection for AI features

**Note:** ChatGPT subscriptions and API billing are separate.

## Run locally

1. Extract this folder and open a terminal inside it.
2. (Recommended) Create a virtual environment:
   - Windows: `py -m venv .venv` then `.venv\\Scripts\\Activate.ps1`
   - macOS: `python3 -m venv .venv` then `source .venv/bin/activate`
3. Install packages: `pip install -r requirements.txt`
4. Copy `.env.example` to `.env`, then add your API key. Never share `.env`.
5. Run: `streamlit run app.py`
6. Open the local URL Streamlit displays (usually http://localhost:8501).

The default model is configured with `OPENAI_MODEL` in `.env`. If it is unavailable to your API account, replace it with a model name available to you.

## Current prototype limitations
Journal entries are held in session memory. Download them from **My Ideas** before closing the session. A future version can add permanent storage, user accounts, audio/MIDI analysis, and cloud deployment.
