

# Create your views here.
from django.shortcuts import render

def home(request):
    return render(request, 'form.html')


def result(request):

    username = request.GET.get('username')

    form_data = request.GET

    return render(request, 'result.html', {
        'username': username,
        'form_data': form_data
    })