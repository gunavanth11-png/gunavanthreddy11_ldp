from django.urls import path
from . import views

urlpatterns = [
 feature/django-student-management
    path('', views.student_list, name='student_list'),
    path('api/students/', views.student_api, name='student_api'),
=======
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
main
]