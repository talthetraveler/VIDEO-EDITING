"""LLM steps. With no API key a step becomes a request Claude Code answers, and the job waits.

python -m storyengine llm list / show <id> / answer <id> <file.json>
A direct Anthropic call is used if ANTHROPIC_API_KEY is ever set. That path is untested so far.
"""
import json
import os
import re
import time
import urllib.request
import uuid

from . import config, store

MODEL = "claude-opus-5-5"


class Pending(Exception):
    """A step is waiting for an answer. .request_id names it."""

    def __init__(self, request_id):
        super().__init__(f"waiting for an answer to request {request_id}")
        self.request_id = request_id


def _api_key():
    k = os.environ.get("ANTHROPIC_API_KEY")
    if k or not config.ENV_FILE.exists():
        return k
    m = re.search(r"^ANTHROPIC_API_KEY=(.+)$", config.ENV_FILE.read_text(encoding="utf-8"), re.M)
    return m.group(1).strip() if m else None


def _direct(prompt, key):
    rq = urllib.request.Request("https://api.anthropic.com/v1/messages",
                                json.dumps({"model": MODEL, "max_tokens": 4000,
                                            "messages": [{"role": "user", "content": prompt}]}).encode(),
                                {"x-api-key": key, "anthropic-version": "2023-06-01",
                                 "content-type": "application/json"})
    d = json.load(urllib.request.urlopen(rq, timeout=300))
    text = "".join(b.get("text", "") for b in d["content"])
    return json.loads(text[text.find("{"):text.rfind("}") + 1])


def ask(kind, key, payload):
    """Returns the answer, or raises Pending. key makes the request idempotent across reruns."""
    rid = f"{kind}-{key}"
    row = store.one("SELECT * FROM llm_requests WHERE id=?", (rid,))
    if row and row["answer"]:
        return json.loads(row["answer"])
    api = _api_key()
    if api and not payload.get("images"):
        ans = _direct(json.dumps(payload, ensure_ascii=False), api)
        store.run("INSERT OR REPLACE INTO llm_requests VALUES(?,?,?,?,?,?)",
                  (rid, kind, json.dumps(payload), json.dumps(ans), "answered", time.time()))
        return ans
    if not row:
        store.run("INSERT INTO llm_requests VALUES(?,?,?,?,?,?)",
                  (rid, kind, json.dumps(payload, ensure_ascii=False), None, "pending", time.time()))
    raise Pending(rid)


def answer(rid, data):
    if not store.one("SELECT id FROM llm_requests WHERE id=?", (rid,)):
        raise KeyError(rid)
    store.run("UPDATE llm_requests SET answer=?,status='answered' WHERE id=?", (json.dumps(data), rid))


def pending():
    return store.q("SELECT id,kind,at FROM llm_requests WHERE status='pending' ORDER BY at")


def new_key():
    return uuid.uuid4().hex[:10]
