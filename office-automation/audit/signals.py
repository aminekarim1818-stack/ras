from django.db.models.signals import post_save
from django.dispatch import receiver

from requests_app.models import Request


@receiver(post_save, sender=Request)
def request_created(sender, instance, created, **kwargs):

    if created:

        print("Request Created")