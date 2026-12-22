# === Stage 18: Избранное ===
# Project: GymPlans
"""Модуль избранного для упражнений GymPlans."""


class Exercise:
    """Упражнение с флагом избранного."""

    def __init__(self, name, muscle_group, weight, repetitions):
        self.name = name
        self.muscle_group = muscle_group
        self.weight = weight
        self.repetitions = repetitions
        self.is_favorite = False

    def __repr__(self):
        return f"Exercise(name={self.name!r}, is_favorite={self.is_favorite})"


class FavoriteBookmarks:
    """Список избранных упражнений с методами пометки и снятия пометки."""

    def __init__(self):
        self._favorites = []

    def add_favorite(self, exercise):
        """Поставить пометку избранному упражнению."""
        self._favorites.append(exercise)

    def remove_favorite(self, exercise):
        """Снять пометку у упражнения, если оно избранный."""
        if exercise in self._favorites:
            self._favorites.remove(exercise)

    def is_favorite(self, exercise):
        """Проверить, отмечено ли упражнение как избранное."""
        return exercise in self._favorites

    def toggle_favorite(self, exercise):
        """Переключить пометку избранного для упражнения."""
        if self.is_favorite(exercise):
            self.remove_favorite(exercise)
        else:
            self.add_favorite(exercise)

    def get_favorites(self):
        """Вернуть список избранных упражнений."""
        return list(self._favorites)

    def __len__(self):
        return len(self._favorites)

    def __contains__(self, exercise):
        return self.is_favorite(exercise)
