from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import EventMap
from .forms import EventMapForm


@login_required
def repository_home(request):
    events = EventMap.objects.order_by("-created_at")[:5]
    # Your templates live at: repository/templates/home.html
    return render(request, "home.html", {"events": events})


@login_required
def start_map(request, pk):
    em = get_object_or_404(EventMap, pk=pk)
    # If no coords yet, send them to the form
    if em.latitude is None or em.longitude is None:
        return redirect("repository:event_form", pk=em.pk)
    # Map template at: repository/templates/map.html
    return render(request, "map.html", {"em": em})


@login_required
def event_form(request, pk):
    em = get_object_or_404(EventMap, pk=pk)

    if request.method == "POST":
        form = EventMapForm(request.POST, instance=em)
        if form.is_valid():
            em = form.save()
            return redirect("repository:start_map", pk=em.pk)
    else:
        # Friendly defaults the first time
        initial = {}
        if em.latitude is None:
            initial["latitude"] = 39.307
        if em.longitude is None:
            initial["longitude"] = -76.615
        form = EventMapForm(instance=em, initial=initial)

    # Form template at: repository/templates/event_form.html
    return render(request, "event_form.html", {"em": em, "form": form})
