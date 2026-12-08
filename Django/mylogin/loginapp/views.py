from django.shortcuts import render
import re

def login_view(request):

    email_error = ""
    password_error = ""

    if request.method == "POST":

        email = request.POST.get('email', '').strip()
        password = request.POST.get('password', '')

        # Email validation
        if not email:
            email_error = "Email is required."

        elif not re.match(r'^[\w.+-]+@[\w-]+(?:\.[\w-]+)+$', email):
            email_error = "Enter a valid email address."

        elif email.lower().endswith('@gmail.com'):
            email_error = "Gmail addresses are not allowed."

        # Password validation
        if not password:
            password_error = "Password is required."

        elif len(password) < 6:
            password_error = "Password must be at least 6 characters."

        # Check validation
        if not email_error and not password_error:
            return render(request, 'loginapp/success.html', {
                'email': email
            })

    return render(request, 'loginapp/login.html', {
    'email_error': email_error,
    'password_error': password_error,
    'email': request.POST.get('email', '')
})