"""Which framework versions this release was tested against, and the verdict for one.

An adapter reaches into a framework this SDK does not control, and a framework
release can change what flows through the surface the adapter patches without
changing the surface itself: the names and signatures the adapter probes stay,
so it installs, and the tree it records is quietly wrong. The probe cannot see
that. Only running the adapter's suite against the release can, so the table
below records the releases that suite was run against, and every other version
is said to be unmeasured when an adapter installs on it. The adapter still
installs: most of what it records is usually still right, and a framework that
ships a patch every few days would otherwise have its tree switched off most of
the time.

THE UNIT IS A DECLARED RANGE, final releases only: a minor (`"0.22"`) by
default; a whole major (`"2"`) for a framework that releases minors faster than
a suite can be re-run and whose contract the adapter reads carries its own
version, checked at install. A pre-release, dev, post or local version was
never the subject of a measurement, so it is unmeasured even when its range is
listed. A patch inside a measured range that is known to break the suite is
listed under `known_bad`. A range whose oldest releases do not pass the suite
carries `since`: the first release that does, and everything below it is
unmeasured.

No dependency on `packaging`: the SDK has none at runtime, and a regular
expression over the release segment is all the comparison needs.
"""

from __future__ import annotations

import re
from dataclasses import dataclass

from .._assembly import guard
from .._enums import AdapterName
from ._probe import installed_distribution

__all__ = ["MEASURED", "Measured", "installed_version", "is_measured", "ranges", "spelled"]


@dataclass(frozen=True, slots=True)
class Measured:
    """One distribution an adapter depends on, and the ranges it was measured on."""

    distribution: str
    minors: tuple[str, ...]
    """Measured ranges: "major.minor", or a bare "major" meaning every final release of it."""

    known_bad: tuple[str, ...] = ()
    """Exact versions inside a measured range that fail the adapter's suite."""

    since: str = ""
    """The first release of the ranges the suite passes on ("2.54"); every release below it
    is unmeasured. Empty when the ranges are measured from their first release."""


#: Every adapter this release ships, and the release lines of its framework its
#: suite passes on. An empty tuple means the adapter's framework has no version
#: read at `init()`: Codex is a CLI, and reading its version would mean
#: spawning it. A framework release outside this table is said to be unmeasured
#: once, when the adapter installs on it.
MEASURED: dict[AdapterName, tuple[Measured, ...]] = {
    AdapterName.ANTHROPIC_AGENT_SDK: (Measured("claude-agent-sdk", ("0.2",)),),
    AdapterName.CODEX_EXEC: (),
    # Hermes states its plugin contract version in every payload, and that, not the package
    # version, is what the adapter was measured on (`KNOWN_SCHEMAS`); the adapter's own status
    # says it once a payload arrives.
    AdapterName.HERMES_AGENT: (),
    # The tool seam lives in a separately versioned distribution that langgraph
    # depends on, so a release of either one can move what the adapter patches.
    # langgraph requires prebuilt 1.1.x up to 1.3.4 and prebuilt 1.2.x from 1.3.5 on, so the
    # 1.3 line is measured on both.
    AdapterName.LANGGRAPH: (
        Measured("langgraph", ("1.2", "1.3")),
        Measured("langgraph-prebuilt", ("1.1", "1.2")),
    ),
    # 0.23 lists an agent's tools inside the agent's span rather than before opening it, so an
    # MCP listing and a failing tool gate land under the agent there, and its streamed path
    # checks input guardrails before leaving a handoff's sender. From 0.24 a run that disables its
    # own tracing is hidden from a trace already open around it, and a run resumed after a tool
    # approval opens its agent's span before it runs the tool. From 0.25 a streamed run makes no
    # model call once an input guardrail has tripped. From 0.29 a function tool's own guardrails
    # each open a span, inside the tool's. Each of these trees is measured.
    AdapterName.OPENAI_AGENTS: (
        Measured(
            "openai-agents",
            ("0.22", "0.23", "0.24", "0.25", "0.26", "0.27", "0.28", "0.29", "0.30"),
        ),
    ),
    # The whole major from 2.54 on: what the adapter reads is pydantic-ai's own OpenTelemetry
    # spans at instrumentation schema version 5, versioned separately from the package and
    # checked at install; the framework releases minors weekly. Below 2.54 a run cancelled
    # while it waits on a request hook records no `chat` span, and the suite fails there.
    AdapterName.PYDANTIC_AI: (Measured("pydantic-ai-slim", ("2",), since="2.54"),),
}

_FINAL = re.compile(r"(\d+)\.(\d+)(?:\.\d+)*")


def is_measured(entry: Measured, version: str) -> bool:
    """Whether `version` of `entry.distribution` is one the adapter was measured on."""
    found = _FINAL.fullmatch(version)
    if found is None or version in entry.known_bad:
        return False
    if entry.since and _release(version) < _release(entry.since):
        return False
    major, minor = int(found[1]), int(found[2])
    return f"{major}.{minor}" in entry.minors or str(major) in entry.minors


def _release(version: str) -> tuple[int, ...]:
    """A final release as numbers, trailing zeros dropped: "2.54" and "2.54.0" are one release."""
    parts = [int(part) for part in version.split(".")]
    while parts and parts[-1] == 0:
        parts.pop()
    return tuple(parts)


def ranges(entry: Measured) -> tuple[str, ...]:
    """Each measured range as a person reads it: ("0.21.x", "0.22.x"), or ("2.x from 2.54",).

    `since` is said on the range it falls in, which a test holds to be the lowest one."""
    out = []
    for minor in entry.minors:
        starts_here = entry.since == minor or entry.since.startswith(f"{minor}.")
        out.append(f"{minor}.x from {entry.since}" if starts_here else f"{minor}.x")
    return tuple(out)


def spelled(entry: Measured) -> str:
    """The measured ranges in one phrase: "0.21.x, 0.22.x", or "2.x from 2.54"."""
    return ", ".join(ranges(entry))


def installed_version(distribution: str) -> str | None:
    """The installed version of `distribution`, or None when it is not installed.

    Read from package metadata, so nothing is imported. A metadata read that
    raises is counted, not raised: a version wardex could not read is reported
    as unknown rather than taking `init()` down.
    """
    dist = installed_distribution(distribution)
    if dist is None:
        return None
    version = None
    with guard("adapters.version_read"):
        version = dist.version
    return version or None  # an empty Version field is no version
