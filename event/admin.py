
from django.contrib import admin

from event.models import Event

from event.models import EventRegistration

from event.models import EventResult




# Register your models here.

admin.site.register(Event)
admin.site.register(EventRegistration)
admin.site.register(EventResult)
