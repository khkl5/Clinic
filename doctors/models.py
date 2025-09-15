from django.db import models
from core.models import User

class Doctor(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='doctor_profile')
    specialty = models.CharField(max_length=100)
    license_number = models.CharField(max_length=50, unique=True)
    phone = models.CharField(max_length=20, blank=True)
    email = models.EmailField(blank=True)
    availability = models.TextField(help_text="مثال: السبت-الخميس من 9 صباحًا إلى 5 مساءً", blank=True)
    off_days = models.TextField(blank=True)

    def __str__(self):
        return f"د. {self.user.get_full_name()}"