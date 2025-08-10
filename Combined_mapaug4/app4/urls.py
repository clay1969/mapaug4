from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("cisc.urls")),                 # your home/login/register
    path("repository/", include("repository.urls")),  # <-- belongs here
]
