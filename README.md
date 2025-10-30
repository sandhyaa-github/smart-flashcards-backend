# Smart Flashcard Backend (Django + DRF)

This project is a backend for an intelligent flashcard system that automatically classifies flashcards by **subject** (like Physics, Chemistry, Biology) using simple NLP keyword-based inference.

---

## Features
- Add flashcards with automatic **subject detection**
- Retrieve a **mixed batch** of flashcards from different subjects
- Built using **Django REST Framework (APIView style)**
- Rule-based keyword subject detection (extendable to ML/NLP models)
- Lightweight, clean, and scalable design

---

## Tech Stack
- **Python 3.10+**
- **Django 5+**
- **Django REST Framework**
- **NLTK** (for tokenization and keyword matching)

---

## Setup Instructions

### Clone the Repository
```bash
git clone https://github.com/<your-username>/smart-flashcards.git
cd smart-flashcards
