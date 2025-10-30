from django.urls import path
from .views import FlashcardView, SubjectFlashcardsView, StudentView

urlpatterns = [
    path('student/', StudentView.as_view(), name='create_student'),
    path('flashcard/', FlashcardView.as_view(), name='add_flashcard'),
    path('get-subject/', SubjectFlashcardsView.as_view(), name='get_subject_flashcards'),
]