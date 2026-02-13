from django.contrib import admin
from .models import EscrowTransaction, WithdrawalRequest

admin.site.register(EscrowTransaction)
admin.site.register(WithdrawalRequest)
