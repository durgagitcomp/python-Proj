from django import forms
from .models import home

class home(forms.ModelForm):
    class Meta:
        model= home
        fields= ["user", "email", "mobile", "comment"]
