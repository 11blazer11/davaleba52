from celery import shared_task
import time
from django.core.mail import send_mail
from django.conf import settings

@shared_task
def delay_task(text):
    time.sleep(10)
    print(f"Message: {text}")


@shared_task
def send_email_task(email, subject):
    message = "Hello! This is a Celery email."

    send_mail(
        subject,
        message,
        settings.EMAIL_HOST_USER,
        [email],
        fail_silently=False,
    )