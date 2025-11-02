from celery import shared_task
from django.core.mail import send_mail
from django.utils import timezone
from django.conf import settings
from .models import UserWeatherPreference
import requests
from datetime import timedelta

OPENWEATHER_API_KEY = getattr(settings, 'OPENWEATHER_API_KEY', None)

def fetch_weather(city):
    if not OPENWEATHER_API_KEY:
        print("❌ OPENWEATHER_API_KEY not set in settings")
        return None

    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={OPENWEATHER_API_KEY}&units=metric"
    try:
        resp = requests.get(url, timeout=10)
        data = resp.json()
        main = data.get('weather', [{}])[0].get('main', 'Unknown')
        temp = data.get('main', {}).get('temp', 'N/A')
        return f"Condition: {main}, Temperature: {temp}°C"
    except Exception as e:
        print(f"⚠️ Failed to fetch weather for {city}: {e}")
        return None


@shared_task
def poll_and_notify():
    """Send weather emails for all users."""
    prefs = UserWeatherPreference.objects.select_related('user').all()
    for pref in prefs:
        user = pref.user
        weather = fetch_weather(pref.city)
        if weather:
            subject = f"🌤 Weather update for {pref.city}"
            message = f"Hello {user.username},\n\nCurrent weather in {pref.city}:\n{weather}\n\nBest,\nWeather Notifier"
            try:
                send_mail(subject, message, settings.DEFAULT_FROM_EMAIL, [user.email], fail_silently=False)
                print(f"✅ Sent weather email to {user.email}")
            except Exception as e:
                print(f"⚠️ Failed to send email to {user.email}: {e}")

@shared_task
def remind_stop_server():
    """Remind users every 30 seconds that they can stop the weather update."""
    prefs = UserWeatherPreference.objects.select_related('user').all()
    for pref in prefs:
        user = pref.user
        subject = "🛑 Stop Weather Update Reminder"
        message = (
            f"Hello {user.username},\n\n"
            "If you want to stop the weather update, please stop the server.\n\n"
            "This message is sent every 30 seconds as a reminder.\n\n"
            "— Weather Notifier System"
        )
        try:
            send_mail(subject, message, settings.DEFAULT_FROM_EMAIL, [user.email], fail_silently=False)
            print(f"📩 Reminder sent to {user.email}")
        except Exception as e:
            print(f"⚠️ Failed to send reminder to {user.email}: {e}")

@shared_task
def remind_to_change():
    """Remind users every 30 seconds that they can stop the weather update."""
    prefs = UserWeatherPreference.objects.select_related('user').all()
    for pref in prefs:
        user = pref.user
        subject = "🔄 Change Weather Update City"
        message = (
            f"Hello {user.username},\n\n"
            "If you want to change the weather update city, please update your preferences.\n\n"
            "This message is sent every 50 seconds as a reminder.\n\n"
            "— Weather Notifier System"
        )
        try:
            send_mail(subject, message, settings.DEFAULT_FROM_EMAIL, [user.email], fail_silently=False)
            print(f"📩 Reminder sent to {user.email}")
        except Exception as e:
            print(f"⚠️ Failed to send reminder to {user.email}: {e}")