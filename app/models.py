from django.db import models
from django.contrib.auth.models import User

class UserWeatherPreference(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    city = models.CharField(max_length=100)
    cooldown_seconds = models.IntegerField(default=30)  # ⏱️ Wait 30 seconds before sending again

    def __str__(self):
        return f" {self.user.username} - {self.city} "