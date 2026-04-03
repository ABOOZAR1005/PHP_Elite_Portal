from django.db import models
from django.contrib.auth.models import User

class Profile(models.Model):
    ROLE_CHOICES = (
        ('expert', 'PHP Expert'),
        ('recruiter', 'Recruiter'),
    )

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    full_name = models.CharField(max_length=200)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES)
    
    # Expert Specific Fields
    mobile = models.CharField(max_length=15, blank=True)
    dob = models.DateField(null=True, blank=True)
    location = models.CharField(max_length=100, blank=True)
    framework = models.CharField(max_length=100, blank=True) # e.g. Laravel, Symfony
    experience_years = models.IntegerField(default=0)
    github_url = models.URLField(blank=True)
    linkedin_url = models.URLField(blank=True)
    resume = models.FileField(upload_to='resumes/', blank=True)
    
    # Recruiter Specific Fields
    company_name = models.CharField(max_length=200, blank=True)

    # Vetting & Payment Status
    app_submitted = models.BooleanField(default=False)
    test_completed = models.BooleanField(default=False)
    test_score = models.IntegerField(default=0)
    payment_done = models.BooleanField(default=False) # <--- ADDED
    is_verified = models.BooleanField(default=False) # Final Admin Approval

    def __str__(self):
        return f"{self.user.username} - {self.role}"