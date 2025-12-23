"""A small, self-contained Python example.

The script demonstrates a few standard-library utilities:
* dataclasses for structured data
* statistics for quick summaries
* datetime for human-friendly formatting

Run it directly with `python main.py` after installing requirements.
"""

from __future__ import annotations

import dataclasses
import datetime as dt
import statistics
from typing import Iterable, List


@dataclasses.dataclass(frozen=True)
class DailyMetric:
    """Represents a single day's metric (e.g., commits, tasks, or events)."""

    date: dt.date
    count: int


def summarize(metrics: Iterable[DailyMetric]) -> str:
    """Build a human-readable summary from a collection of DailyMetric entries."""

    metrics = list(metrics)
    if not metrics:
        return "No data available."

    total = sum(m.count for m in metrics)
    average = statistics.mean(m.count for m in metrics)
    peak = max(metrics, key=lambda m: m.count)

    lines: List[str] = [
        "📈 Demo: Weekly activity summary",
        f"• Records: {len(metrics)} days",
        f"• Total count: {total}",
        f"• Average per day: {average:.2f}",
        f"• Peak day: {peak.date.isoformat()} ({peak.count})",
        "",
        "Daily breakdown:",
    ]

    for metric in metrics:
        weekday = metric.date.strftime("%a")
        lines.append(f"  - {metric.date.isoformat()} ({weekday}): {metric.count}")

    return "\n".join(lines)


def load_sample_data() -> List[DailyMetric]:
    """Create deterministic sample data for the demo."""

    start = dt.date.today().replace(day=1)
    return [
        DailyMetric(date=start + dt.timedelta(days=offset), count=count)
        for offset, count in enumerate([2, 5, 3, 7, 4, 6, 5])
    ]


def main() -> None:
    metrics = load_sample_data()
    report = summarize(metrics)
    print(report)


if __name__ == "__main__":
    main()
