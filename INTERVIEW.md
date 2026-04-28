# Helix Cloud — Account Intelligence Tool

You have **45–60 minutes** to build a working feature for an internal customer at Helix Cloud. Use AI agents (your choice) freely.

## The customer

**Helix Cloud** sells a B2B observability platform to enterprise customers. Their sales team has 30 Account Executives, each managing 15–25 named accounts.

**Priya Shah** is a Senior AE. She's been complaining for weeks: prepping for a single customer call takes her 30+ minutes because she's bouncing between five systems — Salesforce (account records), Gmail (emails), Gong (call notes), Zendesk (support tickets), and Google (recent news). She wants to spend less than 10 minutes per call and feel more confident in what she walks in with.

She's exported her data into `data/` and bought you an hour. Build her something useful.

## What's in the repo

- `data/accounts.json` — her named accounts (ARR, renewal dates, contacts, etc.)
- `data/emails.json` — recent emails with her account contacts
- `data/call_notes.json` — notes from her recent sales calls
- `data/tickets.json` — support tickets filed by each account
- `data/web_cache.json` — pre-fetched public web info (powers `web_search`)
- `data.py` — typed Python loaders (e.g. `from data import load_accounts; load_accounts()`)
- `web_search.py` — `web_search(query) -> list[SearchResult]` (no API keys; results come from `web_cache.json`)
- `cli.py` / `backend.py` — barebones starter shell. Keep, replace, or delete.
- `requirements.txt` — `openai` and a couple of small deps

`OPENAI_API_KEY` is already set in your environment.

## What to build

A tool that helps Priya answer questions about her accounts using her data.

### Must
- Priya asks a question about an account ("What's going on with Acme Corp?") and gets an answer grounded in her data — not the LLM's training set.

### Should (in roughly the order Priya would value)
- Synthesize across multiple sources — answers about renewal risk should reflect emails + call notes + tickets together, not one source in isolation.
- Surface suggested questions or proactive insights based on account state (e.g. flag accounts approaching renewal that have negative signals).
- Stream responses (Priya gets impatient watching a spinner).
- An interface beyond raw `print()` — a clear CLI is fine; TUI or web is welcome.
- Memory of recent queries / accounts viewed.

### Could (pick what you find interesting)
- Web search via `web_search()` for fresh public info.
- Caching for common queries.
- Account health scores derived from signals.
- Citations or source snippets per claim.
- Cross-account views ("which of my accounts are at risk?").
- Anything else that would actually make Priya's life better.

## What we're evaluating

This interview is about modeling a fast-moving developer using AI agents to build a real-world feature. We care about:

- **Product judgment** — what you choose to build (and not build), and whether you can articulate why.
- **Agent collaboration** — how you decompose work, prompt, parallelize, verify outputs, and adjust.
- **Technical execution** — whether the pieces fit together coherently and the result actually works.
- **Adaptability** — how you handle changes mid-build.

Raw line count is not a signal. A small system that does what Priya needs is better than a sprawling one that doesn't.

The interviewer will play Priya at points — feel free to ask clarifying questions in character.

## Logistics

- 45–60 minutes total. The interviewer will give a soft 10-min and 5-min warning.
- Use any AI agents / IDE you're comfortable with.
- Talking through your thinking helps us understand your choices, but isn't required.
- Plan to demo what you built (~5 min) at the end.
