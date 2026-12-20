from django import forms
from .models import Property


class PropertyForm(forms.ModelForm):
    class Meta:
        model = Property
        fields = [
            'title',
            'location',
            'property_type',
            'rent',
            'bedrooms',
            'bathrooms',
            'amenities',
            'description',
            'image',
        ]
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
            'amenities': forms.TextInput(
                attrs={'placeholder': 'e.g. WiFi, Parking, AC'}
            ),
        }