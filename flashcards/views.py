from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
from .models import Student, Flashcard
from .serializers import FlashcardSerializer, StudentSerializer
from .utils import infer_subject
import random


class StudentView(APIView):
    def post(self, request):
        serializer = StudentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({
                "data": serializer.data,
                "message": "Student created successfully",
            }, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class FlashcardView(APIView):
    def post(self, request):
        student_id = request.data.get("student_id")
        question = request.data.get("question")
        answer = request.data.get("answer")

        if not (student_id and question and answer):
            return Response({"error": "Missing required fields"}, status=status.HTTP_400_BAD_REQUEST)

        student = get_object_or_404(Student, student_id=student_id)
        subject = infer_subject(question)

        flashcard = Flashcard.objects.create(
            student=student,
            question=question,
            answer=answer,
            subject=subject
        )

        return Response({
            "message": "Flashcard added successfully",
            "subject": subject
        }, status=status.HTTP_201_CREATED)


class SubjectFlashcardsView(APIView):
    def get(self, request):
        student_id = request.GET.get('student_id')
        limit = int(request.GET.get('limit', 5))
        if not student_id:
            return Response({"error": "student_id is required"}, status=status.HTTP_400_BAD_REQUEST)

        student = get_object_or_404(Student, student_id=student_id)
        flashcards = Flashcard.objects.filter(student=student)
        if not flashcards.exists():
            return Response({"message": "No flashcards found for this student."}, status=status.HTTP_200_OK)

        unique_subjects = list(flashcards.values_list(
            "subject", flat=True).distinct())
        random.shuffle(unique_subjects)
        selected_cards = []
        remaining_limit = limit
        per_subject = max(1, limit // len(unique_subjects))

        for subject in unique_subjects:
            if remaining_limit <= 0:
                break

            subject_cards = list(flashcards.filter(subject=subject))
            random.shuffle(subject_cards)

            take = min(per_subject, remaining_limit, len(subject_cards))
            selected_cards.extend(subject_cards[:take])
            remaining_limit -= take

        if len(selected_cards) < limit:
            remaining = list(set(flashcards) - set(selected_cards))
            random.shuffle(remaining)
            selected_cards.extend(remaining[:limit - len(selected_cards)])

        random.shuffle(selected_cards)
        serializer = FlashcardSerializer(selected_cards[:limit], many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
