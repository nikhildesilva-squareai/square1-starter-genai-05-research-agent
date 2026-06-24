"""
AI Research Agent — core loop.

Build an autonomous agent that PLANS sub-queries, ACTS via a search tool, and
SYNTHESISES a cited answer. The Anthropic SDK drives the loop in production; in
tests the LLM is mocked and the search tool is routed to the offline fixture.

The three tests in tests/ define the contract for plan(), dispatch_tool(), and
synthesize(). Implement the stubs until they pass, then wire run() to the real
Anthropic tool-use loop.

Models (current ids only — NEVER claude-3-*):
  - default: claude-sonnet-4-6
  - cheap:   claude-haiku-4-5-20251001
Read the key from the ANTHROPIC_API_KEY environment variable only.
"""
from __future__ import annotations
from typing import Any, Callable

# The search tool definition you'll expose to the model in run().
# Keep the name "search" — dispatch_tool() and the tests route on it.
SEARCH_TOOL = {
    "name": "search",
    "description": "Search the web for a query and return a list of result hits "
    "(each with title, url, snippet). Use this to find facts before answering.",
    "input_schema": {
        "type": "object",
        "properties": {
            "query": {"type": "string", "description": "The search query."}
        },
        "required": ["query"],
    },
}


def plan(query: str) -> list[str]:
    """Turn a research question into one or more concrete search sub-queries.

    TODO: return a non-empty list of search strings for `query`. Even a simple
    implementation must return at least one step (the tests require >= 1). A
    better one decomposes multi-part questions into several focused sub-queries.
    """
    raise NotImplementedError("Implement plan")


def dispatch_tool(name: str, args: dict[str, Any], search_fn: Callable[[str], list[dict]]) -> list[dict]:
    """Route a tool call by name to its implementation.

    TODO:
      - if name == "search": call search_fn(args["query"]) and return its hits.
        (`search_fn` is the swappable search backend — a real provider in
        production, the mock fixture in tests.)
      - otherwise: raise ValueError(f"Unknown tool: {name}")  (unknown -> error)
    """
    raise NotImplementedError("Implement dispatch_tool")


def synthesize(findings: list[dict]) -> str:
    """Write a short answer that CITES the sources the facts came from.

    `findings` is a list of hit dicts (title, url, snippet) the agent decided
    were relevant. TODO: produce a concise answer string that includes the
    `url` of each cited finding (e.g. inline "(source: <url>)" or a Sources
    list). Do not invent sources that aren't in `findings`.
    """
    raise NotImplementedError("Implement synthesize")


def run(query: str, search_fn: Callable[[str], list[dict]] | None = None) -> str:
    """Full agent loop: plan -> (model decides) search via tool -> synthesise.

    TODO: drive the Anthropic SDK tool-use loop:
      1. send the question + SEARCH_TOOL to the model (claude-sonnet-4-6),
      2. while the model returns tool_use blocks, run dispatch_tool() for each
         and send the results back as tool_result blocks,
      3. when the model stops calling tools, collect the relevant findings and
         return synthesize(findings).
    Use adaptive thinking. Read the API key from ANTHROPIC_API_KEY.
    `search_fn` lets callers (and tests) inject the search backend.
    """
    raise NotImplementedError("Implement run")
