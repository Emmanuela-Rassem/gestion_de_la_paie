from django.contrib import admin
from .models import Employe, BulletinPaie

# Register your models here.
class EmployeAdmin(admin.ModelAdmin):
    list_display = ['nom', 'prenom', 'poste', 'service', 'salaire_base', 'actif']
    list_filter = ['service', 'actif', 'date_embauche']
    search_fields = ['nom', 'prenom', 'email']
    list_editable = ['actif']
    fieldsets = (
        ('Informations personnelles', {
            'fields': ('user', 'nom', 'prenom', 'email', 'telephone', 'date_naissance')
        }),
        ('Informations professionnelles', {
            'fields': ('poste', 'service', 'date_embauche', 'numero_securite_sociale')
        }),
        ('Informations salariales', {
            'fields': ('salaire_base', 'taux_horaire', 'actif')
        }),
    )

class BulletinPaieAdmin(admin.ModelAdmin):
    list_display = ['employe', 'get_mois_display', 'annee', 'salaire_brut', 'salaire_net']
    list_filter = ['mois', 'annee']
    search_fields = ['employe__nom', 'employe__prenom']
    readonly_fields = ['salaire_brut', 'total_cotisations', 'salaire_net']

admin.site.register(Employe, EmployeAdmin)
admin.site.register(BulletinPaie, BulletinPaieAdmin)


