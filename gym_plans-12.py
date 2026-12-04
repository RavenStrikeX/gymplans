# === Stage 12: Группировка ===
# Project: GymPlans
from collections import Counter


def group_exercises_by_muscle_group(exercises):
    grouped = {}
    for exercise in exercises:
        group = exercise["group"]
        grouped.setdefault(group, []).append(exercise)
    return grouped


def count_exercises_by_muscle_group(exercises):
    return Counter(exercise["group"] for exercise in exercises)


if __name__ == "__main__":
    sample = [
        {"name": "Приседания", "group": "Ноги", "weight": 80, "reps": 12},
        {"name": "Жим", "group": "Грудь", "weight": 60, "reps": 10},
        {"name": "Становая тяга", "group": "Спина", "weight": 120, "reps": 5},
        {"name": "Разгибания", "group": "Ноги", "weight": 40, "reps": 15},
        {"name": "Планка", "group": "Кор", "weight": 0, "reps": 60},
    ]

    grouped = group_exercises_by_muscle_group(sample)

    for group, items in grouped.items():
        print(f"Группа: {group}")
        for item in items:
            print(f"  - {item['name']} ({item['weight']} кг, {item['reps']} пов.)")
        print(f"Количество: {len(items)}")
        print()

    counts = count_exercises_by_muscle_group(sample)
    print("Итоги по группам:", dict(counts))
