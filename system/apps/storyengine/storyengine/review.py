"""Stage B's last step: Claude looks at frame strips of the top candidates for action and emotion.

Answers land as their own sub-scores. With no answer yet, the computed scores stand.
Answer shape: {"<scene id>": [{"row": 0, "action": 0.0-1.0, "emotion": 0.0-1.0, "note": "..."}]}
"""
from . import config, llm, match, strips


def request(key, matches, top=3):
    """Writes one sheet per scene and files the request. Returns the request id."""
    sheets = []
    for m in matches:
        rows = [{**c, "label": f'{i} {c["name"]} {c["source_start"]}-{c["source_end"]}'}
                for i, c in enumerate(m["candidates"][:top])]
        if rows:
            p = strips.sheet(rows, config.DATA / "review" / key / f'{m["scene"]["id"]}.jpg', n=4, width=150,
                             title=f'{m["scene"]["id"]} wants: {m["scene"].get("activity", {}).get("labels")}')
            sheets.append({"scene": m["scene"]["id"], "sheet": p})
    payload = {"task": "Score each row 0-1 for how well its action and emotion fit the scene.",
               "images": sheets, "answer_shape": __doc__}
    try:
        llm.ask("strip_review", key, payload)
    except llm.Pending as e:
        return e.request_id
    return f"strip_review-{key}"


def apply(matches, answer):
    """Blends in the reviewed scores, re-sorts and returns the matches."""
    for m in matches:
        rows = answer.get(m["scene"]["id"], [])
        for r in rows:
            c = m["candidates"][r["row"]]
            sub = c["sub"]
            sub["action_review"], sub["emotion_review"] = r["action"], r["emotion"]
            sub["action"] = 0.5 * (sub["action"] or 0) + 0.5 * r["action"]
            sub["emotion"] = 0.5 * (sub["emotion"] or 0) + 0.5 * r["emotion"]
            c["similarity_score"] = match._final(sub)
            c["confidence"] = match.confidence(c["similarity_score"])
            c["review_note"] = r.get("note")
        m["candidates"].sort(key=lambda c: -c["similarity_score"])
    return matches
