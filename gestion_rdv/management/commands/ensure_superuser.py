"""
Management command : ensure_superuser
--------------------------------------
Crée ou recrée entièrement le superuser à partir des variables
d'environnement Render. S'exécute automatiquement à chaque déploiement.

Variables d'environnement requises dans le dashboard Render :
  DJANGO_SUPERUSER_USERNAME  → ex: akram
  DJANGO_SUPERUSER_PASSWORD  → ex: MonMotDePasse123
  DJANGO_SUPERUSER_EMAIL     → ex: akram@example.com  (optionnel)
"""

import os
from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = "Crée ou remet à zéro le superuser depuis les variables d'environnement."

    def handle(self, *args, **kwargs):
        User = get_user_model()

        username = os.environ.get("DJANGO_SUPERUSER_USERNAME")
        password = os.environ.get("DJANGO_SUPERUSER_PASSWORD")
        email    = os.environ.get("DJANGO_SUPERUSER_EMAIL", "admin@example.com")

        if not username or not password:
            self.stderr.write(
                "⚠️  DJANGO_SUPERUSER_USERNAME ou DJANGO_SUPERUSER_PASSWORD "
                "non définis. Commande ignorée."
            )
            return

        user, created = User.objects.get_or_create(username=username)

        # Force tous les flags nécessaires à la connexion admin
        user.email        = email
        user.is_active    = True   # ← cause #1 des échecs silencieux
        user.is_staff     = True   # ← requis pour accéder à /admin/
        user.is_superuser = True
        user.set_password(password)  # hash propre garanti
        user.save()

        action = "créé" if created else "mis à jour"
        self.stdout.write(
            self.style.SUCCESS(
                f"✅  Superuser '{username}' {action} avec succès."
            )
        )
