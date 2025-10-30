#!/bin/bash
echo "Setting up Django settings module..."
export DJANGO_SETTINGS_MODULE=flashcard_project.settings

echo "Running makemigrations..."
python3 manage.py makemigrations

echo "Applying migrations..."
python3 manage.py migrate

