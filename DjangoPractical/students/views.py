from django.http import HttpResponse


def home(request):
    return HttpResponse("Welcome to Student Management!")


def about(request):
    return HttpResponse("This is a Student Management Application.")


def contact(request):
    return HttpResponse("Contact us at student@gmail.com")