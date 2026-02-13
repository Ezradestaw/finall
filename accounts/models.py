from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    is_freelancer = models.BooleanField(default=False)
    is_client = models.BooleanField(default=True)

    def role_label(self):
        if self.is_freelancer and self.is_client:
            return 'Freelancer & Client'
        if self.is_freelancer:
            return 'Freelancer'
        return 'Client'


class FreelancerProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='freelancer_profile')
    bio = models.TextField(blank=True)
    skills = models.CharField(max_length=255, blank=True, help_text='Comma-separated skills')
    hourly_rate = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    portfolio_url = models.URLField(blank=True)
    certifications = models.FileField(upload_to='certifications/', blank=True, null=True)

    def __str__(self):
        return f'{self.user.username} Profile'


class PortfolioItem(models.Model):
    freelancer = models.ForeignKey(User, on_delete=models.CASCADE, related_name='portfolio_items')
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to='portfolio/', blank=True, null=True)
    project_url = models.URLField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
