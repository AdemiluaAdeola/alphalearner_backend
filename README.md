
### backend
# 🧠 AlphaLearner – AI-Powered Study Assistant

**AlphaLearner** is an AI-powered platform designed to help students plan, study, and track their academic progress. It integrates intelligent features like personalized quizzes, topic summaries, performance analytics, and a smart study planner tailored for students across different educational levels.

---

## 🚀 Features

- 📘 **Dynamic Quiz Generator** – Create quizzes based on school, course, topic, and exam type.
- 🧠 **Topic Summarizer** – Automatically generates key points from study materials.
- 📈 **Performance Tracker** – Monitors study time, quiz scores, and learning goals.
- 🗂 **Academic Profiles** – Personalized dashboards with course progress and analytics.
- 📅 **Study Planner** – Set up study goals, reminders, and AI-driven suggestions.
- ✍️ **Blog Integration** – Stay updated with curated study tips and summaries.

---

## ⚙️ Tech Stack

- **Backend**: Django, Django REST Framework  
- **Task Queue**: Celery + Redis  
- **Database**: PostgreSQL  
- **Authentication**: JWT (djangorestframework-simplejwt)  
- **Deployment**: Docker, GitHub Actions (CI/CD)

---

## 📄 Project Structure

```bash
alphalearner/
├── api/                # Core API logic (quizzes, summaries, analytics, etc.)
├── users/              # Authentication and user profiles
├── core/               # Course review feature for study reviews and revisions
├── blog/               # Blog feature for study tips and news
├── quiz/               # Quiz feature for study reviews
├── study_planner/      # Timetable and smart planner
├── requirements.txt
└── manage.py
