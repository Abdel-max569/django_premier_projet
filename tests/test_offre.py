from stages.models.offre import Offre

def test_offre_affiche_bien():
    offre = Offre.objects.create(
        titre="demain des l'aube",
        description="",
        date_debut="20-01-2000",
        date_fin="25-02-2004",
        nb_place=2,
        entreprise=1,
    )
    
    
    
    
    
    