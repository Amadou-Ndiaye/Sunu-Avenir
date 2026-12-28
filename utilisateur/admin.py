
from django.contrib import admin
from .models import Utilisateur, Etudiant, Entreprise

admin.site.register(Utilisateur)
admin.site.register(Etudiant)
admin.site.register(Entreprise)

