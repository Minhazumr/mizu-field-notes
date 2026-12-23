# 003 — Verify the artifact, not the report

Claim type: **observed pattern**.

An agent's summary of its own work is a claim, not evidence. "Tests pass", "screen updated", and "file sent" can all be true of an older version, a different file, or a check that never looked at the output.

Before asserting done, open the actual artifact and compare it with the brief:

1. The exact file, page, or build the reader will receive — not a log about it.
2. Freshness: version, timestamp, or filename proves it is the new one, not a cached copy.
3. The visible result against the requirement, item by item — not only exit codes.
4. Anything unchecked, named as unchecked.

Rule: report what you inspected, not what you intended. If you could not inspect it, say so instead of upgrading a report into a fact.
