from django.db import models
from django.conf import settings 

from .personne import Personne


class EnseignantReferent(Personne):
    user = models.OneToOneField(
    settings.AUTH_USER_MODEL,on_delete=models.PROTECT, null=False )
    
                
    
    
    
    