from django.contrib import admin
from .models import Conference, OrganizingCommittee, Submission
from django.utils.html import format_html

# Customize admin site
admin.site.site_header = "Scientific Conference Management System"
admin.site.site_title = "Conference Admin Portal"
admin.site.index_title = "Welcome to Conference Management Dashboard"

# Inline for Submissions in Conference
class SubmissionStackedInline(admin.StackedInline):
    model = Submission
    extra = 0
    fields = ['submission_id', 'title', 'abstract', 'keywords', 'paper', 'status', 'payed', 'user', 'submission_date']
    readonly_fields = ['submission_id', 'submission_date']
    can_delete = True


class SubmissionTabularInline(admin.TabularInline):
    model = Submission
    extra = 0
    fields = ['title', 'status', 'user', 'payed']
    readonly_fields = ['title']
    can_delete = False


@admin.register(Conference)
class ConferenceAdmin(admin.ModelAdmin):
    list_display = ['title', 'theme', 'location', 'start_date', 'end_date', 'duration']
    list_filter = ['theme', 'location', 'start_date']
    search_fields = ['title', 'description', 'location']
    ordering = ['start_date']
    date_hierarchy = 'start_date'
    
    fieldsets = (
        ('General Information', {
            'fields': ('title', 'theme', 'description')
        }),
        ('Logistics', {
            'fields': ('location', 'start_date', 'end_date')
        }),
    )
    
    # Use SubmissionStackedInline or SubmissionTabularInline
    inlines = [SubmissionTabularInline]
    
    def duration(self, obj):
        """Calculate conference duration in days"""
        if obj.start_date and obj.end_date:
            delta = obj.end_date - obj.start_date
            return f"{delta.days + 1} days"
        return "N/A"
    duration.short_description = 'Duration'


@admin.register(OrganizingCommittee)
class OrganizingCommitteeAdmin(admin.ModelAdmin):
    list_display = ['user', 'conference', 'committee_role', 'date_joined']
    list_filter = ['committee_role', 'conference']
    search_fields = ['user__first_name', 'user__last_name', 'conference__title']


def mark_as_payed(modeladmin, request, queryset):
    """Action to mark submissions as payed"""
    queryset.update(payed=True)
mark_as_payed.short_description = "Mark selected submissions as payed"


def accept_submissions(modeladmin, request, queryset):
    """Action to accept submissions"""
    queryset.update(status='accepted')
accept_submissions.short_description = "Accept selected submissions"


@admin.register(Submission)
class SubmissionAdmin(admin.ModelAdmin):
    list_display = ['title', 'status', 'user', 'conference', 'submission_date', 'payed', 'short_abstract']
    list_filter = ['status', 'payed', 'conference', 'submission_date']
    search_fields = ['title', 'keywords', 'user__username']
    list_editable = ['status', 'payed']
    readonly_fields = ['submission_id', 'submission_date']
    actions = [mark_as_payed, accept_submissions]
    
    fieldsets = (
        ('General Information', {
            'fields': ('submission_id', 'title', 'abstract', 'keywords')
        }),
        ('File and Conference', {
            'fields': ('paper', 'conference')
        }),
        ('Tracking', {
            'fields': ('status', 'payed', 'submission_date', 'user')
        }),
    )
    
    def short_abstract(self, obj):
        """Display truncated abstract"""
        if len(obj.abstract) > 50:
            return obj.abstract[:50] + '...'
        return obj.abstract
    short_abstract.short_description = 'Abstract Preview'