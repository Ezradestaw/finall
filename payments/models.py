from decimal import Decimal
from django.conf import settings
from django.db import models


class EscrowTransaction(models.Model):
    GATEWAY_CHOICES = [('stripe', 'Stripe'), ('paypal', 'PayPal'), ('telebirr', 'Telebirr')]
    order = models.OneToOneField('orders.Order', on_delete=models.CASCADE, related_name='escrow')
    client = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='escrow_payments')
    freelancer = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='escrow_payouts')
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    platform_fee_percent = models.DecimalField(max_digits=5, decimal_places=2, default=Decimal('10.00'))
    gateway = models.CharField(max_length=20, choices=GATEWAY_CHOICES, default='stripe')
    is_released = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    @property
    def platform_fee(self):
        return (self.amount * self.platform_fee_percent) / Decimal('100')

    @property
    def freelancer_amount(self):
        return self.amount - self.platform_fee


class WithdrawalRequest(models.Model):
    STATUS_CHOICES = [('pending', 'Pending'), ('approved', 'Approved'), ('rejected', 'Rejected')]
    freelancer = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='withdrawal_requests')
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    method = models.CharField(max_length=50, help_text='Bank account, PayPal, Telebirr, etc.')
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)
