# === Stage 19: Статусы записей ===
# Project: GymPlans
from enum import Enum


class ExerciseStatus(Enum):
    PLANNED = "planned"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    CANCELLED = "cancelled"


TRANSITIONS = {
    ExerciseStatus.PLANNED: (ExerciseStatus.IN_PROGRESS, ExerciseStatus.CANCELLED),
    ExerciseStatus.IN_PROGRESS: (ExerciseStatus.COMPLETED, ExerciseStatus.CANCELLED),
    ExerciseStatus.COMPLETED: (),
    ExerciseStatus.CANCELLED: (),
}


def can_transition(from_status, to_status):
    return to_status in TRANSITIONS.get(from_status, ())


def transition(status, to_status):
    if not can_transition(status, to_status):
        raise ValueError(
            f"Недопустимый переход из {status.name} в {to_status.name}"
        )
    return to_status
