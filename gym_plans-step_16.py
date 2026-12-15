# === Stage 16: Слияние записей ===
# Project: GymPlans
def merge_records(rec1, rec2, strategy):
    """Объединяет две записи упражнения, выбирая победителя для каждого поля."""
    strategy = strategy.lower()
    fields = ["название", "группа мышц", "вес", "повторения"]
    result = {}
    for field in fields:
        if field not in rec1:
            result[field] = rec2[field]
        elif field not in rec2:
            result[field] = rec1[field]
        elif rec1[field] == rec2[field]:
            result[field] = rec1[field]
        elif strategy == "first":
            result[field] = rec1[field]
        elif strategy == "last":
            result[field] = rec2[field]
        elif strategy == "max":
            result[field] = max(rec1[field], rec2[field])
        elif strategy == "min":
            result[field] = min(rec1[field], rec2[field])
        elif strategy == "sum":
            result[field] = rec1[field] + rec2[field]
        else:
            raise ValueError("Неизвестная стратегия объединения: " + strategy)
    return result


def merge_exercise(ex1, ex2, strategy="first"):
    """Объединяет две записи упражнения с выбором победителя для каждого поля."""
    merged = merge_records(ex1, ex2, strategy)
    return {
        "название": merged["название"],
        "группа мышц": merged["группа мышц"],
        "вес": merged["вес"],
        "повторения": merged["повторения"],
    }


def merge_with_progress(ex1, ex2, strategy="max"):
    """Объединяет упражнение с прогрессом и тренировочный план."""
    merged = merge_records(ex1, ex2, strategy)
    return {
        "название": merged["название"],
        "группа мышц": merged["группа мышц"],
        "вес": merged["вес"],
        "повторения": merged["повторения"],
        "прогресс": merged.get("прогресс", []),
        "план": merged.get("план", []),
    }
