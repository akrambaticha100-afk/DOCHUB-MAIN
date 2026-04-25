from django.urls import path
from django.contrib.auth import views as auth_views  # <-- C'EST LA LIGNE MANQUANTE
from . import views

urlpatterns = [
    path('medecins/', views.liste_medecins, name='liste_medecins'),
    path('reserver/<int:medecin_id>/', views.reserver_rdv, name='reserver_rdv'),
    
    # Authentification
    path('inscription/', views.inscription, name='inscription'),
    path('deconnexion/', views.deconnexion, name='deconnexion'),
    path('connexion/', auth_views.LoginView.as_view(template_name='gestion_rdv/connexion.html', next_page='liste_medecins'), name='connexion'),
]