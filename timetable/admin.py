# timetable/admin.py
from django.contrib import admin
from .models import Subject, TimetableEntry

@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ('name',)

@admin.register(TimetableEntry)
class TimetableEntryAdmin(admin.ModelAdmin):
    list_display = ('subject', 'day', 'start_time', 'end_time', 'room')
    list_filter = ('day',)
    ordering = ('day', 'start_time')
