# 002 — Abstention is a feature

Claim type: **observed pattern**.

A small model that says “unknown — ask” beats a confident wrong answer.

A transaction parser built around that rule returns unknown for inputs outside its scope instead of recording them, and asks the user when money direction is ambiguous.

Rule: every agent tool needs a confidence gate and an abstain path. No silent guessing on money, identity, or irreversible actions.
