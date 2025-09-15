from django.db import models
from core.models import User

class Patient(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='patient_profile')
    age = models.PositiveIntegerField(null=True, blank=True)
    gender = models.CharField(max_length=10, choices=[('male', 'Male'), ('female', 'Female')], blank=True)
    phone = models.CharField(max_length=20, blank=True)
    email = models.EmailField(blank=True)
    insurance = models.CharField(max_length=100, blank=True)
    medical_history = models.TextField(blank=True)

    def __str__(self):
        return self.user.get_full_name() or self.user.username