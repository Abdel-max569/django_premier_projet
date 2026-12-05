from django import forms

from .models import Offre,Candidature

class OffresForm(forms.ModelForm):

    class Meta:
        model = Offre 
        fields = (
            "titre",
            "description",
            "date_debut",
            "date_fin",
            "nb_place",
            "competences"
        )
        
        
class CandidatureForm(forms.ModelForm):  
    class Meta:
        model = Candidature  
        fields = [
            "date_depot"
        ]     