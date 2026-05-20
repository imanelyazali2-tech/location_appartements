from django.contrib.auth.models import AbstractUser
from django.db import models


class Utilisateur(AbstractUser):
    ROLES = (
        ('admin', 'Administrateur'),
        ('proprietaire', 'Propriétaire'),
        ('client', 'Client'),
    )
    role = models.CharField(max_length=20, choices=ROLES, default='client')
    telephone = models.CharField(max_length=20, blank=True)
    photo_profil = models.ImageField(upload_to='profils/', blank=True, null=True)
    bio = models.TextField(blank=True)

    def __str__(self):
        return f"{self.username} ({self.role})"

    def est_admin(self):
        return self.role == 'admin'

    def est_proprietaire(self):
        return self.role == 'proprietaire'

    def est_client(self):
        return self.role == 'client'


from django.db import models

# Create your models here.
