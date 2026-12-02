# === Stage 11: Теги ===
# Project: GymPlans
from collections import defaultdict


class ExerciseTags:
    def __init__(self, name):
        self.name = name
        self.tags = set()

    def add_tag(self, tag):
        self.tags.add(tag)

    def remove_tag(self, tag):
        self.tags.discard(tag)

    def has_tag(self, tag):
        return tag in self.tags

    def tags(self):
        return self.tags


EXERCISE_TAGS = {}


def get_or_create_exercise_tags(name):
    if name not in EXERCISE_TAGS:
        EXERCISE_TAGS[name] = ExerciseTags(name)
    return EXERCISE_TAGS[name]


def add_tag_to_exercise(exercise_name, tag):
    exercise = get_or_create_exercise_tags(exercise_name)
    exercise.add_tag(tag)


def remove_tag_from_exercise(exercise_name, tag):
    exercise = get_or_create_exercise_tags(exercise_name)
    exercise.remove_tag(tag)


def search_exercises_by_tag(tag):
    return [name for name, exercise in EXERCISE_TAGS.items() if exercise.has_tag(tag)]


def get_exercise_tags(exercise_name):
    exercise = get_or_create_exercise_tags(exercise_name)
    return exercise.tags()
