from django.db import models


class Student(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
 feature/django-student-management
    email = models.EmailField(unique=True)
=======
 main
    course = models.CharField(max_length=100)

    def __str__(self):
        return self.name