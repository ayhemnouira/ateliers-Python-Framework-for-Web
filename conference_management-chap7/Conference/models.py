from django.db import models
from django.core.validators import MaxValueValidator, FileExtensionValidator
from django.core.exceptions import ValidationError
from django.utils import timezone
from Category.models import Category
from Participant.models import Participant

def validate_start_date(value):
    """Valider que la date de début est dans le futur"""
    if value < timezone.now().date():
        raise ValidationError('La date de début doit être supérieure à la date actuelle.')

class Conference(models.Model):
    title = models.CharField(
        max_length=200,
        verbose_name='Titre'
    )
    
    description = models.TextField(
        verbose_name='Description'
    )
    
    start_date = models.DateField(
        validators=[validate_start_date],
        verbose_name='Date de début'
    )
    
    end_date = models.DateField(
        verbose_name='Date de fin'
    )
    
    location = models.CharField(
        max_length=200,
        verbose_name='Lieu'
    )
    
    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name='Prix'
    )
    
    capacity = models.IntegerField(
        validators=[MaxValueValidator(1000)],
        verbose_name='Capacité'
    )
    
    program = models.FileField(
        upload_to='programs/',
        validators=[FileExtensionValidator(allowed_extensions=['pdf', 'doc', 'docx'])],
        verbose_name='Programme',
        blank=True,
        null=True
    )
    
    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name='conferences',
        verbose_name='Catégorie'
    )
    
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Date de création'
    )
    
    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name='Date de modification'
    )
    
    participants = models.ManyToManyField(
        Participant,
        through='Reservation',
        related_name='conferences',
        verbose_name='Participants'
    )
    
    class Meta:
        verbose_name = 'Conférence'
        verbose_name_plural = 'Conférences'
        ordering = ['start_date']
    
    def __str__(self):
        return f"{self.title} - {self.start_date}"
    
    def clean(self):
        """Validation personnalisée pour les dates"""
        if self.end_date and self.start_date:
            if self.end_date < self.start_date:
                raise ValidationError({
                    'end_date': 'La date de fin doit être supérieure à la date de début.'
                })


class Reservation(models.Model):
    participant = models.ForeignKey(
        Participant,
        on_delete=models.CASCADE,
        verbose_name='Participant'
    )
    
    conference = models.ForeignKey(
        Conference,
        on_delete=models.CASCADE,
        verbose_name='Conférence'
    )
    
    reservation_date = models.DateField(
        default=timezone.now,
        verbose_name='Date de réservation'
    )
    
    confirmed = models.BooleanField(
        default=False,
        verbose_name='Confirmé'
    )
    
    class Meta:
        verbose_name = 'Réservation'
        verbose_name_plural = 'Réservations'
        unique_together = ('participant', 'conference')
        ordering = ['-reservation_date']
    
    def __str__(self):
        return f"{self.participant.username} - {self.conference.title}"
    
    def clean(self):
        """Validation personnalisée pour les réservations"""
        # Vérifier que la conférence est à venir
        if self.conference and self.conference.start_date < timezone.now().date():
            raise ValidationError('Vous ne pouvez réserver que des conférences à venir.')
        
        # Limiter le nombre de réservations par jour (3 max)
        if self.participant:
            today_reservations = Reservation.objects.filter(
                participant=self.participant,
                reservation_date=timezone.now().date()
            ).count()
            
            if today_reservations >= 3 and not self.pk:
                raise ValidationError('Vous ne pouvez réserver que 3 conférences maximum par jour.')