
from django.db import models

from django.conf import settings


from django.utils import timezone


# Create your models here.


class Event(models.Model):
    title = models.CharField(max_length=256, unique=True)
    description = models.TextField(null=True, blank=True)
    registration_closes_at = models.DateTimeField()
    starts_at = models.DateTimeField()
    ends_at = models.DateTimeField()
    img = models.ImageField(upload_to="pic")
    status = models.CharField(max_length=20, default='Not Updated')  # Status field

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Event"
        verbose_name_plural = "Events"


class EventRegistration(models.Model):
    event = models.ForeignKey('Event', on_delete=models.CASCADE)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    registration_date = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f'{self.user.username} registered for {self.event.title}'

    class Meta:
        verbose_name = "Event Registration"
        verbose_name_plural = "Event Registrations"


class EventResult(models.Model):
    event = models.ForeignKey('Event', on_delete=models.CASCADE)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    position = models.CharField(max_length=20, default='first')  # Default value provided

    def __str__(self):
        return f'Result for {self.event.title} by {self.user.username}'

    class Meta:
        verbose_name = "Event Result"
        verbose_name_plural = "Event Results"