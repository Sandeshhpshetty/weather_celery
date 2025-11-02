import os
from celery import Celery

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'project.settings')

app = Celery('project')
app.config_from_object('django.conf:settings', namespace='CELERY')
app.autodiscover_tasks()

app.conf.beat_schedule = {
    'weather-every-10-seconds': {
        'task': 'app.tasks.poll_and_notify',
        'schedule': 10.0,
    },
    'reminder-every-30-seconds': {
        'task': 'app.tasks.remind_stop_server',
        'schedule': 30.0,
    },
    'update-city-every-50-seconds': {
        'task': 'app.tasks.remind_to_change',
        'schedule': 50.0,
    },
}
