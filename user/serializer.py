from rest_framework import serializers
from user.models import *


class SchoolSerializer(serializers.ModelSerializer):
    class Meta:
        model = School
        fields = [
            'id',
            'name',
        ]

class DeptSerializer(serializers.ModelSerializer):
    class Meta:
        model = Department
        fields = [
            'id',
            'name',
        ]

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = [
            'id',
            'username',
            'first_name',
            'last_name',
            'email',
        ]

class ProfileSerializer(serializers.ModelSerializer):
    school = SchoolSerializer()
    dept = DeptSerializer()
    class Meta:
        model=Profile
        fields = [
            'id',
            'avatar',
            'gender',
            'dob',
            'phone',
            'school',
            'dept',
            'bio',
            'instagram',
            'twitter',
            'linkedin',
            ]
        
class UserInfoSerializer(serializers.ModelSerializer):
    profile = ProfileSerializer()
    class Meta:
        model = User
        fields = [
            'id',
            'username',
            'first_name',
            'last_name',
            'email',
            'profile',
        ]
