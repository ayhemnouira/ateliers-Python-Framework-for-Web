from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import RegexValidator, EmailValidator
from django.core.exceptions import ValidationError
import random
import string

def validate_university_email(value):
    """Validate that email belongs to a university domain"""
    university_domains = ['@esprit.tn', '@university.edu', '@univ.tn']
    if not any(value.endswith(domain) for domain in university_domains):
        raise ValidationError(
            'Email must belong to a university domain (e.g., @esprit.tn)'
        )

def generate_user_id():
    """Generate unique user_id in format USERXXXX"""
    while True:
        random_part = ''.join(random.choices(string.digits, k=4))
        user_id = f'USER{random_part}'
        if not User.objects.filter(user_id=user_id).exists():
            return user_id

class User(AbstractUser):
    ROLE_CHOICES = [
        ('participant', 'Participant'),
        ('organizer', 'Organisateur'),
        ('scientific_committee', 'Membre du Comité Scientifique'),
    ]
    
    user_id = models.CharField(
        max_length=8,
        primary_key=True,
        default=generate_user_id,
        validators=[
            RegexValidator(
                regex=r'^USER\d{4}$',
                message='User ID must be in format USERXXXX',
            )
        ]
    )
    
    first_name = models.CharField(
        max_length=150,
        validators=[
            RegexValidator(
                regex=r'^[a-zA-Z\s\-]+$',
                message='First name must contain only letters, spaces, or hyphens'
            )
        ]
    )
    
    last_name = models.CharField(
        max_length=150,
        validators=[
            RegexValidator(
                regex=r'^[a-zA-Z\s\-]+$',
                message='Last name must contain only letters, spaces, or hyphens'
            )
        ]
    )
    
    email = models.EmailField(
        unique=True,
        validators=[validate_university_email]
    )
    
    role = models.CharField(
        max_length=30,
        choices=ROLE_CHOICES,
        default='participant'
    )
    
    affiliation = models.CharField(max_length=200, blank=True)
    
    # Fix for groups and user_permissions clash
    groups = models.ManyToManyField(
        'auth.Group',
        verbose_name='groups',
        blank=True,
        help_text='The groups this user belongs to.',
        related_name='custom_user_set',
        related_query_name='custom_user',
    )
    user_permissions = models.ManyToManyField(
        'auth.Permission',
        verbose_name='user permissions',
        blank=True,
        help_text='Specific permissions for this user.',
        related_name='custom_user_set',
        related_query_name='custom_user',
    )
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'User'
        verbose_name_plural = 'Users'
    
    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.user_id})"