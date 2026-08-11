from django.shortcuts import render
from .models import Student, Teacher


def students(request):
    student_data = Student.objects.all()
    return render(request, 'school/students.html', {'students': student_data})


def teachers(request):
    teacher_data = Teacher.objects.all()
    return render(request, 'school/teachers.html', {'teachers': teacher_data})