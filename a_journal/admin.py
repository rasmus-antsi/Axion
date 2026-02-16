from django.contrib import admin

from .models import JournalEntry, WeeklyReview


@admin.register(JournalEntry)
class JournalEntryAdmin(admin.ModelAdmin):
    list_display = ("user", "date", "mood", "created_at")
    list_filter = ("mood", "date")
    search_fields = ("user__username", "wins_text", "blockers_text", "lessons_text", "free_text")
    filter_horizontal = ("goals", "habits")


@admin.register(WeeklyReview)
class WeeklyReviewAdmin(admin.ModelAdmin):
    list_display = ("user", "week_start", "created_at")
    list_filter = ("week_start",)
    search_fields = ("user__username", "summary", "next_week_focus")
