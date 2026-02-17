from django.urls import path
from .views import *
urlpatterns = [
    path('',index),
    path('student/<course_id>/',student_course),
]
