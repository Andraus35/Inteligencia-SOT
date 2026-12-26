#!/usr/bin/env python3
"""Ask for a safe session handover once the context budget is reached; fails open.

The transcript format is not documented by the client: any surprise means silence.
"""

from __future__ import annotations

import json
import os
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[2]
THRESHOLD = 0.55
DEFAULT_WINDOW = 1_000_000
TAIL_BYTES = 4_000_000
MARKERS = ".cache/context-budget"
USAGE_KEYS = ("input_tokens", "cache_creation_input_tokens", "cache_read_input_tokens")


def window() -> int:
    try:
        value = int(os.environ.get("CONTEXT_WINDOW_TOKENS", ""))
    except ValueError:
        return DEFAULT_WINDOW
    return value if value > 0 else DEFAULT_WINDOW


def used_tokens(path: Path) -> int:
    """Input size of the last main-thread assistant turn, read from the tail only."""
    with path.open("rb") as stream:
        stream.seek(0, os.SEEK_END)
        stream.seek(max(0, stream.tell() - TAIL_BYTES))
        lines = stream.read(TAIL_BYTES).split(b"\n")
    for line in reversed(lines):
        try:
            entry = json.loads(line)
            if entry.get("type") != "assistant" or entry.get("isSidechain"):
                continue
            usage = entry["message"]["usage"]
            total = sum(int(usage.get(key) or 0) for key in USAGE_KEYS)
        except (ValueError, TypeError, KeyError, AttributeError):
            continue
        if total > 0:
            return total
    return 0


def first_time(session: str, kind: str) -> bool:
    """Create the marker before speaking: an unwritable cache must not repeat the block."""
    folder = ROOT / MARKERS
    folder.mkdir(parents=True, exist_ok=True)
    try:
        (folder / (session + "." + kind)).touch(exist_ok=False)
    except FileExistsError:
        return False
    return True


def message(share: float) -> str:
    return (
        f"Contexto em {share:.0%} da janela (limite {THRESHOLD:.0%}). Não interrompa no meio: "
        "1) conclua o bloco de trabalho em curso, sem começar outro; "
        "2) atualize e persista o estado (continuidade, arquivos e commit/push já permitidos); "
        "3) abra uma sessão nova com create_session, levando no pedido o objetivo, o estado, "
        "as pendências, o que falhou e a regra de alterar arquivo com hash fixado numa única "
        "transação com reversão (docs/CONTEXTO-OPERACAO.md); autorizações desta sessão não "
        "passam para a outra; "
        "4) pare o loop nesta sessão, para os dois não se sobreporem. "
        "Se create_session não existir ou for recusada, informe o usuário e entregue o pedido "
        "pronto, sem contornar. Este aviso não substitui outros hooks nem concede autorização."
    )


def decide(payload: dict) -> dict | None:
    event = payload.get("hook_event_name")
    session = payload.get("session_id")
    if event not in {"PostToolUse", "Stop"} or payload.get("agent_id"):
        return None
    if not isinstance(session, str) or not re.fullmatch(
        r"[A-Za-z0-9][A-Za-z0-9_-]{0,127}", session
    ):
        return None
    if event == "Stop" and payload.get("stop_hook_active"):
        return None
    share = used_tokens(Path(payload["transcript_path"])) / window()
    if share < THRESHOLD or not first_time(session, event):
        return None
    if event == "Stop":
        return {"decision": "block", "reason": message(share)}
    return {"hookSpecificOutput": {"hookEventName": event, "additionalContext": message(share)}}


def main() -> int:
    try:
        result = decide(json.loads(sys.stdin.read()))
        if result is not None:
            print(json.dumps(result, ensure_ascii=False))
    except Exception:  # Advisory hook: an internal failure must never block the client.
        pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
