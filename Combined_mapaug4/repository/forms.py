from django import forms
from .models import EventMap

class EventMapForm(forms.ModelForm):
    class Meta:
        model = EventMap
        fields = ("latitude", "longitude", "zoom")
        widgets = {
            "latitude": forms.NumberInput(attrs={"step": "any", "class": "form-control"}),
            "longitude": forms.NumberInput(attrs={"step": "any", "class": "form-control"}),
            "zoom": forms.NumberInput(attrs={"min": 1, "max": 22, "class": "form-control"}),
        }
