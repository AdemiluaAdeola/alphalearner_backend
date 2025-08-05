from django.urls import path
from .views import *

urlpatterns = [
	path('<str:name>/', QuizListPage.as_view(), name='quiz_list'),
	path('start/<int:id>/', StartQuiz.as_view(), name='start_quiz'),
	path('theory/<str:name>/<str:slug_field>/', PracticeQuestionPage.as_view(), name='theory_questions'),
]