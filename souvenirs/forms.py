from django import forms
from .models import Modelos_Souvenirs, Cliente

class SouvenirForm(forms.ModelForm):
    class Meta:
        model = Modelos_Souvenirs
        fields = "__all__"

class ClienteForm(forms.ModelForm):
    class Meta:
        model = Cliente
        fields = ["nombre", "email", "telefono"]

