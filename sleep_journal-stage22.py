# === Stage 22: Недельный отчёт ===
# Project: SleepJournal
def weekly_report(nights, factors):
    """Формирует текстовый недельный отчёт по ночам и факторам."""
    lines = []
    lines.append("Недельный отчёт сна")
    lines.append("=" * 40)
    lines.append("")

    if not nights:
        lines.append("Нет данных за неделю.")
        return "\n".join(lines)

    days = ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"]
    current_day = None

    for night in nights:
        date = night["date"].split("-")
        day_index = int(date[2])
        if day_index == 1:
            current_day = days[date[1] - 1]
        if current_day != days[date[1] - 1]:
            lines.append(f"{current_day}:")
            current_day = days[date[1] - 1]
        lines.append(
            f"  {night['date']} | {night['duration']} ч | "
            f"качество: {night['quality']} | "
            f"пробуждений: {night['wakes']}"
        )
    lines.append("")

    durations = [n["duration"] for n in nights]
    avg_duration = sum(durations) / len(durations)
    qualities = [n["quality"] for n in nights]
    avg_quality = sum(1 for q in qualities if q == "хорошо") / len(qualities) * 100

    lines.append("Итоги недели:")
    lines.append(f"  ночей: {len(nights)}")
    lines.append(f"  средняя длительность: {avg_duration:.1f} ч")
    lines.append(f"  доля хорошего сна: {avg_quality:.0f}%")
    lines.append("")

    factor_lines = analyze_factors(factors, nights)
    if factor_lines:
        lines.append("Влияние факторов:")
        lines.extend(factor_lines)

    return "\n".join(lines)


def analyze_factors(factors, nights):
    """Оценивает влияние факторов на качество сна по неделям."""
    lines = []
    if not factors:
        return lines

    factor_names = [f["name"] for f in factors]
    for name in factor_names:
        present_days = set(
            n["date"] for n in nights if any(
                f["name"] == name and f["value"] == n.get("factor", {}).get("value")
                for f in factors
            )
        )
        good_days = present_days & {
            n["date"] for n in nights if n["quality"] == "хорошо"
        }
        total = len(present_days)
        good = len(good_days)
        pct = (good / total * 100) if total else 0
        lines.append(f"  {name}: {good}/{total} ({pct:.0f}%)")
    return lines
