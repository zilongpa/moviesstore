from django.shortcuts import render, redirect
from .models import Vote, Petition
# Create your views here.


def index(request):
    template_data = {}
    template_data["petitions"] = Petition.objects.all()
    template_data['title'] = 'Petitions'
    print(template_data["petitions"])

    if request.method == 'GET':
        return render(request, 'petitions/index.html', {'template_data': template_data})

    if "action" in request.POST:
        action = request.POST["action"]
        movie = request.POST["movie"]
        petition = Petition.objects.filter(name__icontains=movie)[0]
        if action == "upvote":
            vote = Vote()
            vote.user = request.user
            vote.petition = petition
            vote.save()
        elif action == "downvote":
            vote = Vote.objects.get(petition=petition, user=request.user)
            vote.delete()
            if petition.vote_count == 0:
                petition.delete()

    if "name" in request.POST and "description" in request.POST:
        petition = Petition()
        petition.name = request.POST["name"]
        petition.description = request.POST["description"]
        petition.save()
        vote = Vote()
        vote.user = request.user
        vote.petition = petition
        vote.save()

    return render(request, 'petitions/index.html', {'template_data': template_data})
