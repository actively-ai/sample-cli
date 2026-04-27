# Interviewer Guide — Helix Cloud Account Intelligence

Internal-only. Don't share with the candidate.

## Before the interview

- Confirm `OPENAI_API_KEY` is set in the environment they'll use.
- Have a fresh clone of the repo ready.
- Skim the dataset (5 accounts, varied story signals — see below) so you can answer in-character questions specifically.
- Pick a primary curveball based on candidate level, or read the room mid-interview.

## The dataset, at a glance

Five accounts assigned to Priya, each with a different story you can probe for in-character. Strong candidates will discover most of these by reading the data:

| Account | Story | Signal sources |
|---|---|---|
| Acme Corporation | Healthy, expansion opportunity (warehouse module, Q3) | Positive emails, positive call notes, low ticket volume, positive news |
| Globex Industries | Active POC at risk — competitive eval against Sentinel | Email mentions Sentinel eval, call notes flag procurement requirement, news on Sentinel funding |
| Initech LLC | High churn risk — champion left, cost-cutting mandate, P0 tickets | New procurement contact, P0 tickets unresolved, layoff news, terse emails |
| Pied Piper | New customer with onboarding pain — possible early churn | Multiple frustrated emails, high ticket volume, integration outages |
| Stark Industries | Stable, low signal — routine | Routine call notes, minimal everything |

Initech is the most interesting test of cross-source synthesis. A candidate who only looks at one facet will miss the risk. Globex is the most interesting test of web-aware reasoning (the Sentinel signal is in both internal data *and* the web cache).

## Playing Priya

You're playing Priya Shah, Senior AE. Stay in character when the candidate asks clarifying questions.

**Personality:** pragmatic, busy, direct. Cares about her own time. Doesn't want to think about implementation, only outcomes. Pushes back if asked something she doesn't care about.

**Things Priya cares about:**
- Concrete answers about her accounts.
- Speed: confident in <2 minutes, not 10.
- Surfacing things she'd otherwise miss.
- Trusting answers — she got burned once when a tool hallucinated.

**Things Priya doesn't care about:**
- Architecture, models, tech stack.
- Generic answers ("Acme is a customer of yours").
- UI polish for its own sake — clear function > pretty form.
- Stale or off-topic web results.

**Defaults if asked underspecified questions:**
- "Should I support multiple users?" → "Just me right now, but be smart about it."
- "Should we persist memory across sessions?" → "Yes, but don't rebuild a whole database for it."
- "How fancy a UI?" → "I don't care, as long as it's clear."
- "Should it handle accounts I'm not assigned?" → "Just my book for now."

## Curveball options (deliver at ~minute 30)

Pick one. The curveball should *extend* what they've built, not invalidate it.

**A. Cross-account view** (use if they have a solid single-account flow)
> "Hey — quick update. My manager just said she wants me to do a full book review next week and flag every account at renewal risk. Can your tool tell me which of my 5 accounts I should be worried about, not just look them up one at a time?"

Tests: shifting from per-account to cross-account; reusing scaffolding vs. re-architecting; parallelizing across accounts via agents.

**B. Freshness / web** (use if they've ignored `web_search`)
> "Embarrassing thing happened in my last call — the customer mentioned they had layoffs last week, all over LinkedIn, and my tool didn't catch it. Can we get it to surface fresh public stuff too?"

Tests: integrating `web_search`; deciding when to invoke external info; do they re-prompt the agent to refit retrieval?

**C. Citations / trust** (use if they've been sloppy about grounding)
> "Got chewed out today. Tool told me an account was 'on track for renewal' and the customer said they're not — they have three open P0 tickets I never saw. I need to be able to see *where* every claim is coming from before I trust it."

Tests: source attribution; distinguishing grounded vs. synthesized output; retrofitting citations across the existing flow.

## Rubric

Score each dimension 1–5. Floor = 1–2, Medium = 3, Strong = 4–5.

**Product judgment**
- 1: Built whatever the agent suggested first; no reasoning offered.
- 3: Built must + 1–2 should features; can name at least one tradeoff.
- 5: Picked features matching Priya's stated pain; can articulate why each matters; declined the cute thing that wasn't useful.

**Agent collaboration**
- 1: Sequential single prompts. Accepted output without verifying. Got stuck without recovering.
- 3: Used agents productively, occasionally in parallel. Spot-checked outputs.
- 5: Decomposed the build, ran agents in parallel on independent pieces, verified outputs against the data, pushed back on bad agent suggestions.

**Technical execution**
- 1: Doesn't run, or runs but ignores the data (relies on the LLM's general knowledge).
- 3: Works for the must case. Some integration across features (memory persists, streaming works).
- 5: Multiple features compose coherently. Edge cases handled (account not found, empty data). Output grounded in data with no obvious hallucinations.

**Adaptability under curveball**
- 1: Panicked, re-architected from scratch, ran out of time.
- 3: Recovered, did the obvious extension, finished something.
- 5: Used the curveball as an extension opportunity; leveraged existing scaffolding; finished with the new feature integrated.

## Things to look for

**Green flags:**
- Reads the data before prompting the agent ("let me see what's in here").
- Asks Priya clarifying questions ("how often do you do book reviews?").
- Runs multiple agents in parallel on independent features.
- Verifies a generated answer against source data.
- Pushes back on the agent ("don't add SQLite, just use a dict").

**Red flags:**
- Pastes "build a perplexity for sales" into the agent and accepts the output.
- Builds a feature Priya didn't ask for and can't explain why.
- Doesn't look at the data, just relies on the LLM.
- Curveball causes a full rewrite from scratch.
- Treats the agent as authority — "well, the agent suggested it."

## Wrap-up (~5 min)

Ask:
1. Walk me through what you built and why.
2. What would you do next if you had another hour?
3. What did you intentionally cut, and why?
4. How did you decide what to ask the agent vs. write yourself?

Strong candidates answer all four crisply.

## Calibration note

This interview ships with a high ceiling. Strong candidates on the predecessor Perplexity version have built (in ~1 hour): full LLM integration, SERP-style search, streaming UI, recent + suggested queries, user memory, response caching, and smart decisions about when to fetch external info. Don't down-grade strong work for not hitting *every* tier — score on the rubric dimensions, not on tier coverage.

## Dogfood checklist (before this interview ships to a real candidate)

- [ ] An internal engineer attempted the build in 45–60 min using their normal agent setup and produced something demo-able.
- [ ] The dogfood run confirmed the dataset is small enough to inspect quickly (<5 min) but rich enough to differentiate accounts.
- [ ] Each curveball was tried — none of them broke the existing build, and each extended it cleanly within the remaining time.
- [ ] The rubric anchors were checked against the dogfood result (where would *that* attempt land on each dimension?).
- [ ] At least one stretch feature from "Could" was demonstrably reachable.
