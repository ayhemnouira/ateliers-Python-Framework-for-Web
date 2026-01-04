from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import Participant

class ParticipantRegistrationForm(UserCreationForm):
    class Meta:
        model = Participant
        fields = ['cin', 'username', 'email', 'first_name', 'last_name', 'participant_category', 'password1', 'password2']
        widgets = {
            'cin': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'CIN (8 chiffres)'}),
            'username': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nom d\'utilisateur'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'email@esprit.tn'}),
            'first_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Prénom'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nom'}),
            'participant_category': forms.Select(attrs={'class': 'form-control'}),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['password1'].widget.attrs.update({'class': 'form-control', 'placeholder': 'Mot de passe'})
        self.fields['password2'].widget.attrs.update({'class': 'form-control', 'placeholder': 'Confirmer le mot de passe'})