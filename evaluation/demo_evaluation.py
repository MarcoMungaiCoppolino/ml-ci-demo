"""Writes the summary a real prompt evaluation would write, with invented scores.

This repository is a demonstration: no Foundry evaluation runs. The scores below are made up so
the pull request shows what the comment and a failing check look like.
"""
import os
import sys
from pathlib import Path

THRESHOLDS = {"groundedness": 0.90, "relevance": 0.90}
rates = {"groundedness": 0.78, "relevance": 0.94}  # invented
ok = all(rates[n] >= t for n, t in THRESHOLDS.items())

run_url = f"{os.environ['GITHUB_SERVER_URL']}/{os.environ['GITHUB_REPOSITORY']}/actions/runs/{os.environ['GITHUB_RUN_ID']}"
lines = [f"| {n} | {rates[n]:.0%} | {THRESHOLDS[n]:.0%} |" for n in THRESHOLDS]
Path("summary.md").write_text(
    "\n".join([f"### Prompt evaluation: {'passed' if ok else 'FAILED'}",
               "| Evaluator | Pass rate | Required |", "| --- | --- | --- |", *lines,
               f"\n[Full report]({run_url})"]),
    encoding="utf-8",
)
sys.exit(0 if ok else 1)
