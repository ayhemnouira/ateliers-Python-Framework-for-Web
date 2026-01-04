from django.contrib import admin
from django.utils import timezone
from .models import Conference, Reservation

class ReservationInline(admin.TabularInline):
    model = Reservation
    extra = 1
    fields = ('participant', 'reservation_date', 'confirmed')
    readonly_fields = ('reservation_date',)

class ParticipantCountFilter(admin.SimpleListFilter):
    title = 'Nombre de participants'
    parameter_name = 'participants_count'
    
    def lookups(self, request, model_admin):
        return (
            ('no', 'No participants'),
            ('yes', 'There are participants'),
        )
    
    def queryset(self, request, queryset):
        if self.value() == 'no':
            return queryset.filter(reservation__isnull=True).distinct()
        if self.value() == 'yes':
            return queryset.filter(reservation__isnull=False).distinct()
        return queryset

class ConferenceDateFilter(admin.SimpleListFilter):
    title = 'Date de la conférence'
    parameter_name = 'conference_date'
    
    def lookups(self, request, model_admin):
        return (
            ('past', 'Past Conferences'),
            ('today', 'Today Conferences'),
            ('upcoming', 'Upcoming Conferences'),
        )
    
    def queryset(self, request, queryset):
        today = timezone.now().date()
        if self.value() == 'past':
            return queryset.filter(start_date__lt=today)
        if self.value() == 'today':
            return queryset.filter(start_date=today)
        if self.value() == 'upcoming':
            return queryset.filter(start_date__gt=today)
        return queryset

@admin.register(Conference)
class ConferenceAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'start_date', 'end_date', 'location', 'capacity', 'price')
    list_filter = ('title', ParticipantCountFilter, ConferenceDateFilter, 'category')
    search_fields = ('title', 'description', 'location')
    list_per_page = 10
    ordering = ('start_date',)
    readonly_fields = ('created_at', 'updated_at')
    autocomplete_fields = ['category']
    inlines = [ReservationInline]
    
    fieldsets = (
        ('Description', {
            'fields': ('title', 'description')
        }),
        ('Horaires de la conférence', {
            'fields': ('start_date', 'end_date')
        }),
        ('Détails', {
            'fields': ('location', 'price', 'capacity', 'program')
        }),
        ('Catégorie de participant', {
            'fields': ('category',)
        }),
        ('Informations système', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

@admin.register(Reservation)
class ReservationAdmin(admin.ModelAdmin):
    list_display = ('participant', 'conference', 'reservation_date', 'confirmed')
    list_filter = ('confirmed', 'reservation_date')
    search_fields = ('participant__username', 'conference__title')
    actions = ['mark_as_confirmed', 'mark_as_unconfirmed']
    
    def mark_as_confirmed(self, request, queryset):
        updated = queryset.update(confirmed=True)
        self.message_user(request, f'{updated} réservation(s) confirmée(s).')
    mark_as_confirmed.short_description = 'Marquer comme confirmé'
    
    def mark_as_unconfirmed(self, request, queryset):
        updated = queryset.update(confirmed=False)
        self.message_user(request, f'{updated} réservation(s) non confirmée(s).')
    mark_as_unconfirmed.short_description = 'Marquer comme non confirmé'