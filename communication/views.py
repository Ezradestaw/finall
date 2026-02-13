from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import DetailView, ListView
from .models import Conversation, Notification


class ConversationListView(LoginRequiredMixin, ListView):
    model = Conversation
    template_name = 'communication/conversation_list.html'
    context_object_name = 'conversations'

    def get_queryset(self):
        return self.request.user.conversations.all()


class ConversationDetailView(LoginRequiredMixin, DetailView):
    model = Conversation
    template_name = 'communication/conversation_detail.html'


class NotificationListView(LoginRequiredMixin, ListView):
    model = Notification
    template_name = 'communication/notification_list.html'
    context_object_name = 'notifications'

    def get_queryset(self):
        return Notification.objects.filter(user=self.request.user).order_by('-created_at')
