from django.shortcuts import render, redirect
from rest_framework import permissions, status, viewsets
from rest_framework.views import APIView
from user.models import *
from user.serializer import *
from rest_framework.response import Response
from rest_framework.generics import *
from django.contrib.auth.models import User
from django.contrib import auth
from django.contrib.auth.decorators import login_required
from django.contrib import messages

# Create your views here.
class UserListView(ListAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAdminUser]

class UserDetailView(RetrieveAPIView):
    queryset = User.objects.all()
    serializer_class = UserInfoSerializer
    permission_classes = [permissions.IsAdminUser]
    lookup_field='pk'

class ProfileView(RetrieveUpdateAPIView):
    """
    Retrieve or update user profile information.
    Supports GET (retrieve) and PUT/PATCH (update) methods.
    """
    queryset = Profile.objects.all()
    serializer_class = ProfileSerializer
    permission_classes = [permissions.IsAuthenticated]
    lookup_field = 'user__id'
    lookup_url_kwarg = 'pk'

    def get_object(self):
        """Override to include ownership check"""
        obj = get_object_or_404(self.get_queryset(), user__id=self.kwargs[self.lookup_url_kwarg])
        self.check_object_permissions(self.request, obj)
        return obj

    def check_object_permissions(self, request, obj):
        """Check if the requesting user owns the profile"""
        super().check_object_permissions(request, obj)
        if request.user.id != obj.user.id:
            self.permission_denied(
                request,
                message="Not authorized to access this profile.",
                code=status.HTTP_403_FORBIDDEN
            )

class UserProfileEditView(RetrieveUpdateAPIView):
    queryset = User.objects.all()
    serializer_class = UserInfoSerializer
    permission_classes = [permissions.IsAuthenticated]
    lookup_field = 'pk'

    def check_object_permissions(self, request, obj):
        """Check if the requesting user owns the profile"""
        super().check_object_permissions(request, obj)
        if request.user.id != obj.pk:
            self.permission_denied(
                request,
                message="Not authorized to access this profile.",
                code=status.HTTP_403_FORBIDDEN
            )

def signin(request):
    
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = auth.authenticate(username=username, password=password)

        if user is not None:
            auth.login(request, user)
            return redirect('/')
        else:
            messages.info(request, 'Credentials Invalid')
            return redirect('signin')

    else:
        return render(request, 'signin.html')

@login_required(login_url='signin')
def logout(request):
    auth.logout(request)
    return redirect('signin')