from django.shortcuts import render
from rest_framework import permissions, status, viewsets
from rest_framework.views import APIView
from core.models import *
from core.serializer import *
from rest_framework.response import Response
from rest_framework.generics import *
from user.models import School
from user.serializer import SchoolSerializer
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter

# Create your views here.
class CourseListView(ListAPIView):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer
    permission_classes = [permissions.AllowAny]

class CourseDetailView(RetrieveAPIView):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer
    permission_classes = [permissions.AllowAny]
    lookup_field = 'code'

class SchoolViewset(viewsets.ModelViewSet):
    queryset = School.objects.all()
    serializer_class = SchoolSerializer
    permission_classes = [permissions.AllowAny]
    # filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    # filterset_fields = ['school']
    # search_fields = ['name', 'description',]

# class OutlineView(APIView):
#     def get(self, request, format=None, **kwargs):
#         outline = Outline.objects.filter(topic__id = kwargs['id']).first()
#         serializer = OutlineSerializer(instance=outline)
#         return Response(serializer.data, status=status.HTTP_200_OK)

class TopicDetailView(RetrieveAPIView):
    queryset = Topic.objects.all()
    serializer_class = TopicSerializer
    permission_classes = [permissions.AllowAny]
    lookup_field = 'pk'