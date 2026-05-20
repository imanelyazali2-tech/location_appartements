from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import Utilisateur

class FormulaireInscription(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = Utilisateur
        fields = ['username', 'email', 'password1', 'password2',
                  'role', 'telephone', 'photo_profil']

class FormulaireConnexion(forms.Form):
    username = forms.CharField(label="Nom d'utilisateur")
    password = forms.CharField(widget=forms.PasswordInput, label="Mot de passe")

class FormulaireProfil(forms.ModelForm):
    class Meta:
        model = Utilisateur
        fields = ['first_name', 'last_name', 'email', 'telephone',
                  'photo_profil', 'bio']