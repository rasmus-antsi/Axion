from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from django.utils import timezone


def _dashboard_context(request, *, active_page: str, page_title: str):
    username = request.user.username if request.user.is_authenticated else "Jordan"
    initial = username[:1].upper() if username else "J"
    return {
        "active_page": active_page,
        "page_title": page_title,
        "today": timezone.localdate(),
        "streak_days": 12,
        "user_initial": initial,
    }


@login_required
def index(request):
    return render(
        request,
        "a_dashboard/index.html",
        _dashboard_context(request, active_page="overview", page_title="Dashboard"),
    )


@login_required
def goals(request):
    return render(
        request,
        "a_dashboard/goals.html",
        _dashboard_context(request, active_page="goals", page_title="Goals"),
    )


@login_required
def habits(request):
    return render(
        request,
        "a_dashboard/habits.html",
        _dashboard_context(request, active_page="habits", page_title="Habits"),
    )


@login_required
def timer(request):
    return render(
        request,
        "a_dashboard/timer.html",
        _dashboard_context(request, active_page="timer", page_title="Focus Timer"),
    )


@login_required
def journal(request):
    return render(
        request,
        "a_dashboard/journal.html",
        _dashboard_context(request, active_page="journal", page_title="Journal"),
    )


@login_required
def mood(request):
    return render(
        request,
        "a_dashboard/mood.html",
        _dashboard_context(request, active_page="mood", page_title="Mood"),
    )
