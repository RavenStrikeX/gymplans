# === Stage 10: Поиск по нескольким словам ===
# Project: GymPlans
def search_exercise(query, exercises):
    """
    Поиск упражнения по нескольким словам с поддержкой исключений.

    Префикс "-" перед словом означает исключение этого слова из поиска.
    Словарь слов: обязательные (нормализованные) и исключаемые.
    """
    required = []
    excluded = []

    for token in query.split():
        if token.startswith("-"):
            excluded.append(token[1:].lower())
        else:
            required.append(token.lower())

    def matches(name, target):
        return target in name.lower().split()

    for exercise in exercises:
        name = exercise.get("name", "")
        words = set(name.lower().split())
        if any(matches(name, word) for word in required):
            if not any(matches(name, word) for word in excluded):
                return exercise

    return None


def search_exercise_all(query, exercises):
    """
    Поиск всех упражнений по нескольким словам с поддержкой исключений.
    """
    required = []
    excluded = []

    for token in query.split():
        if token.startswith("-"):
            excluded.append(token[1:].lower())
        else:
            required.append(token.lower())

    def matches(name, target):
        return target in name.lower().split()

    result = []
    for exercise in exercises:
        name = exercise.get("name", "")
        words = set(name.lower().split())
        if any(matches(name, word) for word in required):
            if not any(matches(name, word) for word in excluded):
                result.append(exercise)

    return result


def main():
    exercises = [
        {"name": "Жим штанги лежа", "group": "Грудь"},
        {"name": "Жим гантелей сидя", "group": "Плечи"},
        {"name": "Становая тяга", "group": "Спина"},
        {"name": "Подтягивания", "group": "Спина"},
    ]

    print(search_exercise("жим лежа", exercises))
    print(search_exercise("жим", exercises))
    print(search_exercise("жим -гантелей", exercises))
    print(search_exercise_all("тяга", exercises))
    print(search_exercise_all("жим -гантелей", exercises))


if __name__ == "__main__":
    main()
