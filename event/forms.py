

from django import forms
from django.contrib.auth.models import User
from .models import Event, EventRegistration, EventResult


class EventForm(forms.ModelForm):
    class Meta:
        model = Event
        fields = ['title', 'description', 'registration_closes_at', 'starts_at', 'ends_at', 'img']


    def __init__(self, *args, **kwargs):
        super(EventForm, self).__init__(*args, **kwargs)
        self.fields['registration_closes_at'].widget.attrs.update({'class': 'form-control datetimepicker-input'})
        self.fields['starts_at'].widget.attrs.update({'class': 'form-control datetimepicker-input'})
        self.fields['ends_at'].widget.attrs.update({'class': 'form-control datetimepicker-input'})




class EventRegistrationForm(forms.ModelForm):
    class Meta:
        model = EventRegistration
        fields = []

    def __init__(self, *args, **kwargs):
        super(EventRegistrationForm, self).__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            field.widget.attrs['readonly'] = True



class ResultEntryForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        participants = kwargs.pop('participants', None)
        super(ResultEntryForm, self).__init__(*args, **kwargs)
        if participants:
            self.fields['user'].queryset = participants

    class Meta:
        model = EventResult
        fields = ['event', 'user', 'position']
        widgets = {
            'event': forms.TextInput(attrs={'readonly': 'readonly'}),
            'user': forms.Select(attrs={'readonly': 'readonly'}),
        }


class PositionForm(forms.ModelForm):
    class Meta:
        model = EventResult
        fields = ['position']