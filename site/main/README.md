# Compatibility of the default branch

What the daily run found for wardex built from `main` (version string `0.7.0b1`, commit `7e54f50e31`). 2 of the rows below were last run by another run, at another commit of `main`: `devbranch--langgraph` at `4d7ac91381`, `devbranch--openai_agents` at `4d7ac91381`.

Generated on 19 Dec 2026 from the run records on this branch; nothing here is written by hand. A row marked *watching* is run and reported and never turns the run red. A pass older than 3 days is shown as when it last passed, not as passing. How to reproduce a row: [AGENTS.md](https://github.com/Faithful-Cybernetics/wardex-sdk/blob/main/AGENTS.md).

## all_frameworks


| Check | What | Version | Python | Result | Last run | Last pass |
|---|---|---|---|---|---|---|
| frameworks together (watching) | newest tested release | `claude-agent-sdk 0.2.200, langgraph 1.2.25, langgraph-prebuilt 1.1.3, openai-agents 0.23.1, pydantic-ai-slim 2.83.0` | `3.14` | pass | 19 Dec 2026 | 19 Dec 2026 |

## claude-agent-sdk

- Tested range, as this build states it: `claude-agent-sdk` 0.2.x
- Evidence: the framework's Python package runs against recorded output of `claude CLI 2.1.286`, replayed. A pass does not show that a newer build of that program behaves the same.
- Newest release on PyPI when last planned: `0.2.200`

| Check | What | Version | Python | Result | Last run | Last pass |
|---|---|---|---|---|---|---|
| framework release | newest tested release | `claude-agent-sdk 0.2.200` | `3.14` | pass | 19 Dec 2026 | 19 Dec 2026 |
| framework release | newest tested release, oldest Python | `claude-agent-sdk 0.2.200` | `3.10` | pass | 19 Dec 2026 | 19 Dec 2026 |
| framework release | oldest tested release | `claude-agent-sdk 0.2.82` | `3.10` | pass | 19 Dec 2026 | 19 Dec 2026 |
| live program (watching) | newest tested release | `claude-agent-sdk 0.2.200` | `3.14` | pass | 19 Dec 2026 | 19 Dec 2026 |

## codex_exec


| Check | What | Version | Python | Result | Last run | Last pass |
|---|---|---|---|---|---|---|
| live program (watching) | newer than the tested range | `@openai/codex 0.179.0` | `3.14` | pass | 19 Dec 2026 | 19 Dec 2026 |
| live program (watching) | newest tested release | `@openai/codex 0.160.0` | `3.14` | pass | 19 Dec 2026 | 19 Dec 2026 |

## hermes_agent


| Check | What | Version | Python | Result | Last run | Last pass |
|---|---|---|---|---|---|---|
| Hermes release (watching) | newer than the tested range | `hermes-agent v1.0.7` | `3.14` | tests fail | 19 Dec 2026 | - |
| Hermes release (watching) | newest tested release | `hermes-agent v0.23.3` | `3.14` | pass | 19 Dec 2026 | - |

Failing tests on `hermes-agent v1.0.7`:

- `the smoke failed in cli mode (exit 1, 8 ok lines)`
- `the smoke failed in library mode (exit 1, 10 ok lines)`

## langgraph

- Tested range, as this build states it: `langgraph` 1.2.x; `langgraph-prebuilt` 1.1.x
- Evidence: the framework itself runs in the test.
- Newest release on PyPI when last planned: `1.3.5`

| Check | What | Version | Python | Result | Last run | Last pass |
|---|---|---|---|---|---|---|
| development branch (watching) | head of the default branch | `langgraph head-e37840c3e9, langgraph-prebuilt head-e37840c3e9` | `3.14` | passed, not run since 7 Dec 2026 | 7 Dec 2026 | 7 Dec 2026 |
| framework release | newer than the tested range | `langgraph 1.3.5` | `3.14` | pass | 19 Dec 2026 | 19 Dec 2026 |
| framework release | newest tested release | `langgraph 1.2.25, langgraph-prebuilt 1.1.3` | `3.14` | pass | 19 Dec 2026 | 19 Dec 2026 |
| framework release | newest tested release, oldest Python | `langgraph 1.2.25` | `3.10` | pass | 19 Dec 2026 | 19 Dec 2026 |
| framework release | oldest tested release | `langgraph 1.2.0, langgraph-prebuilt 1.1.0` | `3.10` | pass | 19 Dec 2026 | 19 Dec 2026 |
| beside another instrumentation (watching) | newest tested release | `langgraph 1.2.25, langgraph-prebuilt 1.1.3` | `3.14` | pass | 19 Dec 2026 | 19 Dec 2026 |

## openai-agents

- Tested range, as this build states it: `openai-agents` 0.22.x, 0.23.x
- Evidence: the framework itself runs in the test.
- Newest release on PyPI when last planned: `0.28.0`

| Check | What | Version | Python | Result | Last run | Last pass |
|---|---|---|---|---|---|---|
| development branch (watching) | head of the default branch | `openai-agents head-7c8a356e46` | `3.14` | tests fail, not run since 7 Dec 2026 | 7 Dec 2026 | - |
| beside another instrumentation (watching) | newest tested release | `openai-agents 0.23.1` | `3.14` | pass | 19 Dec 2026 | 19 Dec 2026 |
| framework release | newer than the tested range | `openai-agents 0.26.2` | `3.14` | tests fail | 19 Dec 2026 | - |
| framework release | newer than the tested range | `openai-agents 0.27.0` | `3.14` | tests fail | 19 Dec 2026 | - |
| framework release | newer than the tested range | `openai-agents 0.28.0` | `3.14` | tests fail | 19 Dec 2026 | - |
| framework release | newest tested release | `openai-agents 0.23.1` | `3.14` | pass | 19 Dec 2026 | 19 Dec 2026 |
| framework release | newest tested release, oldest Python | `openai-agents 0.23.1` | `3.10` | pass | 19 Dec 2026 | 19 Dec 2026 |
| framework release | oldest tested release | `openai-agents 0.22.0` | `3.10` | pass | 19 Dec 2026 | 19 Dec 2026 |
| framework release | newest patch of a tested line | `openai-agents 0.22.3` | `3.14` | pass | 19 Dec 2026 | 19 Dec 2026 |

Failing tests on `openai-agents head-7c8a356e46`:

- `test_openai_agents_adapter.py::test_a_run_resumed_after_a_tool_approval_ships_under_its_own_root`
- `test_openai_agents_adapter.py::test_a_streamed_input_guardrail_tripwire_reaches_the_consumer`
- `test_openai_agents_silent_gaps.py::test_a_disabled_nested_run_inside_a_traced_one_loses_only_its_own_joins`
- `test_openai_agents_silent_gaps.py::test_a_disabling_run_config_inside_an_open_trace_says_exactly_what_is_lost`

Failing tests on `openai-agents 0.26.2`:

- `test_openai_agents_adapter.py::test_a_run_resumed_after_a_tool_approval_ships_under_its_own_root`
- `test_openai_agents_adapter.py::test_a_streamed_input_guardrail_tripwire_reaches_the_consumer`
- `test_openai_agents_silent_gaps.py::test_a_disabled_nested_run_inside_a_traced_one_loses_only_its_own_joins`
- `test_openai_agents_silent_gaps.py::test_a_disabling_run_config_inside_an_open_trace_says_exactly_what_is_lost`

Failing tests on `openai-agents 0.27.0`:

- `test_openai_agents_adapter.py::test_a_run_resumed_after_a_tool_approval_ships_under_its_own_root`
- `test_openai_agents_adapter.py::test_a_streamed_input_guardrail_tripwire_reaches_the_consumer`
- `test_openai_agents_silent_gaps.py::test_a_disabled_nested_run_inside_a_traced_one_loses_only_its_own_joins`
- `test_openai_agents_silent_gaps.py::test_a_disabling_run_config_inside_an_open_trace_says_exactly_what_is_lost`

Failing tests on `openai-agents 0.28.0`:

- `test_openai_agents_adapter.py::test_a_run_resumed_after_a_tool_approval_ships_under_its_own_root`
- `test_openai_agents_adapter.py::test_a_streamed_input_guardrail_tripwire_reaches_the_consumer`
- `test_openai_agents_silent_gaps.py::test_a_disabled_nested_run_inside_a_traced_one_loses_only_its_own_joins`
- `test_openai_agents_silent_gaps.py::test_a_disabling_run_config_inside_an_open_trace_says_exactly_what_is_lost`

## openai_agents__langgraph


| Check | What | Version | Python | Result | Last run | Last pass |
|---|---|---|---|---|---|---|
| frameworks together (watching) | newest tested release | `langgraph 1.2.25, langgraph-prebuilt 1.1.3, openai-agents 0.23.1` | `3.14` | pass | 19 Dec 2026 | 19 Dec 2026 |

## openai_agents__pydantic_ai


| Check | What | Version | Python | Result | Last run | Last pass |
|---|---|---|---|---|---|---|
| frameworks together (watching) | newest tested release | `openai-agents 0.23.1, pydantic-ai-slim 2.83.0` | `3.14` | pass | 19 Dec 2026 | 19 Dec 2026 |

## pydantic-ai

- Tested range, as this build states it: `pydantic-ai-slim` 2.x from 2.54
- Evidence: the framework itself runs in the test.
- Newest release on PyPI when last planned: `2.83.0`

| Check | What | Version | Python | Result | Last run | Last pass |
|---|---|---|---|---|---|---|
| beside another instrumentation (watching) | newest tested release | `pydantic-ai-slim 2.83.0` | `3.14` | pass | 19 Dec 2026 | 19 Dec 2026 |
| framework release | newest tested release | `pydantic-ai-slim 2.83.0` | `3.14` | pass | 19 Dec 2026 | 19 Dec 2026 |
| framework release | newest tested release, oldest Python | `pydantic-ai-slim 2.54.0` | `3.10` | pass | 19 Dec 2026 | 19 Dec 2026 |
| framework release | oldest tested release | `pydantic-ai-slim 2.54.0` | `3.10` | pass | 19 Dec 2026 | 19 Dec 2026 |

## What the README says, and what proves it

Each sentence of the README that says wardex was tested, verified or measured against something, and the scheduled check behind it. Where there is none, that is said here instead of left to be assumed.

| The README says | Proven on a schedule by |
|---|---|
| Each adapter is tested against the framework releases in the table above. | framework release points, daily |
| Langfuse and Phoenix are tested destinations | nothing yet: checked by hand against a live receiver; no scheduled run starts one |
| Hermes Agent (through a Hermes plugin; measured on v0.23.3) | Hermes release points, daily (watching) |
| Verified against codex-cli 0.160.0. | live program points, daily (watching) |
| Prebuilt wheels cover Linux with glibc (x86_64, aarch64), macOS (x86_64, arm64) and Windows (x86_64) | nothing yet: each wheel is built and import-checked at release; the tests run on Linux x86_64 only |
| Measured on one arm64 macOS machine at a load average of about 2, not a guarantee. | nothing yet: one measurement on one machine, stated as such; no scheduled run repeats it |
