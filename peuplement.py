import datetime
from stages.models import Competence, Entreprise, Etudiant, EnseignantReferent, TuteurEntreprise, Offre, Candidature, Stage

print("Début du peuplement de la base de données...")

# ---------------------------------------------------------
# 1. PEUPLEMENT DU MODÈLE : Competence
# ---------------------------------------------------------
# Nettoyage préalable pour éviter les doublons si vous relancez le script
Competence.objects.all().delete()

comp_python = Competence.objects.create(libelle='PYTHON')
comp_django = Competence.objects.create(libelle='DJANGO')
comp_sql = Competence.objects.create(libelle='SQL')
comp_js = Competence.objects.create(libelle='JS')
comp_html = Competence.objects.create(libelle='HTML_CSS')

# Ajout d'une option fictive si votre modèle l'accepte ou utilisation des existants démultipliés
print("-> 5 Compétences principales créées.")


# ---------------------------------------------------------
# 2. PEUPLEMENT DU MODÈLE : Entreprise
# ---------------------------------------------------------
Entreprise.objects.all().delete()

ent1 = Entreprise.objects.create(nom="Sirius Digital", ville="Lomé", secteur="Développement Web", contact="contact@sirius.tg")
ent2 = Entreprise.objects.create(nom="Togo Telecom", ville="Lomé", secteur="Télécommunications", contact="info@togotelecom.tg")
ent3 = Entreprise.objects.create(nom="Alpha Tech", ville="Sokodé", secteur="Sécurité Informatique", contact="support@alphatech.tg")
ent4 = Entreprise.objects.create(nom="CEET", ville="Atakpamé", secteur="Énergie", contact="ceet@ceet.tg")
ent5 = Entreprise.objects.create(nom="SAZOF", ville="Kara", secteur="Logistique", contact="contact@sazof.tg")
ent6 = Entreprise.objects.create(nom="SOTOCO", ville="Kpalimé", secteur="Agroalimentaire", contact="sotoco@sotoco.tg")

print("-> 6 Entreprises créées.")


# ---------------------------------------------------------
# 3. PEUPLEMENT DU MODÈLE : EnseignantReferent
# ---------------------------------------------------------
EnseignantReferent.objects.all().delete()

ens1 = EnseignantReferent.objects.create(nom="KOFFI", prenom="Jean", date_naissance="1980-05-12", email="jean.koffi@univ.tg", sexe="H")
ens2 = EnseignantReferent.objects.create(nom="AMEDEE", prenom="Abla", date_naissance="1985-09-22", email="abla.amedee@univ.tg", sexe="F")
ens3 = EnseignantReferent.objects.create(nom="SANNI", prenom="Moussa", date_naissance="1978-02-28", email="moussa.sanni@univ.tg", sexe="H")
ens4 = EnseignantReferent.objects.create(nom="ADJOVI", prenom="Fafa", date_naissance="1988-11-15", email="fafa.adjovi@univ.tg", sexe="F")
ens5 = EnseignantReferent.objects.create(nom="TRAORE", prenom="Ali", date_naissance="1982-07-04", email="ali.traore@univ.tg", sexe="H")
ens6 = EnseignantReferent.objects.create(nom="BALOGOUN", prenom="Ekoué", date_naissance="1975-12-30", email="ekoue.balogoun@univ.tg", sexe="H")

print("-> 6 Enseignants Référents créés.")


# ---------------------------------------------------------
# 4. PEUPLEMENT DU MODÈLE : TuteurEntreprise
# ---------------------------------------------------------
TuteurEntreprise.objects.all().delete()

tut1 = TuteurEntreprise.objects.create(nom="AGBÉGNIADAN", prenom="Kossi", date_naissance="1984-03-14", email="kossi@sirius.tg", sexe="H", entreprise=ent1)
tut2 = TuteurEntreprise.objects.create(nom=" Lawson", prenom="Sika", date_naissance="1989-10-10", email="sika@togotelecom.tg", sexe="F", entreprise=ent2)
tut3 = TuteurEntreprise.objects.create(nom="OUADJA", prenom="Abdou", date_naissance="1991-01-25", email="abdou@alphatech.tg", sexe="H", entreprise=ent3)
tut4 = TuteurEntreprise.objects.create(nom="DOSSOU", prenom="Afi", date_naissance="1987-06-18", email="afi@ceet.tg", sexe="F", entreprise=ent4)
tut5 = TuteurEntreprise.objects.create(nom="TCHALA", prenom="Essowavan", date_naissance="1983-08-08", email="essowavan@sazof.tg", sexe="H", entreprise=ent5)
tut6 = TuteurEntreprise.objects.create(nom="EKLOU", prenom="Komi", date_naissance="1990-04-02", email="komi@sotoco.tg", sexe="H", entreprise=ent6)

print("-> 6 Tuteurs d'Entreprise créés.")


# ---------------------------------------------------------
# 5. PEUPLEMENT DU MODÈLE : Etudiant
# ---------------------------------------------------------
Etudiant.objects.all().delete()

et1 = Etudiant.objects.create(nom="AGOUDA", prenom="Abdel", date_naissance="2005-07-29", email="abdel@etudiant.tg", sexe="H", matricule="TG-001", promotion="2025-2026")
et2 = Etudiant.objects.create(nom="ALI", prenom="Essohanam", date_naissance="2004-11-03", email="esso@etudiant.tg", sexe="H", matricule="TG-002", promotion="2025-2026")
et3 = Etudiant.objects.create(nom="BATAKO", prenom="Awa", date_naissance="2005-02-14", email="awa@etudiant.tg", sexe="F", matricule="TG-003", promotion="2025-2026")
et4 = Etudiant.objects.create(nom="GADO", prenom="Fadil", date_naissance="2003-08-19", email="fadil@etudiant.tg", sexe="H", matricule="TG-004", promotion="2024-2025")
et5 = Etudiant.objects.create(nom="KAMBOTE", prenom="Yasmine", date_naissance="2006-01-05", email="yasmine@etudiant.tg", sexe="F", matricule="TG-005", promotion="2025-2026")
et6 = Etudiant.objects.create(nom="TCHAGAO", prenom="Rachad", date_naissance="2004-05-23", email="rachad@etudiant.tg", sexe="H", matricule="TG-006", promotion="2024-2025")

