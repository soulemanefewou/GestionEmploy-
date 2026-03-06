from django import forms
from .models import Employe

class EmployeForm(forms.ModelForm):
    class Meta:
        model = Employe
        fields = ['nom', 'email', 'post', 'salaire']
        widgets = {
            'nom': forms.TextInput(attrs={
                'class': 'input w-full',
                'placeholder': 'Nom '
                }),
            'email': forms.EmailInput(attrs={
                'class': 'input w-full',
                'placeholder': 'Email '
                }),
            'post': forms.TextInput(attrs={
                'class': 'input w-full',
                'placeholder': 'Post '
                }),
            'salaire': forms.NumberInput(attrs={
                'class': 'input w-full',
                'placeholder': 'Salaire '
                }),
        }