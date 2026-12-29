# === Stage 21: История изменений ===
# Project: GymPlans
from datetime import datetime


class ExerciseHistoryEntry:
    def __init__(self, changed_at, change_description):
        self.changed_at = datetime.fromisoformat(changed_at)
        self.change_description = change_description


class Exercise:
    def __init__(self, name, muscle_group, weight=0.0, repetitions=0):
        self.name = name
        self.muscle_group = muscle_group
        self.weight = weight
        self.repetitions = repetitions
        self.history = []

    def change(self, description):
        self.history.append(
            ExerciseHistoryEntry(datetime.now().isoformat(), description)
        )

    def get_history(self):
        return self.history

    def __repr__(self):
        return (
            "Exercise(name={!r}, muscle_group={!r}, weight={}, "
            "repetitions={}, history_count={})".format(
                self.name,
                self.muscle_group,
                self.weight,
                self.repetitions,
                len(self.history),
            )
        )


def build_sample():
    exercise = Exercise("Приседания", "Ноги", 60.0, 10)
    exercise.change("Создан новый объект упражнения")
    exercise.change("Увеличен вес до 70 кг")
    exercise.change("Увеличено число повторений до 12")
    return exercise


if __name__ == "__main__":
    demo = build_sample()
    print(demo)
    for entry in demo.get_history():
        print(
            "  {} — {}".format(entry.changed_at, entry.change_description)
        )
