from django.urls import path
from .views import (
    ProjectRequestCreateView,
    ProjectRequestListView,
    ServiceCreateView,
    ServiceDetailView,
    ServiceListView,
)

app_name = 'marketplace'

urlpatterns = [
    path('', ServiceListView.as_view(), name='service_list'),
    path('new/', ServiceCreateView.as_view(), name='service_create'),
    path('<int:pk>/', ServiceDetailView.as_view(), name='service_detail'),
    path('projects/', ProjectRequestListView.as_view(), name='project_list'),
    path('projects/new/', ProjectRequestCreateView.as_view(), name='project_create'),
]
