from stages.models import Entreprise


def test_entreprise_s_affiche_avec_sa_ville(db):
    entreprise = Entreprise.objects.create(
        nom="Sokodé Numerique",
        ville="Sokodé",
        secteur="Services informatiques",
        contact="Contact@sokode-numerique.example",
    )
    
    assert str(entreprise) == "Sokodé Numerique (Sokodé)"
    
    