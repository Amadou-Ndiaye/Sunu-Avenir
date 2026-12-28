from django.db import transaction
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, authenticate, logout

from .models import Utilisateur, Etudiant, Entreprise
from candidatures.models import Candidature
from offres.models import Offre

def inscription(request):

    if request.method == 'POST':
        
        nom = request.POST.get('nom')
        email = request.POST.get('email')
        mot_de_passe = request.POST.get('mot_de_passe')
        age = request.POST.get('age')
        if not nom or not email or not mot_de_passe or not age:
            return render(request, 'utilisateur/inscription.html', {
             'erreur': 'Tous les champs obligatoires doivent être remplis.'
             })
        profil = request.POST.get('profil') 
        formation = request.POST.get('formation')
        competences = request.POST.get('competences')
    
        nom_entreprise = request.POST.get('nom_entreprise')
        secteur = request.POST.get('secteur')
        description = request.POST.get('description')

        if not nom or not email or not mot_de_passe or not age:
            return render(request, 'utilisateur/inscription.html')
        if User.objects.filter(username=email).exists():
          return render(request, 'utilisateur/inscription.html', {
           'erreur': 'Cette adresse email est déjà utilisée.'
         })
        if age and not age.isdigit():
           return render(request, 'utilisateur/inscription.html', {
            'erreur': 'Veuillez saisir un âge valide.'
        })
        if profil not in ['etudiant', 'entreprise']:
          return render(request, 'utilisateur/inscription.html', {
           'erreur': 'Veuillez choisir un type de compte valide.'
        })
        if profil == 'etudiant' and (not formation or not competences):
          return render(request, 'utilisateur/inscription.html', {
           'erreur': 'La formation et les compétences sont obligatoires.'
       })

        if profil == 'entreprise' and (not nom_entreprise or not secteur or not description):
          return render(request, 'utilisateur/inscription.html', {
        'erreur': "Tous les champs de l'entreprise sont obligatoires."
       })
        with transaction.atomic():

            utilisateur_auth = User.objects.create_user(
                username=email,
                email=email,
                password=mot_de_passe
            )

            utilisateur = Utilisateur.objects.create(
                nom=nom,
                email=email,
                age=age
            )

            if profil == 'etudiant':
                Etudiant.objects.create(
                    utilisateur=utilisateur,
                    formation=formation,
                    competences=competences
                )

            elif profil == 'entreprise':
                Entreprise.objects.create(
                    utilisateur=utilisateur,
                    nom_entreprise=nom_entreprise,
                    secteur=secteur,
                    description=description
                )

        login(request, utilisateur_auth)
        return redirect('liste_offres')

    return render(request, 'utilisateur/inscription.html')

