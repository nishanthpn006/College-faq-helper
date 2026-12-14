# College FAQ Helper

A Python project that reads approved college FAQ information and serves a growing College FAQ Helper application.

## Progress

- **Day 2**: Python and virtual environment setup (`Python/hello.py`)
- **Day 3**: Python basics (`Python/basics.py`) and rule-based bot (`Python/rules_bot.py`)
- **Day 4**: Approved FAQ dataset (`data/faq.md`), FAQ file reader (`Python/faq_reader.py`), and keyword-matching CLI chat (`Python/faq_chat.py`)
- **Day 5**: Git and GitHub setup (`.gitignore`, `README.md`)
- **Day 6**: Machine learning model comparison on the Iris dataset (`Python/ml_models.py`, results in `docs/day6_results.md`)
- **Day 7**: First Flask web app (`app.py` with `/` and `/about` routes, `requirements.txt`)

## Project Structure

- `app.py` — Flask web application (`/` and `/about` routes)
- `data/faq.md` — Approved college FAQ sections
- `Python/` — Practice scripts and CLI bots (`hello.py`, `basics.py`, `rules_bot.py`, `faq_reader.py`, `faq_chat.py`, `ml_models.py`)
- `docs/day6_results.md` — Day 6 ML model accuracy and K-Means silhouette results
- `requirements.txt` — Python dependencies (`Flask`)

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
