from django.shortcuts import render

def employee_list(request):

    employees = [
        {
            'name': 'Rahul',
            'job_title': 'Python Developer',
            'salary': 30000,
            'is_full_time': True
        },
        {
            'name': 'Anjali',
            'job_title': 'Web Designer',
            'salary': 25000,
            'is_full_time': False
        },
        {
            'name': 'Arun',
            'job_title': 'Django Developer',
            'salary': 35000,
            'is_full_time': True
        }
    ]

    return render(request, 'employees/employees_list.html', {
        'employees': employees
    })
# Create your views here.
