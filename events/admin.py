from django.contrib import admin
from .models import Event

@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'date', 'location', 'owner')
    list_filter = ('date', 'location')
    search_fields = ('title', 'location', 'owner__username')
