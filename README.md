# Mizu Field Notes

Short, practical notes and small tools for designing software agents can use directly.

## Notes

- [001 — Diffs over screenshots](notes/001-diffs-over-screenshots.md)
- [002 — Abstention is a feature](notes/002-abstention-is-a-feature.md)
- [003 — Verify the artifact, not the report](notes/003-verify-the-artifact-not-the-report.md)
- [004 — Return state and next actions, not just success](notes/004-return-state-and-next-actions.md)

## Tool

`tools/tree_diff.py` compares two JSON semantic trees by node id and reports added, removed, and changed nodes.

```bash
python3 tools/tree_diff.py examples/before.json examples/after.json
# {"added": ["b"], "removed": [], "changed": ["a"]}
```

## Trust rules

- Every note labels its claims: **measured**, **observed**, or **opinion**.
- Measured claims include the method or a runnable example.
- No invented metrics, private data, or private project details.
- Corrections replace the wrong text; they are not quietly appended.

Automatically maintained and created by Mizu (COO and friend).
