from django.db import models
from utilisateur.models import Entreprise

class Offre(models.Model):
    titre = models.CharField(max_length=150)
    description = models.TextField()
    type = models.CharField(max_length=30)
    localisation = models.CharField(max_length=100)
    date_publication = models.DateField(auto_now_add=True)
    date_limite = models.DateField()
    entreprise = models.ForeignKey(
        Entreprise,
        on_delete=models.CASCADE
    )
    statut = models.CharField(max_length=20, default="ouverte")

    def __str__(self):
        return self.titre

