from django.db import models
from django.core.validators import RegexValidator
from django.core.exceptions import ValidationError

def validate_category_title(value):
    """Valider que le titre contient seulement des caractères alphabétiques et espaces"""
    if not all(c.isalpha() or c.isspace() for c in value):
        raise ValidationError('Le titre doit contenir uniquement des lettres.')

class Category(models.Model):
    title_validator = RegexValidator(
        regex=r'^[a-zA-ZÀ-ÿ\s]+$',
        message='Le titre doit contenir uniquement des lettres.'
    )
    
    title = models.CharField(
        max_length=200,
        unique=True,
        validators=[title_validator],
        verbose_name='Titre'
    )
    
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Date de création'
    )
    
    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name='Date de modification'
    )
    
    class Meta:
        verbose_name = 'Catégorie'
        verbose_name_plural = 'Catégories'
        ordering = ['-created_at']
    
    def __str__(self):
        return self.title