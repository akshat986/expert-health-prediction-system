"""
Celery configuration for Health Prediction System.
"""

import os
from celery import Celery
from celery.schedules import crontab

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')

app = Celery('health_prediction')

# Load config from Django settings
app.config_from_object('django.conf:settings', namespace='CELERY')

# Auto-discover tasks from all registered Django apps
app.autodiscover_tasks()

# Periodic Tasks
app.conf.beat_schedule = {
    'cleanup-predictions-daily': {
        'task': 'predictions.tasks.cleanup_old_predictions',
        'schedule': crontab(hour=0, minute=0),
    },
    'generate-health-reports-weekly': {
        'task': 'patients.tasks.generate_weekly_health_reports',
        'schedule': crontab(hour=0, minute=0, day_of_week=0),
    },
}

@app.task(bind=True)
def debug_task(self):
    print(f'Request: {self.request!r}')
