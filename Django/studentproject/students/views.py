from django.shortcuts import render

def student_list(request):

    students = [
        {
            'name': 'Rahul',
            'grade': 'A',
            'passed': True
        },
        {
            'name': 'Anjali',
            'grade': 'B',
            'passed': True
        },
        {
            'name': 'Arun',
            'grade': 'D',
            'passed': False
        },
        {
            'name': 'Meera',
            'grade': 'A+',
            'passed': True
        }
    ]

    return render(request, 'students/student_list.html', {
        'students': students
    })
