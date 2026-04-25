from django.contrib import admin
from .models import Specialite, Medecin, Patient, RendezVous

# Ces classes permettent de personnaliser l'affichage pour un rendu plus professionnel
@admin.register(Medecin)
class MedecinAdmin(admin.ModelAdmin):
    list_display = ('user', 'specialite', 'telephone')

@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ('user', 'date_naissance', 'telephone')

@admin.register(RendezVous)
class RendezVousAdmin(admin.ModelAdmin):
    list_display = ('patient', 'medecin', 'date', 'heure', 'statut')
    list_filter = ('statut', 'date', 'medecin') # Ajoute des filtres sur le côté droit

admin.site.register(Specialite)