from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import FreelancerProfile, PortfolioItem, User


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        ('Roles', {'fields': ('is_freelancer', 'is_client')}),
    )


admin.site.register(FreelancerProfile)
admin.site.register(PortfolioItem)
