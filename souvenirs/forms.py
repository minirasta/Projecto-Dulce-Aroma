from django import forms
from souvenirs.models import Modelos_Souvenirs

class Modelos_SouvenirsForm(forms.ModelForm):
    class Meta:
        model = Modelos_Souvenirs
        fields = [
            "nombre",
            "nro_id",
            "email",
            "nro_stock"
        ]

        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'from-control'}),
            'nro_id': forms.NumberInput(attrs={'class': 'from-control'}),
            'nro_stock': forms.NumberInput(attrs={'class': 'from-control'}),
            'email': forms.EmailInput(attrs={'class': 'from-control'}),
#            'fecha_de_creacion': forms.DateInput(attrs={'class': 'from-control'})
        }