from django.contrib.auth import login
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import redirect
from django.views.generic import CreateView, UpdateView

from .forms import FreelancerProfileForm, SignUpForm
from .models import FreelancerProfile


class SignUpView(CreateView):
    form_class = SignUpForm
    template_name = 'accounts/signup.html'

    def form_valid(self, form):
        response = super().form_valid(form)
        login(self.request, self.object)
        return response

    def get_success_url(self):
        return '/dashboard/'


class FreelancerProfileUpdateView(LoginRequiredMixin, UpdateView):
    form_class = FreelancerProfileForm
    template_name = 'accounts/freelancer_profile_form.html'

    def get_object(self, queryset=None):
        profile, _ = FreelancerProfile.objects.get_or_create(user=self.request.user)
        return profile

    def get_success_url(self):
        return '/dashboard/'
