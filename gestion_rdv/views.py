from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from .models import Medecin

def liste_medecins(request):
    # L'ORM de Django : ceci équivaut à "SELECT * FROM Medecin" en SQL
    medecins = Medecin.objects.all() 
    
    # On envoie ces données au futur fichier HTML de Mehdi
    return render(request, 'gestion_rdv/liste_medecins.html', {'medecins': medecins})

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Medecin, Patient, RendezVous

def reserver_rdv(request, medecin_id):
    # 1. On identifie le médecin ciblé
    medecin = get_object_or_404(Medecin, id=medecin_id)
    
    # 2. Si le système reçoit des données (méthode POST)
    if request.method == 'POST':
        # On intercepte la date et l'heure envoyées
        date_rdv = request.POST.get('date')
        heure_rdv = request.POST.get('heure')
        motif_rdv = request.POST.get('motif', 'Consultation générale')
        
        # On récupère le patient connecté (grâce au OneToOneField créé précédemment)
        try:
            patient = request.user.patient
        except:
            messages.error(request, "Erreur : Vous devez être connecté en tant que patient pour réserver.")
            return redirect('liste_medecins') # On le renverra vers l'accueil

        # 3. L'ALGORITHME : Vérification des conflits (Anti-Double Réservation)
        conflit = RendezVous.objects.filter(medecin=medecin, date=date_rdv, heure=heure_rdv).exists()
        
        if conflit:
            # Créneau déjà pris !
            messages.error(request, f"Désolé, le Dr. {medecin.user.last_name} est déjà pris à cette date et heure.")
        else:
            # Créneau libre : On sauvegarde dans la base de données
            RendezVous.objects.create(
                patient=patient,
                medecin=medecin,
                date=date_rdv,
                heure=heure_rdv,
                motif=motif_rdv
            )
            messages.success(request, "Parfait ! Votre rendez-vous est confirmé.")
            return redirect('liste_medecins') # Redirection après le succès
            
    # Si la méthode est GET, on prépare juste l'affichage de la page
    return render(request, 'gestion_rdv/formulaire_rdv.html', {'medecin': medecin})

def inscription(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            # 1. On sauvegarde le nouvel utilisateur
            user = form.save()
            # 2. IMPORTANT : On crée son profil "Patient" automatiquement
            Patient.objects.create(user=user, telephone="À renseigner",date_naissance="2000-01-01")
            # 3. On le connecte tout de suite après l'inscription
            login(request, user)
            messages.success(request, f"Bienvenue sur DocHub, {user.username} !")
            return redirect('liste_medecins')
    else:
        form = UserCreationForm()
    
    return render(request, 'gestion_rdv/inscription.html', {'form': form})

def deconnexion(request):
    logout(request)
    messages.info(request, "Vous avez été déconnecté. À bientôt !")
    return redirect('liste_medecins')