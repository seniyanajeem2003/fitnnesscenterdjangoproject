from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import wellness

class SignUpForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']

class WeightEntryForm(forms.ModelForm):
    class Meta:
        model = wellness
        fields = ['weight']
