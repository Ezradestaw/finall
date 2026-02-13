from django.contrib import admin
from .models import Deliverable, Milestone, Order

admin.site.register(Order)
admin.site.register(Milestone)
admin.site.register(Deliverable)
