from django import forms
from .models import Destination

class DestinationForm(forms.ModelForm):
    class Meta:
        model = Destination
        fields = ['nom', 'pays', 'description', 'prix_depart', 'type_voyage', 'image', 'promotion', 'pourcentage_promo']
        widgets = {
            'nom': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Name of the destination'}),
            'pays': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Country'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Description'}),
            'prix_depart': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'placeholder': 'Price'}),
            'type_voyage': forms.Select(attrs={'class': 'form-control'}),
            'image': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Image file name (e.g., paris.jpg)'}),
            'promotion': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'pourcentage_promo': forms.NumberInput(attrs={'class': 'form-control', 'min': '0', 'max': '100', 'placeholder': 'Percentage'}),
        }