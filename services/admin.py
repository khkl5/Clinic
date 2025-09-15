from django.contrib import admin
from .models import Service

@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('name', 'service_type', 'duration_minutes', 'price')
    list_filter = ('service_type',)
    search_fields = ('name',)