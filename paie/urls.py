from django.urls import path
from . import views

app_name = 'paie'

urlpatterns = [
    path('', views.accueil, name='accueil'),  # Un seul chemin racine
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    
    # Supprimez cette ligne : path('', views.index, name='index'),
    
    # Vos autres URLs (à ajouter)
    path('employes/', views.liste_employes, name='liste_employes'),
    path('employes/ajouter/', views.ajouter_employe, name='ajouter_employe'),
    path('employes/<int:pk>/', views.detail_employe, name='detail_employe'),
    path('bulletins/', views.liste_bulletins, name='liste_bulletins'),
    path('employes/<int:employe_pk>/bulletin/generer/', views.generer_bulletin, name='generer_bulletin'),
    path('employes/<int:employe_pk>/bulletin/generer/', views.generer_bulletin, name='generer_bulletin'),

]