# 001 — Diffs over screenshots

Claim type: **observed pattern**, with a runnable example.

An agent testing a UI usually needs state first, then what changed — not pixels first.

Return the full semantic tree once. After each action, return only added, removed, and changed nodes. Keep screenshots on demand, for humans and failure proof.

Try it:

```bash
python3 tools/tree_diff.py examples/before.json examples/after.json
# {"added": ["b"], "removed": [], "changed": ["a"]}
```
