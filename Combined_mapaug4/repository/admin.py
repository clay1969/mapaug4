# repository/admin.py
from django.contrib import admin
from .models import EventMap, Marker


class MarkerInline(admin.TabularInline):
    model = Marker
    extra = 0
    fields = ("label", "icon", "lat", "lng", "created_at")
    readonly_fields = ("created_at",)


@admin.register(EventMap)
class EventMapAdmin(admin.ModelAdmin):
    list_display = ("event_name", "address", "latitude", "longitude", "is_locked", "created_at")
    list_filter = ("is_locked", "created_at")
    search_fields = ("event_name", "address")
    readonly_fields = ("created_at",)
    inlines = [MarkerInline]


@admin.register(Marker)
class MarkerAdmin(admin.ModelAdmin):
    list_display = ("event_map", "label", "icon", "lat", "lng", "created_at")
    search_fields = ("label", "icon", "event_map__event_name")
    readonly_fields = ("created_at",)
    list_select_related = ("event_map",)
