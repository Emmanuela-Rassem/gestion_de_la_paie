from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required, permission_required
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib import messages
from django.http import HttpResponse
from django.contrib.auth import authenticate, login, logout
from .models import Employe, BulletinPaie
from .forms import EmployeForm, BulletinPaieForm

# Create your views here.
@staff_member_required
def liste_employes(request):
    employes = Employe.objects.filter(actif=True)
    return render(request, 'paie/liste_employes.html', {
        'employes': employes
    })

@staff_member_required
def detail_employe(request, pk):
    employe = get_object_or_404(Employe, pk=pk)
    bulletins = employe.bulletins.all().order_by('-annee', '-mois')
    return render(request, 'paie/detail_employe.html', {
        'employe': employe,
        'bulletins': bulletins
    })

@staff_member_required
@permission_required('gestion_paie.add_employe', raise_exception=True)
def ajouter_employe(request):
    if request.method == 'POST':
        form = EmployeForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Employé ajouté avec succès!")
            return redirect('liste_employes')
    else:
        form = EmployeForm()
    return render(request, 'paie/employe_form.html', {
        'form': form,
        'titre': 'Ajouter un employé'
    })

@staff_member_required
def liste_bulletins(request):
    bulletins = BulletinPaie.objects.all().select_related('employe')
    return render(request, 'paie/liste_bulletins.html', {
        'bulletins': bulletins
    })

@staff_member_required
def generer_bulletin(request, employe_pk):
    employe = get_object_or_404(Employe, pk=employe_pk)
    if request.method == 'POST':
        form = BulletinPaieForm(request.POST)
        if form.is_valid():
            bulletin = form.save(commit=False)
            bulletin.employe = employe
            bulletin.save()
            messages.success(request, "Bulletin généré avec succès!")
            return redirect('paie:detail_employe', pk=employe.pk)
    else:
        form = BulletinPaieForm(initial={
            'salaire_base': employe.salaire_base
        })
    return render(request, 'paie/bulletin_form.html', {
        'form': form,
        'employe': employe,
        'titre': f'Générer bulletin pour {employe}'
    })


def login_view(request):
    if request.user.is_authenticated:
        return redirect('paie:accueil')
    
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            messages.success(request, f'Bienvenue {username}!')
            return redirect('paie:accueil')
        else:
            messages.error(request, 'Nom d\'utilisateur ou mot de passe incorrect.')
    return render(request, 'paie/login.html')

def logout_view(request):
    logout(request)
    messages.success(request, 'Vous avez été déconnecté avec succès.')
    return redirect('paie:login')

# AJOUTEZ CETTE FONCTION
@login_required
def accueil(request):
    """Page d'accueil après connexion"""
    return render(request, 'paie/accueil.html')