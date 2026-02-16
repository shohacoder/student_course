from django.urls import path, include

from .views import students_view, students_by_course, student_detail

urlpatterns = [
    path('', students_view, name="home"),
    path('course/<int:course_id>', students_by_course, name="by_course"),
    path("student/<int:pk>", student_detail, name="detail"),
]
