from django.conf import settings
from django.db import models

from a_goals.models import Goal
from a_habits.models import Habit


class JournalEntry(models.Model):
    MOOD_VERY_LOW = 1
    MOOD_LOW = 2
    MOOD_NEUTRAL = 3
    MOOD_GOOD = 4
    MOOD_GREAT = 5

    MOOD_CHOICES = [
        (MOOD_VERY_LOW, "Very low"),
        (MOOD_LOW, "Low"),
        (MOOD_NEUTRAL, "Neutral"),
        (MOOD_GOOD, "Good"),
        (MOOD_GREAT, "Great"),
    ]

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    date = models.DateField()
    mood = models.PositiveSmallIntegerField(choices=MOOD_CHOICES, default=MOOD_NEUTRAL)
    wins_text = models.TextField(blank=True)
    blockers_text = models.TextField(blank=True)
    lessons_text = models.TextField(blank=True)
    free_text = models.TextField(blank=True)
    goals = models.ManyToManyField(Goal, blank=True, related_name="journal_entries")
    habits = models.ManyToManyField(Habit, blank=True, related_name="journal_entries")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-date", "-created_at"]
        unique_together = ("user", "date")

    def __str__(self):
        return f"{self.user} journal {self.date}"


class WeeklyReview(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    week_start = models.DateField()
    summary = models.TextField(blank=True)
    next_week_focus = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-week_start", "-created_at"]
        unique_together = ("user", "week_start")

    def __str__(self):
        return f"{self.user} review {self.week_start}"
