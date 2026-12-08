#!/usr/bin/env python3
"""Write the one-shot TypeScript prompt formula to /output/entry.txt.

The formula is the reusable prompt a developer pastes to an AI coding
agent to ship a clean, zero-bug TypeScript app in a single pass. It sets
the agent's role, spells out non-negotiable engineering constraints
(strict typing with no escape hatches, explicit error handling, tests,
a clean build and lint gate), tells the agent how to verify its own work
and what proof to show before calling the app shipped, and stays
adaptable across projects through placeholders and short variants.
"""

import argparse
import os
import sys

# Every placeholder and verification gate the formula must contain.
REQUIRED_PLACEHOLDERS = ("[APP]", "[STACK]", "[USER]", "[FEATURES]")
REQUIRED_GATES = ("npm run typecheck", "npm run lint", "npm test", "npm run build")

FORMULA = """You are a senior TypeScript engineer. Build [APP] with [STACK] for [USER]: [FEATURES]. Non-negotiables: strict TS (strict, noImplicitAny, exactOptionalPropertyTypes). No any, as, !, @ts-ignore, or eslint-disable. Every function fully typed; every error handled explicitly — Result or try/catch, no silent catch, no TODO, no placeholder. Validate all input at boundaries (zod); never cast unvalidated JSON or fetch data. Tests: unit tests for every branch plus one happy-path e2e; all green. Verify before calling it done: run npm run typecheck && npm run lint && npm test && npm run build — all must pass with zero warnings. Never weaken a check to make it pass; fix the code. Then paste proof: the four command outputs, files changed, and a 3-step manual smoke test. If a requirement is ambiguous, choose the safest reading, note it, and keep building. Variants: reuse for a CLI, API, or UI by changing only [STACK] and [FEATURES]; the gates stay identical."""


def self_check(formula: str) -> None:
    """Fail loudly if the formula lost a placeholder or a gate command."""
    missing = [p for p in REQUIRED_PLACEHOLDERS if p not in formula]
    missing += [g for g in REQUIRED_GATES if g not in formula]
    if missing:
        print(f"error: formula is missing: {', '.join(missing)}", file=sys.stderr)
        sys.exit(1)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Write the one-shot TypeScript prompt formula."
    )
    parser.add_argument(
        "--output",
        default=os.path.join(os.environ.get("OUTPUT_DIR", "/output"), "entry.txt"),
        help="where to write the formula (default: $OUTPUT_DIR/entry.txt)",
    )
    parser.add_argument(
        "--print",
        action="store_true",
        help="print the formula to stdout instead of writing a file",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    self_check(FORMULA)
    if args.print:
        print(FORMULA)
        return
    os.makedirs(os.path.dirname(args.output) or ".", exist_ok=True)
    with open(args.output, "w", encoding="utf-8") as f:
        f.write(FORMULA)
    print(f"wrote {len(FORMULA)} characters to {args.output}")


if __name__ == "__main__":
    main()
