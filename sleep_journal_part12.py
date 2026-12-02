# === Stage 12: Группировка ===
# Project: SleepJournal
from collections import Counter


def group_nights_by_duration(nights):
    durations = [night["duration"] for night in nights if night is not None]
    return Counter(durations)


def summarize_duration_groups(nights):
    groups = group_nights_by_duration(nights)
    summary = {}
    for duration, count in sorted(groups.items()):
        summary[duration] = count
    return summary


def format_weekly_report(nights):
    summary = summarize_duration_groups(nights)
    lines = ["Группировка ночей по длительности (часы):"]
    for duration, count in summary.items():
        lines.append(f"  {duration} ч: {count} ночей")
    return "\n".join(lines)


if __name__ == "__main__":
    sample_nights = [
        {"date": "2024-01-01", "duration": 7.5, "quality": 8, "wakes": 1},
        {"date": "2024-01-02", "duration": 6.0, "quality": 6, "wakes": 3},
        {"date": "2024-01-03", "duration": 7.5, "quality": 9, "wakes": 0},
        {"date": "2024-01-04", "duration": 8.0, "quality": 7, "wakes": 2},
        {"date": "2024-01-05", "duration": 6.0, "quality": 5, "wakes": 4},
    ]
    print(format_weekly_report(sample_nights))
