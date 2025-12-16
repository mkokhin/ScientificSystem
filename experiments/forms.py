from django import forms
from .models import Experiment

class ExperimentForm(forms.ModelForm):
    class Meta:
        model = Experiment
        exclude = ['user', 'created_at', 'updated_at']