from django.shortcuts import get_object_or_404, render ,redirect
from django.http import HttpRequest, HttpResponse
from stages.forms import OffresForm
from django.contrib.auth.decorators import login_required , permission_required


from ..models import Entreprise ,Competence,Offre

def liste_offres(request:HttpRequest):
    return render(
        request,
        "stages/offres/liste_offres.html",
        {
            "offres": Offre.objects.select_related("entreprise")
                                    .prefetch_related("competences")
        }
        )


def show_offer(request:HttpRequest , offre_id:int):
    return render(
        request,
        "stages/offres/show_offer.html",
        {"offre":get_object_or_404(Offre,pk=offre_id)}
    )
    
@login_required
@permission_required("stages.add_offre",raise_exception=True)
def publier_offre(request:HttpRequest)->HttpResponse:
    entreprise = get_object_or_404(
        Entreprise,
        pk=request.user.id
    )    
    competences = Competence.objects.all()
    
    if request.method == "POST":
        form = OffresForm(request.POST)
        print(request.POST)
        print(request.POST.getlist("competences"))
        # offre = Offre.objects.create(
        #     entreprise = entreprise,
        #     titre = request.POST["titre"],
        #     description = request.POST["description"],
        #     date_debut = request.POST["date_debut"],
        #     date_fin = request.POST["date_fin"],
        #     nb_place = request.POST["nb_place"],
        # )
        
        if form.is_valid():
            offre = form.save(commit=False)
            offre.entreprise = entreprise
            offre.save()
            form.save_m2m()
            return redirect("stages:detail_offre" , offre_id= offre.id)
    else:
            form = OffresForm()
    return render(
        request,
        "stages/offres/publier_offre.html",
        {"entreprise":entreprise , "competences":competences,'form':form}
    )