import pytest
from django.urls import reverse
from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group , Permission

from stages.models import Offre, Etudiant,Entreprise,Candidature,TuteurEntreprise


@pytest.fixture
def entreprise(db):
    return Entreprise.objects.create(
        nom="TogoTech"
    )

@pytest.fixture
def entreprise_concurrent(db):
    return Entreprise.objects.create(
        nom="entreprise concurrent"
    )

@pytest.fixture
def group_etudiant(db):
    group = Group.objects.create(name="etudiants")
    group.permissions.set(
        [Permission.objects.get(codename="add_candidature")]
    )
    return group     


@pytest.fixture
def group_tuteur(db):
    group = Group.objects.create(name="tuteurs")
    group.permissions.set(
        [Permission.objects.get(codename="add_offre")]
    )
    return group     


@pytest.fixture
def offre(entreprise):
    return Offre.objects.create(
        titre="demain des l'aube",
        description="",
        date_debut="2000-01-20",
        date_fin="2004-02-25",
        nb_place=2,
        entreprise=entreprise,
    )


@pytest.fixture
def etudiant(db,group_etudiant):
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
    
    group_etudiant.user_set.add(etudiant.user)
    return etudiant


@pytest.fixture
def tuteur(db,entreprise,group_tuteur):
    User = get_user_model()
    utilisateur = User.objects.create_user(
        username="tuteur pro",
        password="MotDePasseSecurise123!",
        email="tuteur.pro@exemple.tg"
        
    )
    tuteur = TuteurEntreprise.objects.create(
        user=utilisateur,
        entreprise=entreprise,
        nom="Mensah",
        prenom="Kofi",
        date_naissance="2002-05-15",
        email="kofi.mensah@exemple.tg",
        sexe="M",
    )
    
    group_tuteur.user_set.add(tuteur.user)
    return tuteur
    
@pytest.fixture    
def  tuteur_concurrent(entreprise_concurrent):
    User = get_user_model()
    utilisateur = User.objects.create_user(
        username="tuteur concurrent",
        password="MotDePasseSecurise123!",
        email="tuteur.pro@exemple.tg"
    )
    return TuteurEntreprise.objects.create(
        user=utilisateur,
        entreprise=entreprise_concurrent,
        nom="Super tuteur",
        prenom="Ali",
        date_naissance="2002-05-15",
        email="ali.ali@exemple.tg",
        sexe="M",
    )    


def test_anonyme_est_renvoyer_a_la_connexion(client, offre, etudiant):
    url = reverse("stages:candidate_offre", args=[offre.pk])
    response = client.post(url, data={"date_depot": "2026-05-12"})

    assert response.status_code == 302
    assert response.headers["Location"].startswith("/comptes/login")
    assert not Candidature.objects.exists()


def test_etudiant_candidature_en_son_propre_nom(client, offre, etudiant):
    client.force_login(etudiant.user)
    response = client.post(reverse("stages:candidate_offre",args=[offre.pk]),data={"date_depot": "2026-05-12"})
    
    print(response.text)
    assert response.status_code == 302
    assert Candidature.objects.get().etudiant == etudiant
    
    
    
def test_tuteur_ne_peut_pas_candidater(client, offre, tuteur):
    client.force_login(tuteur.user)
    response = client.post(reverse("stages:candidate_offre",args=[offre.pk]),data={"date_depot": "2026-05-12"})
    
    print(response.text)
    assert response.status_code == 403
    


def test_un_tuteur_concurrent_ne_peut_pas_approuver_une_candidature(client,db,tuteur_concurrent,etudiant,offre):
    candidature = Candidature.objects.create(
        etudiant = etudiant,
        offre = offre,
        date_depot = "2026-05-12"
    )
    
    client.force_login(tuteur_concurrent.user)
    response = client.post(
        reverse("stages:changer_statut",args=[candidature.pk]),
    )
    
    assert response.status_code == 403 
    
def test_un_personne_anonyme_changeant_status_provoque_500(client,db,etudiant,offre):
    candidature = Candidature.objects.create(
        etudiant = etudiant,
        offre = offre,
        date_depot = "2026-05-12"
    )
    response = client.post(
        reverse("stages:changer_statut",args=[candidature.pk]),
    )
    assert response.status_code == 302 
    
    
def test_un_etudiant_recoit_un_403_au_changement_status(client,db,etudiant,offre):
    candidature = Candidature.objects.create(
        etudiant = etudiant,
        offre = offre,
        date_depot = "2026-05-12"
    )
    client.force_login(etudiant.user)
    
    response = client.post(
        reverse("stages:changer_statut",args=[candidature.pk]),
    )
    
    
    assert response.status_code == 403 
         
         
###-----------------------Offre----------------------------------

def test_anonyme_cree_une_offre(db,client,entreprise):
    url = reverse("stages:publier_offre")
    data = {
        "titre": "demain des l'aube",
        "description": "",
        "date_debut": "2000-01-20",
        "date_fin": "2004-02-25",
        "nb_place": 2,
        "entreprise": entreprise.id, 
    }
    response = client.post(url,data=data)
    
    assert response.status_code == 302
    assert response.headers["Location"].startswith("/comptes/login")
    assert not Offre.objects.exists()
    

def test_etudiant_cree_une_offre(db,client,entreprise,etudiant):
    
    client.force_login(etudiant.user)
    url = reverse("stages:publier_offre")
    data = {
        "titre": "demain des l'aube",
        "description": "",
        "date_debut": "2000-01-20",
        "date_fin": "2004-02-25",
        "nb_place": 2,
        "entreprise": entreprise.id, 
    }
    response = client.post(url,data=data)
    
    assert response.status_code == 403

def test_tuteur_cree_une_offre(db,client,entreprise,tuteur):
    
    client.force_login(tuteur.user)
    url = reverse("stages:publier_offre")
    data = {
        "titre": "demain des l'aube",
        "description": "",
        "date_debut": "2000-01-20",
        "date_fin": "2004-02-25",
        "nb_place": 2,
        "entreprise": entreprise.id, 
    }
    response = client.post(url,data=data)
    
    assert response.status_code == 200

     
         