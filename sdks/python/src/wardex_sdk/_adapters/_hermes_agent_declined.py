"""Hermes's plugin contract, the part this adapter leaves alone.

Owns: `NOT_REGISTERED`, every Hermes hook name and middleware kind that is not a row of `CONTRACT`
(`_hermes_agent_events.py`), with the reason wardex does not register it. Nothing reads it while
recording. It is what the tests hold against Hermes's own list of names, so a name Hermes adds is
either registered or left alone for a stated reason.

Kept apart from the contract module because it grows by one line with every hook Hermes adds.
"""

from __future__ import annotations

from collections.abc import Mapping

__all__ = ["NOT_REGISTERED"]

_KANBAN = "kanban workers are not measured, and the payload carries profile_name"
_STORE = "session store lifecycle, not a turn"
_IN_TOOL = "approval prompts run inside a tool frame and are outside the scope map"

#: Every hook name and middleware kind Hermes declares at the newest measured version (v1.0.7)
#: that is no row of CONTRACT, with the reason wardex leaves it alone. CONTRACT names plus these
#: keys equal Hermes's full list there. An older Hermes declares fewer of these and every
#: CONTRACT name.
NOT_REGISTERED: Mapping[str, str] = {
    "llm_request": "request middleware may rewrite the request and costs Hermes a deep copy of "
    "it; llm_execution carries the same ids on the same loop thread",
    "tool_request": "request middleware may rewrite tool arguments; tool_execution carries the "
    "same ids",
    "pre_api_request": "duplicates the llm_execution frame's ids from a hook thread",
    "pre_tool_call": "duplicates the tool_execution frame's ids and can veto a tool",
    "on_tool_start": "duplicates the tool_execution frame's ids from a hook thread",
    "on_session_start": "fires per turn before pre_llm_call with no turn_id to key on",
    "transform_llm_output": "a transform: its return value changes what the user sees",
    "transform_tool_result": "a transform: its return value changes what the model sees",
    "transform_terminal_output": "a transform: its return value changes terminal output",
    "transform_api_error_classification": "a transform: its return value changes retry policy",
    "on_stream_start": "the wire is the authority for content and timing",
    "on_stream_delta": "the wire is the authority for content, and it costs a call per delta",
    "on_stream_end": "the wire is the authority for content and timing",
    "on_interim_message": "content",
    "pre_verify": "its return value decides whether the turn continues",
    "on_session_open": _STORE,
    "on_session_reset": _STORE,
    "on_session_delete": _STORE,
    "on_skill_lifecycle": "skill lifecycle facts, not a turn",
    "pre_gateway_dispatch": "can skip or rewrite an incoming message, and carries the sender",
    "post_gateway_admission": "carries the sender, which is end-user identity and not recorded",
    "agent_loop_stopped": "a gateway stop names a session key, not a turn; the interrupted "
    "turn's on_session_end closes the turn",
    "pre_approval_request": _IN_TOOL,
    "post_approval_response": _IN_TOOL,
    "on_human_input_request": "content, inside a tool frame",
    "on_human_input_resolved": "content, inside a tool frame",
    "on_session_prompt": "a gateway prompt a person answers, not a turn; its params are content",
    "on_session_prompt_settled": "the end of an on_session_prompt, not a turn",
    "on_room_member_activity": "hosted group chat, not measured",
    "pre_transcription": "its return value can rewrite transcription parameters",
    "kanban_task_claimed": _KANBAN,
    "kanban_task_completed": _KANBAN,
    "kanban_task_blocked": _KANBAN,
    "on_kanban_worker_spawned": _KANBAN,
    "on_kanban_worker_exited": _KANBAN,
    "on_kanban_worker_stale_claim": _KANBAN,
    "on_kanban_task_updated": _KANBAN,
    "on_kanban_dispatch_tick": _KANBAN,
    "gateway_platform_event": "platform envelopes such as reactions and edits, not a turn",
    "pre_command": "slash commands, not a turn",
    "post_compaction": "the compaction's model calls arrive as auxiliary calls; this adds only "
    "a summary of content",
    "post_curator_run": "curator passes write files, not turns",
    "pre_background_review": "its return value changes what the background review does, and "
    "it names the session and no turn",
}
