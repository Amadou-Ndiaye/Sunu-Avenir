from django.urls import path
from . import views

urlpatterns = [
    path('inscription/', views.inscription, name='inscription'),
    path('connexion/', views.connexion, name='connexion'),
    path('profil/', views.profil_etudiant, name='profil_etudiant'),
    path('modifier-profil/', views.modifier_profil, name='modifier_profil'),
    path('profil-entreprise/', views.profil_entreprise, name='profil_entreprise'),
    path('modifier-profil-entreprise/', views.modifier_profil_entreprise, name='modifier_profil_entreprise'),
    path('tableau-bord-etudiant/', views.tableau_bord_etudiant, name='tableau_bord_etudiant'),
    path('tableau-bord-entreprise/', views.tableau_bord_entreprise, name='tableau_bord_entreprise'),
    path('tableau-bord-admin/', views.tableau_bord_admin, name='tableau_bord_admin'),
    path('deconnexion/', views.deconnexion, name='deconnexion'),
]
