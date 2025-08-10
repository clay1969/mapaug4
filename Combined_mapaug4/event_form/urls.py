from django.urls import path
from . import views

app_name = "event_form"

urlpatterns = [
    path('new/', views.new_event, name='new_event'),
]
