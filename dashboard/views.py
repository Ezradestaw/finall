from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Avg, Count, Sum
from django.shortcuts import render
from django.utils.decorators import method_decorator
from django.views.generic import TemplateView

from marketplace.models import Review, Service
from orders.models import Order
from payments.models import EscrowTransaction


class DashboardOverviewView(LoginRequiredMixin, TemplateView):
    template_name = 'dashboard/overview.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        user = self.request.user
        context['client_orders'] = Order.objects.filter(client=user).count()
        context['freelancer_orders'] = Order.objects.filter(freelancer=user).count()
        context['services'] = Service.objects.filter(freelancer=user).count()
        context['avg_rating'] = Review.objects.filter(freelancer=user).aggregate(Avg('rating'))['rating__avg'] or 0
        return context


@method_decorator(staff_member_required, name='dispatch')
class AdminAnalyticsView(TemplateView):
    template_name = 'dashboard/admin_analytics.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['total_orders'] = Order.objects.count()
        context['completed_orders'] = Order.objects.filter(status='completed').count()
        context['active_users'] = Order.objects.values('client').distinct().count() + Order.objects.values('freelancer').distinct().count()
        context['platform_revenue'] = sum(tx.platform_fee for tx in EscrowTransaction.objects.all())
        context['top_freelancers'] = (
            Review.objects.values('freelancer__username')
            .annotate(avg_rating=Avg('rating'), reviews_count=Count('id'))
            .order_by('-avg_rating')[:10]
        )
        return context


def monetization_plan(request):
    return render(request, 'dashboard/monetization_plan.html')
