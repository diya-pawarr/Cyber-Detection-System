from django.db import models
from django.contrib.auth.models import User

class CrimeReport(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    description = models.TextField()
    ip_address = models.CharField(max_length=50)
    location = models.CharField(max_length=100)
    threat_type = models.CharField(max_length=100)
    severity = models.CharField(max_length=50)
    created_at = models.DateTimeField(auto_now_add=True)
    latitude = models.FloatField(null=True, blank=True)
    longitude = models.FloatField(null=True, blank=True)
    

    def __str__(self):
        return self.title