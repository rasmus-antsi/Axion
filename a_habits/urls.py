from django.urls import path

from .views import index

app_name = "habits"

urlpatterns = [
    path("", index, name="index"),
]
