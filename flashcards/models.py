from django.db import models
from django.contrib.auth.models import User

# Create your models here.
from django.db import models


class Student(models.Model):
    name = models.CharField(max_length=50, verbose_name="student_name")
    student_id = models.CharField(max_length=10, verbose_name="student_id")

    def __str__(self):
        return self.name


class Flashcard(models.Model):
    student = models.ForeignKey(
        Student, on_delete=models.CASCADE, related_name='flashcard_student')
    question = models.TextField(null=True, blank=True)
    answer = models.TextField(null=True, blank=True)
    subject = models.CharField(max_length=100, verbose_name='subject')

    def __str__(self):
        return f"{self.subject} - {self.question[:30]}"
