import pytest
from django.db import IntegrityError
from stages.models import Convention, Stage
from django.contrib.auth import get_user_model
from stages.models import (
    TuteurEntreprise,
    EnseignantReferent,
    Offre,
    Etudiant,
    Entreprise,
    Candidature,
)
from unittest.mock import patch
from datetime import datetime
from django.utils import timezone


@pytest.fixture
def entreprise(db):
    return Entreprise.objects.create(nom="TogoTech")


@pytest.fixture
def tuteur(db, entreprise):
    User = get_user_model()
    utilisateur = User.objects.create_user(
        username="tuteur pro",
        password="MotDePasseSecurise123!",
        email="tuteur.pro@exemple.tg",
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
    return tuteur


@pytest.fixture
def enseignant_referent(db):
    User = get_user_model()
    utilisateur = User.objects.create_user(
        username="enseignant_ref",
        password="MotDePasseSecurise123!",
        email="enseignant.ref@exemple.tg",
    )
    enseignant = EnseignantReferent.objects.create(
        user=utilisateur,
        nom="Agouda",
        prenom="Kodjo",
        date_naissance="1985-08-20",
        email="kodjo.agouda@exemple.tg",
        sexe="M",
    )
    return enseignant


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
def etudiant1(db):
    User = get_user_model()
    utilisateur = User.objects.create_user(
        username="kofi.mensah",
        password="MotDePasseSecurise123!",
        email="kofi.mensah@exemple.tg",
    )
    return Etudiant.objects.create(
        user=utilisateur,
        nom="Mensah",
        prenom="Kofi",
        date_naissance="2002-05-15",
        email="kofi.mensah@exemple.tg",
        sexe="M",
        matricule="ETU-2026-0042",
        promotion="2025-2026",
    )


@pytest.fixture
def etudiant2(db):
    User = get_user_model()
    utilisateur = User.objects.create_user(
        username="ami.koffi",
        password="MotDePasseSecurise123!",
        email="ami.koffi@exemple.tg",
    )
    return Etudiant.objects.create(
        user=utilisateur,
        nom="Koffi",
        prenom="Ami",
        date_naissance="2003-09-10",
        email="ami.koffi@exemple.tg",
        sexe="F",
        matricule="ETU-2026-0043",
        promotion="2025-2026",
    )


@pytest.fixture
def candidature1(db, etudiant1, offre):
    return Candidature.objects.create(
        etudiant=etudiant1,
        offre=offre,
        date_depot="2026-05-12",
    )


@pytest.fixture
def candidature2(db, etudiant2, offre):
    return Candidature.objects.create(
        etudiant=etudiant2,
        offre=offre,
        date_depot="2026-05-13",
    )


@pytest.fixture
def stage1(db, enseignant_referent, tuteur, candidature1):
    return Stage.objects.create(
        sujet="Stage_test1",
        enseignant_referent=enseignant_referent,
        tuteur_entreprise=tuteur,
        candidature=candidature1,
    )


@pytest.fixture
def stage2(db, enseignant_referent, tuteur, candidature2):
    return Stage.objects.create(
        sujet="Stage_test2",
        enseignant_referent=enseignant_referent,
        tuteur_entreprise=tuteur,
        candidature=candidature2,
    )


def test_numerotation_sequentielle(db, stage1, stage2):
    date_2026 = timezone.make_aware(datetime(2026, 12, 15))
    with patch("stages.models.convention.timezone.now", return_value=date_2026):
        conv1 = Convention.objects.create(stage=stage1)
        conv2 = Convention.objects.create(stage=stage2)

    print("Numéro 1 :", conv1.numero)
    print("Numéro 2 :", conv2.numero)

    assert conv1.numero == "CONV-2026-001"
    assert conv2.numero == "CONV-2026-002"


def test_convention_2028_repart_a_001(db, stage1, stage2):
    Convention.objects.create(stage=stage1, numero="CONV-2027-001")

    date_2028 = timezone.make_aware(datetime(2028, 1, 1))
    with patch("stages.models.convention.timezone.now", return_value=date_2028):
        conv_2028 = Convention.objects.create(stage=stage2)

    assert conv_2028.numero == "CONV-2028-001"


def test_sauvegarde_convention_existante_ne_change_pas_numero(db, stage1):
    conv = Convention.objects.create(stage=stage1)
    numero_initial = conv.numero

    conv.save()

    conv.refresh_from_db()
    assert conv.numero == numero_initial


def test_suppression_troisieme_convention_donne_006(
    db, etudiant1, enseignant_referent, tuteur, entreprise
):
    date_2027 = timezone.make_aware(datetime(2027, 5, 10))

    def creer_stage(numero_stage):
        offre_unique = Offre.objects.create(
            titre=f"Offre {numero_stage}",
            description="",
            date_debut="2027-01-20",
            date_fin="2027-06-25",
            nb_place=2,
            entreprise=entreprise,
        )
        cand = Candidature.objects.create(
            etudiant=etudiant1,
            offre=offre_unique,
            date_depot="2027-05-01",
        )
        return Stage.objects.create(
            sujet=f"Stage {numero_stage}",
            enseignant_referent=enseignant_referent,
            tuteur_entreprise=tuteur,
            candidature=cand,
        )

    with patch("stages.models.convention.timezone.now", return_value=date_2027):
        conventions = [
            Convention.objects.create(stage=creer_stage(i))
            for i in range(1, 6)
        ]

        conventions[2].delete()

        conv_suivante = Convention.objects.create(stage=creer_stage(6))

    assert conv_suivante.numero == "CONV-2027-006"


def test_unicite_numero_en_base_de_donnees(db, stage1, stage2):
    conv1 = Convention.objects.create(stage=stage1)

    conv2 = Convention(stage=stage2, numero=conv1.numero)

    with pytest.raises(IntegrityError):
        conv2.save()
