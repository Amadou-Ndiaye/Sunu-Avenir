from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone

from .models import Candidature
from offres.models import Offre
from utilisateur.models import Utilisateur, Etudiant, Entreprise

@login_required(login_url='connexion')
def postuler(request, id):
    if request.method != 'POST':
        return redirect('liste_offres')

    utilisateur = Utilisateur.objects.filter(email=request.user.email).first()

    if not utilisateur or not Etudiant.objects.filter(utilisateur=utilisateur).exists():
        return redirect('liste_offres')

    etudiant = Etudiant.objects.get(utilisateur=utilisateur)

    offre = get_object_or_404(Offre, id=id)

    if offre.date_limite < timezone.localdate():
       offre.statut = "fermée"
       offre.save()

    if offre.statut != 'ouverte':
       messages.warning(request, "Cette offre n'est plus disponible.")
       return redirect('liste_offres')
    
    candidature, cree = Candidature.objects.get_or_create(
        etudiant=etudiant,
        offre=offre
    )

    if cree:
        messages.success(request, "Votre candidature a été envoyée avec succès !")
    else:
        messages.warning(request, "Vous avez déjà postulé à cette offre.")

    return redirect('liste_offres')

@login_required(login_url='connexion')
def mes_candidatures(request):

    utilisateur = Utilisateur.objects.filter(email=request.user.email).first()

    if not utilisateur or not Etudiant.objects.filter(utilisateur=utilisateur).exists():
        return redirect('liste_offres')

    etudiant = Etudiant.objects.get(utilisateur=utilisateur)

    candidatures = Candidature.objects.filter(etudiant=etudiant)

    return render(request, 'candidatures/mes_candidatures.html', {
        'candidatures': candidatures
    })

@login_required(login_url='connexion')
def candidatures_recues(request):

    utilisateur = Utilisateur.objects.filter(email=request.user.email).first()

    if not utilisateur or not Entreprise.objects.filter(utilisateur=utilisateur).exists():
        return redirect('liste_offres')

    entreprise = Entreprise.objects.get(utilisateur=utilisateur)

    offres = Offre.objects.filter(entreprise=entreprise)

    candidatures = Candidature.objects.filter(
        offre__in=offres
    )

    return render(request, 'candidatures/candidatures_recues.html', {
        'candidatures': candidatures
    })

@login_required(login_url='connexion')
def modifier_statut(request, id):
    if request.method != 'POST':
        return redirect('candidatures_recues')

    utilisateur = Utilisateur.objects.filter(email=request.user.email).first()

    if not utilisateur or not Entreprise.objects.filter(utilisateur=utilisateur).exists():
        return redirect('liste_offres')

    entreprise = Entreprise.objects.get(utilisateur=utilisateur)

    candidature = get_object_or_404(
        Candidature,
        id=id,
        offre__entreprise=entreprise
    )

    if request.method == 'POST':
        statut = request.POST.get('statut')

        if statut in ['acceptée', 'refusée']:
           candidature.statut = statut
           candidature.save()

           messages.success(request, "Le statut de la candidature a été modifié.")

        else:
           messages.error(request, "Statut invalide.")

    return redirect('candidatures_recues')