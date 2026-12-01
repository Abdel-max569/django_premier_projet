import pytest
from django.urls import reverse
from django.contrib.auth import get_user_model
from stages.models import Offre, Etudiant,Entreprise

def test_anonyme_est_renvoyer_a_la_connexion(client,db):
    
    entreprise = Entreprise.objects.create(
        nom="TogoTech" 
    )

    offre = Offre.objects.create(
        titre="demain des l'aube",
        description="",
        date_debut="2000-01-20",
        date_fin="2004-02-25",
        nb_place=2,
        entreprise=entreprise,
    )
   
    
    User = get_user_model()
    utilisateur = User.objects.create_user(
        username="kofi.mensah",
        password="MotDePasseSecurise123!",
        email="kofi.mensah@exemple.tg",
    )

    etudiant = Etudiant.objects.create(
        user=utilisateur,
        nom="Mensah",
        prenom="Kofi",
        date_naissance="2002-05-15",  
        email="kofi.mensah@exemple.tg",
        sexe="M",
        matricule="ETU-2026-0042",
        promotion="2025-2026",
    )
    
    url = reverse("stages:candidate_offre", args=[offre.pk, etudiant.pk])
    response = client.post(url)
    
    assert response.status_code == 302 
    assert "/comptes/login" in response.headers["Location"]



