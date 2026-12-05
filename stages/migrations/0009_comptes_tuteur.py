from django.db import migrations
from django.conf import settings 


def creer_les_comptes_tuteur(apps, schema_editor):
    TuteurEntreprise = apps.get_model("stages", "TuteurEntreprise")
    User = apps.get_model(settings.AUTH_USER_MODEL) 
    i = 0
    for tuteur in TuteurEntreprise.objects.filter(user=None):
        while User.objects.filter(username="tuteur" + str(i + 100)).exists():
            i += 1
        tuteur.user = User.objects.create_user(
            username="tuteur" + str(i + 100),
            password="tuteur2026",
            email="tuteur" + str(i + 100) + "@gmail.com"
        )
        tuteur.save()
        i += 1


class Migration(migrations.Migration):

    dependencies = [
        ('stages', '0009_tuteurentreprise_user'),
    ]

    operations = [
        migrations.RunPython(creer_les_comptes_tuteur),
    ]
