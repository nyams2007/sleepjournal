# === Stage 23: Месячный отчёт ===
# Project: SleepJournal
from datetime import datetime, timedelta

MONTH_NAMES = [
    "января", "февраля", "марта", "апреля", "мая", "июня",
    "июля", "августа", "сентября", "октября", "ноября", "декабря",
]


def _month_key(night):
    date = night["date"]
    if isinstance(date, str):
        date = datetime.fromisoformat(date)
    return (date.year, date.month)


def _month_name(month):
    return MONTH_NAMES[month - 1]


def _summarize(nights):
    if not nights:
        return None
    nights_sorted = sorted(nights, key=lambda n: _month_key(n))
    total_nights = len(nights_sorted)
    total_hours = sum(nights_sorted[i].get("duration_hours", 0) for i in range(total_nights))
    total_wakeups = sum(nights_sorted[i].get("wakeups", 0) for i in range(total_nights))
    if total_nights:
        avg_hours = total_hours / total_nights
        avg_wakeups = total_wakeups / total_nights
        avg_quality = sum(nights_sorted[i].get("quality", 0) for i in range(total_nights)) / total_nights
    else:
        avg_hours = avg_wakeups = avg_quality = 0
    month_label = f"{_month_name(nights_sorted[0]['month'])} {nights_sorted[0]['year']}"
    return {
        "month": month_label,
        "nights": total_nights,
        "total_hours": round(total_hours, 1),
        "avg_hours": round(avg_hours, 1),
        "avg_wakeups": round(avg_wakeups, 1),
        "avg_quality": round(avg_quality, 1),
    }


def _difference(current, previous):
    if previous is None:
        return None
    diff_hours = current["avg_hours"] - previous["avg_hours"]
    diff_wakeups = current["avg_wakeups"] - previous["avg_wakeups"]
    diff_quality = current["avg_quality"] - previous["avg_quality"]
    return {
        "hours": round(diff_hours, 1),
        "wakeups": round(diff_wakeups, 1),
        "quality": round(diff_quality, 1),
    }


def monthly_report(nights, previous_nights=None):
    current = _summarize(nights)
    previous = _summarize(previous_nights)
    if current is None:
        return None
    result = dict(current)
    result["previous"] = previous["month"] if previous else None
    result["difference"] = _difference(current, previous)
    return result
