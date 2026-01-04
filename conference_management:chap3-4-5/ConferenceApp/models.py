from django.db import models
from django.core.validators import MinLengthValidator, RegexValidator, FileExtensionValidator
from django.core.exceptions import ValidationError
from UserApp.models import User
import random
import string
from datetime import date

class Conference(models.Model):
    THEME_CHOICES = [
        ('cs_ai', 'Computer Science & Artificial Intelligence'),
        ('science_eng', 'Science & Engineering'),
        ('social_edu', 'Social Sciences & Education'),
        ('interdisciplinary', 'Interdisciplinary Themes'),
    ]
    
    title = models.CharField(
        max_length=200,
        validators=[
            RegexValidator(
                regex=r'^[a-zA-Z\s]+$',
                message='Conference title must contain only letters and spaces'
            )
        ]
    )
    
    theme = models.CharField(max_length=50, choices=THEME_CHOICES)
    
    description = models.TextField(
        validators=[MinLengthValidator(30, 'Description must be at least 30 characters')]
    )
    
    location = models.CharField(max_length=200)
    
    start_date = models.DateField()
    end_date = models.DateField()
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Conference'
        verbose_name_plural = 'Conferences'
    
    def clean(self):
        if self.start_date and self.end_date:
            if self.start_date >= self.end_date:
                raise ValidationError('Start date must be before end date')
    
    def __str__(self):
        return self.title


class OrganizingCommittee(models.Model):
    ROLE_CHOICES = [
        ('chair', 'Chair'),
        ('co-chair', 'Co-Chair'),
        ('member', 'Member'),
    ]
    
    conference = models.ForeignKey(Conference, on_delete=models.CASCADE, related_name='committees')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='committees')
    
    committee_role = models.CharField(max_length=20, choices=ROLE_CHOICES)
    date_joined = models.DateField()
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Organizing Committee'
        verbose_name_plural = 'Organizing Committees'
        unique_together = ['conference', 'user']
    
    def __str__(self):
        return f"{self.user} - {self.committee_role} at {self.conference}"


def generate_submission_id():
    """Generate unique submission_id in format SUB-XXXXXXXX"""
    while True:
        random_part = ''.join(random.choices(string.ascii_uppercase + string.digits, k=8))
        sub_id = f'SUB-{random_part}'
        if not Submission.objects.filter(submission_id=sub_id).exists():
            return sub_id


def validate_keywords_count(value):
    """Validate that keywords don't exceed maximum count"""
    keywords = [k.strip() for k in value.split(',') if k.strip()]
    if len(keywords) > 10:
        raise ValidationError('Maximum 10 keywords allowed')


class Submission(models.Model):
    STATUS_CHOICES = [
        ('submitted', 'Submitted'),
        ('under_review', 'Under Review'),
        ('accepted', 'Accepted'),
        ('rejected', 'Rejected'),
    ]
    
    submission_id = models.CharField(
        max_length=12,
        primary_key=True,
        default=generate_submission_id
    )
    
    title = models.CharField(max_length=300)
    
    abstract = models.TextField()
    
    keywords = models.CharField(
        max_length=500,
        validators=[validate_keywords_count],
        help_text='Separate keywords with commas (max 10)'
    )
    
    paper = models.FileField(
        upload_to='submissions/',
        validators=[FileExtensionValidator(allowed_extensions=['pdf'])]
    )
    
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='submitted'
    )
    
    submission_date = models.DateField(auto_now_add=True)
    
    payed = models.BooleanField(default=False)
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='submissions')
    conference = models.ForeignKey(Conference, on_delete=models.CASCADE, related_name='submissions')
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Submission'
        verbose_name_plural = 'Submissions'
    
    def clean(self):
        # Check if conference is in the future
        if self.conference and self.conference.start_date < date.today():
            raise ValidationError('Submissions can only be made for upcoming conferences')
        
        # Limit submissions per day per user
        if self.user:
            today_submissions = Submission.objects.filter(
                user=self.user,
                submission_date=date.today()
            ).exclude(submission_id=self.submission_id).count()
            
            if today_submissions >= 3:
                raise ValidationError('Maximum 3 submissions per day allowed')
    
    def is_registration_valid(self):
        """Check if user registration is valid"""
        return self.status == 'accepted' and self.payed
    
    def __str__(self):
        return f"{self.title} - {self.user}"