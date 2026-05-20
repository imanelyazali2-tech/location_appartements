from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import FormulaireInscription, FormulaireConnexion, FormulaireProfil


def inscription(request):
    if request.method == 'POST':
        form = FormulaireInscription(request.POST, request.FILES)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Inscription réussie !")
            return redirect('accueil')
    else:
        form = FormulaireInscription()
    return render(request, 'accounts/inscription.html', {'form': form})


def connexion(request):
    if request.method == 'POST':
        form = FormulaireConnexion(request.POST)
        if form.is_valid():
            user = authenticate(
                request,
                username=form.cleaned_data['username'],
                password=form.cleaned_data['password']
            )
            if user:
                login(request, user)
                return redirect('accueil')
            else:
                messages.error(request, "Identifiants incorrects.")
    else:
        form = FormulaireConnexion()
    return render(request, 'accounts/connexion.html', {'form': form})


def deconnexion(request):
    logout(request)
    return redirect('connexion')


@login_required
def profil(request):
    if request.method == 'POST':
        form = FormulaireProfil(request.POST, request.FILES, instance=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, "Profil mis à jour !")
            return redirect('profil')
    else:
        form = FormulaireProfil(instance=request.user)
    return render(request, 'accounts/profil.html', {'form': form})


from django.shortcuts import render

# Create your views here.
