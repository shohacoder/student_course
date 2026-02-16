from django.shortcuts import render

from .models import Student, Course

def students_view(request):
    students = Student.objects.all()
    courses = Course.objects.all()

    context = {
        "title" : "Leaders Academy",
        "students" :   students,
        "courses" : courses
    }
    
    return  render(request, "core/students.html", context)


def students_by_course(request, course_id):
    course = Course.objects.get(id=course_id)

    students = Student.objects.filter(course_id=course_id)
    courses = Course.objects.all()

    context = {
        "title": course.name,
        "students" : students,
        "courses" : courses
    }

    return render(request, "core/students.html", context)


def student_detail(request, pk):
    student = Student.objects.get(pk=pk)

    context = {
        "student" : student
    }

    return render(request,"core/detail.html", context)

