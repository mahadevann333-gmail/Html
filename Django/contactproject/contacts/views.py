from django.shortcuts import render
from .models import Contact

def home(request):
    message = ""

    if request.method == "POST":
        name = request.POST.get('full_name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')

        Contact.objects.create(
            full_name=name,
            email=email,
            phone=phone
        )

        message = f"Thank you, {name}!"

    return render(request, 'contact.html', {'message': message})