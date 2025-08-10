from django.urls import path
from . import views

app_name = "repository"

urlpatterns = [
    path("", views.repository_home, name="home"),
    path("start-map/<int:pk>/", views.start_map, name="start_map"),
    path("event-form/<int:pk>/", views.event_form, name="event_form"),
]

