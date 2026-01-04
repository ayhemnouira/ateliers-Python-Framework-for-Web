from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import RegexValidator
from django.core.exceptions import ValidationError

def validate_email_domain(value):
    """Valider que l'email appartient au domaine esprit.tn"""
    if not value.endswith('@esprit.tn'):
        raise ValidationError('L\'email doit appartenir au domaine @esprit.tn')

class Participant(AbstractUser):
    PARTICIPANT_CATEGORIES = [
        ('etudiant', 'Étudiant'),
        ('enseignant', 'Enseignant'),
        ('doctorant', 'Doctorant'),
        ('chercheur', 'Chercheur'),
    ]
    
    cin_validator = RegexValidator(
        regex=r'^\d{8}$',
        message='Le CIN doit contenir exactement 8 chiffres.'
    )
    
    cin = models.CharField(
        primary_key=True,
        max_length=8,
        validators=[cin_validator],
        verbose_name='CIN'
    )
    
    participant_category = models.CharField(
        max_length=20,
        choices=PARTICIPANT_CATEGORIES,
        verbose_name='Catégorie de participant'
    )
    
    email = models.EmailField(
        unique=True,
        validators=[validate_email_domain],
        verbose_name='Email'
    )
    
    username = models.CharField(
        max_length=150,
        unique=True,
        verbose_name='Nom d\'utilisateur'
    )
    
    USERNAME_FIELD = 'username'
    REQUIRED_FIELDS = ['email', 'cin', 'participant_category']
    
    class Meta:
        verbose_name = 'Participant'
        verbose_name_plural = 'Participants'
    
    def __str__(self):
        return f"{self.username} - {self.get_participant_category_display()}"