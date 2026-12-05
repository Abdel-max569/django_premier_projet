from django.db import models

from .entreprise import Entreprise
from .competence import Competence
from django.core.exceptions import ValidationError

from stages.models.entreprise import Entreprise

class Offre(models.Model):
    titre = models.CharField(max_length=100)
    description = models.TextField(max_length=400)
    
    # entreprise = models.ForeignKey(
    #     Entreprise,
    #     related_name="offres",
    #     on_delete= models.PROTECT
    # )
    date_debut = models.DateField()
    date_fin = models.DateField()
    nb_place = models.PositiveIntegerField()
    
    competences = models.ManyToManyField(
                    Competence,
                    related_name="offres",
                   )
    
    entreprise = models.ForeignKey('Entreprise',related_name="offres",on_delete=models.PROTECT, null=True, blank=True)

   
    class Meta:
        ordering = ["titre"]

    def clean(self):
        if self.date_debut is not None and self.date_fin is not None:
            if self.date_fin < self.date_debut:
                raise ValidationError("La date de fin ne peut pas être antérieure à la date de début.")
                
   