import json
import random
import sys
import textwrap
import unicodedata
from datetime import datetime
from html import escape
from pathlib import Path
from zoneinfo import ZoneInfo

QUOTES = [
    "Forecasting is easy. Knowing when to stop is the whole problem.",
    "An agent without uncertainty is just a confident hallucinator.",
    "Time series are 80% assumptions and 20% numerics.",
    "If your critic never vetoes, you don't have a critic.",
    "Belief is what you carry between two pieces of evidence.",
    "Every protocol is a contract against future you.",
    "A Pareto frontier is honest if it has zero points on it.",
    "Drift is the model's autobiography.",
    "Reviewers don't kill papers — unclear papers kill themselves.",
    "The harness is the product. The model is replaceable.",
    "Stop discipline is the only metric that compounds.",
    "An evidence theory that can't be falsified is a vibe.",
    "Make the next agent's job easier. They will be you, tired.",
    "Confidence without calibration is just noise with branding.",
]


def render(lines):
    rows = []
    for i, line in enumerate(lines):
        rows.append(f'<text x="12" y="{25 + 25*i}">{escape(line)}</text>')
    height = 25 * len(rows) + 14
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="{height}" viewBox="0 0 900 {height}">
<style>text {{font: 16px monospace; fill: #24292f}}
@media (prefers-color-scheme: dark) {{text {{fill: #e6edf3}}}}</style>
{"".join(rows)}
</svg>
'''


def shorten(title):
    width = 0
    for index, char in enumerate(title):
        width += 2 if unicodedata.east_asian_width(char) in ("W", "F") else 1
        if width > 62:
            return title[:index].rstrip() + "..."
    return title


def subjects(commits):
    if not isinstance(commits, list) or not commits:
        raise ValueError("Expected a non-empty list of commits")
    for item in commits[:8]:
        commit = item["commit"]
        title = " ".join(commit["message"].splitlines()[:1]).strip() or "(empty message)"
        prefix = f'{commit["author"]["date"][:10]}  {item["sha"][:7]}  '
        yield prefix + shorten(title)


if __name__ == "__main__":
    target = Path(sys.argv[1])
    if target.name == "quote.svg":
        today = datetime.now(ZoneInfo("Asia/Shanghai")).date()
        quote = random.Random(today.toordinal()).choice(QUOTES)
        lines = textwrap.wrap(quote, 84)
    elif target.name == "aion.svg":
        lines = list(subjects(json.load(sys.stdin)))
    else:
        raise ValueError(target)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(render(lines), encoding="utf-8")
