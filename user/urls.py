from django.urls import path
from user.views import *

urlpatterns = [
    path('list/', UserListView.as_view()),
    path('<int:pk>/', UserDetailView.as_view()),
    #settings - update
    path('<int:pk>/profile/', ProfileView.as_view()),
    path('<int:pk>/info/', UserProfileEditView.as_view()),
    #pseudo-authentication
    path('signin/', signin, name='signin'),
    path('logout/', logout, name='logout'),
]
