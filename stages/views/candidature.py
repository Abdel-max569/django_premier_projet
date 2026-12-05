from stages.models import Offre ,Etudiant,Candidature
from stages.forms import CandidatureForm
from django.shortcuts import get_object_or_404, render ,redirect


def candidate_offre(request,offre_id ,etudiant_id):
    offre = get_object_or_404(
        Offre,
        pk=offre_id
    )
    etudiant = get_object_or_404(
        Etudiant,
        pk= etudiant_id
    )
    if request.method == "POST":
        print("request.method")
        form = CandidatureForm(request.POST)
        
        if form.is_valid() :
            candidature = form.save(commit=False)
            candidature.offre = offre
            candidature.etudiant = etudiant
            candidature.statut = "depose"
            form.save()
            form.save_m2m()
            return redirect("stages:detail_offre",offre_id)
        
    else:
        form = CandidatureForm()    



    return render(request,"stages/candidature/candidater.html",{
        "form":form
    })

def changer_statut(request,candidature_id):
    candidature = get_object_or_404(
        Candidature,
        pk=candidature_id
    )
    
    if request.method == "POST":
        print(request.POST.get("status"))
        status = request.POST.get("status")
        if status in ["refuse","retenue"]:
            candidature.statut = status
            candidature.save()
    

    return redirect("stages:detail_offre" , candidature.offre.id)