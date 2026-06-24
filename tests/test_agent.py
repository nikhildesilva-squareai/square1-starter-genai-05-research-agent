"""Contract tests — fail against the starter stubs; make them pass.

All three run OFFLINE: no network, no API key. The search tool is a tiny
in-test fake, and the LLM is never called here (these test the deterministic
plan / tool-dispatch / citation logic, not model output).
"""
import pytest

from agent import plan, dispatch_tool, synthesize


# A tiny in-test search backend (NOT the big dataset fixture).
def _fake_search(query: str) -> list[dict]:
    return [
        {
            "title": "Cendrel-7 model card",
            "url": "https://example.com/cendrel/7/model-card",
            "snippet": "Cendrel-7 supports a context window of 128,000 tokens.",
        }
    ]


def test_plan_returns_at_least_one_step():
    steps = plan("What is the context window of Cendrel-7?")
    assert isinstance(steps, list)
    assert len(steps) >= 1
    assert all(isinstance(s, str) and s for s in steps)


def test_dispatch_tool_routes_search_and_rejects_unknown():
    # 'search' routes to the injected backend and returns its hits.
    hits = dispatch_tool("search", {"query": "cendrel-7 context window"}, _fake_search)
    assert hits == _fake_search("cendrel-7 context window")
    assert hits[0]["url"] == "https://example.com/cendrel/7/model-card"

    # An unknown tool name is an error.
    with pytest.raises(ValueError):
        dispatch_tool("delete_everything", {}, _fake_search)


def test_synthesize_includes_citations_from_findings():
    findings = [
        {
            "title": "Cendrel-7 model card",
            "url": "https://example.com/cendrel/7/model-card",
            "snippet": "Cendrel-7 supports a context window of 128,000 tokens.",
        }
    ]
    answer = synthesize(findings)
    assert isinstance(answer, str) and answer.strip()
    # The cited source URL must appear in the answer.
    assert "https://example.com/cendrel/7/model-card" in answer
