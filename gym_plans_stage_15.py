# === Stage 15: Поиск дубликатов ===
# Project: GymPlans
from collections import defaultdict


def normalize(name: str, muscle_group: str, weight: float, repetitions: int) -> tuple:
    """Нормализация значений полей упражнения для поиска дубликатов."""
    normalized_name = name.strip().lower()
    normalized_muscle_group = muscle_group.strip().lower()
    normalized_weight = float(weight)
    normalized_repetitions = int(repetitions)
    return (
        normalized_name,
        normalized_muscle_group,
        normalized_weight,
        normalized_repetitions,
    )


def find_duplicates(exercises: list) -> list:
    """Поиск дубликатов среди упражнений по нормализованным значениям полей."""
    normalized_exercises = [
        normalize(
            exercise["name"],
            exercise["muscle_group"],
            exercise["weight"],
            exercise["repetitions"],
        )
        for exercise in exercises
    ]
    duplicates = []
    seen = set()
    for normalized_exercise in normalized_exercises:
        if normalized_exercise in seen:
            duplicates.append(normalized_exercise)
        else:
            seen.add(normalized_exercise)
    return duplicates
