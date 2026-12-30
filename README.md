# AI Meeting Minutes Generator (Acta de Reunión)

An AI-powered web application that transforms unstructured meeting transcripts into executive summaries, key agreements, blockers, and an editable action plan—ready to export to Excel (`.xlsx`) or Markdown (`.md`).

## Business Problem
Product, Strategy, and Operations teams spend hours manually writing meeting notes, chasing unclear action items, and translating vague deadlines (*"this Friday"*, *"next Tuesday"*) into trackers. This tool automates the extraction while keeping a human-in-the-loop before sharing.

## Key Features
- **Strict Structured Outputs:** Uses Google Gemini API + Pydantic schemas to guarantee consistent JSON output without broken formatting.
- **Relative Date Resolution:** Converts relative expressions (e.g., *"next Wednesday"*) into exact `YYYY-MM-DD` dates based on the meeting date.
- **Hallucination Control:** Explicitly flags missing owners or deadlines as `"Por definir"` / `"TBD"` instead of fabricating information.
- **Bilingual Support (ES / EN):** Automatically responds in the language of the transcript, with one-click sample transcripts in both Spanish and English.
- **Human-in-the-Loop Editing & Export:** Interactive table (`st.data_editor`) to adjust owners, dates, or priorities before downloading a formatted two-sheet Excel workbook or email-ready Markdown.

## Tech Stack
- **Python 3.12**
- **Google Gemini API (`google-genai`)** — Structured JSON extraction
- **Pydantic** — Schema validation
- **Streamlit** — Interactive web interface & custom editorial UI
- **Pandas & OpenPyXL** — In-memory Excel generation

## Project Structure
```text
├── .streamlit/config.toml   # Custom color theme
├── sample_data/             # Bilingual sample transcripts (ES & EN)
├── src/
│   ├── schema.py            # Pydantic models (ActionItem, MinutaReunion)
│   ├── extractor.py         # Gemini API integration & prompt rules
│   └── exporter.py          # Excel (.xlsx) & Markdown (.md) export
├── app.py                   # Streamlit application
└── requirements.txt
Run Locally
Clone the repository and create a virtual environment:
Bash
python -m venv venv
source venv/bin/activate  # On Windows: .\venv\Scripts\Activate.ps1
pip install -r requirements.txt

Create a .env file in the root directory with your Google AI Studio key:
Fragmento de código
GEMINI_API_KEY=your_api_key_here

Launch the app:
Bash
streamlit run app.py