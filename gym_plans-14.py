# === Stage 14: Быстрые фильтры ===
# Project: GymPlans
import datetime

from datetime import timedelta


def _parse_date(value):
    if isinstance(value, datetime.datetime):
        return value.date()
    if isinstance(value, str):
        try:
            return datetime.datetime.fromisoformat(value.strip()).date()
        except ValueError:
            return None
    return None


def get_exercises_today(exercises):
    today = datetime.date.today()
    return [
        exercise for exercise in exercises
        if _parse_date(exercise.get("date")) == today
    ]


def get_exercises_this_week(exercises):
    today = datetime.date.today()
    start_of_week = today - timedelta(days=today.weekday())
    end_of_week = start_of_week + timedelta(days=6)
    return [
        exercise for exercise in exercises
        if start_of_week <= _parse_date(exercise.get("date")) <= end_of_week
    ]


def get_overdue_exercises(exercises):
    now = datetime.datetime.now()
    return [
        exercise for exercise in exercises
        if _parse_date(exercise.get("date")) is not None
        and _parse_date(exercise.get("date")) < now.date()
    ]


def get_exercises_by_filter(exercises, filter_name):
    if filter_name == "today":
        return get_exercises_today(exercises)
    if filter_name == "this_week":
        return get_exercises_this_week(exercises)
    if filter_name == "overdue":
        return get_overdue_exercises(exercises)
    return []
