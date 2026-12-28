from django.db import models

class Utilisateur(models.Model):
    nom = models.CharField(max_length=100)
    email = models.EmailField()
    age = models.IntegerField()

    def __str__(self):
        return self.nom
    

class Etudiant(models.Model):
    utilisateur = models.OneToOneField(
        Utilisateur, on_delete=models.CASCADE
    )

    formation = models.CharField(max_length=100)
    competences = models.TextField()

    def modifier_informations(self, formation, competences):

        if not formation or not formation.strip():
            return False

        if not competences or not competences.strip():
            return False

        self.formation = formation.strip()
        self.competences = competences.strip()

        return True
    
    @property
    def formation_actuelle(self):
        return self.formation

    @formation_actuelle.setter
    def formation_actuelle(self, nouvelle_formation):
        if not nouvelle_formation or not nouvelle_formation.strip():
            raise ValueError("La formation ne peut pas être vide.")

        self.formation = nouvelle_formation.strip()

    @property
    def competences_actuelles(self):
        return self.competences

    @competences_actuelles.setter
    def competences_actuelles(self, nouvelles_competences):
        if not nouvelles_competences or not nouvelles_competences.strip():
            raise ValueError("Les compétences ne peuvent pas être vides.")

        self.competences = nouvelles_competences.strip()    
    
class Entreprise(models.Model):
    utilisateur = models.OneToOneField(
        Utilisateur, on_delete=models.CASCADE)
        
    nom_entreprise = models.CharField(max_length=100)
    secteur = models.CharField(max_length=100)
    description = models.TextField()

    def __str__(self):
        return self.nom_entreprise