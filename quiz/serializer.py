from rest_framework import serializers
from .models import *
from core.serializer import TopicSerializer

class QuizListSerializer(serializers.ModelSerializer):
    topic = TopicSerializer(read_only=True)
    #quiz = serializers.HyperlinkedIdentityField(view_name='start_quiz',lookup_field = "id",)
    class Meta:
        model = Quiz
        fields = [
            'id',
            'topic',
            'name',
            #'quiz',
        ]

class QuizSerializer(serializers.ModelSerializer):
    class Meta:
        model = Question
        fields = [
            'id',
            'question',
            'option_a',
            'option_b',
            'option_c',
            'option_d',
            'correct',
        ]

class TheorySerializer(serializers.ModelSerializer):
    class Meta:
        model = PracticeQuestion
        fields = [
            'id',
            'question',
            'answer',
        ]
#practice-list