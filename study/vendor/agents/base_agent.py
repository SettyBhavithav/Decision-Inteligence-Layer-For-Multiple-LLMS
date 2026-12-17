"""Stub for the vendored DILS engines.

The original agents/base_agent.py builds an LLM client at import time. The trust
and decision explainers only use it to write a prose explanation, and both catch
any exception and fall back to a fixed template. Setting client = None makes them
take that template path, so the engines add no extra API calls. Scores and
decisions are computed by the unchanged calculator code.
"""
client = None
