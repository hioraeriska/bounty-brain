#!/usr/bin/env python3
"""Bounty Brain: one giant context, no RAG.

Loads the entire sanitized bounty-hunting corpus (winner patterns, error
lessons, gap lessons, top-rank rules, and submission history), appends a new
bounty brief, and asks SubQ Savant for a winner-strategy brief in a single
call. Savant's 4M-token window holds the whole history at once, so nothing
is chunked, embedded, or retrieved piecemeal: the model can cross-reference
a pattern in the postmortem against a failure in the submission history in
the same forward pass.

Usage:
    # Direct API (set SUBQ_BEARER to your SubQ credential):
    SUBQ_BEARER=... python3 bounty_brain.py examples/sample-bounty.md \
        --out examples/sample-output.md

    # Or through a local helper that already holds the credential:
    python3 bounty_brain.py examples/sample-bounty.md \
        --helper /path/to/subq.py --out examples/sample-output.md
"""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import tempfile
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent
MODEL = "subq-savant-latest"
API_URL = "https://api.subq.ai/v1/chat/completions"

INSTRUCTIONS = """\
You are Bounty Brain. Below is the ENTIRE sanitized history of one bounty
hunter: winner-pattern postmortems, error lessons, gap lessons, top-rank
rules, and the full submission record. It is all in your context at once.
Do not ask for more data and do not invent results that are not in the
corpus. If the history shows no paid win yet, say so plainly and treat the
brief as a plan to break that streak, not as a victory lap.

For the NEW BOUNTY at the end, output a winner-strategy brief with exactly
these sections:

## Read of the bounty
What is actually being judged, who the paid ranks are, and where the
cutoff pressure sits.

## Winning angle
The single strongest angle, and why it fits the winner patterns in the
corpus better than the obvious entries.

## Patterns to use
Concrete patterns lifted from the corpus, each tied to the corpus section
it came from.

## Errors to avoid
Specific past mistakes from the lessons/history that this bounty tempts
you to repeat.

## Draft entry
One concrete draft entry that follows the angle, within the stated limits.

## Pre-submit checks
The short checklist to run before submitting, drawn from the lessons.
"""


def load_corpus(corpus_dir: Path) -> tuple[str, dict[str, int]]:
    parts: list[str] = []
    stats: dict[str, int] = {}
    for path in sorted(corpus_dir.iterdir()):
        if path.is_file() and path.suffix in {".md", ".json", ".txt"}:
            text = path.read_text(encoding="utf-8", errors="ignore")
            stats[path.name] = len(text)
            parts.append(f"\n\n===== CORPUS FILE: {path.name} =====\n\n{text}")
    if not parts:
        raise SystemExit(f"No corpus files found in {corpus_dir}")
    return "".join(parts), stats


def build_prompt(corpus: str, bounty_brief: str) -> str:
    return (
        INSTRUCTIONS
        + "\n\n===== BEGIN FULL HISTORY CORPUS =====\n"
        + corpus
        + "\n\n===== END FULL HISTORY CORPUS =====\n"
        + "\n\n===== NEW BOUNTY =====\n\n"
        + bounty_brief.strip()
        + "\n"
    )


def call_via_helper(helper: Path, prompt: str, max_tokens: int, effort: str) -> str:
    with tempfile.NamedTemporaryFile(
        "w", suffix=".txt", encoding="utf-8", delete=False
    ) as handle:
        handle.write(prompt)
        prompt_path = handle.name
    try:
        result = subprocess.run(
            [
                sys.executable,
                str(helper),
                "generate",
                "--model",
                MODEL,
                "--prompt-file",
                prompt_path,
                "--max-tokens",
                str(max_tokens),
                "--reasoning-effort",
                effort,
            ],
            capture_output=True,
            text=True,
            timeout=1800,
        )
    finally:
        os.unlink(prompt_path)
    if result.returncode != 0:
        raise SystemExit(f"Helper failed ({result.returncode}): {result.stderr[-2000:]}")
    return result.stdout.strip()


def call_direct(prompt: str, max_tokens: int, effort: str) -> str:
    credential = os.environ.get("SUBQ_BEARER")
    if not credential:
        raise SystemExit(
            "Set SUBQ_BEARER to your SubQ credential, or pass --helper."
        )
    body = json.dumps(
        {
            "model": MODEL,
            "messages": [{"role": "user", "content": prompt}],
            "max_tokens": max_tokens,
            "reasoning_effort": effort,
        }
    ).encode("utf-8")
    request = urllib.request.Request(
        API_URL,
        data=body,
        headers={
            "Authorization": f"Bearer {credential}",
            "Content-Type": "application/json",
        },
        method="POST",
    )
    with urllib.request.urlopen(request, timeout=1800) as response:
        payload = json.loads(response.read().decode("utf-8"))
    return payload["choices"][0]["message"]["content"].strip()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("bounty", type=Path, help="Markdown file with the new bounty brief")
    parser.add_argument("--corpus", type=Path, default=ROOT / "corpus")
    parser.add_argument("--helper", type=Path, default=None,
                        help="Optional local helper script that holds the credential")
    parser.add_argument("--out", type=Path, default=None, help="Also save the brief here")
    parser.add_argument("--max-tokens", type=int, default=6000)
    parser.add_argument("--reasoning-effort", choices=["low", "high", "max"], default="high")
    args = parser.parse_args()

    corpus, stats = load_corpus(args.corpus)
    brief = args.bounty.read_text(encoding="utf-8")
    prompt = build_prompt(corpus, brief)
    est_tokens = len(prompt) // 4
    print(
        f"Corpus: {sum(stats.values()):,} chars in {len(stats)} files; "
        f"full prompt {len(prompt):,} chars (~{est_tokens:,} tokens est.) "
        f"in ONE Savant context (4M window). No RAG, no chunking.",
        file=sys.stderr,
    )
    for name, size in stats.items():
        print(f"  {name}: {size:,} chars", file=sys.stderr)

    if args.helper:
        output = call_via_helper(args.helper, prompt, args.max_tokens, args.reasoning_effort)
    else:
        output = call_direct(prompt, args.max_tokens, args.reasoning_effort)

    print(output)
    if args.out:
        args.out.write_text(output + "\n", encoding="utf-8")
        print(f"\nSaved to {args.out}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
