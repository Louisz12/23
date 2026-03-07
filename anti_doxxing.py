"""Simple anti-doxxing utility for redacting common personal identifiers.

Usage:
    python anti_doxxing.py "My email is me@example.com and phone is +1 415-555-2671"
"""

from __future__ import annotations

import argparse
import re
from dataclasses import dataclass


@dataclass(frozen=True)
class RedactionRule:
    name: str
    pattern: re.Pattern[str]
    replacement: str


RULES: tuple[RedactionRule, ...] = (
    RedactionRule(
        name="email",
        pattern=re.compile(r"(?i)\b[a-z0-9._%+-]+@[a-z0-9.-]+\.[a-z]{2,}\b"),
        replacement="[REDACTED_EMAIL]",
    ),
    RedactionRule(
        name="phone",
        # Matches common international/local phone patterns.
        pattern=re.compile(r"(?<!\w)(?:\+?\d{1,3}[\s.-])?(?:\(?\d{2,4}\)?[\s.-])\d{3,4}[\s.-]\d{3,4}(?!\w)"),
        replacement="[REDACTED_PHONE]",
    ),
    RedactionRule(
        name="ipv4",
        pattern=re.compile(r"\b(?:(?:25[0-5]|2[0-4]\d|1?\d?\d)\.){3}(?:25[0-5]|2[0-4]\d|1?\d?\d)\b"),
        replacement="[REDACTED_IP]",
    ),
    RedactionRule(
        name="credit_card",
        # 13-19 digits with optional spaces/dashes.
        pattern=re.compile(r"\b(?:\d[ -]*?){13,19}\b"),
        replacement="[REDACTED_CARD]",
    ),
    RedactionRule(
        name="national_id_like",
        # Generic 9-14 digit IDs (tune this for your locale).
        pattern=re.compile(r"\b\d{9,14}\b"),
        replacement="[REDACTED_ID]",
    ),
)


def redact_text(text: str) -> str:
    """Return text with likely doxxing-sensitive fields redacted."""
    redacted = text
    for rule in RULES:
        redacted = rule.pattern.sub(rule.replacement, redacted)
    return redacted


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Redact common PII from text")
    parser.add_argument("text", nargs="?", help="Input text to redact")
    parser.add_argument(
        "--file",
        dest="file_path",
        help="Read input from file (UTF-8)",
    )
    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()

    if args.file_path and args.text:
        parser.error("Provide either positional text OR --file, not both.")

    if args.file_path:
        with open(args.file_path, "r", encoding="utf-8") as f:
            source = f.read()
    elif args.text:
        source = args.text
    else:
        parser.error("You must provide text or --file.")

    print(redact_text(source))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
