# College FAQ Helper

A Python project that reads approved college FAQ information and serves a growing College FAQ Helper application.

## Progress

- **Day 2**: Python and virtual environment setup (`Python/hello.py`)
- **Day 3**: Python basics (`Python/basics.py`) and rule-based bot (`Python/rules_bot.py`)
- **Day 4**: Approved FAQ dataset (`data/faq.md`), FAQ file reader (`Python/faq_reader.py`), and keyword-matching CLI chat (`Python/faq_chat.py`)
- **Day 5**: Git and GitHub setup (`.gitignore`, `README.md`)
- **Day 6**: Machine learning model comparison on the Iris dataset (`Python/ml_models.py`, results in `docs/day6_results.md`)
- **Day 7**: First Flask web app (`app.py` with `/` and `/about` routes, `requirements.txt`)
- **Day 8**: Styled question form and reply page (`templates/index.html`, `static/style.css`, GET/POST on `/`)
- **Day 9**: Grounded LLM prompting and test evaluation
- **Day 10**: First AI API call setup with environment variables (`.env.example`, `ask_gemini.py`, `ask_other.py`, `requests`, `python-dotenv`)
- **Day 11**: Agent loop demo with human approval (`agent_demo.py`)
- **Day 12**: AI-DLC team roles and AI use log (`docs/team.md`, `docs/ai-use.md`)
- **Day 13**: Inception 1 — problem, users, and intent (`docs/intent.md`)
- **Day 14**: Inception 2 — testable requirements and user stories (`docs/requirements.md`)
- **Day 15**: Inception 3 — units of work and bolts (`docs/units.md`)

## Project Structure

- `app.py` — Flask web application (`/`, `/about`)
- `templates/index.html` & `static/style.css` — Question form UI and styling
- `ask_gemini.py` & `ask_other.py` — Standalone AI API call scripts using `.env`
- `agent_demo.py` — Rule-based agent loop demonstration with human approval
- `data/faq.md` — Approved college FAQ sections
- `Python/` — Practice scripts and CLI bots (`hello.py`, `basics.py`, `rules_bot.py`, `faq_reader.py`, `faq_chat.py`, `ml_models.py`)
- `docs/` — AI-DLC project docs (`day6_results.md`, `team.md`, `ai-use.md`, `intent.md`, `requirements.md`, `units.md`)
- `.env.example` — Template for environment variables (real `.env` stays untracked)
- `requirements.txt` — Python dependencies (`flask`, `requests`, `python-dotenv`)

## Run Locally

Activate the virtual environment and install dependencies:

```bash
.venv\Scripts\activate
pip install -r requirements.txt
```

Run the Flask web app:

```bash
python app.py
```

Or run the CLI FAQ chat:

```bash
python Python/faq_chat.py
```
