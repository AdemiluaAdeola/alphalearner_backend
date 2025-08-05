from django.db import models
from core.models import *

# Create your models here.
class Quiz(models.Model):
    topic = models.ForeignKey(Topic, related_name="quiz", on_delete=models.CASCADE)
    name = models.CharField(max_length=255)

    class Meta:
        verbose_name = 'Quiz'
        verbose_name_plural = 'Quizzes'

    def __str__(self):
        return self.name

class Question(models.Model):
    quiz = models.ForeignKey(Quiz, related_name="question", on_delete=models.CASCADE)
    question = models.TextField()
    option_a = models.CharField(max_length=255)
    option_b = models.CharField(max_length=255)
    option_c = models.CharField(max_length=255)
    option_d = models.CharField(max_length=255)
    correct = models.CharField(max_length=255)

    class Meta:
        verbose_name = 'Question'
        verbose_name_plural = 'Questions'

    def __str__(self):
        return self.quiz.title

class PracticeQuestion(models.Model):
    course = models.ForeignKey(Course, related_name="practice", default=1, on_delete=models.CASCADE)
    chapter = models.ForeignKey(Topic, related_name="practice", on_delete=models.CASCADE)
    question = models.TextField()
    answer = models.TextField()
    isverified = models.BooleanField(default=False)

    class Meta:
        verbose_name = 'Practice Question'
        verbose_name_plural = 'Practice Questions'

    def __str__(self):
        return self.chapter.name