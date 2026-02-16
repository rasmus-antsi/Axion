from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import CreateView, ListView

from .models import Goal


class GoalListView(LoginRequiredMixin, ListView):
    model = Goal
    template_name = "a_goals/goal_list.html"
    context_object_name = "goals"

    def get_queryset(self):
        return Goal.objects.filter(user=self.request.user).prefetch_related("milestones")


class GoalCreateView(LoginRequiredMixin, CreateView):
    model = Goal
    template_name = "a_goals/goal_form.html"
    fields = ["title", "category", "metric_name", "target_value", "current_value", "target_date", "status"]
    success_url = reverse_lazy("goals:list")

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)
