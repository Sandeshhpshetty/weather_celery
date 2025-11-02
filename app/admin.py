from django.contrib import admin
from .models import UserWeatherPreference

@admin.register(UserWeatherPreference)
class UserWeatherPreferenceAdmin(admin.ModelAdmin):
    list_display = ('user', 'city', 'cooldown_seconds')