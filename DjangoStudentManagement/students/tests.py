
from django.test import TestCase, Client
from django.urls import reverse
from students.models import Student


class StudentModelTest(TestCase):

    def setUp(self):
        self.student = Student.objects.create(
            name="Rahul",
            age=22,
            email="rahul@gmail.com",
            course="Python",
            phone="9876543210"
        )

    def test_student_creation(self):
        self.assertEqual(self.student.name, "Rahul")
        self.assertEqual(self.student.age, 22)
        self.assertEqual(self.student.course, "Python")

    def test_student_update(self):
        self.student.name = "Rahul Kumar"
        self.student.course = "Java"
        self.student.save()

        updated_student = Student.objects.get(id=self.student.id)

        self.assertEqual(updated_student.name, "Rahul Kumar")
        self.assertEqual(updated_student.course, "Java")

    def test_student_delete(self):
        student_id = self.student.id

        self.student.delete()

        self.assertFalse(
            Student.objects.filter(id=student_id).exists()
        )

    def test_student_count(self):
        self.assertEqual(Student.objects.count(), 1)


class StudentViewTest(TestCase):

    def setUp(self):
        self.client = Client()

        self.student = Student.objects.create(
            name="Priya",
            age=21,
            email="priya@gmail.com",
            course="Django",
            phone="9876543211"
        )

    def test_student_list_page(self):
        response = self.client.get("/")

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Priya")

    def test_add_student(self):
        response = self.client.post("/add/", {
            "name": "Amit",
            "age": 23,
            "email": "amit@gmail.com",
            "course": "Java",
            "phone": "9876543212"
        })

        self.assertEqual(response.status_code, 302)
        self.assertTrue(
            Student.objects.filter(email="amit@gmail.com").exists()
        )

    def test_update_student(self):
        response = self.client.post(
            f"/update/{self.student.id}/",
            {
                "name": "Priya Sharma",
                "age": 22,
                "email": "priya@gmail.com",
                "course": "Python",
                "phone": "9876543211"
            }
        )

        self.assertEqual(response.status_code, 302)

        self.student.refresh_from_db()

        self.assertEqual(self.student.name, "Priya Sharma")
        self.assertEqual(self.student.course, "Python")

    def test_delete_student(self):
        student_id = self.student.id

        response = self.client.post(
            f"/delete/{student_id}/"
        )

        self.assertEqual(response.status_code, 302)

        self.assertFalse(
            Student.objects.filter(id=student_id).exists()
        )
