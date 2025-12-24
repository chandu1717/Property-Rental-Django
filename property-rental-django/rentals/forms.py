from django import forms
from .models import RentalRecord

class RentalForm(forms.ModelForm):
    class Meta:
        model = RentalRecord
        fields = ['property', 'rent', 'start_date']
        widgets = {
            'property': forms.Select(attrs={'class': 'form-control'}),
            'rent': forms.NumberInput(attrs={'class': 'form-control'}),
            'start_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
        }
