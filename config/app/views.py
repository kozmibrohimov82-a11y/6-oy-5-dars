from django.shortcuts import render
from django.http import HttpRequest
from .models import Course,Student
def index(request:HttpRequest):
    student=Student.objects.all()
    context={
        'title':"Wall street",
        "students":student
    }

    return render(request,'app/index.html',context)


def student_course(request:HttpRequest):

    course=Course.objects.all()
    student=Student.objects.all()

    context={
        'course':course,
        'student':student
    }
    return render(request,'app/about.html',context)