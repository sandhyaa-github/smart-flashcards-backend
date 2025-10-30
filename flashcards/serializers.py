from rest_framework import serializers
from django.contrib.auth.models import User

from flashcards.models import Flashcard, Student


class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = ['id', 'name', 'student_id']


class FlashcardSerializer(serializers.ModelSerializer):
    student = StudentSerializer(read_only=True)

    class Meta:
        model = Flashcard
        fields = ['id', 'student', 'question', 'answer', 'subject']
        read_only_fields = ['subject']
