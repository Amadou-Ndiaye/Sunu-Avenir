
from django.db import models

from utilisateur.models import Etudiant
from offres.models import Offre

class Candidature(models.Model):
    etudiant = models.ForeignKey(
        Etudiant,
        on_delete=models.CASCADE
    )

    offre = models.ForeignKey(
        Offre,
        on_delete=models.CASCADE
    )
    date_candidature = models.DateTimeField(auto_now_add=True)
    statut = models.CharField(
        max_length=30,
        default="soumise"
    )

    def __str__(self):
        return self.etudiant.utilisateur.nom + " - " + self.offre.titre

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['etudiant','offre'],
                name = 'unique_candidature'
            )
        ]