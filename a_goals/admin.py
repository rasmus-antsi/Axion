from django.contrib import admin

from .models import Goal, GoalMilestone


@admin.register(Goal)
class GoalAdmin(admin.ModelAdmin):
    list_display = ("title", "user", "status", "target_date", "created_at")
    list_filter = ("status", "category")
    search_fields = ("title", "category", "metric_name", "user__username")


@admin.register(GoalMilestone)
class GoalMilestoneAdmin(admin.ModelAdmin):
    list_display = ("title", "goal", "due_date", "completed_at")
    list_filter = ("due_date",)
    search_fields = ("title", "goal__title", "goal__user__username")
