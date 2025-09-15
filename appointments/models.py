from django.db import models
from patients.models import Patient
from doctors.models import Doctor
from services.models import Service

class Appointment(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
        ('no_show', 'No-show'),
    ]

    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='appointments')
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE, related_name='appointments')
    service = models.ForeignKey(Service, on_delete=models.CASCADE, related_name='appointments')
    date = models.DateTimeField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    source = models.CharField(max_length=20, choices=[('online', 'Online'), ('reception', 'Reception')], default='reception')
    notes = models.TextField(blank=True)

    def __str__(self):
        return f"{self.patient} مع {self.doctor} في {self.date.strftime('%Y-%m-%d %H:%M')}"