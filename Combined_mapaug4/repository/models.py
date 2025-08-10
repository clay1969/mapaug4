from django.db import models
from django.contrib.auth.models import User  # <-- needed for created_by


class EventMap(models.Model):
    event_name = models.CharField(max_length=200)
    address = models.CharField(max_length=300, blank=True)

    # Coords optional so we can redirect to event_form when missing
    latitude = models.FloatField(null=True, blank=True)
    longitude = models.FloatField(null=True, blank=True)
    zoom = models.PositiveIntegerField(default=15)

    qr_code = models.ImageField(upload_to="qrcodes/", blank=True, null=True)
    is_locked = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self) -> str:
        return self.event_name

    @property
    def has_map(self) -> bool:
        """Convenience flag for templates/views."""
        return self.latitude is not None and self.longitude is not None


class Marker(models.Model):
    event_map = models.ForeignKey(
        EventMap, on_delete=models.CASCADE, related_name="markers"
    )
    label = models.CharField(max_length=120, blank=True)
    icon = models.CharField(max_length=200, default="default")
    lat = models.FloatField()
    lng = models.FloatField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self) -> str:
        return f"{self.label or self.icon} @ {self.lat},{self.lng}"
