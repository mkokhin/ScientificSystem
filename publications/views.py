from django.shortcuts import render, redirect
from .models import Publication
from .forms import PublicationForm

def publication_list(request):
    publications = Publication.objects.filter(authors=request.user)
    return render(request, 'publications/list.html', {'publications': publications})

def add_publication(request):
    if request.method == 'POST':
        form = PublicationForm(request.POST, request.FILES)
        if form.is_valid():
            publication = form.save(commit=False)
            publication.authors.add(request.user)
            publication.save()
            return redirect('publication-list')
    else:
        form = PublicationForm()
    return render(request, 'publications/add.html', {'form': form})