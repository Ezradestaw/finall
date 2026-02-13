from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Q
from django.views.generic import CreateView, DetailView, ListView

from .forms import ProjectRequestForm, ServiceForm
from .models import Category, ProjectRequest, Service


class ServiceListView(ListView):
    model = Service
    template_name = 'marketplace/service_list.html'
    context_object_name = 'services'
    paginate_by = 12

    def get_queryset(self):
        queryset = Service.objects.filter(is_active=True).select_related('category', 'freelancer')
        q = self.request.GET.get('q')
        category = self.request.GET.get('category')
        max_price = self.request.GET.get('max_price')

        if q:
            queryset = queryset.filter(Q(title__icontains=q) | Q(tags__icontains=q) | Q(description__icontains=q))
        if category:
            queryset = queryset.filter(category__slug=category)
        if max_price:
            queryset = queryset.filter(price__lte=max_price)

        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categories'] = Category.objects.all()
        return context


class ServiceDetailView(DetailView):
    model = Service
    template_name = 'marketplace/service_detail.html'


class ServiceCreateView(LoginRequiredMixin, CreateView):
    form_class = ServiceForm
    template_name = 'marketplace/service_form.html'

    def form_valid(self, form):
        form.instance.freelancer = self.request.user
        return super().form_valid(form)

    def get_success_url(self):
        return f'/services/{self.object.pk}/'


class ProjectRequestCreateView(LoginRequiredMixin, CreateView):
    form_class = ProjectRequestForm
    template_name = 'marketplace/project_form.html'

    def form_valid(self, form):
        form.instance.client = self.request.user
        return super().form_valid(form)

    def get_success_url(self):
        return '/dashboard/'


class ProjectRequestListView(ListView):
    model = ProjectRequest
    template_name = 'marketplace/project_list.html'
    context_object_name = 'projects'

    def get_queryset(self):
        return ProjectRequest.objects.filter(is_open=True).order_by('-created_at')
