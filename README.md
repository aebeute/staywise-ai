# StayWise AI

A chat assistant that answers questions from my own library of documents.

## Who it's for

Short-term rental guests, vacation rental hosts, and property managers. StayWise AI is designed to help guests find accurate information about their accommodation while reducing repetitive inquiries for property managers.

## What it will answer

- What time can I check in and check out?
- Is parking available, and where should I park?
- What amenities are available in the apartment?

## What's in this repo

| Piece | Where | Status |
|---|---|---|
| The repo | `README.md` | Completed |
| The documents | `documents/` and `documents.py` | completed |
| The questions | `questions.json` | completed |
| The baseline | `baseline.py`, `baseline_answers.json` and `BASELINE.md` | Completed |
| The plan | `PLAN.md` | Completed |

## How to run it

To load the property documents and run the two checks:

```bash
uv run documents.py
```

### Run the baseline evaluation

Make sure Ollama is running and the qwen3:4b model
is installed.

Create a local `.env` file containing:

```env
API_KEY=not-required
MODEL_URL=http://localhost:11434/api/chat
MODEL_NAME=qwen3:4b
```

Run the baseline script:

```bash
uv run baseline.py
```

The results are saved in `baseline_answers.json`.
The evaluation and findings are documented in
`BASELINE.md`.