# Liaison de la relation ManyToMany pour les compétences des étudiants
et1.competences.add(comp_python, comp_django, comp_sql)
et2.competences.add(comp_js, comp_html)
et3.competences.add(comp_python, comp_html)
et4.competences.add(comp_sql, comp_js)
et5.competences.add(comp_django, comp_html)
et6.competences.add(comp_python, comp_js)

print("-> 6 Étudiants créés et liés à leurs compétences.")


# ---------------------------------------------------------
# 6. PEUPLEMENT DU MODÈLE : Offre
# ---------------------------------------------------------
Offre.objects.all().delete()

o1 = Offre.objects.create(titre="Stage Développeur Django Fullstack", description="Conception d'une application de gestion interne.", date_debut="2026-11-01", date_fin="2027-02-28", nb_place=2, entreprise=ent1)
o2 = Offre.objects.create(titre="Administrateur de Base de Données SQL", description="Optimisation des requêtes et migration des données.", date_debut="2026-12-01", date_fin="2027-03-31", nb_place=1, entreprise=ent2)
o3 = Offre.objects.create(titre="Stage Développeur Frontend JS", description="Refonte complète de l'interface utilisateur web.", date_debut="2026-11-15", date_fin="2027-01-15", nb_place=3, entreprise=ent3)
o4 = Offre.objects.create(titre="Intégrateur Web HTML/CSS", description="Création de landing pages responsives et modernes.", date_debut="2026-11-01", date_fin="2026-12-31", nb_place=2, entreprise=ent4)
o5 = Offre.objects.create(titre="Développeur Backend Python Analyste", description="Écriture de scripts d'automatisation et IA.", date_debut="2027-01-10", date_fin="2027-06-30", nb_place=1, entreprise=ent5)
o6 = Offre.objects.create(titre="Stage Data Analyst junior", description="Exploitation et visualisation de rapports SQL.", date_debut="2026-11-20", date_fin="2027-02-20", nb_place=2, entreprise=ent6)

# Liaison de la relation ManyToMany pour les compétences requises par les offres
o1.competences.add(comp_python, comp_django)
o2.competences.add(comp_sql)
o3.competences.add(comp_js)
o4.competences.add(comp_html)
o5.competences.add(comp_python)
o6.competences.add(comp_sql, comp_python)

print("-> 6 Offres créées et liées à leurs compétences.")


# ---------------------------------------------------------
# 7. PEUPLEMENT DU MODÈLE : Candidature
# ---------------------------------------------------------
Candidature.objects.all().delete()

# Respect de la contrainte d'unicité (UniqueConstraint) : un étudiant ne postule qu'une seule fois à une offre donnée
cand1 = Candidature.objects.create(etudiant=et1, offre=o1, date_depot="2026-10-15", statut="retenue")
cand2 = Candidature.objects.create(etudiant=et2, offre=o3, date_depot="2026-10-16", statut="depose")
cand3 = Candidature.objects.create(etudiant=et3, offre=o1, date_depot="2026-10-17", statut="refuse")
cand4 = Candidature.objects.create(etudiant=et4, offre=o2, date_depot="2026-10-18", statut="retenue")
cand5 = Candidature.objects.create(etudiant=et5, offre=o4, date_depot="2026-10-19", statut="depose")
cand6 = Candidature.objects.create(etudiant=et6, offre=o6, date_depot="2026-10-20", statut="retenue")

print("-> 6 Candidatures insérées.")


# ---------------------------------------------------------
# 8. PEUPLEMENT DU MODÈLE : Stage
# ---------------------------------------------------------
Stage.objects.all().delete()

# Respect de la contrainte OneToOneField : chaque stage doit posséder une candidature unique
stg1 = Stage.objects.create(sujet="Développement du module de Gestion Hôtel en Django", enseignant_referent=ens1, tuteur_entreprise=tut1, candidature=cand1)
stg2 = Stage.objects.create(sujet="Audit et optimisation des index de base de données", enseignant_referent=ens2, tuteur_entreprise=tut2, candidature=cand4)
stg3 = Stage.objects.create(sujet="Mise en place de l'outil d'analyse prédictive coton", enseignant_referent=ens3, tuteur_entreprise=tut6, candidature=cand6)

# Pour atteindre au moins 6 objets "Stage", créons 3 autres candidatures spécifiques à lier à de nouveaux stages
cand_supp1 = Candidature.objects.create(etudiant=et3, offre=o5, date_depot="2026-10-21", statut="retenue")
cand_supp2 = Candidature.objects.create(etudiant=et5, offre=o3, date_depot="2026-10-22", statut="retenue")
cand_supp3 = Candidature.objects.create(etudiant=et2, offre=o4, date_depot="2026-10-23", statut="retenue")

stg4 = Stage.objects.create(sujet="Automatisation de scripts de serveurs en Python", enseignant_referent=ens4, tuteur_entreprise=tut5, candidature=cand_supp1)
stg5 = Stage.objects.create(sujet="Refonte du portail web grand public", enseignant_referent=ens5, tuteur_entreprise=tut3, candidature=cand_supp2)
