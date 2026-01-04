from django import forms
from .models import Conference

class ConferenceForm(forms.ModelForm):
    class Meta:
        model = Conference
        fields = ['title', 'theme', 'description', 'location', 'start_date', 'end_date']
        
        labels = {
            'title': 'Conference Title',
            'theme': 'Conference Theme',
            'description': 'Conference Description',
            'location': 'Conference Location',
            'start_date': 'Start Date',
            'end_date': 'End Date',
        }
        
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter conference title (letters and spaces only)'
            }),
            'theme': forms.Select(attrs={
                'class': 'form-control',
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Enter conference description (minimum 30 characters)',
                'rows': 5
            }),
            'location': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter conference location (e.g., Tunis, Tunisia)'
            }),
            'start_date': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
            'end_date': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
        }
        
        help_texts = {
            'title': 'Only letters and spaces are allowed',
            'description': 'Must be at least 30 characters long',
            'start_date': 'Conference start date',
            'end_date': 'Conference end date (must be after start date)',
        }