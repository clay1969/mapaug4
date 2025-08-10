from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from repository.forms import EventMapForm

@login_required
def new_event(request):
    if request.method == 'POST':
        form = EventMapForm(request.POST, request.FILES)
        if form.is_valid():
            em = form.save(commit=False)
            em.created_by = request.user
            em.save()
            return redirect('repository:start_map', pk=em.pk)
    else:
        form = EventMapForm()
    return render(request, 'event_form/new_event.html', {'form': form})
