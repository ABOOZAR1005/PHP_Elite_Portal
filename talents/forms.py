from django import forms
from django.contrib.auth.models import User
from .models import Profile

class ExpertRegistrationForm(forms.ModelForm):
    # Standard User fields
    username = forms.CharField(max_length=100)
    email = forms.EmailField()
    password = forms.CharField(widget=forms.PasswordInput)
    
    class Meta:
        model = Profile
        fields = ['full_name', 'mobile', 'dob', 'location', 'framework', 
                  'experience_years', 'github_url', 'linkedin_url', 'resume']
        widgets = {
            'dob': forms.DateInput(attrs={'type': 'date'}),
        }