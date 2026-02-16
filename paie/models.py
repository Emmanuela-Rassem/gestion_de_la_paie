from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator

# Create your models here.
class Employe(models.Model):
    # Informations personnelles
    user = models.OneToOneField(User, on_delete=models.CASCADE, null=True, blank=True)
    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    telephone = models.CharField(max_length=20, blank=True)
    date_naissance = models.DateField()
    date_embauche = models.DateField()
    
    # Informations professionnelles
    poste = models.CharField(max_length=100)
    service = models.CharField(max_length=100)
    numero_securite_sociale = models.CharField(max_length=50, unique=True)
    
    # Informations salariales
    salaire_base = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(0)])
    taux_horaire = models.DecimalField(max_digits=8, decimal_places=2, validators=[MinValueValidator(0)])
    
    # Statut
    actif = models.BooleanField(default=True)
    
    def __str__(self):
        return f"{self.prenom} {self.nom}"
    
    class Meta:
        verbose_name = "Employé"
        verbose_name_plural = "Employés"

class BulletinPaie(models.Model):
    MOIS_CHOICES = [
        (1, 'Janvier'), (2, 'Février'), (3, 'Mars'), (4, 'Avril'),
        (5, 'Mai'), (6, 'Juin'), (7, 'Juillet'), (8, 'Août'),
        (9, 'Septembre'), (10, 'Octobre'), (11, 'Novembre'), (12, 'Décembre')
    ]
    
    employe = models.ForeignKey(Employe, on_delete=models.CASCADE, related_name='bulletins')
    mois = models.IntegerField(choices=MOIS_CHOICES)
    annee = models.IntegerField()
    date_emission = models.DateField(auto_now_add=True)
    
    # Éléments de paie
    salaire_base = models.DecimalField(max_digits=10, decimal_places=2)
    heures_travaillees = models.DecimalField(max_digits=5, decimal_places=2, default=151.67)
    
    # Primes et indemnités
    prime_anciennete = models.DecimalField(max_digits=8, decimal_places=2, default=0)
    prime_panier = models.DecimalField(max_digits=8, decimal_places=2, default=0)
    prime_transport = models.DecimalField(max_digits=8, decimal_places=2, default=0)
    heures_supplementaires = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    
    # Cotisations (exemples simplifiés)
    cotisation_securite_sociale = models.DecimalField(max_digits=8, decimal_places=2, default=0)
    cotisation_retraite = models.DecimalField(max_digits=8, decimal_places=2, default=0)
    cotisation_mutuelle = models.DecimalField(max_digits=8, decimal_places=2, default=0)
    
    # Retenues
    avance_salaire = models.DecimalField(max_digits=8, decimal_places=2, default=0)
    absence = models.DecimalField(max_digits=8, decimal_places=2, default=0)
    
    # Totaux
    salaire_brut = models.DecimalField(max_digits=10, decimal_places=2, editable=False, null=True, blank=True)
    total_cotisations = models.DecimalField(max_digits=10, decimal_places=2, editable=False, null=True, blank=True)
    salaire_net = models.DecimalField(max_digits=10, decimal_places=2, editable=False, null=True, blank=True)
    
    def calculer_salaire(self):
        # Logique de calcul à implémenter
        pass
    
    def save(self, *args, **kwargs):
        # Calcul automatique avant sauvegarde
        self.calculer_salaire()
        super().save(*args, **kwargs)
    
    def __str__(self):
        return f"Bulletin {self.employe} - {self.get_mois_display()} {self.annee}"
    
    class Meta:
        verbose_name = "Bulletin de paie"
        verbose_name_plural = "Bulletins de paie"
        unique_together = ['employe', 'mois', 'annee']  # Évite les doublons

