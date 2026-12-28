# === Stage 21: Общая сводка ===
# Project: SleepJournal
def summarize_nights(nights):
    if not nights:
        return {
            "count": 0,
            "duration_distribution": {},
            "latest_entries": [],
        }

    durations = [n["duration"] for n in nights]
    distribution = {}
    for d in durations:
        distribution[d] = distribution.get(d, 0) + 1

    latest = sorted(nights, key=lambda n: n["date"], reverse=True)[:3]

    return {
        "count": len(nights),
        "duration_distribution": distribution,
        "latest_entries": latest,
    }


if __name__ == "__main__":
    sample_nights = [
        {"date": "2024-01-05", "duration": 7.5, "quality": 4, "wakeups": 1},
        {"date": "2024-01-06", "duration": 6.0, "quality": 3, "wakeups": 2},
        {"date": "2024-01-07", "duration": 8.0, "quality": 5, "wakeups": 0},
    ]
    print(summarize_nights(sample_nights))
