# === Stage 20: Смена статуса ===
# Project: GymPlans
from enum import Enum


class ExerciseStatus(Enum):
    NOT_PERFORMED = "not_performed"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"


class InvalidTransition(Exception):
    def __init__(self, message, from_status, to_status):
        super().__init__(message)
        self.from_status = from_status
        self.to_status = to_status


_TRANSITIONS = {
    ExerciseStatus.NOT_PERFORMED: (
        ExerciseStatus.IN_PROGRESS,
        ExerciseStatus.COMPLETED,
    ),
    ExerciseStatus.IN_PROGRESS: (
        ExerciseStatus.COMPLETED,
        ExerciseStatus.NOT_PERFORMED,
    ),
    ExerciseStatus.COMPLETED: (),
}


def change_status(current, target, reason=None):
    valid_targets = _TRANSITIONS.get(current, ())
    if target not in valid_targets:
        raise InvalidTransition(
            f"Недопустимый переход: {current.value} -> {target.value}",
            current,
            target,
        )
    return target, reason
