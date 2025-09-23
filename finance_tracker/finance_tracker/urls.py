from django.urls import path, include

urlpatterns = [
    path("", include("finance_tracker.backend.urls")),
]
