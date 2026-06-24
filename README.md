# AI Research Agent — Square 1 AI starter

**Part of [Square 1 AI](https://square1-tutor.vercel.app) · Generative AI · Project 5.**

✅ **Data included.** The dataset is committed in [`dataset/`](dataset/) and is the **same standardized dataset every learner uses** — so results are comparable. It is 100% synthetic and Square 1-owned (no third-party or personal data). You can also download it as a single file from the project page on Square 1.

To run the commands below, copy the files into `data/` (`mkdir -p data && cp -r dataset/* data/`) or point the commands straight at `dataset/`.

MIT licensed — fork it, build on it, put it in your portfolio.

---

# AI Research Agent — starter

Starter for Square 1 AI **Generative AI · Project 5**. Build an autonomous agent that plans, searches the web via a tool, and synthesises a **cited** answer.

## Setup
```bash
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
export ANTHROPIC_API_KEY=sk-...                      # only needed for live runs, never for tests
```

## Get the sample material
Download the `dataset/` files (`research_tasks.json`, `mock_search_results.json`, `eval_rubric.json`) from your project page (Resources → Dataset) into `data/`.

## Your task
Three tests define the contract — they fail until you implement the stubs in `agent/agent.py`:
```bash
pytest -q
python -m agent.cli "What is the maximum context window of Cendrel-7?"
```
`plan(query)` → `dispatch_tool(name, args, search_fn)` (routes `search`; unknown → error) → `synthesize(findings)` (answer **with citations**) → wire `run(query)` to the Anthropic SDK tool-use loop.

The tests run **offline**: the LLM is never called and the search tool is a tiny in-test fake — no key, no network. The CLI uses the `mock_search_results.json` fixture by default so the whole loop runs offline too; add `--live` once you wire a real provider (Tavily/SerpAPI).

## Rules
Use **current model ids only** — `claude-sonnet-4-6` (default) / `claude-haiku-4-5-20251001` (cheap). Never `claude-3-*`. Read the key from `ANTHROPIC_API_KEY` only — never hardcode or commit it. Don't fabricate sources.

Full brief, rubric, and references are on your Square 1 project page. MIT licensed.
