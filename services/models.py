from django.db import models

class Service(models.Model):
    SERVICE_TYPES = [
        ('consultation', 'استشارة'),
        ('checkup', 'كشف'),
        ('followup', 'متابعة'),
        ('procedure', 'عملية بسيطة'),
    ]

    name = models.CharField(max_length=100)
    service_type = models.CharField(max_length=50, choices=SERVICE_TYPES)
    duration_minutes = models.PositiveIntegerField(default=30)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    requirements = models.TextField(blank=True)

    def __str__(self):
        return self.name