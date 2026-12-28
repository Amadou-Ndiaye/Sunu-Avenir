from django.urls import path
from . import views

urlpatterns = [
    path('postuler/<int:id>/', views.postuler, name='postuler'),
    path('mes-candidatures/', views.mes_candidatures, name='mes_candidatures'),
    path('recues/', views.candidatures_recues, name='candidatures_recues'),
    path('modifier-statut/<int:id>/', views.modifier_statut, name='modifier_statut'),
]