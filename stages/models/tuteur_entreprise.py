from django.db import models

from .personne import Personne
from django.conf import settings 

from .entreprise import Entreprise

class TuteurEntreprise(Personne):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,on_delete=models.PROTECT, null=False )
    
    entreprise = models.ForeignKey(
        Entreprise, 
        related_name="entreprise",
        on_delete=models.CASCADE
    )
    

    
    
    
    