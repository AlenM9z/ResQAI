# ResQAI — Emergency Response Prototype

## Requirements
- Python 3.10+
- A Gemini API key from Google AI Studio
- Internet connection for Gemini requests

## Setup (Linux / Lubuntu)

```bash
cd ResQAI
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

Edit `.env` and add your Gemini API key. Never share or commit this file.

## Run

```bash
uvicorn backend.main:app --reload
```

Open http://127.0.0.1:8000

## Notes
- Image and audio attachments are sent to Gemini for analysis.
- Text reports are stored in a local SQLite database.
- This is a competition prototype, not a certified emergency dispatch system.
- The resource directory is a starting point. Confirm contact details and availability with official authorities before a real deployment.
- The AI must not be treated as a substitute for emergency responders or medical professionals.
