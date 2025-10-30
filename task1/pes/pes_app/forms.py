from django import forms
from .models import Plik
from django.forms import ModelForm

class PlikForm(ModelForm):
    class Meta:
        model=Plik
        fields='__all__'