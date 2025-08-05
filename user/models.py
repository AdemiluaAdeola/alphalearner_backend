from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class UserType(models.Model):
    user = models.OneToOneField(User, related_name="usertype", on_delete=models.CASCADE)
    is_premiun = models.BooleanField(default=False)

    def __str__(self):
        return self.user.username + "'s subscription"


class School(models.Model):
    name=models.CharField(max_length=2000000000000000)
    short_code = models.CharField(max_length=2000000000000000)

    def __str__(self):
        return self.name

class Department(models.Model):
    name = models.CharField(max_length=2000000000000000)

    def __str__(self):
        return self.name

class Profile(models.Model):
    gender_choices = (
        ("Male", "Male"),
        ("Female", "Female"),
    )
    user=models.OneToOneField(User, related_name='profile', on_delete=models.CASCADE)
    avatar = models.URLField(blank=True, null=True)
    gender = models.CharField(max_length=25, choices=gender_choices)
    dob = models.DateField()
    school = models.ForeignKey(School, on_delete=models.DO_NOTHING, blank=True, null=True)
    dept = models.ForeignKey(Department, on_delete=models.DO_NOTHING, blank=True, null=True)
    phone = models.PositiveBigIntegerField()
    bio = models.TextField()
    instagram = models.URLField(blank=True, null=True)
    twitter = models.URLField(blank=True, null=True)
    linkedin = models.URLField(blank=True, null=True)

    @property
    def get_phone_number(self):
        return f"+234{str(self.phone)}"
    
    def __str__(self):
        return self.user.username

