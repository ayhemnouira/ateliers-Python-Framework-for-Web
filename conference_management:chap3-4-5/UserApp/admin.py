from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User

class UserAdmin(BaseUserAdmin):
    list_display = ['user_id', 'username', 'email', 'first_name', 'last_name', 'role', 'affiliation']
    list_filter = ['role', 'is_staff', 'is_active']
    search_fields = ['user_id', 'username', 'email', 'first_name', 'last_name']
    
    fieldsets = (
        (None, {'fields': ('user_id', 'username', 'password')}),
        ('Personal info', {'fields': ('first_name', 'last_name', 'email', 'affiliation')}),
        ('Role', {'fields': ('role',)}),
        ('Permissions', {'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')}),
        ('Important dates', {'fields': ('last_login', 'date_joined')}),
    )
    
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('username', 'first_name', 'last_name', 'email', 'affiliation', 'role', 'password1', 'password2'),
        }),
    )
    
    readonly_fields = ['user_id', 'date_joined', 'last_login']

admin.site.register(User, UserAdmin)