"""Text preprocessing helpers for the spelling correction system."""

import re
from typing import List, Tuple

WORD_RE = re.compile(r"[A-Za-z']+")


def tokenize(text: str) -> List[str]:
    """Return normalized tokens from text."""
    return [m.group(0).lower() for m in WORD_RE.finditer(text)]


def tokenize_with_spans(text: str) -> List[Tuple[str, int, int]]:
    """Return normalized tokens with (start, end) character spans."""
    return [(m.group(0).lower(), m.start(), m.end()) for m in WORD_RE.finditer(text)]
