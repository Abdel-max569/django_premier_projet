from django.db import models
from django.db.models import Max
from django.utils import timezone
from .stage import Stage

class Convention(models.Model):
    stage = models.OneToOneField(
        Stage,
        on_delete=models.CASCADE,
        related_name="convention",
    )
    numero = models.CharField(
        unique=True,
        editable=False,
    )
    date_signature = models.DateField(
        null=True,
        blank=True,
    )

    def generer_numero(self):
        """Génère le prochain numéro au format CONV-AAAA-NNN."""
        annee = timezone.now().year
        prefixe = f"CONV-{annee}-"

        dernier_numero = (
            Convention.objects.filter(numero__startswith=prefixe)
            .aggregate(Max("numero"))["numero__max"]
        )

        if dernier_numero:
            sequence = int(dernier_numero.split("-")[-1]) + 1
        else:
            sequence = 1

        return f"{prefixe}{sequence:03d}"

    def save(self, *args, **kwargs):
        # On génère le numéro uniquement s'il n'est pas déjà défini
        if not self.numero:
            self.numero = self.generer_numero()

        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.numero} ({self.stage})"
