from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required

from .models import Offre
from utilisateur.models import Utilisateur, Entreprise, Etudiant
from django.utils import timezone
from django.db.models import Q


def liste_offres(request):
    offres = Offre.objects.all()

    # Fermer automatiquement les offres expirées
    for offre in offres:
        if offre.date_limite < timezone.localdate():
            offre.statut = "fermée"
            offre.save()

   # Récupérer les critères de recherche
    type_offre = request.GET.get('type', '').strip()
    secteur = request.GET.get('secteur', '').strip()
    localisation = request.GET.get('localisation', '').strip()

# Filtrer par type d'offre
    if type_offre:
        offres = offres.filter(type=type_offre)

# Filtrer par secteur de l'entreprise
    if secteur:
        offres = offres.filter(entreprise__secteur__icontains=secteur)

# Filtrer par localisation
    if localisation:
        offres = offres.filter(localisation__icontains=localisation)
    tableau_bord = None

    if request.user.is_authenticated:
        if request.user.is_staff:
            tableau_bord = 'tableau_bord_admin'
        else:
            try:
                utilisateur = Utilisateur.objects.get(email=request.user.email)

                if Entreprise.objects.filter(utilisateur=utilisateur).exists():
                    tableau_bord = 'tableau_bord_entreprise'

                elif Etudiant.objects.filter(utilisateur=utilisateur).exists():
                    tableau_bord = 'tableau_bord_etudiant'

            except Utilisateur.DoesNotExist:
                pass

    return render(request, 'offres/liste_offres.html', {
        'offres': offres,
        'tableau_bord': tableau_bord,
        'type_selectionne': type_offre,
        'secteur_selectionne': secteur,
        'localisation_selectionnee': localisation,
    })

@login_required(login_url='connexion')
def ajouter_offre(request):
    utilisateur = Utilisateur.objects.filter(email=request.user.email).first()

    if not utilisateur or not Entreprise.objects.filter(utilisateur=utilisateur).exists():
        return redirect('liste_offres')

    entreprise = Entreprise.objects.get(utilisateur=utilisateur)

    if request.method == 'POST':

        titre = request.POST.get('titre', '').strip()
        description = request.POST.get('description', '').strip()
        type_offre = request.POST.get('type', '').strip()
        localisation = request.POST.get('localisation', '').strip()
        date_limite = request.POST.get('date_limite', '').strip()

        if not titre or not description or not type_offre or not localisation or not date_limite:
            return render(request, 'offres/ajouter_offre.html', {
                'erreur': 'Tous les champs sont obligatoires.'
            })
        if date_limite < str(timezone.localdate()):
            return render(request, 'offres/ajouter_offre.html', {
                 'erreur': 'La date limite doit être dans le futur.'
       })

        Offre.objects.create(
            titre=titre,
            description=description,
            type=type_offre,
            localisation=localisation,
            date_limite=date_limite,
            entreprise=entreprise
        )

        return redirect('liste_offres')

    return render(request, 'offres/ajouter_offre.html')

@login_required(login_url='connexion')
def mes_offres(request):
    utilisateur = Utilisateur.objects.filter(email=request.user.email).first()

    if not utilisateur or not Entreprise.objects.filter(utilisateur=utilisateur).exists():
        return redirect('liste_offres')

    entreprise = Entreprise.objects.get(utilisateur=utilisateur)

    offres = Offre.objects.filter(entreprise=entreprise)

    return render(request, 'offres/mes_offres.html', {
        'offres': offres
    })

@login_required(login_url='connexion')
def fermer_offre(request, id):
    if request.method != 'POST':
        return redirect('mes_offres')

    utilisateur = Utilisateur.objects.filter(email=request.user.email).first()

    if not utilisateur or not Entreprise.objects.filter(utilisateur=utilisateur).exists():
        return redirect('liste_offres')

    entreprise = Entreprise.objects.get(utilisateur=utilisateur)

    offre = get_object_or_404(
        Offre,
        id=id,
        entreprise=entreprise
    )

    offre.statut = "fermée"
    offre.save()

    return redirect('mes_offres')

@login_required(login_url='connexion')
def modifier_offre(request, id):
    utilisateur = Utilisateur.objects.filter(email=request.user.email).first()

    if not utilisateur or not Entreprise.objects.filter(utilisateur=utilisateur).exists():
        return redirect('liste_offres')

    entreprise = Entreprise.objects.get(utilisateur=utilisateur)
    offre = get_object_or_404(Offre, id=id, entreprise=entreprise)

    if request.method == 'POST':

        titre = request.POST.get('titre', '').strip()
        description = request.POST.get('description', '').strip()
        type_offre = request.POST.get('type', '').strip()
        localisation = request.POST.get('localisation', '').strip()
        date_limite = request.POST.get('date_limite', '').strip()

        if not titre or not description or not type_offre or not localisation or not date_limite:
            return render(request, 'offres/modifier_offre.html', {
                'offre': offre,
                'erreur': 'Tous les champs sont obligatoires.'
            })
        if offre.statut == "ouverte" and date_limite < str(timezone.localdate()):

          return render(request, 'offres/modifier_offre.html', {
              'offre': offre,
              'erreur': 'La date limite doit être dans le futur.'
    })

        offre.titre = titre
        offre.description = description
        offre.type = type_offre
        offre.localisation = localisation
        offre.date_limite = date_limite

        offre.save()

        return redirect('mes_offres')

    return render(request, 'offres/modifier_offre.html', {
        'offre': offre
    })

@login_required(login_url='connexion')
def supprimer_offre(request, id):
    utilisateur = Utilisateur.objects.filter(email=request.user.email).first()

    if not utilisateur or not Entreprise.objects.filter(utilisateur=utilisateur).exists():
        return redirect('liste_offres')

    entreprise = Entreprise.objects.get(utilisateur=utilisateur)

    offre = get_object_or_404(Offre, id=id, entreprise=entreprise)

    if request.method == 'POST':
        offre.delete()
        return redirect('mes_offres')

    return render(request, 'offres/confirmer_suppression.html', {
        'offre': offre
    })