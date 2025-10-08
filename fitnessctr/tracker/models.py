from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

class wellness(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    weight = models.FloatField()
    date_added = models.DateField(default=timezone.now)

    def __str__(self):
        return f"{self.user.username} - {self.weight} kg on {self.date_added}"
