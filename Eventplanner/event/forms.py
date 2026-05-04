from django import forms
from django.contrib.auth.models import User
from django.forms import ModelForm
from.models import EventVideo

class EventVideoForm(ModelForm):

    class Meta:
        
        model=EventVideo
        fields=['event_name','description','video']

class UserForm(ModelForm):

    class Meta:
        
        model=User
        fields=['username','email','password']
