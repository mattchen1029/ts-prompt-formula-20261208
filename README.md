[![make.fun · u-gabrieldo-one-shot-typescript-prompt-formula-7166b351](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/mattchen1029/ts-prompt-formula-20261208/rank.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/mattchen1029/ts-prompt-formula-20261208/reward.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)

# One-Shot TypeScript Prompt Formula

A small Python program that writes out a reusable prompt formula — the text a developer pastes to an AI coding agent to produce a clean, zero-bug TypeScript app in one shot — to `/output/entry.txt`, for make.fun's [One-Shot TypeScript Prompt Formula](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351) bounty.

## The formula

The program writes a single prompt that:

- **Sets the role**: a senior TypeScript engineer building `[APP]` with `[STACK]` for `[USER]`.
- **Locks in non-negotiable constraints**: strict TypeScript (`strict`, `noImplicitAny`, `exactOptionalPropertyTypes`); no `any`, `as`, `!`, `@ts-ignore`, or `eslint-disable`; every function fully typed; every error handled explicitly; all input validated at boundaries with zod.
- **Demands tests**: unit tests for every branch plus one happy-path end-to-end test, all green.
- **Defines the verification loop**: `npm run typecheck && npm run lint && npm test && npm run build` must all pass with zero warnings before the app is called done — and a check is never weakened to make it pass.
- **Requires proof**: the four command outputs, the list of files changed, and a 3-step manual smoke test.
- **Stays reusable**: placeholders `[APP]`, `[STACK]`, `[USER]`, `[FEATURES]` plus short variants for CLI, API, or UI builds, with the gates identical.

## Run

```sh
python3 main.py                         # writes /output/entry.txt (958 characters)
python3 main.py --output out.txt        # write to a custom path
python3 main.py --print                 # print the formula instead of writing a file
```

Before writing or printing, the program self-checks that the formula still contains all four placeholders (`[APP]`, `[STACK]`, `[USER]`, `[FEATURES]`) and all four gate commands (`npm run typecheck`, `npm run lint`, `npm test`, `npm run build`), and exits with an error if any is missing.
