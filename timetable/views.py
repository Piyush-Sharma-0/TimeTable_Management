from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from .models import TimetableEntry
from .forms import TimetableEntryForm

@login_required
def admin_dashboard(request):
    if not request.user.is_superuser:
        return HttpResponseForbidden("Unauthorized")
    return render(request, 'timetable/admin_dashboard.html')

@login_required
def generate_timetable(request):
    if not request.user.is_superuser:
        return HttpResponseForbidden("Unauthorized")

    if request.method == "POST":
        form = TimetableEntryForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('manage_timetable')
    else:
        form = TimetableEntryForm()
    return render(request, 'timetable/generate_timetable.html', {'form': form})

@login_required
def manage_timetable(request):
    if not request.user.is_superuser:
        return HttpResponseForbidden("Unauthorized")

    entries = TimetableEntry.objects.all().order_by('day', 'start_time')
    return render(request, 'timetable/manage_timetable.html', {'entries': entries})

@login_required
def edit_timetable_entry(request, pk):
    if not request.user.is_superuser:
        return HttpResponseForbidden("Unauthorized")

    entry = get_object_or_404(TimetableEntry, pk=pk)
    if request.method == "POST":
        form = TimetableEntryForm(request.POST, instance=entry)
        if form.is_valid():
            form.save()
            return redirect('manage_timetable')
    else:
        form = TimetableEntryForm(instance=entry)
    return render(request, 'timetable/edit_timetable_entry.html', {'form': form})

@login_required
def delete_timetable_entry(request, pk):
    if not request.user.is_superuser:
        return HttpResponseForbidden("Unauthorized")

    entry = get_object_or_404(TimetableEntry, pk=pk)
    if request.method == "POST":
        entry.delete()
        return redirect('manage_timetable')
    return render(request, 'timetable/delete_timetable_entry.html', {'entry': entry})
