from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Participant

@admin.register(Participant)
class ParticipantAdmin(UserAdmin):
    list_display = ('cin', 'username', 'email', 'participant_category', 'is_staff', 'is_active')
    list_filter = ('participant_category', 'is_staff', 'is_active')
    search_fields = ('cin', 'username', 'email')
    ordering = ('username',)
    
    fieldsets = (
        (None, {'fields': ('username', 'password')}),
        ('Informations personnelles', {'fields': ('cin', 'email', 'first_name', 'last_name', 'participant_category')}),
        ('Permissions', {'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')}),
        ('Dates importantes', {'fields': ('last_login', 'date_joined')}),
    )
    
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('cin', 'username', 'email', 'participant_category', 'password1', 'password2'),
        }),
    )