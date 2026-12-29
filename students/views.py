
from django.shortcuts import render, redirect
from .models import Student

def home(request):
    return render(request, 'dashboard/index.html')


def add_student(request):
    if request.method == 'POST':
        name = request.POST.get('studentName')
        email = request.POST.get('studentEmail')
        roll = request.POST.get('rollNumber')
        course = request.POST.get('studentCourse')

        Student.objects.create(
            name=name,
            email=email,
            roll_number=roll,
            course=course
        )
        return redirect('add_student')

    students = Student.objects.all()
    return render(request, 'dashboard/add-student.html', {'students': students})


def delete_student(request, id):
    student = Student.objects.get(id=id)
    student.delete()
    return redirect('add_student')


def courses(request):
    return render(request, 'dashboard/courses.html')


def about(request):
    return render(request, 'dashboard/about.html')


def contact(request):
    return render(request, 'dashboard/contact.html')
