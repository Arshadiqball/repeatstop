"""collapsewatch — stop when outputs start repeating themselves."""
from __future__ import annotations

from collections import Counter


def halt(samples: list[str], system_prompt: str) -> bool:
    if not samples:
        raise ValueError("samples required")
    prompt = system_prompt.strip()
    for sample in samples:
        text = sample.strip()
        if prompt and text == prompt:
            return True
        words = text.split()
        if len(words) < 4:
            continue
        grams = [" ".join(words[index:index + 4]) for index in range(len(words) - 3)]
        if Counter(grams).most_common(1)[0][1] >= 3:
            return True
    return False
