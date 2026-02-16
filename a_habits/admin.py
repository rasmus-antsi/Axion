from django.contrib import admin

from .models import Habit, HabitEntry


@admin.register(Habit)
class HabitAdmin(admin.ModelAdmin):
    list_display = ("name", "user", "frequency", "target_per_week", "archived_at", "created_at")
    list_filter = ("frequency", "archived_at")
    search_fields = ("name", "user__username")


@admin.register(HabitEntry)
class HabitEntryAdmin(admin.ModelAdmin):
    list_display = ("habit", "date", "completed", "created_at")
    list_filter = ("completed", "date")
    search_fields = ("habit__name", "habit__user__username", "note")
