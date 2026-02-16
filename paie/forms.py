from django import forms
from .models import Employe, BulletinPaie

class EmployeForm(forms.ModelForm):
    class Meta:
        model = Employe
        fields = '__all__'  # ou spécifie les champs

class BulletinPaieForm(forms.ModelForm):
    class Meta:
        model = BulletinPaie
        fields = '__all__'  # ou spécifie les champs