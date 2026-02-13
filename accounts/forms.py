from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import FreelancerProfile, User


class SignUpForm(UserCreationForm):
    is_freelancer = forms.BooleanField(required=False)
    is_client = forms.BooleanField(required=False, initial=True)

    class Meta:
        model = User
        fields = ('username', 'email', 'is_freelancer', 'is_client', 'password1', 'password2')


class FreelancerProfileForm(forms.ModelForm):
    class Meta:
        model = FreelancerProfile
        fields = ('bio', 'skills', 'hourly_rate', 'portfolio_url', 'certifications')
