#!/usr/bin/env python3
"""Write the One-Shot TypeScript Prompt Formula to /output/entry.txt.

The formula is a paste-ready prompt: a developer fills in [APP], [FEATURES]
and [STACK], hands it to an AI coding agent, and gets a clean, zero-bug
TypeScript app in a single pass, with proof before it may call the app shipped.
"""
import os

ENTRY = (
    "You are a senior TypeScript engineer. Ship [APP] in one pass: build "
    "[FEATURES] on [STACK] (TS 5.9 strict, Vitest, ESLint). "
    "Non-negotiables: strict mode; no `any`, no `as` casts, no `@ts-ignore`, "
    "no non-null `!`, no TODOs or stubs; every function, prop, return "
    "explicitly typed; every error a typed value handled at the boundary \u2014 "
    "never thrown across it, never swallowed. Test first: write the failing "
    "test, then the smallest passing code. Deliver src/, one module per "
    "concern, a README with run steps, and tests for the happy path, "
    "invalid input and failure. Reuse: change only the brackets; a CLI "
    "adds argv parsing and exit codes, web adds routing and loading "
    "states. Before shipping, run `npm run typecheck && npm run lint && "
    "npm test && npm run build` and paste the last line of each. If a gate "
    "fails, fix the code \u2014 never weaken the check, skip a test or edit "
    "the gate. Ship only when all four are green, with a SHIP NOTE: what "
    "changed, what you tested, what you skipped, and how to run it."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
