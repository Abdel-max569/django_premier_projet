from stages.models import Offre ,Etudiant,Candidature
from stages.forms import CandidatureForm
from django.shortcuts import get_object_or_404, render ,redirect
from django.contrib.auth.decorators import login_required,permission_required
from django.http.response import HttpResponseForbidden

@login_required
@permission_required("stages.add_candidature",raise_exception=True)
def candidate_offre(request,offre_id):
    offre = get_object_or_404(
        Offre,
        pk=offre_id
    )
    etudiant = get_object_or_404(
        Etudiant,
        user= request.user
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



@login_required
def changer_statut(request,candidature_id):
    user = request.user

    try:
        candidature = Candidature.objects.get(
            pk=candidature_id,
            offre__entreprise__tuteurs__user = user
        )
    except Candidature.DoesNotExist:
        return HttpResponseForbidden(
            "Vous n'etes pas autoriser a changer le status d'une candidature"
            )
        
        
    if request.method == "POST":
        print(request.POST.get("status"))
        status = request.POST.get("status")
        if status in ["refuse","retenue"]:
            candidature.statut = status
            candidature.save()
    

    return redirect("stages:detail_offre" , candidature.offre.id)

