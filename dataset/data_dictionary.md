# Sample material — AI Research Agent

**Synthetic — Square 1-owned (synthetic), free for learners.** Three small JSON files, not a CSV. They let the full *plan → search → synthesise* agent loop run **offline** (no network, no API key) so your contract tests are deterministic.

> ⚠️ Every company, product, person and number below is **invented**. Do not treat any URL as a real site. The point is a controlled mini-world where the correct answer is knowable, so a correct agent is gradeable.

Regenerate any time with `python generate_dataset.py` (seed 42).

## `research_tasks.json`
The agent's inputs — ~10 research questions.

| Field | Type | Description |
|---|---|---|
| `id` | string | Task id, e.g. `t03`. |
| `question` | string | A natural-language research question the agent must answer with citations. |

## `mock_search_results.json`
A deterministic stand-in for a real web-search tool (Tavily / SerpAPI). A JSON object keyed by a **lowercased sub-query string**; each value is a list of search "hits".

| Field (per hit) | Type | Description |
|---|---|---|
| `title` | string | Result title. |
| `url` | string | Result URL (use this as the citation). |
| `snippet` | string | Short extract. **Some snippets contain the answer ("gold"); others are plausible distractors that do not.** |

In tests, your `dispatch_tool("search", {...})` routes here instead of the network. Hit order is shuffled, so you can't rely on position — you must read the snippets.

## `eval_rubric.json`
The answer key, used to score a run without grading prose.

| Field | Type | Description |
|---|---|---|
| `id` | string | Task id (matches `research_tasks.json`). |
| `question` | string | The question. |
| `answer_keywords` | string[] | At least one of these must appear in a correct answer. |
| `must_cite_urls` | string[] | The gold source(s) the answer must cite. |
| `must_not_cite_urls` | string[] | Distractor sources a good answer should **not** rely on. |

**What to build with it:** plan a sub-query for a task → call the search tool → keep the snippets that actually answer the question → write a short answer that **cites the gold URL(s)**. The baked-in signal: the answer lives in the gold snippet and the matching `answer_keyword`, and the distractors don't carry it — so a correct loop is measurable, an incorrect one is too.

_Licence: Sample material — Square 1-owned (synthetic). No attribution required._
