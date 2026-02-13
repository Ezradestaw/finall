from django.urls import path
from .views import EscrowListView, WithdrawalListView

app_name = 'payments'

urlpatterns = [
    path('escrow/', EscrowListView.as_view(), name='escrow_list'),
    path('withdrawals/', WithdrawalListView.as_view(), name='withdrawal_list'),
]
