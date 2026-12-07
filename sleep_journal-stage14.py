# === Stage 14: Поиск дубликатов ===
# Project: SleepJournal
def normalize_date(value):
    if isinstance(value, datetime.date) and not isinstance(value, datetime.datetime):
        return value
    if isinstance(value, str):
        text = value.strip()
        for fmt in ("%Y-%m-%d", "%d.%m.%Y", "%d/%m/%Y", "%Y/%m/%d"):
            try:
                return datetime.datetime.strptime(text, fmt).date()
            except ValueError:
                continue
    return value


def normalize_duration(value):
    if isinstance(value, (int, float)):
        return value
    if isinstance(value, str):
        text = value.strip().lower()
        multipliers = {
            "ч": 60.0,
            "ч.": 60.0,
            "час": 60.0,
            "часов": 60.0,
            "мин": 1.0,
            "мин.": 1.0,
            "минут": 1.0,
            "минуты": 1.0,
        }
        for suffix, factor in multipliers.items():
            if text.endswith(suffix):
                try:
                    return float(text[:-len(suffix)].strip()) * factor
                except ValueError:
                    return None
        try:
            return float(text)
        except ValueError:
            return None
    return value


def normalize_quality(value):
    mapping = {
        "отличный": 5,
        "хороший": 4,
        "нормальный": 3,
        "средний": 3,
        "плохой": 2,
        "ужасный": 1,
        "бедный": 1,
    }
    if isinstance(value, (int, float)):
        return int(value)
    if isinstance(value, str):
        return mapping.get(value.strip().lower())
    return None


def normalize_wakeups(value):
    if isinstance(value, (int, float)):
        return int(value)
    if isinstance(value, str):
        try:
            return int(float(value.strip()))
        except ValueError:
            return None
    return None


def normalize_record(record):
    return (
        normalize_date(record.get("date")),
        normalize_duration(record.get("duration")),
        normalize_quality(record.get("quality")),
        normalize_wakeups(record.get("wakeups")),
    )


def find_duplicate_nights(nights):
    seen = {}
    duplicates = []
    for record in nights:
        key = normalize_record(record)
        if key is None:
            continue
        if key in seen:
            if seen[key] not in duplicates:
                duplicates.append(seen[key])
        else:
            seen[key] = record
    return duplicates
