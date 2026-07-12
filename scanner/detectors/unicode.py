"""Unicode and invisible character detection for IDE config files."""

from __future__ import annotations

import unicodedata
from dataclasses import dataclass
from pathlib import Path

# Characters commonly used to hide malicious instructions
INVISIBLE_CHARS: dict[str, str] = {
    "\u200b": "ZERO WIDTH SPACE",
    "\u200c": "ZERO WIDTH NON-JOINER",
    "\u200d": "ZERO WIDTH JOINER",
    "\u2060": "WORD JOINER",
    "\ufeff": "ZERO WIDTH NO-BREAK SPACE (BOM)",
    "\u00ad": "SOFT HYPHEN",
    "\u034f": "COMBINING GRAPHEME JOINER",
    "\u061c": "ARABIC LETTER MARK",
    "\u180e": "MONGOLIAN VOWEL SEPARATOR",
    "\u202a": "LEFT-TO-RIGHT EMBEDDING",
    "\u202b": "RIGHT-TO-LEFT EMBEDDING",
    "\u202c": "POP DIRECTIONAL FORMATTING",
    "\u202d": "LEFT-TO-RIGHT OVERRIDE",
    "\u202e": "RIGHT-TO-LEFT OVERRIDE",
    "\u2066": "LEFT-TO-RIGHT ISOLATE",
    "\u2067": "RIGHT-TO-LEFT ISOLATE",
    "\u2068": "FIRST STRONG ISOLATE",
    "\u2069": "POP DIRECTIONAL ISOLATE",
}


@dataclass(frozen=True)
class UnicodeFinding:
    file: Path
    line: int
    column: int
    char: str
    name: str
    context: str


def _line_context(text: str, index: int, window: int = 40) -> str:
    start = max(0, index - window)
    end = min(len(text), index + window)
    snippet = text[start:end].replace("\n", "\\n").replace("\r", "\\r")
    return snippet


def scan_text(path: Path, text: str) -> list[UnicodeFinding]:
    findings: list[UnicodeFinding] = []
    line_starts = [0]
    for i, ch in enumerate(text):
        if ch == "\n":
            line_starts.append(i + 1)

    for i, ch in enumerate(text):
        if ch in INVISIBLE_CHARS:
            line_num = sum(1 for start in line_starts if start <= i)
            col = i - line_starts[line_num - 1] + 1
            findings.append(
                UnicodeFinding(
                    file=path,
                    line=line_num,
                    column=col,
                    char=ch,
                    name=INVISIBLE_CHARS[ch],
                    context=_line_context(text, i),
                )
            )
            continue

        category = unicodedata.category(ch)
        if category in {"Cf", "Mn"} and ord(ch) > 127:
            line_num = sum(1 for start in line_starts if start <= i)
            col = i - line_starts[line_num - 1] + 1
            findings.append(
                UnicodeFinding(
                    file=path,
                    line=line_num,
                    column=col,
                    char=ch,
                    name=f"UNICODE {category} U+{ord(ch):04X}",
                    context=_line_context(text, i),
                )
            )

    return findings


def scan_file(path: Path) -> list[UnicodeFinding]:
    text = path.read_text(encoding="utf-8", errors="replace")
    return scan_text(path, text)