def connexion(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        mot_de_passe = request.POST.get('mot_de_passe')
        utilisateur = authenticate(
            request,
            username=email,
            password=mot_de_passe
        )

        if utilisateur is not None:
            login(request, utilisateur)
            return redirect(request.GET.get('next') or 'liste_offres')
        else:
            return render(request, 'utilisateur/connexion.html')

    return render(request, 'utilisateur/connexion.html')

def deconnexion(request):
    if request.method == 'POST':
        logout(request)
    return redirect('liste_offres')

@login_required(login_url='connexion')
def profil_etudiant(request):
    utilisateur = Utilisateur.objects.filter(email=request.user.email).first()

    if not utilisateur or not Etudiant.objects.filter(utilisateur=utilisateur).exists():
        return redirect('liste_offres')

    etudiant = Etudiant.objects.get(utilisateur=utilisateur)

    return render(request, 'utilisateur/profil_etudiant.html', {
        'utilisateur': utilisateur,
        'etudiant': etudiant
    })

@login_required(login_url='connexion')
def modifier_profil(request):
    utilisateur = Utilisateur.objects.filter(email=request.user.email).first()

    if not utilisateur or not Etudiant.objects.filter(utilisateur=utilisateur).exists():
        return redirect('liste_offres')

    etudiant = Etudiant.objects.get(utilisateur=utilisateur)

    if request.method == 'POST':
        resultat = etudiant.modifier_informations(
            request.POST.get('formation'),
            request.POST.get('competences')
        )

        if resultat:
            etudiant.save()
            return redirect('profil_etudiant')

        return render(request, 'utilisateur/modifier_profil.html', {
            'etudiant': etudiant,
            'erreur': 'La formation et les compétences sont obligatoires.'
        })

    return render(request, 'utilisateur/modifier_profil.html', {
        'etudiant': etudiant
    })

@login_required(login_url='connexion')
def profil_entreprise(request):

    utilisateur = Utilisateur.objects.filter(email=request.user.email).first()

    if not utilisateur or not Entreprise.objects.filter(utilisateur=utilisateur).exists():
        return redirect('liste_offres')

    entreprise = Entreprise.objects.get(utilisateur=utilisateur)

    return render(request, 'utilisateur/profil_entreprise.html', {
        'entreprise': entreprise
    })

@login_required(login_url='connexion')
def modifier_profil_entreprise(request):

    utilisateur = Utilisateur.objects.filter(email=request.user.email).first()

    if not utilisateur or not Entreprise.objects.filter(utilisateur=utilisateur).exists():
        return redirect('liste_offres')

    entreprise = Entreprise.objects.get(utilisateur=utilisateur)

    if request.method == 'POST':

        nom_entreprise = request.POST.get('nom_entreprise')
        secteur = request.POST.get('secteur')
        description = request.POST.get('description')

        if not nom_entreprise or not nom_entreprise.strip() or not secteur or not secteur.strip() or not description or not description.strip():

            return render(request, 'utilisateur/modifier_profil_entreprise.html', {
                'entreprise': entreprise,
                'erreur': 'Tous les champs sont obligatoires.'
            })

        entreprise.nom_entreprise = nom_entreprise.strip()
        entreprise.secteur = secteur.strip()
        entreprise.description = description.strip()

        entreprise.save()

        return redirect('profil_entreprise')

    return render(request, 'utilisateur/modifier_profil_entreprise.html', {
        'entreprise': entreprise
    })
@login_required(login_url='connexion')
def tableau_bord_etudiant(request):

    utilisateur = Utilisateur.objects.filter(email=request.user.email).first()

    if not utilisateur or not Etudiant.objects.filter(utilisateur=utilisateur).exists():
        return redirect('liste_offres')

    etudiant = Etudiant.objects.get(utilisateur=utilisateur)

    candidatures = Candidature.objects.filter(etudiant=etudiant)

    total_candidatures = candidatures.count()

    candidatures_acceptees = candidatures.filter(statut='acceptée').count()

    candidatures_refusees = candidatures.filter(statut='refusée').count()

    offres_disponibles = Offre.objects.filter(statut='ouverte').count()

    return render(request, 'utilisateur/tableau_bord_etudiant.html', {
        'total_candidatures': total_candidatures,
        'candidatures_acceptees': candidatures_acceptees,
        'candidatures_refusees': candidatures_refusees,
        'offres_disponibles': offres_disponibles
    })
@login_required(login_url='connexion')
def tableau_bord_entreprise(request):

    utilisateur = Utilisateur.objects.filter(email=request.user.email).first()

    if not utilisateur or not Entreprise.objects.filter(utilisateur=utilisateur).exists():
        return redirect('liste_offres')

    entreprise = Entreprise.objects.get(utilisateur=utilisateur)
    offres = Offre.objects.filter(entreprise=entreprise)

    total_offres = offres.count()

    candidatures = Candidature.objects.filter(offre__in=offres)

    total_candidatures = candidatures.count()

    candidatures_acceptees = candidatures.filter(statut='acceptée').count()

    candidatures_en_attente = candidatures.filter(statut='soumise').count()

    return render(request, 'utilisateur/tableau_bord_entreprise.html', {
        'total_offres': total_offres,
        'total_candidatures': total_candidatures,
        'candidatures_acceptees': candidatures_acceptees,
        'candidatures_en_attente': candidatures_en_attente
    })

@login_required(login_url='connexion')
def tableau_bord_admin(request):

    if not request.user.is_staff:
        return redirect('connexion')

    total_utilisateurs = Utilisateur.objects.count()
    total_etudiants = Etudiant.objects.count()
    total_entreprises = Entreprise.objects.count()
    total_offres = Offre.objects.count()
    total_candidatures = Candidature.objects.count()

    return render(request, 'utilisateur/tableau_bord_admin.html', {
        'total_utilisateurs': total_utilisateurs,
        'total_etudiants': total_etudiants,
        'total_entreprises': total_entreprises,
        'total_offres': total_offres,
        'total_candidatures': total_candidatures,
    })

