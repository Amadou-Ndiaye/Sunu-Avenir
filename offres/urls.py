from django.urls import path
from . import views

urlpatterns =[
    path('', views.liste_offres, name='liste_offres'),
    path('ajouter/', views.ajouter_offre, name='ajouter_offre'),
    path('mes-offres/', views.mes_offres, name='mes_offres'),
    path('fermer/<int:id>/', views.fermer_offre, name='fermer_offre'),
    path('modifier/<int:id>/', views.modifier_offre, name='modifier_offre'),
    path('supprimer/<int:id>/', views.supprimer_offre, name='supprimer_offre'),
]