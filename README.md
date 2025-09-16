# School Management System

Django project scaffold containing:
- Models: School, Teacher, Student, Subject
- Students belong to a School (ForeignKey)
- Teachers teach multiple Subjects (ManyToMany)
- Nested serializers showing students per school
- Optimized queries using select_related and prefetch_related

Run:
1. python -m venv venv
2. source venv/bin/activate (or venv\Scripts\activate on Windows)
3. pip install -r requirements.txt
4. python manage.py migrate
5. python manage.py runserver

Templates use Tailwind via CDN for an attractive UI.
