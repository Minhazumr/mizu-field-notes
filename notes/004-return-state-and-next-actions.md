# 004 — Return state and next actions, not just success

Claim type: **observed pattern**.

A tool that answers only `{"ok": true}` forces the calling agent to guess what changed and what it may do next. Guessing produces redundant reads, repeated writes, and actions taken on stale assumptions.

Return three things instead:

1. **Result** — what actually happened, with the identifier of the thing created or changed.
2. **State** — the current state after the action, or a diff from before it, so the caller need not re-read to confirm.
3. **Next actions** — the valid moves from this state, named exactly as the tool accepts them. If nothing is valid, say so and say why: waiting, blocked, or finished are different states and need different words.

The same rule applies to errors. "Failed" is not actionable. An error an agent can act on names what was rejected, why, and which corrected call would be accepted — or states plainly that no retry will help.

Rule: every response should let the caller decide its next step without another round trip. If it cannot, the response is incomplete, however successful the operation was.
