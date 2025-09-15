from django.contrib import admin
from .models import Appointment

@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ('patient', 'doctor', 'service', 'date', 'status', 'source')
    list_filter = ('status', 'source', 'date')
    search_fields = ('patient__user__username', 'doctor__user__username')