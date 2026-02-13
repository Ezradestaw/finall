from django import forms
from .models import ProjectRequest, Service


class ServiceForm(forms.ModelForm):
    class Meta:
        model = Service
        fields = [
            'title', 'description', 'category', 'subcategory', 'tags',
            'price', 'price_type', 'delivery_time_days', 'is_featured',
        ]


class ProjectRequestForm(forms.ModelForm):
    class Meta:
        model = ProjectRequest
        fields = ['title', 'description', 'budget_min', 'budget_max', 'deadline']
        widgets = {'deadline': forms.DateInput(attrs={'type': 'date'})}
