# === Stage 16: Массовое обновление ===
# Project: SleepJournal
def select_and_preview_update(nights, night_id, condition, new_value):
    """Preview и применить массовое обновление ночей по условиению."""
    selected = [n for n in nights if condition(n)]
    if night_id is not None:
        selected = [n for n in selected if n["id"] == night_id]
    if not selected:
        return [], False

    preview = [
        {"id": n["id"], "old": n.get("quality", "N/A"), "new": new_value}
        for n in selected
    ]
    print("Предварительный просмотр изменений:")
    for row in preview:
        print(f"  {row['id']}: {row['old']} -> {row['new']}")

    if not _confirm_changes(len(preview)):
        return [], False

    for n in selected:
        n["quality"] = new_value
    return selected, True


def _confirm_changes(count):
    try:
        answer = input(
            f"\nПодтвердить обновление {count} записей? (y/n): "
        )
        return answer.strip().lower() in {"y", "yes"}
    except (EOFError, KeyboardInterrupt):
        print("\nОтмена.")
        return False


if __name__ == "__main__":
    nights = [
        {"id": 1, "date": "2024-01-01", "quality": 3},
        {"id": 2, "date": "2024-01-02", "quality": 5},
        {"id": 3, "date": "2024-01-03", "quality": 2},
        {"id": 4, "date": "2024-01-04", "quality": 4},
    ]

    condition = lambda n: n["quality"] <= 3
    selected, changed = select_and_preview_update(
        nights, condition=condition, new_value=5
    )
    print(f"\nОбновлено записей: {len(selected)}")
