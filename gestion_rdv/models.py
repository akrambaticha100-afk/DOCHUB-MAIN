from django.db import models
from django.contrib.auth.models import User

class Specialite(models.Model):
    nom = models.CharField(max_length=100)

    def __str__(self):
        return self.nom

class Medecin(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    specialite = models.ForeignKey(Specialite, on_delete=models.SET_NULL, null=True)
    telephone = models.CharField(max_length=15)
    adresse = models.TextField()

    def __str__(self):
        return f"Dr. {self.user.last_name}"

class Patient(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    date_naissance = models.DateField()
    telephone = models.CharField(max_length=15)

    def __str__(self):
        return f"{self.user.first_name} {self.user.last_name}"

class RendezVous(models.Model):
    STATUT_CHOICES = [
        ('PRV', 'Prévu'),
        ('ANN', 'Annulé'),
        ('TER', 'Terminé'),
    ]
    
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    medecin = models.ForeignKey(Medecin, on_delete=models.CASCADE)
    date = models.DateField()
    heure = models.TimeField()
    motif = models.TextField(blank=True)
    statut = models.CharField(max_length=3, choices=STATUT_CHOICES, default='PRV')

    class Meta:
        unique_together = ('medecin', 'date', 'heure') # Empêche deux RDV en même temps pour un médecin

    def __str__(self):
        return f"RDV: {self.patient} avec {self.medecin} le {self.date}"