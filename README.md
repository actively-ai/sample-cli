# Account Intelligence — Building Interview

Starter kit for the Building interview round. The scenario is fictional ("Helix Cloud").

## Candidate

Read [INTERVIEW.md](./INTERVIEW.md). Then build.

## Interviewer

See [INTERVIEWER_GUIDE.md](./INTERVIEWER_GUIDE.md). Don't share with the candidate.

## Setup

```bash
pip install -r requirements.txt
export OPENAI_API_KEY=...
```

## Layout

- `INTERVIEW.md` — candidate-facing brief
- `INTERVIEWER_GUIDE.md` — internal interviewer notes (rubric, curveballs, persona)
- `data/` — fixture dataset (5 accounts, emails, call notes, tickets, web cache)
- `data.py` — typed loaders
- `web_search.py` — mock web search backed by `data/web_cache.json`
- `cli.py` / `backend.py` — barebones starter shell (intentionally thin)
- `requirements.txt` — minimal deps
