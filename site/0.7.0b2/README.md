# Compatibility of wardex 0.7.0b2, before its release is run

The daily run has not yet run `wardex-sdk==0.7.0b2` as PyPI serves it: it is not published, or no run since has planned it. As long as none has, this page shows what the run found for wardex built from `main`, whose version string that is (commit `f978dff889`). No row here is a result of the published wheel. 2 of the rows below were last run by another run, at another commit of `main`: `devbranch--langgraph` at `2dcf04c0a3`, `devbranch--openai_agents` at `2dcf04c0a3`.

Generated on 25 Dec 2026 from the run records on this branch; nothing here is written by hand. A row marked *watching* is run and reported and never turns the run red. A pass older than 3 days is shown as when it last passed, not as passing. How to reproduce a row: [AGENTS.md](https://github.com/Faithful-Cybernetics/wardex-sdk/blob/main/AGENTS.md).

## all_frameworks


| Check | What | Version | Python | Result | Last run | Last pass |
|---|---|---|---|---|---|---|
| frameworks together (watching) | newest tested release | `claude-agent-sdk 0.2.205, langgraph 1.3.6, langgraph-prebuilt 1.2.0, openai-agents 0.28.0, pydantic-ai-slim 2.84.0` | `3.14` | pass | 25 Dec 2026 | 25 Dec 2026 |

## claude-agent-sdk

- Tested range, as this build states it: `claude-agent-sdk` 0.2.x
- Evidence: the framework's Python package runs against recorded output of `claude CLI 2.1.286`, replayed. A pass does not show that a newer build of that program behaves the same.
- Newest release on PyPI when last planned: `0.2.205`

| Check | What | Version | Python | Result | Last run | Last pass |
|---|---|---|---|---|---|---|
| framework release | newest tested release | `claude-agent-sdk 0.2.205` | `3.14` | pass | 25 Dec 2026 | 25 Dec 2026 |
| framework release | newest tested release, oldest Python | `claude-agent-sdk 0.2.205` | `3.10` | pass | 25 Dec 2026 | 25 Dec 2026 |
| framework release | oldest tested release | `claude-agent-sdk 0.2.82` | `3.10` | pass | 25 Dec 2026 | 25 Dec 2026 |
| live program (watching) | newest tested release | `claude-agent-sdk 0.2.205` | `3.14` | pass | 25 Dec 2026 | 25 Dec 2026 |

## codex_exec


| Check | What | Version | Python | Result | Last run | Last pass |
|---|---|---|---|---|---|---|
| live program (watching) | newer than the tested range | `@openai/codex 0.180.0` | `3.14` | pass | 25 Dec 2026 | 25 Dec 2026 |
| live program (watching) | newest tested release | `@openai/codex 0.160.0` | `3.14` | pass | 25 Dec 2026 | 25 Dec 2026 |

## hermes_agent


| Check | What | Version | Python | Result | Last run | Last pass |
|---|---|---|---|---|---|---|
| Hermes release (watching) | newer than the tested range | `hermes-agent v1.1.1` | `3.14` | pass | 25 Dec 2026 | - |
| Hermes release (watching) | newest tested release | `hermes-agent v1.0.7` | `3.14` | pass | 25 Dec 2026 | - |
| Hermes release (watching) | earlier tested release | `hermes-agent v0.23.3` | `3.14` | pass | 25 Dec 2026 | - |

## langgraph

- Tested range, as this build states it: `langgraph` 1.2.x, 1.3.x; `langgraph-prebuilt` 1.1.x, 1.2.x
- Evidence: the framework itself runs in the test.
- Newest release on PyPI when last planned: `1.3.6`

| Check | What | Version | Python | Result | Last run | Last pass |
|---|---|---|---|---|---|---|
| development branch (watching) | head of the default branch | `langgraph head-88bcebd3ff, langgraph-prebuilt head-88bcebd3ff` | `3.14` | pass | 21 Dec 2026 | 21 Dec 2026 |
| framework release | newest tested release | `langgraph 1.3.6, langgraph-prebuilt 1.2.0` | `3.14` | pass | 25 Dec 2026 | 25 Dec 2026 |
| framework release | newest tested release, oldest Python | `langgraph 1.2.25` | `3.10` | pass | 25 Dec 2026 | 25 Dec 2026 |
| framework release | oldest tested release | `langgraph 1.2.0, langgraph-prebuilt 1.1.0` | `3.10` | pass | 25 Dec 2026 | 25 Dec 2026 |
| framework release | newest patch of a tested line | `langgraph 1.2.25` | `3.14` | pass | 25 Dec 2026 | 25 Dec 2026 |
| beside another instrumentation (watching) | newest tested release | `langgraph 1.3.6, langgraph-prebuilt 1.2.0` | `3.14` | pass | 25 Dec 2026 | 25 Dec 2026 |

## openai-agents

- Tested range, as this build states it: `openai-agents` 0.22.x, 0.23.x, 0.24.x, 0.25.x, 0.26.x, 0.27.x, 0.28.x
- Evidence: the framework itself runs in the test.
- Newest release on PyPI when last planned: `0.30.0`

| Check | What | Version | Python | Result | Last run | Last pass |
|---|---|---|---|---|---|---|
| development branch (watching) | head of the default branch | `openai-agents head-6861fec7b3` | `3.14` | pass | 21 Dec 2026 | 21 Dec 2026 |
| beside another instrumentation (watching) | newest tested release | `openai-agents 0.28.0` | `3.14` | pass | 25 Dec 2026 | 25 Dec 2026 |
| framework release | newer than the tested range | `openai-agents 0.29.0` | `3.14` | pass | 25 Dec 2026 | 25 Dec 2026 |
| framework release | newer than the tested range | `openai-agents 0.30.0` | `3.14` | pass | 25 Dec 2026 | 25 Dec 2026 |
| framework release | newest tested release | `openai-agents 0.28.0` | `3.14` | pass | 25 Dec 2026 | 25 Dec 2026 |
| framework release | newest tested release, oldest Python | `openai-agents 0.28.0` | `3.10` | pass | 25 Dec 2026 | 25 Dec 2026 |
| framework release | oldest tested release | `openai-agents 0.22.0` | `3.10` | pass | 25 Dec 2026 | 25 Dec 2026 |
| framework release | newest patch of a tested line | `openai-agents 0.22.3` | `3.14` | pass | 25 Dec 2026 | 25 Dec 2026 |
| framework release | newest patch of a tested line | `openai-agents 0.23.1` | `3.14` | pass | 25 Dec 2026 | 25 Dec 2026 |
| framework release | newest patch of a tested line | `openai-agents 0.24.0` | `3.14` | pass | 25 Dec 2026 | 25 Dec 2026 |
| framework release | newest patch of a tested line | `openai-agents 0.25.0` | `3.14` | pass | 25 Dec 2026 | 25 Dec 2026 |
| framework release | newest patch of a tested line | `openai-agents 0.26.2` | `3.14` | pass | 25 Dec 2026 | 25 Dec 2026 |
| framework release | newest patch of a tested line | `openai-agents 0.27.0` | `3.14` | pass | 25 Dec 2026 | 25 Dec 2026 |

## openai_agents__langgraph


| Check | What | Version | Python | Result | Last run | Last pass |
|---|---|---|---|---|---|---|
| frameworks together (watching) | newest tested release | `langgraph 1.3.6, langgraph-prebuilt 1.2.0, openai-agents 0.28.0` | `3.14` | pass | 25 Dec 2026 | 25 Dec 2026 |

## openai_agents__pydantic_ai


| Check | What | Version | Python | Result | Last run | Last pass |
|---|---|---|---|---|---|---|
| frameworks together (watching) | newest tested release | `openai-agents 0.28.0, pydantic-ai-slim 2.84.0` | `3.14` | pass | 25 Dec 2026 | 25 Dec 2026 |

## pydantic-ai

- Tested range, as this build states it: `pydantic-ai-slim` 2.x from 2.54
- Evidence: the framework itself runs in the test.
- Newest release on PyPI when last planned: `2.84.0`

| Check | What | Version | Python | Result | Last run | Last pass |
|---|---|---|---|---|---|---|
| beside another instrumentation (watching) | newest tested release | `pydantic-ai-slim 2.84.0` | `3.14` | pass | 25 Dec 2026 | 25 Dec 2026 |
| framework release | newest tested release | `pydantic-ai-slim 2.84.0` | `3.14` | pass | 25 Dec 2026 | 25 Dec 2026 |
| framework release | newest tested release, oldest Python | `pydantic-ai-slim 2.54.0` | `3.10` | pass | 25 Dec 2026 | 25 Dec 2026 |
| framework release | oldest tested release | `pydantic-ai-slim 2.54.0` | `3.10` | pass | 25 Dec 2026 | 25 Dec 2026 |

## What the README says, and what proves it

Each sentence of the README that says wardex was tested, verified or measured against something, and the scheduled check behind it. Where there is none, that is said here instead of left to be assumed.

| The README says | Proven on a schedule by |
|---|---|
| Each adapter is tested against the framework releases in the table above. | framework release points, daily |
| Langfuse and Phoenix are tested destinations | nothing yet: checked by hand against a live receiver; no scheduled run starts one |
| Hermes Agent (through a Hermes plugin; measured on v0.23.3 and v1.0.7) | Hermes release points, daily (watching) |
| Verified against codex-cli 0.160.0. | live program points, daily (watching) |
| Prebuilt wheels cover Linux with glibc (x86_64, aarch64), macOS (x86_64, arm64) and Windows (x86_64) | nothing yet: each wheel is built and import-checked at release; the tests run on Linux x86_64 only |
| Measured on one arm64 macOS machine at a load average of about 2, not a guarantee. | nothing yet: one measurement on one machine, stated as such; no scheduled run repeats it |
