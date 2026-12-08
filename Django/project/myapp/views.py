from django.shortcuts import render

def home(request):
    return render(request, 'form.html')


def result(request):
    if request.method == 'POST':

        name = request.POST.get('name')
        color = request.POST.get('color')

        form_data = request.POST

        return render(request, 'result.html', {
            'name': name,
            'color': color,
            'form_data': form_data
        })

# Create your views here.
