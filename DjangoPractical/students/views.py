 feature/django-student-management
from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import Student
from .serializers import StudentSerializer


def student_list(request):
    students = Student.objects.all()

    return render(
        request,
        'students/student_list.html',
        {'students': students}
    )


@api_view(['GET', 'POST'])
def student_api(request):

    if request.method == 'GET':
        students = Student.objects.all()
        serializer = StudentSerializer(students, many=True)
        return Response(serializer.data)

    if request.method == 'POST':
        serializer = StudentSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)

        return Response(serializer.errors, status=400)
=======
from django.http import HttpResponse


def home(request):
    return HttpResponse("Welcome to Student Management!")


def about(request):
    return HttpResponse("This is a Student Management Application.")


def contact(request):
    return HttpResponse("Contact us at student@gmail.com")
main
