# === Stage 22: Общая сводка ===
# Project: GymPlans
from collections import Counter


def summarize_exercises(exercises):
    if not exercises:
        return {
            "count": 0,
            "by_group": {},
            "latest": [],
        }

    by_group = Counter()
    for exercise in exercises:
        group = exercise.get("group")
        by_group[group] = by_group.get(group, 0) + 1

    latest = sorted(
        exercises,
        key=lambda x: x.get("updated_at", ""),
        reverse=True,
    )

    return {
        "count": len(exercises),
        "by_group": dict(by_group),
        "latest": latest,
    }


def format_summary(summary):
    lines = []
    lines.append(f"Всего упражнений: {summary['count']}")

    if not summary["by_group"]:
        lines.append("Группы мышц: (нет данных)")
    else:
        lines.append("Распределение по группам мышц:")
        for group, count in sorted(
            summary["by_group"].items(),
            key=lambda kv: kv[1],
            reverse=True,
        ):
            lines.append(f"  {group}: {count}")

    if not summary["latest"]:
        lines.append("Свежие записи: (нет данных)")
    else:
        lines.append("Самые свежие записи:")
        for exercise in summary["latest"]:
            lines.append(
                f"  {exercise.get('name')} "
                f"({exercise.get('group')}) "
                f"- {exercise.get('weight')} кг x "
                f"{exercise.get('reps')} повт"
            )

    return "\n".join(lines)


if __name__ == "__main__":
    sample = [
        {
            "name": "Приседания",
            "group": "Ноги",
            "weight": 80,
            "reps": 10,
            "updated_at": "2024-01-15",
        },
        {
            "name": "Жим лёжа",
            "group": "Грудь",
            "weight": 60,
            "reps": 8,
            "updated_at": "2024-01-14",
        },
        {
            "name": "Становая тяга",
            "group": "Спина",
            "weight": 120,
            "reps": 5,
            "updated_at": "2024-01-16",
        },
        {
            "name": "Приседания",
            "group": "Ноги",
            "weight": 85,
            "reps": 12,
            "updated_at": "2024-01-17",
        },
    ]

    print(format_summary(summarize_exercises(sample)))
