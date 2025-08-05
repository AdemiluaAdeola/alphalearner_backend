from rest_framework import serializers
from core.models import *


class TopicSerializer(serializers.ModelSerializer):
    class Meta:
        model=Topic
        fields=[
            'id',
            'name',
            'code',
        ]

class CourseSerializer(serializers.ModelSerializer):
    #topic = TopicSerializer(many=True)
    class Meta:
        model=Course
        fields=[
            'id',
            'name',
            'code',
        ]

class CourseDetailSerializer(serializers.ModelSerializer):
    topic = TopicSerializer(many=True)
    class Meta:
        model=Course
        fields=[
            'id',
            'name',
            'code',
            'topic',
        ]

class OutlineSerializer(serializers.ModelSerializer):
    topic = TopicSerializer(read_only=True)
    class Meta:
        model = Outline
        fields = [
            'title',
            'body',
        ]

class TopicDetailSerializer(serializers.ModelSerializer):
    outline = OutlineSerializer(read_only = True, many=False)
    class Meta:
        model=Topic
        fields=[
            'id',
            'name',
            'outline',
        ]