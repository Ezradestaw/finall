from django.urls import path
from .views import FreelancerProfileUpdateView, SignUpView

app_name = 'accounts'

urlpatterns = [
    path('signup/', SignUpView.as_view(), name='signup'),
    path('freelancer-profile/', FreelancerProfileUpdateView.as_view(), name='freelancer_profile'),
]
