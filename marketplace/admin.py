from django.contrib import admin
from .models import Category, ProjectRequest, Proposal, Review, Service, ServiceImage, SubCategory

admin.site.register(Category)
admin.site.register(SubCategory)
admin.site.register(Service)
admin.site.register(ServiceImage)
admin.site.register(ProjectRequest)
admin.site.register(Proposal)
admin.site.register(Review)
