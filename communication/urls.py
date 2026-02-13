from django.urls import path
from .views import ConversationDetailView, ConversationListView, NotificationListView

app_name = 'communication'

urlpatterns = [
    path('', ConversationListView.as_view(), name='conversation_list'),
    path('<int:pk>/', ConversationDetailView.as_view(), name='conversation_detail'),
    path('notifications/', NotificationListView.as_view(), name='notification_list'),
]
