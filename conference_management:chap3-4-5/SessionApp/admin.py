from django.contrib import admin
from .models import Session

@admin.register(Session)
class SessionAdmin(admin.ModelAdmin):
    list_display = ['title', 'conference', 'session_day', 'start_time', 'end_time', 'room']
    list_filter = ['conference', 'session_day']
    search_fields = ['title', 'topic', 'room']
    date_hierarchy = 'session_day'
    
    fieldsets = (
        ('Session Information', {
            'fields': ('title', 'topic', 'conference')
        }),
        ('Schedule', {
            'fields': ('session_day', 'start_time', 'end_time', 'room')
        }),
    )