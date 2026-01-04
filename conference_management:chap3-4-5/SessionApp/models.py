from django.db import models
from django.core.validators import RegexValidator
from django.core.exceptions import ValidationError
from ConferenceApp.models import Conference


def validate_session_date(value):
    """This will be called in the model's clean method"""
    pass


class Session(models.Model):
    title = models.CharField(max_length=200)
    
    topic = models.CharField(max_length=300)
    
    session_day = models.DateField()
    
    start_time = models.TimeField()
    end_time = models.TimeField()
    
    room = models.CharField(
        max_length=50,
        validators=[
            RegexValidator(
                regex=r'^[a-zA-Z0-9]+$',
                message='Room name must contain only letters and numbers'
            )
        ]
    )
    
    conference = models.ForeignKey(
        Conference,
        on_delete=models.CASCADE,
        related_name='sessions'
    )
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Session'
        verbose_name_plural = 'Sessions'
    
    def clean(self):
        # Validate session_day is within conference dates
        if self.conference and self.session_day:
            if not (self.conference.start_date <= self.session_day <= self.conference.end_date):
                raise ValidationError(
                    f'Session date must be between conference dates '
                    f'({self.conference.start_date} and {self.conference.end_date})'
                )
        
        # Validate end_time is after start_time
        if self.start_time and self.end_time:
            if self.end_time <= self.start_time:
                raise ValidationError('End time must be after start time')
    
    def __str__(self):
        return f"{self.title} - {self.conference.title}"