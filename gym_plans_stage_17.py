# === Stage 17: Массовое обновление ===
# Project: GymPlans
from typing import Callable, Iterable, Optional


def preview_changes(
    entities: Iterable[dict],
    predicate: Callable[[dict], bool],
    mutator: Callable[[dict], None],
    *,
    label: str = "запись",
) -> list[dict]:
    """Построить список изменений до применения мутатора.

    Предварительно отбираются сущности по предикату, для каждой из них
    вычисляется ожидаемое новое состояние, затем мутатор применяется к
    исходным сущностям. Возвращается список различий между исходным и
    изменённым состоянием.
    """
    selected = [item for item in entities if predicate(item)]
    before = {id(item): dict(item) for item in selected}
    for item in selected:
        mutator(item)
    after = {id(item): dict(item) for item in selected}
    return [
        {
            label: _diff(before[id(item)], after[id(item)]),
            "id": id(item),
        }
        for item in selected
    ]


def _diff(before: dict, after: dict) -> dict:
    """Сравнить два состояния полей и вернуть только изменённые."""
    changed: dict[str, tuple[Optional[str], Optional[str]]] = {}
    for key in before:
        old_value = before[key]
        new_value = after.get(key, old_value)
        if old_value != new_value:
            changed[key] = (old_value, new_value)
    return {key: (old, new) for key, (old, new) in changed.items()}
