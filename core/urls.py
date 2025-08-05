from django.urls import path, include
from core.views import *
from rest_framework import routers

router = routers.DefaultRouter()
router.register(r'school', SchoolViewset)

urlpatterns = [
    path('', include(router.urls)),
    path('course/list/', CourseListView.as_view()),
    path('course/<str:code>/', CourseDetailView.as_view()),
    path('topic/<int:pk>/', TopicDetailView.as_view()),
]
