from django import forms
from .models import AcademicRequest

class AcademicRequestForm(forms.ModelForm):
    class Meta:
        model = AcademicRequest
        fields = ['title', 'description']