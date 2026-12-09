from django.shortcuts import render
from .models import Movie

def home(request):
    message = ""

    if request.method == "POST":
        name = request.POST.get('name')
        year = request.POST.get('year')

        Movie.objects.create(name=name, year=year)

        message = f"Movie saved: {name} ({year})"

    return render(request, 'movie.html', {'message': message})