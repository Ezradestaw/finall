from django.urls import path
from .views import AdminAnalyticsView, DashboardOverviewView, monetization_plan

app_name = 'dashboard'

urlpatterns = [
    path('', DashboardOverviewView.as_view(), name='overview'),
    path('analytics/', AdminAnalyticsView.as_view(), name='analytics'),
    path('monetization/', monetization_plan, name='monetization'),
]
