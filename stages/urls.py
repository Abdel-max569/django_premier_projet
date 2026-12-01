from django.urls import path

from stages.views import home, offres , candidature

from .views import entreprise

app_name = "stages"
urlpatterns = [
    path ('',home.home,
                name="home"),
    
    path ('entreprises/',entreprise.liste_entreprises,
            name="liste_entreprises"),
    
    path("offres/publier/<int:entreprise_id>/",offres.publier_offre,name="publier_offre"),
    
    path('entreprises/<int:entreprise_id>', entreprise.detail_entreprise, name="detail_entreprise"),
    
    path('offres/', offres.liste_offres, name="liste_offres"),
    
    path('offres/<int:offre_id>', offres.show_offer, name="detail_offre"),
    
    path('offres/<int:offre_id>/<int:etudiant_id>', candidature.candidate_offre, name="candidate_offre"),
    
    path('changer/statut/<int:candidature_id>', candidature.changer_statut, name="changer_statut"),
]

