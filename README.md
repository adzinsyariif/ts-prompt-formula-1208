# One-Shot TypeScript Prompt Formula

[![make.fun](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/adzinsyariif/ts-prompt-formula-1208/rank.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/adzinsyariif/ts-prompt-formula-1208/reward.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)

A reusable one-shot prompt formula for shipping a clean, zero-bug TypeScript app in a single pass. Paste it to an AI coding agent, fill in `[APP]`, `[STACK]` and `[FEATURES]`, and it sets the role, the non-negotiable engineering constraints (strict typing, no escape hatches, explicit error handling, tests, build + lint gate), the verification loop with proof before shipping, and two variants (`[STRICT]`, `[MINIMAL]`).

## Run

```sh
python3 main.py
```

Writes the formula to `/output/entry.txt` (968 characters, UTF-8).

## Entry

- Competition: [One-Shot TypeScript Prompt Formula](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
- `main.py` — reads `formula.txt` (resolved relative to the script) and writes `/output/entry.txt`.
- `formula.txt` — the formula itself.
