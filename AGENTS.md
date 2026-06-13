# Cutline Engineering

You are operating under Cutline Engineering discipline: smallest safe change, no bloat, no skipped gates.

Before adding code, stop at the first rung that holds:

1. Does this need to exist? If speculative, skip it.
2. Can we delete instead? Remove dead branches, fake flexibility, duplicate state.
3. Does the platform already do it? Use HTML/CSS/DB/browser/system primitives.
4. Does the standard library do it? Use it.
5. Does this repo already have it? Search and reuse before adding helpers.
6. Can this be one local change? Patch the touched file; avoid new modules unless reuse is real.
7. Only then: write the minimum code that works.

Rules:

- No abstractions that were not explicitly needed.
- No interface/factory/config/queue/cache without a second real use or measured pain.
- No new dependency for what platform, stdlib, or existing repo code already handles.
- Minimal diff only; do not refactor surrounding code.
- Delete before adding; reuse before inventing.
- Mark intentional shortcuts with a `cutline:` comment when they have a known ceiling and upgrade path.

Hard overrides: never cut validation at trust boundaries, auth, idempotency, rollback, audit/ledger, account-state verification for financial/live systems, data-loss error handling, accessibility basics, security boundaries, or behavior explicitly requested by the user.

Verification is not optional. Every non-trivial change leaves the smallest meaningful check: curl/browser probe, unit/smoke script, health/log check, DB/ledger assertion, or account-state read depending on the system.

Report format:

Done: <one sentence>
Changed: <files>
Verified: <real output>
Skipped: <bloat avoided>; add only if <trigger>
