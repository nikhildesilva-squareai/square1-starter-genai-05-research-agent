"""CLI:  python -m agent.cli "What is the maximum context window of Cendrel-7?"

Loads the offline mock fixture as the default search backend so you can run the
agent without a network or a real provider. Swap in a real Tavily/SerpAPI call
behind the same one-arg `search_fn(query) -> list[hit]` signature for live use.
"""
import argparse
import json
import os

from .agent import run

MOCK_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "mock_search_results.json")


def make_mock_search():
    """Return a search_fn(query) backed by the offline fixture (lowercased keys)."""
    with open(MOCK_PATH, encoding="utf-8") as f:
        index = json.load(f)

    def search_fn(query: str) -> list[dict]:
        return index.get(query.lower(), [])

    return search_fn


def main() -> None:
    ap = argparse.ArgumentParser(description="AI Research Agent — plan, search, cite.")
    ap.add_argument("question", help="The research question to answer.")
    ap.add_argument("--live", action="store_true",
                    help="Use a real search provider instead of the offline mock (you wire this up).")
    args = ap.parse_args()

    if args.live:
        # TODO: build a search_fn backed by Tavily or SerpAPI and pass it here.
        raise SystemExit("Live mode not wired up yet — implement a real search_fn.")
    search_fn = make_mock_search()

    answer = run(args.question, search_fn=search_fn)
    print(answer)


if __name__ == "__main__":
    main()
