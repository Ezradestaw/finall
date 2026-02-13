from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import ListView
from .models import EscrowTransaction, WithdrawalRequest


class EscrowListView(LoginRequiredMixin, ListView):
    model = EscrowTransaction
    template_name = 'dashboard/escrow_list.html'
    context_object_name = 'transactions'

    def get_queryset(self):
        return EscrowTransaction.objects.filter(client=self.request.user) | EscrowTransaction.objects.filter(
            freelancer=self.request.user
        )


class WithdrawalListView(LoginRequiredMixin, ListView):
    model = WithdrawalRequest
    template_name = 'dashboard/withdrawal_list.html'
    context_object_name = 'withdrawals'

    def get_queryset(self):
        return WithdrawalRequest.objects.filter(freelancer=self.request.user)
