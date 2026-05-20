"""Sanity check: does our Anthropic API key actually work?

Run this BEFORE building the full inbox agent. If this script prints
Claude's reply, your API setup is ready. If it errors, fix the API
setup first — don't waste time debugging a complex agent on top of a
broken connection.

Usage
-----
Set your Anthropic key in your environment first:

    # Windows PowerShell
    $env:ANTHROPIC_API_KEY = "sk-ant-..."

    # macOS / Linux
    export ANTHROPIC_API_KEY="sk-ant-..."

Then run:

    python ping_anthropic.py
"""

from __future__ import annotations

import os
import sys

try:
    from anthropic import Anthropic
except ImportError:
    sys.exit("Please run: pip install anthropic")


def main() -> None:
    if not os.environ.get("ANTHROPIC_API_KEY"):
        sys.exit(
            "ANTHROPIC_API_KEY is not set in your environment. "
            "Get a key at https://console.anthropic.com/settings/keys"
        )

    client = Anthropic()  # picks up ANTHROPIC_API_KEY automatically

    print("Pinging Claude Haiku ...")
    response = client.messages.create(
        model="claude-haiku-4-5-20251001",
        max_tokens=80,
        messages=[
            {
                "role": "user",
                "content": (
                    "Reply with exactly one short sentence confirming "
                    "you are Claude. No preamble."
                ),
            }
        ],
    )

    # Anthropic API returns a list of content blocks. We only sent one
    # text-only message, so we expect exactly one text block back.
    reply = response.content[0].text
    print()
    print(f"Claude says: {reply}")
    print()
    print("API key works. You can proceed with the full agent (step C2).")


if __name__ == "__main__":
    main()
