from django.views.generic import TemplateView
from marketplace.models import Category, Service


class HomeView(TemplateView):
    template_name = 'home.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categories'] = Category.objects.all()[:8]
        context['featured_services'] = Service.objects.filter(is_featured=True, is_active=True)[:6]
        context['recent_services'] = Service.objects.filter(is_active=True).order_by('-created_at')[:6]
        return context
