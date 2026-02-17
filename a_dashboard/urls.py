from django.urls import path

from .views import goals, habits, index, journal, mood, timer

app_name = "dashboard"

urlpatterns = [
    path("", index, name="index"),
    path("goals/", goals, name="goals"),
    path("habits/", habits, name="habits"),
    path("timer/", timer, name="timer"),
    path("journal/", journal, name="journal"),
    path("mood/", mood, name="mood"),
]
